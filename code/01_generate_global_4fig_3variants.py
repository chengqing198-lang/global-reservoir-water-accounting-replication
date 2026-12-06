"""Compose all four main figures at exact 159.2 mm ISO A4 width across three publication editions."""
import argparse
import io
import json
import os
import re
import subprocess
import sys
import warnings
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parent
ENV = Path(sys.prefix)
os.environ.setdefault("GDAL_DATA", str(ENV / "Library/share/gdal"))
os.environ.setdefault("PROJ_DATA", str(ENV / "Library/share/proj"))
sys.dont_write_bytecode = True

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap, ListedColormap
from matplotlib.path import Path as MplPath
from matplotlib.patches import PathPatch, Rectangle
from fontTools.ttLib import TTFont
import geopandas as gpd
import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import pymupdf as mu
from pyproj import Transformer
from scipy.stats import gaussian_kde, spearmanr
from shapely import union_all
from shapely.geometry import box
from shapely.geometry.polygon import orient

WIDTH = 159.2
HEIGHTS = [122, 80, 120, 86]
NAMES = [
    "Fig1_Global_Coverage_and_Scale_Collapse",
    "Fig2_Global_Phase_Diagram_Flat_vs_Seasonal",
    "Fig3_Observed_ResOpsUS_and_Global_GRS",
    "Fig4_Natural_Storage_Buffering_and_Hangzhou_Anchor",
]
EDITION = ["Nature Water Editorial", "HESS / NeuralHydrology & Nayak", "PNAS / WRR Print Classic"]
INK = "#20292E"
MUTED = "#50616B"
RULE = "#CDD5D8"
BINS = ["<0.60", "0.60-0.85", "0.85-1.15", "1.15-1.65", ">=1.65"]
ALPHA = [0, 0.05, 0.15, 0.30, 0.50, 1.0]
REGIONS = ["Global", "Europe", "South America", "North America", "Oceania"]
COLORS = {
    "A": ("#1B6B63", "#C45A3B", "#3B6E9C", "#6B7280"),
    "B": ("#31688E", "#6D597A", "#440154", "#7D6B99"),
    "C": ("#1E3A5F", "#9E2A3B", "#C88A2E", "#5A6772"),
}
HEAT = {
    "A": ["#D5EAE6", "#EBE3C6", "#E1B78C", "#C57654", "#8E3F32"],
    "B": "cividis",
    "C": ["#FBF4E2", "#E3C989", "#C8954A", "#A25935", "#72303B"],
}
# 5 discrete GMS classes matching Zone thresholds: <10 (I), 10-20, 20-30 (II), 30-45, >=45 (III)
GMS_EDGES = [0, 10, 20, 30, 45, 100]
GMS_PALETTE = {
    "A": ["#BFE2DA", "#69B5AC", "#1F7A72", "#DE8A5A", "#A63B2A"],
    "B": ["#CFE6B8", "#6DC29C", "#2A8F9B", "#3E548C", "#440154"],
    "C": ["#D4E2EC", "#88AEC9", "#3E6D96", "#C88A2E", "#9E2A3B"],
}

mpl.rcParams.update({
    "font.family": ["Arial", "DejaVu Sans"],
    "font.size": 8,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "text.color": INK,
    "axes.labelcolor": INK,
    "xtick.color": INK,
    "ytick.color": INK,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.6,
    "ytick.labelsize": 7.6,
    "axes.linewidth": 0.6,
    "axes.unicode_minus": True,
    "legend.frameon": False,
    "savefig.bbox": None,
    "path.simplify": False,
})


def pretty(s):
    return s.replace(">=", "≥").replace("-", "–")


def cmap(source):
    return mpl.colormaps[source] if isinstance(source, str) else LinearSegmentedColormap.from_list("local", source)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def geom_to_paths(geom):
    out = []
    if geom is None or geom.is_empty:
        return out
    geoms = [geom] if geom.geom_type == "Polygon" else list(geom.geoms)
    for polygon in geoms:
        if polygon.is_empty or polygon.geom_type != "Polygon" or polygon.area == 0:
            continue
        polygon = orient(polygon, sign=1)
        parts = []
        for ring in [polygon.exterior, *polygon.interiors]:
            coords = np.asarray(ring.coords)
            if len(coords) < 4:
                continue
            codes = np.full(len(coords), MplPath.LINETO, dtype=np.uint8)
            codes[0], codes[-1] = MplPath.MOVETO, MplPath.CLOSEPOLY
            parts.append(MplPath(coords, codes))
        if parts:
            out.append(MplPath.make_compound_path(*parts))
    return out


def lines_to_arrays(geom):
    segs = []
    if geom is None or geom.is_empty:
        return segs
    if geom.geom_type == "LineString":
        segs.append(np.asarray(geom.coords))
    elif hasattr(geom, "geoms"):
        for sub in geom.geoms:
            segs.extend(lines_to_arrays(sub))
    return segs


class Data:
    def __init__(self):
        g = ROOT / "03_global_caravan_benchmark"
        r = ROOT / "02_observed_reservoirs_resopsus"
        self.b = pd.read_parquet(g / "CARAVAN_GLOBAL_BASIN_METRICS.parquet")
        self.phase = pd.read_csv(g / "CARAVAN_GLOBAL_PHASE_DIAGRAM.csv")
        self.reg = pd.read_csv(g / "CARAVAN_FOREST_BUFFERING_REGRESSIONS.csv")
        self.d = pd.read_csv(r / "RESOPSUS_OBSERVED_DAM_METRICS.csv")
        self.grs_df = pd.read_csv(r / "GRS_GLOBAL_7245_STORAGE_SWING.csv")
        self.global_summary = read_json(g / "CARAVAN_GLOBAL_SUMMARY.json")
        self.obs = read_json(r / "OBSERVED_RESERVOIRS_SUMMARY.json")
        self.hz = read_json(Path(self.global_summary["sources"]["Hangzhou_comparator"]))["hangzhou"]
        self.anchor, self.design = [
            v for v in self.global_summary["comparators"]["Hangzhou_S01"]["placements"] if v["u"] == 0.5
        ]
        assert [len(self.b), len(self.phase), len(self.reg), len(self.d), len(self.grs_df)] == [2478, 750, 1980, 205, 7115]
        assert self.d.n_years.sum() == 7246
        self.matched = self.d[self.d.within_75_km].dropna(subset=["alpha_obs_active", "GMS_obs", "aridity_bin", "alpha_bin"])
        self.draw = self.d.dropna(subset=["GMS_obs", "GMS_stor_drawdown"])
        assert len(self.matched) == 181 and len(self.draw) == 183
        assert self.b.groupby("continent").size().to_dict() == dict(zip(REGIONS[1:], [871, 564, 895, 148]))
        assert self.draw.GMS_stor_drawdown.gt(1).sum() == 13
        assert self.matched.zone.ne("I").sum() == 161
        assert self.matched.alpha_obs_active.lt(0.005).sum() == 6 and self.matched.alpha_obs_active.gt(10).sum() == 1

        self.shp = ENV / "Lib/site-packages/pyogrio/tests/fixtures/naturalearth_lowres/naturalearth_lowres.shp"
        countries = gpd.read_file(self.shp)
        assert countries.crs.to_epsg() == 4326 and len(countries) == 177

        # Equal Earth global land (Antarctica omitted for clean hydrology viewport)
        self.eq_crs = "+proj=eqearth +datum=WGS84 +units=m +no_defs"
        self.to_eq = Transformer.from_crs("EPSG:4326", self.eq_crs, always_xy=True)
        no_ant = countries[countries["continent"] != "Antarctica"].copy()
        land_eq = gpd.GeoSeries([union_all(no_ant.geometry)], crs="EPSG:4326").to_crs(self.eq_crs).iloc[0]
        self.land_eq = geom_to_paths(land_eq)

        # Albers Equal Area Conic CONUS basemap + Natural Earth 50m/10m rivers, lakes & mountains
        self.aea_crs = "+proj=aea +lat_1=29.5 +lat_2=45.5 +lat_0=37.5 +lon_0=-96 +datum=WGS84 +units=m +no_defs"
        self.to_aea = Transformer.from_crs("EPSG:4326", self.aea_crs, always_xy=True)
        conus_clip = box(-125.5, 24.0, -66.0, 50.0)
        neigh_clip = box(-128.5, 21.5, -63.0, 53.0)

        ne50 = Path(r"E:\hydrology_open_cache\natural_earth_50m")
        self.plateau_paths, self.broad_mtn_paths, self.ridge_mtn_paths = [], [], []
        self.lake_paths, self.river_main_segs, self.river_trib_segs = [], [], []

        if (ne50 / "land_50m").exists():
            c50 = gpd.read_file(ne50 / "land_50m")
            iso_col = "ISO_A3" if "ISO_A3" in c50.columns else ("ADM0_A3" if "ADM0_A3" in c50.columns else "iso_a3")
            usa_wgs = union_all(c50[c50[iso_col] == "USA"].geometry.intersection(conus_clip))
            neigh_wgs = union_all(c50[c50[iso_col].isin(["CAN", "MEX"])].geometry.intersection(neigh_clip))
        else:
            usa_wgs = union_all(countries[countries["iso_a3"] == "USA"].geometry.intersection(conus_clip))
            neigh_wgs = union_all(countries[countries["iso_a3"].isin(["CAN", "MEX"])].geometry.intersection(neigh_clip))

        self.conus_paths = geom_to_paths(gpd.GeoSeries([usa_wgs], crs="EPSG:4326").to_crs(self.aea_crs).iloc[0])
        self.neigh_paths = geom_to_paths(gpd.GeoSeries([neigh_wgs], crs="EPSG:4326").to_crs(self.aea_crs).iloc[0])

        if (ne50 / "phys_polys").exists() and (ne50 / "phys_polys_10m").exists():
            phys50 = gpd.read_file(ne50 / "phys_polys")
            phys10 = gpd.read_file(ne50 / "phys_polys_10m")

            def clip_phys(gdf, names):
                sub = gdf[gdf["NAME"].isin(names)]
                if sub.empty:
                    return []
                merged = union_all(sub.geometry).intersection(usa_wgs)
                if merged.is_empty:
                    return []
                return geom_to_paths(gpd.GeoSeries([merged], crs="EPSG:4326").to_crs(self.aea_crs).iloc[0])

            self.plateau_paths = clip_phys(phys50, {"COLORADO PLATEAU", "COLUMBIA PLAT.", "ALLEGHENY PLATEAU", "CUMBERLAND PLAT.", "Ozark Plateau"})
            self.broad_mtn_paths = clip_phys(phys50, {"ROCKY MOUNTAINS", "APPALACHIAN MTS.", "CASCADE RANGE", "SIERRA NEVADA", "COAST RANGES", "COLUMBIA MTS."})
            self.ridge_mtn_paths = clip_phys(phys10, {"Front Range", "Wasatch Range", "Bitterroot Range", "Blue Ridge", "Adirondack Mts.", "Klamath Mts.", "Ouachita Mts.", "Salmon River Mts.", "Black Hills", "SIERRA NEVADA", "CASCADE RANGE"})

        if (ne50 / "lakes").exists():
            lakes = gpd.read_file(ne50 / "lakes")
            lakes_sub = lakes[lakes.intersects(box(-125.0, 24.5, -67.0, 49.5)) & (lakes["scalerank"] <= 4)].to_crs(self.aea_crs)
            for geom in lakes_sub.geometry:
                self.lake_paths.extend(geom_to_paths(geom))

        if (ne50 / "rivers_global").exists():
            rv50 = gpd.read_file(ne50 / "rivers_global")
            rv50 = rv50[rv50.intersects(conus_clip) & (rv50["featurecla"] == "River")].copy()
            rv50["geometry"] = rv50.geometry.intersection(usa_wgs)
            rv50 = rv50[~rv50.is_empty].to_crs(self.aea_crs)
            mainstems = {"Mississippi", "Missouri", "Ohio", "Colorado", "Columbia", "Rio Grande", "Arkansas", "Snake", "Tennessee"}
            for _, row in rv50.iterrows():
                segs = lines_to_arrays(row.geometry)
                (self.river_main_segs if row["name"] in mainstems else self.river_trib_segs).extend(segs)

        if (ne50 / "rivers_na").exists():
            rv10 = gpd.read_file(ne50 / "rivers_na")
            extras = {"Red", "Platte", "North Platte", "South Platte", "Yellowstone", "Canadian", "Pecos", "Cumberland", "Susquehanna", "Delaware", "Connecticut", "Roanoke", "Santee", "Apalachicola", "Pearl", "Sabine", "Trinity", "Nueces", "Green", "San Juan"}
            rv10 = rv10[rv10["name"].isin(extras) & (rv10["featurecla"] == "River")].copy()
            rv10["geometry"] = rv10.geometry.intersection(usa_wgs)
            rv10 = rv10[~rv10.is_empty].to_crs(self.aea_crs)
            for _, row in rv10.iterrows():
                self.river_trib_segs.extend(lines_to_arrays(row.geometry))


class Canvas:
    """Full-figure mm coordinate canvas (0..WIDTH, 0..height) measured from top-left."""
    def __init__(self, fig, variant):
        self.fig = fig
        self.v = variant
        self.p, self.accent, self.alt, self.neutral = COLORS[variant]
        self.w = WIDTH
        self.h = fig.get_figheight() * 25.4
        self.a = fig.add_axes([0, 0, 1, 1])
        self.a.set(xlim=(0, self.w), ylim=(self.h, 0))
        self.a.set_axis_off()

    def t(self, x, y, label, size=8, color=INK, bold=False, align="left", **kw):
        return self.a.text(
            x, y, label, fontsize=size, color=color, weight="bold" if bold else "normal",
            va="center", ha=align, clip_on=False, **kw,
        )

    def line(self, x1, y1, x2, y2, color=RULE, lw=0.6, **kw):
        self.a.plot([x1, x2], [y1, y2], color=color, lw=lw, solid_capstyle="butt", clip_on=False, **kw)

    def mark(self, x, y, marker, size, fill, edge, lw=0.7, **kw):
        self.a.plot(x, y, marker=marker, ms=size, mfc=fill, mec=edge, mew=lw, ls="none", clip_on=False, **kw)

    def rect(self, x, y, w, h, face, edge="none", lw=0, **kw):
        self.a.add_patch(Rectangle((x, y), w, h, facecolor=face, edgecolor=edge, lw=lw, clip_on=False, **kw))

    def heading(self, x, y, tag, title, sub):
        classic = self.v == "C"
        self.t(x, y, f"({tag})" if classic else tag, 11.75, bold=True)
        self.t(x + (6.2 if classic else 4.6), y, title, 9.5, bold=self.v != "C")
        if sub:
            self.t(x, y + 4.6, sub, 7.6, MUTED)

    def axes(self, x, y, w, h, box_all=False):
        ax = self.fig.add_axes([x / self.w, 1 - (y + h) / self.h, w / self.w, h / self.h])
        for side, sp in ax.spines.items():
            sp.set_visible(box_all or self.v == "C" or side in ["left", "bottom"])
            sp.set_color(self.neutral if (self.v == "C" or box_all) else "#8D9CA1")
            sp.set_linewidth(0.55)
        ax.tick_params(length=2.1, width=0.55, pad=2)
        return ax


class Panel:
    """Two-column panel helper kept intact for Figures 2 and 4."""
    def __init__(self, fig, spec, variant):
        self.a = fig.add_subplot(spec)
        self.v = variant
        self.p, self.accent, self.alt, self.neutral = COLORS[variant]
        box_pos = self.a.get_position()
        self.w = box_pos.width * WIDTH
        self.h = fig.get_figheight() * 25.4
        self.a.set(xlim=(0, self.w), ylim=(self.h, 0))
        self.a.set_axis_off()

    def t(self, x, y, label, size=8, color=INK, bold=False, align="left", **kw):
        return self.a.text(
            x, y, label, fontsize=size, color=color, weight="bold" if bold else "normal",
            va="center", ha=align, clip_on=False, **kw,
        )

    def line(self, x1, y1, x2, y2, color=RULE, lw=0.6, **kw):
        self.a.plot([x1, x2], [y1, y2], color=color, lw=lw, solid_capstyle="butt", clip_on=False, **kw)

    def mark(self, x, y, marker, size, fill, edge, lw=0.7):
        self.a.plot(x, y, marker=marker, ms=size, mfc=fill, mec=edge, mew=lw, ls="none", clip_on=False)

    def rect(self, x, y, w, h, face, edge="none", lw=0, **kw):
        self.a.add_patch(Rectangle((x, y), w, h, facecolor=face, edgecolor=edge, lw=lw, clip_on=False, **kw))

    def heading(self, tag, title, sub):
        classic = self.v == "C"
        self.t(0, 4.9, f"({tag})" if classic else tag, 11.75, bold=True)
        self.t(6.1 if classic else 4.7, 4.9, title, 9.8, bold=self.v != "C")
        self.t(0, 10.0, sub, 7.8, MUTED)

    def axes(self, x, y, w, h):
        ax = self.a.inset_axes([x / self.w, 1 - (y + h) / self.h, w / self.w, h / self.h])
        for side, sp in ax.spines.items():
            sp.set_visible(self.v == "C" or side in ["left", "bottom"])
            sp.set_color(self.neutral if self.v == "C" else "#9AA8AB")
        ax.tick_params(length=2.1, width=0.55, pad=2)
        return ax

    def ramp(self, x, y, w, h, cm):
        for i in range(96):
            self.rect(x + i * w / 96, y, w / 96 + 0.07, h, cm(i / 95), antialiased=False)


def fig1_upgraded(cv, d):
    """Top full-width Equal Earth global map + South Pacific GMS histogram; bottom collapse KDE/intervals + blindness bars."""
    v = cv.v
    pal = GMS_PALETTE[v]
    disc_cm = ListedColormap(pal)
    disc_norm = BoundaryNorm(GMS_EDGES, ncolors=len(pal))

    # --- Panel a: Full-width Equal Earth global map ---
    cv.heading(3.0, 4.4, "a", "Global catchment network and grey-storage share",
               "2,478 Caravan catchments at flat u = 0.50, α = 0.30, and the Hangzhou comparator")
    ax = cv.axes(3.0, 10.6, WIDTH - 6.0, 49.4, box_all=False)
    ax.set_axis_off()

    # Equal Earth viewport: lon -148..156, lat -55..71
    xmin, _ = d.to_eq.transform(-148, 0)
    xmax, _ = d.to_eq.transform(156, 0)
    _, ymin = d.to_eq.transform(0, -55)
    _, ymax = d.to_eq.transform(0, 71)
    ax.set(xlim=(xmin, xmax), ylim=(ymin, ymax), aspect="equal")

    # Subtle lat/lon reference graticule in Equal Earth
    for lat in (-30, 0, 30, 60):
        lons = np.linspace(-148, 156, 120)
        gx, gy = d.to_eq.transform(lons, np.full_like(lons, lat))
        ax.plot(gx, gy, color="#E4E9EC", lw=0.35, ls=":" if lat else "--", zorder=0)

    for path in d.land_eq:
        ax.add_patch(PathPatch(path, facecolor="#EFF2F4", edgecolor="#C7D2DA", lw=0.38, zorder=1))

    # Sort basins by GMS ascending so high-subsidy hotspots appear cleanly on top
    bs = d.b.assign(gms_pct=100.0 * d.b["flat_u50_GMS_a030"]).sort_values("gms_pct")
    bx, by = d.to_eq.transform(bs["gauge_lon"].to_numpy(), bs["gauge_lat"].to_numpy())
    ax.scatter(
        bx, by, c=bs["gms_pct"].to_numpy(), cmap=disc_cm, norm=disc_norm,
        s=5.8, alpha=0.86, linewidths=0.14, edgecolors="#FFFFFF", zorder=3,
    )

    # Hangzhou S01 comparator diamond + clean callout
    hx, hy = d.to_eq.transform(120.15, 30.27)
    ax.plot(hx, hy, marker="D", ms=5.6, mfc=cv.accent, mec=INK, mew=0.65, zorder=6)
    tx, ty = d.to_eq.transform(132.0, 9.0)
    ax.annotate(
        "Hangzhou S01", (hx, hy), xytext=(tx, ty), ha="left", va="center", fontsize=7.6, weight="bold",
        color=INK, arrowprops=dict(arrowstyle="-", color=INK, lw=0.6, shrinkA=1.5, shrinkB=3.0), zorder=7,
    )

    # Clean continental count tags placed strictly in open ocean away from gauges/coastlines
    for lon, lat, lab, ha in [
        (-125, 20, "NA  n = 895", "right"),
        (-16, 53, "EU  n = 871", "right"),
        (-86, -34, "SA  n = 564", "right"),
        (106, -36, "OC  n = 148", "right"),
    ]:
        lx, ly = d.to_eq.transform(lon, lat)
        ax.text(lx, ly, lab, fontsize=7.6, color=INK, va="center", ha=ha, zorder=5)

    # South Pacific inset histogram (Ibrahim 2025 HESS idiom) cleanly above the discrete legend
    hax = cv.axes(9.8, 35.8, 25.5, 17.5, box_all=False)
    hax.set_facecolor("none")
    counts, _ = np.histogram(bs["gms_pct"].to_numpy(), bins=GMS_EDGES)
    x_idx = np.arange(len(counts))
    hax.bar(x_idx, counts, width=0.78, color=pal, edgecolor="#FFFFFF", linewidth=0.4)
    hax.set_xticks([0, 2, 4])
    hax.set_xticklabels(["<10", "20–30", "≥45"], fontsize=7.5)
    hax.set_yticks([0, 400, 800])
    hax.set_yticklabels(["0", "400", "800"], fontsize=7.5)
    hax.set_ylim(0, 860)
    hax.set_ylabel("Basins", fontsize=7.5, labelpad=1.5)
    hax.tick_params(length=1.8, width=0.5, pad=1.5)
    hax.text(2.1, 805, f"Med. {bs['gms_pct'].median():.1f}%", fontsize=7.5, ha="center", va="top", color=INK)

    # Discrete 5-class horizontal swatch legend under Panel a
    ly = 62.6
    cv.t(3.0, ly, "GMS (%)", 8.0, INK, bold=True)
    sw_x = 18.0
    sw_w = 18.2
    labels_5 = ["<10 (Zone I)", "10–20", "20–30", "30–45", "≥45 (Zone III)"]
    for i, (col, lab) in enumerate(zip(pal, labels_5)):
        sx = sw_x + i * (sw_w + 1.0)
        cv.rect(sx, ly - 1.3, sw_w, 2.5, col, edge="#FFFFFF", lw=0.4)
        cv.t(sx + sw_w / 2, ly + 3.4, lab, 7.5, INK, align="center")
    # Hangzhou S01 legend entry on the far right of legend row
    cv.mark(121.0, ly, "D", 4.6, cv.accent, INK, 0.6)
    cv.t(124.2, ly, "Hangzhou comparator", 7.6, INK)
    cv.line(3.0, 68.4, WIDTH - 3.0, 68.4, RULE, 0.55)

    # --- Panel b (bottom-left): Cross-scale collapse with half-violin KDE + median/IQR/10-90 + Monthly/Annual ---
    cv.heading(3.0, 72.4, "b", "Delivery across time scales", "Flat demand at u = 0.50 · daily KDE & quantiles")
    bx0, bx1 = 27.5, 97.5
    fx = lambda q: bx0 + (bx1 - bx0) * q
    short = ["Global", "Europe", "S. America", "N. America", "Oceania"]
    row_ys = [87.4 + 6.1 * i for i in range(5)]

    # Compact frameless legend cleanly below Panel b subtitle
    cv.mark(28.5, 81.2, "o", 3.6, "white", INK, 0.8)
    cv.t(31.2, 81.2, "Annual", 7.5, INK)
    cv.mark(45.5, 81.2, "D", 3.4, cv.accent, "white", 0.4)
    cv.t(48.2, 81.2, "Monthly", 7.5, INK)
    cv.mark(64.5, 81.2, "o", 3.5, cv.p if v != "B" else "#35B779", "white", 0.45)
    cv.t(67.2, 81.2, "Daily (α = 0) med. & IQR", 7.5, INK)

    for tick in (0.0, 0.25, 0.50, 0.75, 1.0):
        cv.line(fx(tick), 84.0, fx(tick), 114.2, "#E1E6E9", 0.48, ls=":" if v != "C" else "-")
        cv.t(fx(tick), 116.4, str(int(100 * tick)), 7.6, INK, align="center")
    cv.t((bx0 + bx1) / 2, 119.8, "Demand met (%)", 8.5, INK, align="center")

    xgrid = np.linspace(0.0, 1.0, 160)
    for i, (name, label) in enumerate(zip(REGIONS, short)):
        dat = d.b if i == 0 else d.b[d.b.continent == name]
        yc = row_ys[i]
        cv.t(3.0, yc - 0.9, label, 7.8, INK, bold=(i == 0))
        cv.t(3.0, yc + 2.1, f"({len(dat):,})", 7.5, MUTED)

        vals = dat["flat_u50_F_daily_0"].to_numpy()
        # Subtle KDE density silhouette above the whisker line
        kde = gaussian_kde(vals, bw_method=0.22)
        dens = kde(xgrid)
        dens = dens / dens.max() * 2.9
        poly_x = np.concatenate([[fx(xgrid[0])], fx(xgrid), [fx(xgrid[-1])]])
        poly_y = np.concatenate([[yc], yc - dens, [yc]])
        kde_col = cv.p if v != "B" else "#31688E"
        cv.a.fill(poly_x, poly_y, facecolor=kde_col, alpha=0.20, edgecolor=kde_col, linewidth=0.35, clip_on=False)

        lo, q1, med, q3, hi = np.quantile(vals, [0.10, 0.25, 0.50, 0.75, 0.90])
        ann = dat["flat_u50_F_annual"].median()
        mon = dat["flat_u50_F_monthly"].median()
        cv.line(fx(med), yc + 0.7, fx(ann), yc + 0.7, "#B8C4C9", 0.65)
        cv.line(fx(lo), yc + 0.7, fx(hi), yc + 0.7, kde_col, 0.95)
        cv.line(fx(q1), yc + 0.7, fx(q3), yc + 0.7, cv.p if v != "B" else "#440154", 2.9)
        if v == "C":
            for pt in (lo, hi):
                cv.line(fx(pt), yc + 0.0, fx(pt), yc + 1.4, cv.p, 0.55)
        cv.mark(fx(med), yc + 0.7, "o", 3.6, cv.p if v != "B" else "#35B779", "white", 0.5)
        cv.mark(fx(mon), yc + 0.7, "D", 3.5, cv.accent, "white", 0.4)
        cv.mark(fx(ann), yc + 0.7, "o", 3.9, "white", INK, 0.85)

    # --- Panel c (bottom-right): Static drought blindness horizontal bar chart ---
    cv.heading(104.0, 72.4, "c", "Static drought blindness", "Median % of surplus years ≥30 deficit d")
    cx0, cx1 = 105.0, 145.5
    fc = lambda q: cx0 + (cx1 - cx0) * q
    for tick in (0.0, 0.5, 1.0):
        cv.line(fc(tick), 84.0, fc(tick), 114.2, "#E1E6E9", 0.48, ls=":" if v != "C" else "-")
        cv.t(fc(tick), 116.4, str(int(100 * tick)), 7.6, INK, align="center")
    cv.t((cx0 + cx1) / 2, 119.8, "Blind years (%)", 8.5, INK, align="center")

    for i, name in enumerate(REGIONS):
        dat = d.b if i == 0 else d.b[d.b.continent == name]
        yc = row_ys[i] + 0.4
        val = dat["flat_u50_drought_blindness"].median()
        bar_col = cv.accent if i == 0 else ("#D4866E" if v == "A" else ("#7D6B99" if v == "B" else "#8E4B57"))
        if v == "C" and i > 0:
            cv.rect(cx0, yc - 1.35, fc(val) - cx0, 2.7, "white", bar_col, 0.75)
        else:
            cv.rect(cx0, yc - 1.35, fc(val) - cx0, 2.7, bar_col)
        cv.t(fc(val) + 1.5, yc, f"{100 * val:.1f}%", 7.6, INK, bold=(i == 0), align="left")


def fig2(a, b, d):
    cm = cmap(HEAT[a.v])
    a.heading("a", "Flat municipal demand", "2,478 catchments at u = 0.50")
    b.heading("b", "Seasonal irrigation demand", "Equal annual volume · local monthly PET raised to 1.5")
    for p, regime in [(a, "flat_u50"), (b, "seas_irr_u50")]:
        data = d.phase[(d.phase.scope == "GLOBAL") & (d.phase.regime == regime)].set_index(["aridity_bin", "alpha"])
        humid_first = p.v == "C"
        bins = BINS if humid_first else BINS[::-1]
        x, y, cw, ch = 16.2, 19, (p.w - 16.8) / 6, 6.20
        p.t(0, 15, "Aridity φ", 9)
        counts = data.zone.value_counts().to_dict()
        assert counts == ({"II": 26, "III": 4} if p is a else {"III": 30})
        subtitle = "26 Zone II  /  4 Zone III" if p is a else "30 of 30 in Zone III"
        p.t(p.w - 0.3, 15, subtitle, 8, p.p, True, "right")
        allzones = np.array([[data.loc[(rr, al), "zone"] for al in ALPHA] for rr in bins])
        for row, rr in enumerate(bins):
            p.t(x - 1.5, y + (row + 0.5) * ch, pretty(rr), 8, align="right")
            for col, al in enumerate(ALPHA):
                val = 100 * data.loc[(rr, al), "GMS_median"]
                rgb = cm(np.clip(val / 52, 0, 1))[:3]
                gap = {"A": 0.15, "B": 0.03, "C": 0.10}[p.v]
                left, top = x + col * cw, y + row * ch
                p.rect(left + gap, top + gap, cw - 2 * gap, ch - 2 * gap, rgb)
                lin = np.where(np.array(rgb) <= 0.04045, np.array(rgb) / 12.92, ((np.array(rgb) + 0.055) / 1.055) ** 2.4)
                lum = lin @ np.array([0.2126, 0.7152, 0.0722])
                fg = "#FFFFFF" if lum < 0.179 else "#101518"
                p.t(left + cw / 2, top + ch * 0.50, f"{val:.0f}%", 8, fg, align="center")
                if allzones[row, col] == "III":
                    for dr, dc, edge in [(-1, 0, (0, 0, 1, 0)), (1, 0, (0, 1, 1, 1)), (0, -1, (0, 0, 0, 1)), (0, 1, (1, 0, 1, 1))]:
                        r, c = row + dr, col + dc
                        if not (0 <= r < 5 and 0 <= c < 6 and allzones[r, c] == "III"):
                            x0, y0, x1, y1 = edge
                            p.line(left + x0 * cw, top + y0 * ch, left + x1 * cw, top + y1 * ch, "#1B252A", 1.35, zorder=5)
        if p is a:
            xx = lambda al: x + (np.interp(al, ALPHA, np.arange(6)) + 0.5) * cw
            yy = y + (bins.index(BINS[0]) + 1) * ch - 0.52
            start, end = xx(d.anchor["alpha"]), xx(d.design["alpha"])
            if p.v == "B":
                p.line(start, yy, end, yy, "white", 1.75)
            p.line(start, yy, end, yy, INK, 0.85)
            p.mark(start, yy, "o", 2.8, "white", INK, 0.6)
            p.mark(end, yy, "D", 2.8, INK, "white" if p.v == "B" else INK, 0.5)
        for j, s in enumerate(["0", ".05", ".15", ".30", ".50", "1.00"]):
            p.t(x + (j + 0.5) * cw, 52.8, s, 8, align="center")
        p.t(x + 3 * cw, 57.0, "Storage ratio α", 9, align="center")
    a.mark(1.1, 62, "o", 3.3, "white", INK)
    a.mark(4.5, 62, "D", 3, INK, INK)
    a.t(7.4, 62, "Hangzhou: operating 0.102 to design 0.965", 7.6)
    b.t(0, 62, "Zone III: max(median GMS, median timing gap) ≥ 30%", 7.6)
    a.t(39, 67.5, "Median GMS (%)", 9, align="right")
    a.ramp(46, 66.4, 62, 2.1, cm)
    for pos, val in [(45, "0"), (110, "52")]:
        a.t(pos, 67.5, val, 8, align="right" if val == "0" else "left")
    med = [100 * d.b[f"{r}_GMS_a030"].median() for r in ["flat_u50", "seas_urb_u50", "seas_irr_u50"]]
    a.t(0, 73.1, f"Global median GMS at α = 0.30: {med[0]:.1f}% flat → {med[1]:.1f}% seasonal urban → {med[2]:.1f}% seasonal irrigation.", 8)
    a.t(0, 77.1, f"Hangzhou comparator (φ = {d.hz['placement']['phi']:.2f}): {100 * d.anchor['GMS']:.1f}% at operating storage ratio (α = 0.102).", 8, MUTED)


def fig3_upgraded(cv, d):
    """2x2 panorama: (a) CONUS 205 dams map, (b) metered drawdown scatter, (c) active storage regime ribbon, (d) Global GRS swings."""
    v = cv.v
    zones = {"I": cv.neutral if v != "B" else "#31688E",
             "II": cv.p if v != "B" else "#35A078",
             "III": cv.accent}
    if v == "C":
        zones = {"I": "#5A6772", "II": "#AF7829", "III": "#9E2A3B"}

    # --- Panel a (top-left): CONUS Albers map of 205 ResOpsUS dams with Option 2 physiography ---
    cv.heading(3.0, 4.4, "a", "Observed US reservoir regimes", "205 ResOpsUS dams · 7,246 dam-years")
    ax_m = cv.axes(3.0, 11.5, 74.5, 42.5, box_all=False)
    ax_m.set_axis_off()
    ax_m.set(xlim=(-2.35e6, 2.25e6), ylim=(-1.35e6, 1.55e6), aspect="equal")
    for path in d.neigh_paths:
        ax_m.add_patch(PathPatch(path, facecolor="#F7F9FA", edgecolor="#E1E7EB", lw=0.35, zorder=0))
    for path in d.conus_paths:
        ax_m.add_patch(PathPatch(path, facecolor="#EFF2F4", edgecolor="#AEBCC4", lw=0.52, zorder=1))

    # Option 2 Balanced Nature Water pure-vector mountain relief, Great Lakes, and major rivers
    mtn_col = "#8C8378" if v != "B" else "#7E8B92"
    riv_col = "#3F759C" if v != "B" else "#487498"
    for path in d.plateau_paths:
        ax_m.add_patch(PathPatch(path, facecolor=mtn_col, edgecolor="none", alpha=0.11, zorder=1.6))
    for path in d.broad_mtn_paths:
        ax_m.add_patch(PathPatch(path, facecolor=mtn_col, edgecolor="none", alpha=0.22, zorder=1.7))
    for path in d.ridge_mtn_paths:
        ax_m.add_patch(PathPatch(path, facecolor=mtn_col, edgecolor="none", alpha=0.18, zorder=1.8))
    for path in d.lake_paths:
        ax_m.add_patch(PathPatch(path, facecolor="#98BDD6", edgecolor="#7BA3BE", lw=0.20, alpha=0.45, zorder=1.9))
    for seg in d.river_trib_segs:
        ax_m.plot(seg[:, 0], seg[:, 1], color=riv_col, lw=0.36, alpha=0.34, solid_capstyle="round", zorder=2.0)
    for seg in d.river_main_segs:
        ax_m.plot(seg[:, 0], seg[:, 1], color=riv_col, lw=0.68, alpha=0.52, solid_capstyle="round", zorder=2.1)
    for path in d.conus_paths:
        ax_m.add_patch(PathPatch(path, facecolor="none", edgecolor="#9AAAB3", lw=0.50, zorder=2.2))

    # Plot dams sized by log10 annual outflow and colored by Zone (I -> II -> III so Zone III pops)
    outflow = np.clip(d.d["mean_annual_outflow_MCM"].to_numpy(), 10.0, 1e5)
    sizes = 7.0 + 9.5 * (np.log10(outflow) - 1.0)
    dx, dy = d.to_aea.transform(d.d["LONG"].to_numpy(), d.d["LAT"].to_numpy())
    for z in ("I", "II", "III"):
        mask = (d.d["zone"] == z).to_numpy()
        shape = {"I": "o", "II": "s", "III": "^"}[z] if v == "C" else "o"
        ax_m.scatter(
            dx[mask], dy[mask], s=sizes[mask], c=zones[z], marker=shape,
            alpha=0.84, edgecolors="white", linewidths=0.32, zorder={"I": 3.0, "II": 3.2, "III": 3.4}[z],
        )

    # Compact legend strip directly beneath CONUS map
    zc = d.d["zone"].value_counts().to_dict()
    ly = 56.2
    for i, (z, xpos) in enumerate([("I", 4.5), ("II", 24.5), ("III", 45.5)]):
        shape = {"I": "o", "II": "s", "III": "^"}[z] if v == "C" else "o"
        cv.mark(xpos, ly, shape, 4.2, zones[z], "white", 0.35)
        cv.t(xpos + 3.0, ly, f"Zone {z} ({zc[z]})", 7.5, INK)
    # Compact size legend at right side of bottom legend
    cv.t(68.0, ly, "Size ∝ flow", 7.5, MUTED, align="left")

    # --- Panel b (top-right): Flux-derived GMS vs Metered storage drawdown ---
    cv.heading(84.0, 4.4, "b", "Metered storage drawdown", "183 paired dams · 13 above 100% omitted")
    ax_s = cv.axes(95.5, 11.8, 59.5, 36.5)
    for z in ("I", "II", "III"):
        grp = d.draw[(d.draw.zone == z) & d.draw.GMS_stor_drawdown.le(1.0)]
        shape = {"I": "o", "II": "s", "III": "^"}[z] if v == "C" else "o"
        ax_s.scatter(
            grp.GMS_obs * 100, grp.GMS_stor_drawdown * 100, c=zones[z], s=12.5, alpha=0.72,
            marker=shape, linewidths=0.25, edgecolors="white", zorder=2,
        )
    ax_s.plot([0, 105], [0, 105], ls=(0, (3, 2.5)), lw=0.8, color=MUTED, zorder=1)
    ax_s.set(xlim=(0, 105), ylim=(0, 105), xticks=[0, 25, 50, 75, 100], yticks=[0, 25, 50, 75, 100])
    ax_s.set_xlabel("Flux-derived GMS (%)", fontsize=8.3, labelpad=2.0)
    ax_s.set_ylabel("Metered drawdown (%)", fontsize=8.3, labelpad=2.0)
    rho_draw, p_draw = spearmanr(d.draw.GMS_obs, d.draw.GMS_stor_drawdown)
    primary = d.obs["primary"]
    ax_s.text(102, 33.5, f"Med. GMS = {100 * primary['GMS_obs']['median']:.1f}%", fontsize=7.5, ha="right", color=INK)
    ax_s.text(102, 23.5, f"Drawdown = {100 * d.draw.GMS_stor_drawdown.median():.1f}%", fontsize=7.5, ha="right", color=INK)
    ax_s.text(102, 13.5, f"ρ = {rho_draw:.3f} (p = {p_draw * 1e39:.1f} × 10⁻³⁹)", fontsize=7.5, ha="right", color=MUTED)

    cv.line(3.0, 61.0, WIDTH - 3.0, 61.0, RULE, 0.5)

    # --- Panel c (bottom-left): Active storage ratio vs Observed GMS with shaded zone bands & IQR ribbon ---
    cv.heading(3.0, 65.2, "c", "Active storage and observed subsidy", "181 climate-matched dams · binned median & IQR")
    ax_a = cv.axes(13.5, 72.8, 63.5, 36.2)
    ax_a.set_xscale("log")
    ax_a.set(
        xlim=(0.005, 10), ylim=(0, 100), yticks=[0, 25, 50, 75, 100],
        xticks=[0.005, 0.03, 0.15, 0.6, 3, 10], xticklabels=[".005", ".03", ".15", ".60", "3", "10"],
    )
    ax_a.xaxis.set_minor_locator(mpl.ticker.NullLocator())
    ax_a.tick_params(axis="x", pad=3.8)
    ax_a.set_xlabel("Active storage ratio α", fontsize=8.3, labelpad=2.2)
    ax_a.set_ylabel("Observed GMS (%)", fontsize=8.3, labelpad=2.0)

    # Soft translucent Zone I/II/III bands
    ax_a.axhspan(0, 10, facecolor=zones["I"], alpha=0.07, zorder=0)
    ax_a.axhspan(10, 30, facecolor=zones["II"], alpha=0.07, zorder=0)
    ax_a.axhspan(30, 100, facecolor=zones["III"], alpha=0.06, zorder=0)
    for yth in (10, 30):
        ax_a.axhline(yth, lw=0.65, ls=(0, (4, 2.5)), color="#7B8B94", zorder=1)

    matched = d.matched
    for z in ("I", "II", "III"):
        grp = matched[matched.zone == z]
        for mark, mask in [
            ("o", grp.alpha_obs_active.between(0.005, 10)),
            ("<", grp.alpha_obs_active.lt(0.005)),
            (">", grp.alpha_obs_active.gt(10)),
        ]:
            sub = grp[mask]
            shape = {"I": "o", "II": "s", "III": "^"}[z] if (v == "C" and mark == "o") else mark
            ax_a.scatter(
                sub.alpha_obs_active.clip(0.005, 10), sub.GMS_obs * 100, s=11.5, marker=shape,
                facecolors=zones[z], edgecolors="white" if mark == "o" else INK,
                linewidths=0.25, alpha=0.68 if mark == "o" else 1.0, clip_on=(mark == "o"), zorder=2,
            )

    grouped = matched.groupby("alpha_bin")
    order = ["<0.15", "0.15-0.30", "0.30-0.60", ">=0.60"]
    xs = grouped.alpha_obs_active.median().loc[order].values
    lo, md, hi = [grouped.GMS_obs.quantile(q).loc[order].values * 100 for q in (0.25, 0.50, 0.75)]
    ribbon_col = cv.p if v == "A" else ("#6D597A" if v == "B" else cv.p)
    ax_a.fill_between(xs, lo, hi, facecolor=ribbon_col, alpha=0.18, zorder=3)
    ax_a.plot(xs, lo, ls="--", lw=0.55, color=ribbon_col, alpha=0.7, zorder=3)
    ax_a.plot(xs, hi, ls="--", lw=0.55, color=ribbon_col, alpha=0.7, zorder=3)
    ax_a.plot(xs, md, color=INK, marker="s" if v == "C" else "D", mfc="white", ms=3.8, lw=1.2, zorder=5)

    # Crisp inline annotations inside empty upper-left and right margins
    outside = matched.zone.ne("I").sum()
    rho_a = spearmanr(matched.alpha_obs_active, matched.GMS_obs).statistic
    ax_a.text(0.0062, 95.0, f"{100 * outside / len(matched):.1f}% outside Zone I", fontsize=7.5, color=INK, va="top")
    ax_a.text(0.0062, 84.5, f"ρ(α, GMS) = {rho_a:+.3f}", fontsize=7.5, color=INK, va="top")
    ax_a.text(0.0062, 74.0, f"{100 * primary['pooled_blind_dam_years']['30']['fraction']:.1f}% dam-yr blind", fontsize=7.5, color=MUTED, va="top")
    ax_a.text(0.0062, 63.5, "Edge: 6 < .005, 1 > 10", fontsize=7.5, color=MUTED, va="top")
    for zlab, yv in [("III", 89), ("II", 20), ("I", 5)]:
        ax_a.text(8.8, yv, f"Zone {zlab}", fontsize=7.5, color=zones[zlab], ha="right", va="center")

    # --- Panel d (bottom-right): Global GRS 7,115 reservoirs annual swing distribution & volume sum ---
    cv.heading(84.0, 65.2, "d", "Global satellite storage swings", "7,115 GRS reservoirs · 1999–2018")
    pub_pct = d.grs_df["annual_swing_pct_of_max"].dropna().to_numpy()
    ni_pct = d.grs_df["noninterpolated_annual_swing_pct_of_max"].dropna().to_numpy()
    grs = d.obs["GRS"]
    pub_sum = grs["published_product"]["sum_median_annual_swing_km3_per_year"]
    ni_sum = grs["noninterpolated_only"]["sum_median_annual_swing_km3_per_year"]
    common_sum = grs["published_swing_sum_on_noninterpolated_contributors_km3_per_year"]

    # Upper sub-panel: annual swing % density curves (Published vs Non-interpolated)
    ax_g1 = cv.axes(93.5, 72.8, 61.5, 17.0)
    x_s = np.linspace(0, 100, 180)
    d_pub = gaussian_kde(pub_pct, bw_method=0.22)(x_s)
    d_ni = gaussian_kde(ni_pct, bw_method=0.24)(x_s)
    peak = max(d_pub.max(), d_ni.max())
    d_pub = d_pub / peak
    d_ni = d_ni / peak
    ax_g1.fill_between(x_s, 0, d_pub, facecolor=cv.p, alpha=0.22, zorder=1)
    ax_g1.plot(x_s, d_pub, color=cv.p, lw=1.15, zorder=3)
    ax_g1.fill_between(x_s, 0, d_ni, facecolor=cv.accent, alpha=0.14, zorder=2)
    ax_g1.plot(x_s, d_ni, color=cv.accent, lw=1.05, ls="--", zorder=4)
    ax_g1.axvline(np.median(pub_pct), color=cv.p, lw=0.8, ls=":")
    ax_g1.axvline(np.median(ni_pct), color=cv.accent, lw=0.8, ls=":")
    ax_g1.set(xlim=(0, 100), ylim=(0, 1.38), xticks=[0, 25, 50, 75, 100], yticks=[])
    ax_g1.set_xlabel("Annual swing (% of max storage)", fontsize=7.8, labelpad=1.5)
    ax_g1.set_ylabel("Density", fontsize=7.8, labelpad=2.0)
    ax_g1.text(99, 1.34, f"Pub. 7,115 (med. {np.median(pub_pct):.1f}%)", fontsize=7.5, color=cv.p, ha="right", va="top")
    ax_g1.text(99, 1.02, f"Non-int. 1,635 (med. {np.median(ni_pct):.1f}%)", fontsize=7.5, color=cv.accent, ha="right", va="top")

    # Lower sub-panel: global annual swing sum horizontal bars (km3/yr)
    ax_g2 = cv.axes(112.0, 96.8, 43.0, 14.8)
    bar_labels = ["Pub. (7,115)", "Non-int. (1,635)", "Same 1,635 (pub.)"]
    bar_vals = [pub_sum, ni_sum, common_sum]
    bar_cols = [cv.p, cv.accent, cv.neutral]
    ypos = np.arange(3)[::-1]
    for yk, val, col in zip(ypos, bar_vals, bar_cols):
        if v == "C" and col == cv.neutral:
            ax_g2.barh(yk, val, height=0.58, facecolor="white", edgecolor=col, linewidth=0.8)
        else:
            ax_g2.barh(yk, val, height=0.58, color=col, alpha=0.88)
        ax_g2.text(val + 22, yk, f"{val:,.1f}", va="center", ha="left", fontsize=7.5, color=INK)
    ax_g2.set_yticks(ypos)
    ax_g2.set_yticklabels(bar_labels, fontsize=7.5)
    ax_g2.set(xlim=(0, 1420), xticks=[0, 500, 1000])
    ax_g2.set_xlabel("Sum of median swings (km³/yr)", fontsize=7.8, labelpad=1.8)
    ax_g2.tick_params(axis="y", length=0, pad=2.5)


def fig4(a, b, d):
    a.heading("a", "Natural storage buffering", "Flat demand, u = 0.50, α = 0.30 · 2° × 2° block-clustered 95% CIs")
    b.heading("b", "Hangzhou accounting anchor", "Humid lower-bound comparator · Asia, φ = 0.51")
    sub = d.reg[(d.reg.regime == "flat_u50") & (d.reg.alpha == 0.3) & (d.reg.outcome == "GMS")]
    sub = sub.set_index(["spec", "scope", "term"])
    assert sub.index.is_unique
    rr = sub.loc[("B", "GLOBAL", "for_pc_sse")]
    groups = [
        (15.2, f"Global adjusted · n = {int(rr.N):,}, {int(rr.N_clusters)} blocks, R² = {rr.R2:.2f}",
         [("B", "GLOBAL", t, l) for t, l in [("for_pc_sse", "Forest cover"), ("swc_pc_syr", "Soil water storage"), ("frac_snow", "Snowpack fraction")]]),
        (32.0, "Forest cover by continent · climate + storage controls",
         [("C_B", s, "for_pc_sse", s) for s in ["North America", "Oceania", "Europe", "South America"]]),
        (52.7, "Forest cover by aridity · climate + storage controls",
         [("D", s, "for_pc_sse", pretty(s)) for s in BINS]),
    ]
    x0, x1 = 29.2, a.w - 12
    fx = lambda val: x0 + (val + 8) * (x1 - x0) / 14
    for top, title, rows in groups:
        a.t(0, top, title, 7.8, bold=True)
        if top > 16:
            a.line(0, top - 2.65, a.w - 0.4, top - 2.65, RULE, 0.5)
        a.line(fx(0), top + 2.0, fx(0), top + 4.1 + (len(rows) - 1) * 4.0 + 1.7, "#8B969D", 0.7, ls=(0, (2, 2)))
        for i, (spec, scope, term, label) in enumerate(rows):
            y = top + 4.15 + 4 * i
            row = sub.loc[(spec, scope, term)]
            sig = row.cluster_p < 0.05
            color = ("#1B6B63" if row.estimate_pp < 0 else "#C45A3B") if sig else "#66747F"
            a.t(0, y, label, 8)
            lo, hi = row.cluster_CI95_low, row.cluster_CI95_high
            a.line(fx(lo), y, fx(hi), y, color, 1.1 if a.v == "A" else 0.90)
            if a.v in "BC":
                for end in [lo, hi]:
                    a.line(fx(end), y - 0.55, fx(end), y + 0.55, color, 0.65)
            marker = {"A": "o", "B": "D", "C": "s"}[a.v]
            a.mark(fx(row.estimate_pp), y, marker, 4.2 if sig else 3.8, color if sig else "white", color, 0.75)
            a.t(a.w - 0.4, y, f"{row.estimate_pp:+.2f}".replace("-", "−"), 7.8, color, align="right")
    a.line(x0, 76, x1, 76, MUTED, 0.55)
    for tick in [-8, -4, 0, 4]:
        a.line(fx(tick), 76, fx(tick), 76.8, MUTED, 0.55)
        a.t(fx(tick), 78.7, str(tick).replace("-", "−"), 8, align="center")
    a.t((x0 + x1) / 2, 83.1, "GMS effect (pp per SD)", 9, align="center")

    h = d.hz
    sp = h["spatial"]
    att = h["attribution"]["2021-2025"]["out_of_Zhejiang"]
    x = 24.4
    w = b.w - x - 13.8

    def bar(y, label, value, maxval, unit, fill, fmt, start=0):
        b.t(0, y, label, 7.7)
        left = x + w * start / maxval
        right = x + w * value / maxval
        if b.v == "C" and (fill == b.p or start > 0):
            b.rect(left, y - 0.73, right - left, 1.46, "white", fill, 0.8)
        else:
            b.rect(left, y - 0.73, right - left, 1.46, fill)
        if b.v == "B":
            b.mark(right, y, "o", 3.0, fill, fill, 0.45)
        elif b.v == "C":
            b.line(right, y - 1.05, right, y + 1.05, INK, 0.65)
        b.t(right + 1.2, y, fmt + unit, 7.65)

    b.t(0, 15.2, "Temporal benchmark", 8.5, bold=True)
    b.t(0, 19.4, "GMS at u = 0.50 and operating α = 0.102", 7.6, MUTED)
    v_val = d.anchor["GMS"] * 100
    bracket = [100 * k["GMS_median"] for k in d.anchor["Caravan_global_brackets"]]
    bar(24.0, "Hangzhou S01", v_val, 35, "%", b.accent, f"{v_val:.1f}")
    bar(28.7, "Humid φ < 0.60", bracket[1], 35, "%", b.p, f"{bracket[0]:.1f}–{bracket[1]:.1f}", bracket[0])
    b.line(0, 32.1, b.w, 32.1, RULE, 0.5)
    b.t(0, 35.4, "Spatial conservation", 8.5, bold=True)
    b.t(0, 39.6, f"{sp['units']} disjoint units covering {sp['union_area_km2']:,.0f} km²", 7.6, MUTED)
    for y, lab, val, col in [
        (44, "Disjoint union", 1, b.p),
        (48.7, "6-domain area", sp["area_multiple"], b.accent),
        (53.4, "Gross yield", sp["yield_blend_mm_gross_multiple"], b.accent),
    ]:
        bar(y, lab, val, 4, "×", col, f"{val:.2f}")
    b.line(0, 56.8, b.w, 56.8, RULE, 0.5)
    b.t(0, 60, "Transboundary attribution", 8.5, bold=True)
    b.t(0, 64.1, f"Outside Zhejiang, 2021–2025 · {att['primary_over_union']:.2f}× dilution", 7.6, MUTED)
    for y, lab, key, col in [(68.5, "Operating S01", "S01_PRIMARY", b.accent), (73.1, "6-domain union", "SIX_DOMAIN_UNION", b.p)]:
        val = 100 * att[key]
        bar(y, lab, val, 61, "%", col, f"{val:.1f}")
    b.line(0, 76, b.w, 76, RULE, 0.5)
    low, high = h["utility_VA_over_conditional_delta_range"]
    hyp = h["hypothetical_stacking"]["pure_timing"]
    b.t(0, 79.3, f"Utility VA / equal-output savings = {low:.1f}×–{high:.1f}×", 7.55)
    b.t(0, 83.2, f"({hyp['times_utility_VA_low']:.0f}×–{hyp['times_utility_VA_high']:.0f}× hypothetical product).", 7.55, MUTED)


def compose(number, variant, d):
    fig = plt.figure(figsize=(WIDTH / 25.4, HEIGHTS[number - 1] / 25.4), dpi=144)
    if number in (1, 3):
        cv = Canvas(fig, variant)
        (fig1_upgraded if number == 1 else fig3_upgraded)(cv, d)
    else:
        ratio = [(1.32, 1), (1, 1), (1, 1.12), (1.18, 0.92)][number - 1]
        grid = fig.add_gridspec(1, 2, left=3 / WIDTH, right=1 - 3 / WIDTH, bottom=0, top=1,
                                width_ratios=ratio, wspace=8 / (WIDTH - 10))
        a, b = [Panel(fig, grid[0, j], variant) for j in (0, 1)]
        (fig2 if number == 2 else fig4)(a, b, d)

    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    labels = []
    for t in fig.findobj(mpl.text.Text):
        if not t.get_visible() or not t.get_text().strip():
            continue
        bounds = t.get_window_extent(renderer)
        if bounds.width == 0 or bounds.height == 0:
            continue
        x0, y0, x1, y1 = np.array(bounds.extents) * 72 / fig.dpi
        labels.append((t.get_text(), [x0, fig.get_figheight() * 72 - y1, x1, fig.get_figheight() * 72 - y0]))
    path = OUT / f"{NAMES[number - 1]}_variant_{variant}.pdf"
    with path.open("wb") as handle:
        fig.savefig(handle, format="pdf", metadata={"Title": NAMES[number - 1].replace("_", " "), "Creator": "Matplotlib"})
    plt.close(fig)
    return path, labels


def collisions(boxes):
    found = []
    for i, (s1, b1) in enumerate(boxes):
        for s2, b2 in boxes[i + 1:]:
            dx = min(b1[2], b2[2]) - max(b1[0], b2[0])
            dy = min(b1[3], b2[3]) - max(b1[1], b2[1])
            if dx > 0.04 and dy > 0.04:
                found.append(dict(first=s1, second=s2, intersection_pt=[round(dx, 3), round(dy, 3)]))
    return found


def audit(path, labels, num):
    mu.TOOLS.set_small_glyph_heights(True)
    with mu.open(path) as doc:
        assert len(doc) == 1
        page = doc[0]
        w, h = page.rect.br
        words = page.get_text("words", clip=mu.INFINITE_RECT())
        full = page.get_text("text", clip=mu.INFINITE_RECT())
        trace = page.get_texttrace()
        glyphs = [(chr(c[0]), c[3]) for s in trace for c in s["chars"] if chr(c[0]).strip()]
        expected = Counter(c for label, _ in labels for c in label if not c.isspace())
        actual = Counter(c for c, _ in glyphs)
        boxes = [(v[4], list(v[:4])) for v in words]
        clipped = []
        for s, rect in [*glyphs, *labels]:
            if rect[0] < -0.01 or rect[1] < -0.01 or rect[2] > w + 0.01 or rect[3] > h + 0.01:
                clipped.append({"text": s, "bbox": [round(v, 3) for v in rect]})
        overlaps = collisions(boxes)
        artist_overlaps = collisions(labels)
        fonts = []
        for ref, *_ in page.get_fonts(full=True):
            name, ext, typ, buf = doc.extract_font(ref)
            glyf = False
            if buf and ext == "ttf":
                with TTFont(io.BytesIO(buf)) as ft:
                    glyf = "glyf" in ft and "loca" in ft
            fonts.append(dict(name=name, type=typ, bytes=len(buf), true_type_program=glyf))
        xrefs = sum(doc.xref_get_key(x, "Subtype") == ("name", "/Image") for x in range(1, doc.xref_length()))
        painted = max(len(page.get_image_info()), sum(k == "fill-image" for k, _ in page.get_bboxlog()))
        cjk = re.findall(r"[\u2e80-\u9fff\uac00-\ud7af\uf900-\ufaff\U00020000-\U0003134f]", full)
        sizes = sorted({round(s["size"], 3) for s in trace})
        result = dict(
            file=path.name, width_mm=round(w * 25.4 / 72, 5), height_mm=round(h * 25.4 / 72, 5),
            embedded_bitmaps=xrefs, painted_images=painted, cjk_chars=len(cjk),
            clipped_text=clipped, overlapping_text=overlaps + artist_overlaps,
            embedded_TrueType_fonts=bool(fonts) and all(v["true_type_program"] for v in fonts),
            fonts=fonts, font_sizes_pt=sizes, word_boxes_checked=len(boxes),
            artist_boxes_checked=len(labels), vector_paths=len(page.get_drawings()),
            missing_printable_glyphs=dict(expected - actual), unexpected_printable_glyphs=dict(actual - expected),
        )
        result["status"] = "PASS" if (
            abs(result["width_mm"] - WIDTH) <= 0.1
            and abs(result["height_mm"] - HEIGHTS[num - 1]) <= 0.1
            and not (xrefs or painted or cjk or clipped or overlaps or artist_overlaps)
            and result["embedded_TrueType_fonts"]
            and min(sizes) >= 7.45
            and max(sizes) == 11.75
            and result["vector_paths"] > 0
            and expected == actual
        ) else "FAIL"
        return result


def png_and_sheet(number, paths):
    tiles = []
    for path in paths:
        with mu.open(path) as doc:
            for dpi in (600, 300):
                pix = doc[0].get_pixmap(dpi=dpi, alpha=False, colorspace=mu.csRGB)
                im = Image.frombytes("RGB", (pix.width, pix.height), pix.samples)
                if dpi == 600:
                    im.save(path.with_suffix(".png"), dpi=(600, 600))
                    im.close()
                else:
                    tiles.append(im)
    w, h = tiles[0].size
    margin, gutter, header = 34, 35, 105
    sheet = Image.new("RGB", (3 * w + 2 * gutter + 2 * margin, h + header + margin), "white")
    dr = ImageDraw.Draw(sheet)
    bold = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 38)
    normal = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 37)
    for i, (v, tile) in enumerate(zip("ABC", tiles)):
        x = margin + i * (w + gutter)
        dr.text((x + 12, 27), f"{v}", font=bold, fill=COLORS[v][0])
        dr.text((x + 70, 27), EDITION[i], font=normal, fill=INK)
        dr.line((x + 12, 85, x + w - 12, 85), fill="#BAC5CA", width=2)
        sheet.paste(tile, (x, header))
        tile.close()
    sheet.save(OUT / f"JURY_SHEET_Fig{number}.png", dpi=(300, 300))
    sheet.close()


def acl_report(names):
    script = r"""
    $ErrorActionPreference = 'Stop'
    [Console]::InputEncoding = [Text.UTF8Encoding]::new($false)
    [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
    $names = [Console]::In.ReadToEnd() | ConvertFrom-Json
    $result = foreach ($name in $names) {
        $acl = Get-Acl -LiteralPath $name
        $inherited = @($acl.Access | Where-Object IsInherited).Count
        $explicit = @($acl.Access | Where-Object { -not $_.IsInherited }).Count
        [pscustomobject]@{file=$name; protected=$acl.AreAccessRulesProtected; inherited=$inherited; explicit=$explicit}
    }
    ConvertTo-Json -InputObject @($result) -Compress
    """
    proc = subprocess.run(
        ["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
        cwd=OUT, input=json.dumps(names), capture_output=True, text=True, encoding="utf-8", check=True,
    )
    return json.loads(proc.stdout)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--proof", action="store_true")
    parser.add_argument("--variants", default="ABC", choices=["A", "B", "C", "ABC"])
    args = parser.parse_args()
    records, raster = [], []
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        d = Data()
        for n in range(1, 5):
            paths = []
            for v in args.variants:
                path, labels = compose(n, v, d)
                res = audit(path, labels, n)
                records.append(res)
                paths.append(path)
                print(n, v, res["status"], "clipped", ascii(res["clipped_text"]), "overlaps", ascii(res["overlapping_text"]), flush=True)
                if res["missing_printable_glyphs"] or res["unexpected_printable_glyphs"]:
                    print("Text mismatch:", ascii(res["missing_printable_glyphs"]), ascii(res["unexpected_printable_glyphs"]))
            if not args.proof:
                png_and_sheet(n, paths)
                for p, dpi in [(p.with_suffix(".png"), 600) for p in paths] + [(OUT / f"JURY_SHEET_Fig{n}.png", 300)]:
                    with Image.open(p) as im:
                        im.verify()
                    with Image.open(p) as im:
                        resolution = im.info["dpi"]
                        assert all(abs(val - dpi) < 0.1 for val in resolution)
                        if dpi == 600:
                            assert abs(im.width - WIDTH * dpi / 25.4) <= 1 and abs(im.height - HEIGHTS[n - 1] * dpi / 25.4) <= 1
                        raster.append(dict(file=p.name, dpi=dpi, pixels=list(im.size)))
    warning_text = sorted({str(x.message) for x in caught})
    if warning_text:
        print("Warnings:", ascii(warning_text))
    passed = sum(rec["status"] == "PASS" for rec in records)
    if args.proof:
        return 0 if passed == len(records) and not warning_text else 1
    report = OUT / "VECTOR_AUDIT_REPORT.json"
    with report.open("w", encoding="utf-8") as handle:
        json.dump({"status": "audit in progress"}, handle)
    files = [Path(__file__).name, "STYLE_PROVENANCE.md", report.name, *[r["file"] for r in records], *[r["file"] for r in raster]]
    acls = acl_report(sorted(files))
    acl_ok = len(acls) == 31 and all(not r["protected"] and r["inherited"] > 0 and r["explicit"] == 0 for r in acls)
    success = passed == 12 and len(raster) == 16 and acl_ok and not warning_text
    payload = dict(
        status="PASS" if success else "FAIL", pdfs_passed=passed, pdfs_checked=12,
        summary=f"{passed}/12 PASS", all_files_inherited_acl=acl_ok, warnings=warning_text,
        audit_engine=f"PyMuPDF {mu.__version__}", matplotlib=mpl.__version__, pdfs=records,
        raster_exports=raster, windows_dacls=acls,
        text_geometry="All unclipped PDF word pairs and all visible source-label pairs; intersection tolerance 0.04 pt per axis. Glyph and whole-label page-edge tolerance 0.01 pt.",
    )
    with report.open("w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=False)
    print(f"{passed}/12 PASS. ACL inheritance: {acl_ok}. Rendering warnings: {len(warning_text)}.")
    return 0 if success else 1


if __name__ == "__main__":
    raise SystemExit(main())
