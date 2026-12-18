"""Generate print figures from the archived analytical and Natural Earth layers."""
import gzip
import argparse
import json
import os
import re
import runpy
import subprocess
import sys
import warnings
from collections import Counter
from itertools import combinations
from pathlib import Path

sys.dont_write_bytecode = True
WORKSPACE = Path(__file__).resolve().parents[1]
OUT = WORKSPACE / "figures"
DATA = WORKSPACE / "data"
ENV = Path(sys.prefix)
os.environ.setdefault("GDAL_DATA", str(ENV / "Library/share/gdal"))
os.environ.setdefault("PROJ_DATA", str(ENV / "Library/share/proj"))

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import BoundaryNorm, LinearSegmentedColormap, ListedColormap
from matplotlib.font_manager import FontProperties, findfont
from matplotlib.path import Path as MplPath
from matplotlib.patches import PathPatch, Rectangle

import numpy as np
import pandas as pd
from PIL import Image, ImageDraw, ImageFont
import pymupdf as mu
from pyproj import Transformer
from scipy.stats import gaussian_kde, spearmanr
from shapely import union_all
from shapely.geometry import box
from shapely.geometry.polygon import orient

"""Physical print style shared by all four Paper 1B figures."""

import matplotlib as mpl
from matplotlib import font_manager

WIDTH_MM = 159.20
FONT = "Times New Roman"
TAG_PT = 11.5
LABEL_PT = 9.0
TICK_PT = 8.0
NOTE_PT = 8.0
SPINE_PT = 0.75
SPINE = "#111719"
INK = "#1A2126"
MUTED = "#50616B"
RULE = "#CDD5D8"
TEAL, RUST, GRAY = "#155854", "#BA572F", "#81888A"
HEAT = ["#D5EAE6", "#EBE3C6", "#E1B78C", "#C57654", "#8E3F32"]
GMS_PALETTE = ["#F0F7F7", "#92C5AE", "#349E94", "#BA572F", "#641206"]


def apply_style():
    for weight in ("normal", "bold"):
        font_manager.findfont(
            font_manager.FontProperties(family=[FONT], weight=weight),
            fallback_to_default=False,
        )
    mpl.rcParams.update({
        "font.family": "serif",
        "font.serif": [FONT],
        "font.size": NOTE_PT,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
        "mathtext.fontset": "stix",
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": SPINE,
        "axes.linewidth": SPINE_PT,
        "axes.labelsize": LABEL_PT,
        "axes.titlesize": LABEL_PT,
        "xtick.color": SPINE,
        "ytick.color": SPINE,
        "xtick.labelsize": TICK_PT,
        "ytick.labelsize": TICK_PT,
        "axes.unicode_minus": True,
        "legend.fontsize": NOTE_PT,
        "legend.frameon": False,
        "savefig.bbox": None,
        "path.simplify": False,
    })


def style_axes(ax):
    for side, spine in ax.spines.items():
        spine.set_visible(side in ("left", "bottom"))
        spine.set_color(SPINE)
        spine.set_linewidth(SPINE_PT)
    ax.tick_params(length=2.1, width=SPINE_PT, pad=2)
    return ax

HEIGHTS = [123, 80, 136, 87]
NAMES = [
    "Fig1_Global_Coverage_and_Scale_Collapse",
    "Fig2_Global_Phase_Diagram_Flat_vs_Seasonal",
    "Fig3_Observed_ResOpsUS_and_Global_GRS",
    "Fig4_Natural_Storage_Buffering_and_Hangzhou_Anchor",
]
BINS = ["<0.60", "0.60-0.85", "0.85-1.15", "1.15-1.65", ">=1.65"]
ALPHA = [0, 0.05, 0.15, 0.30, 0.50, 1.0]
REGIONS = ["Global", "Europe", "South America", "North America", "Oceania"]
GMS_EDGES = [0, 10, 20, 30, 45, 100]


def pretty(s):
    return s.replace(">=", "≥").replace("-", "–")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


class Data:
    def __init__(self):
        g = r = DATA
        HANGZHOU_SUMMARY = DATA / "MULTISCALE_BENCHMARK_SUMMARY.json"
        self.b = pd.read_parquet(g / "CARAVAN_GLOBAL_BASIN_METRICS.parquet")
        self.phase = pd.read_csv(g / "CARAVAN_GLOBAL_PHASE_DIAGRAM.csv")
        self.reg = pd.read_csv(g / "CARAVAN_FOREST_BUFFERING_REGRESSIONS.csv")
        self.d = pd.read_csv(r / "RESOPSUS_OBSERVED_DAM_METRICS.csv")
        self.grs_df = pd.read_csv(r / "GRS_GLOBAL_7245_STORAGE_SWING.csv")
        self.global_summary = read_json(g / "CARAVAN_GLOBAL_SUMMARY.json")
        self.obs = read_json(r / "OBSERVED_RESERVOIRS_SUMMARY.json")
        self.hz = read_json(HANGZHOU_SUMMARY)["hangzhou"]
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

        self.eq_crs = "+proj=eqearth +datum=WGS84 +units=m +no_defs"
        self.to_eq = Transformer.from_crs("EPSG:4326", self.eq_crs, always_xy=True)
        self.aea_crs = "+proj=aea +lat_1=29.5 +lat_2=45.5 +lat_0=37.5 +lon_0=-96 +datum=WGS84 +units=m +no_defs"
        self.to_aea = Transformer.from_crs("EPSG:4326", self.aea_crs, always_xy=True)
        with gzip.open(DATA / "Natural_Earth_paths.json.gz","rt") as file:
            for key, parts in json.load(file).items():
                setattr(self, key, [np.array(v) if key.endswith("segs") else MplPath(*v) for v in parts])

class Canvas:
    """Position figure elements in millimeters from the top left of a panel."""

    def __init__(self, fig, spec=None):
        self.fig = fig
        self.p, self.accent, self.neutral = TEAL, RUST, GRAY
        self.h = fig.get_figheight() * 25.4
        self.a = fig.add_axes([0, 0, 1, 1]) if spec is None else fig.add_subplot(spec)
        bounds = self.a.get_position()
        self.left = bounds.x0
        self.w = bounds.width * WIDTH_MM
        self.a.set(xlim=(0, self.w), ylim=(self.h, 0))
        self.a.set_axis_off()

    def t(self, x, y, label, size=NOTE_PT, color=INK, bold=False, align="left", **kw):
        return self.a.text(
            x, y, label, fontsize=size, color=color, weight="bold" if bold else "normal",
            va="center", ha=align, clip_on=False, **kw,
        )

    def line(self, x1, y1, x2, y2, color=RULE, lw=0.5, **kw):
        self.a.plot([x1, x2], [y1, y2], color=color, lw=lw, solid_capstyle="butt",
                    clip_on=False, **kw)

    def mark(self, x, y, marker, size, fill, edge, lw=0.7, **kw):
        self.a.plot(x, y, marker=marker, ms=size, mfc=fill, mec=edge, mew=lw,
                    ls="none", clip_on=False, **kw)

    def rect(self, x, y, w, h, face, edge="none", lw=0, **kw):
        self.a.add_patch(Rectangle((x, y), w, h, facecolor=face, edgecolor=edge,
                                   lw=lw, clip_on=False, **kw))

    def heading(self, x, y, tag, title, sub):
        self.t(x, y, tag, TAG_PT, bold=True)
        self.t(x + 4.6, y, title, LABEL_PT, bold=True)
        self.t(x, y + 4.6, sub, NOTE_PT, MUTED)

    def axes(self, x, y, w, h):
        bounds = [self.left + x / WIDTH_MM, 1 - (y + h) / self.h,
                  w / WIDTH_MM, h / self.h]
        return style_axes(self.fig.add_axes(bounds))

    def ramp(self, x, y, w, h, cm):
        for i in range(96):
            self.rect(x + i * w / 96, y, w / 96 + 0.07, h, cm(i / 95), antialiased=False)


def fig1(cv, d):
    """Top full-width Equal Earth global map + South Pacific GMS histogram; bottom collapse KDE/intervals + blindness bars."""
    pal = GMS_PALETTE
    disc_cm = ListedColormap(pal)
    disc_norm = BoundaryNorm(GMS_EDGES, ncolors=len(pal))

    # --- Panel a: Full-width Equal Earth global map ---
    cv.heading(3.0, 4.4, "a", "Global catchment network and storage dependence",
               "2,478 Caravan catchments at flat u = 0.50, α = 0.30, and the Hangzhou comparator")
    ax = cv.axes(12.0, 10.6, WIDTH_MM - 6.0, 49.4)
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
        ax.add_patch(PathPatch(path, facecolor="#EFF2F4", edgecolor="#CDD7DE", lw=0.38, zorder=1))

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
        "Hangzhou S01", (hx, hy), xytext=(tx, ty), ha="left", va="center", weight="bold",
        color=INK, arrowprops=dict(arrowstyle="-", color=INK, lw=0.6, shrinkA=1.5, shrinkB=3.0), zorder=7,
    )

    # Clean continental count tags placed strictly in open ocean away from gauges/coastlines
    for lon, lat, lab, ha in [
        (-125, 20, "NA  n = 895", "right"),
        (-28, 28, "EU  n = 871", "right"),
        (-86, -34, "SA  n = 564", "right"),
        (106, -36, "OC  n = 148", "right"),
    ]:
        lx, ly = d.to_eq.transform(lon, lat)
        ax.text(lx, ly, lab, color=INK, va="center", ha=ha, zorder=5)

    # South Pacific inset histogram (Ibrahim 2025 HESS idiom) cleanly above the discrete legend
    hax = cv.axes(9.8, 35.8, 25.5, 17.5)
    hax.set_facecolor("none")
    counts, _ = np.histogram(bs["gms_pct"].to_numpy(), bins=GMS_EDGES)
    x_idx = np.arange(len(counts))
    hax.bar(x_idx, counts, width=0.78, color=pal, edgecolor="#FFFFFF", linewidth=0.4)
    hax.set_xticks([0, 2, 4])
    hax.set_xticklabels(["<10", "20–30", "≥45"], fontsize=TICK_PT)
    hax.set_yticks([0, 400, 800])
    hax.set_yticklabels(["0", "400", "800"], fontsize=TICK_PT)
    hax.set_ylim(0, 860)
    hax.set_ylabel("Basins", labelpad=1.5)
    hax.tick_params(length=1.8, pad=1.5)
    hax.text(2.1, 805, f"Med. {bs['gms_pct'].median():.1f}%", ha="center", va="top", color=INK)

    # Discrete 5-class horizontal swatch legend under Panel a
    ly = 62.6
    cv.t(3.0, ly, "GMS (%)", 8.0, INK, bold=True)
    sw_x = 18.0
    sw_w = 18.2
    labels_5 = ["<10", "10–20", "20–30", "30–45", "≥45"]
    for i, (col, lab) in enumerate(zip(pal, labels_5)):
        sx = sw_x + i * (sw_w + 1.0)
        cv.rect(sx, ly - 1.3, sw_w, 2.5, col, edge="#FFFFFF", lw=0.4)
        cv.t(sx + sw_w / 2, ly + 3.4, lab, NOTE_PT, INK, align="center")
    # Hangzhou S01 legend entry on the far right of legend row
    cv.mark(121.0, ly, "D", 4.6, cv.accent, INK, 0.6)
    cv.t(124.2, ly, "Hangzhou comparator", NOTE_PT, INK)
    cv.line(3.0, 68.4, WIDTH_MM - 3.0, 68.4, RULE, 0.55)

    # --- Panel b (bottom-left): Cross-scale collapse with half-violin KDE + median/IQR/10-90 + Monthly/Annual ---
    cv.heading(3.0, 72.4, "b", "Delivery across time scales", "Flat demand at u = 0.50 · daily KDE & quantiles")
    bx0, bx1 = 27.5, 97.5
    fx = lambda q: bx0 + (bx1 - bx0) * q
    short = ["Global", "Europe", "S. America", "N. America", "Oceania"]
    row_ys = [87.4 + 6.1 * i for i in range(5)]

    # Compact frameless legend cleanly below Panel b subtitle
    cv.mark(28.5, 81.2, "o", 3.6, "white", INK, 0.8)
    cv.t(31.2, 81.2, "Annual", NOTE_PT, INK)
    cv.mark(45.5, 81.2, "D", 3.4, cv.accent, "white", 0.4)
    cv.t(48.2, 81.2, "Monthly", NOTE_PT, INK)
    cv.mark(64.5, 81.2, "o", 3.5, cv.p, "white", 0.45)
    cv.t(67.2, 81.2, "Daily (α = 0) med. & IQR", NOTE_PT, INK)

    ax_b = cv.axes(bx0, 84, bx1 - bx0, 30.2)
    ax_b.set_facecolor("none")
    ax_b.set(xlim=(0, 100), ylim=(5, 0), xticks=[0, 25, 50, 75, 100], yticks=[])
    ax_b.grid(axis="x", color="#E1E6E9", linewidth=0.48, linestyle=":")
    ax_b.set_xlabel("Demand met (%)", labelpad=1.5)

    xgrid = np.linspace(0.0, 1.0, 160)
    for i, (name, label) in enumerate(zip(REGIONS, short)):
        dat = d.b if i == 0 else d.b[d.b.continent == name]
        yc = row_ys[i]
        cv.t(3.0, yc - 0.9, label, NOTE_PT, INK, bold=(i == 0))
        cv.t(3.0, yc + 2.1, f"({len(dat):,})", NOTE_PT, MUTED)

        vals = dat["flat_u50_F_daily_0"].to_numpy()
        # Subtle KDE density silhouette above the whisker line
        kde = gaussian_kde(vals, bw_method=0.22)
        dens = kde(xgrid)
        dens = dens / dens.max() * 2.9
        poly_x = np.concatenate([[fx(xgrid[0])], fx(xgrid), [fx(xgrid[-1])]])
        poly_y = np.concatenate([[yc], yc - dens, [yc]])
        kde_col = "#92C5AE"
        cv.a.fill(poly_x, poly_y, facecolor=kde_col, alpha=0.20, edgecolor=kde_col, linewidth=0.35, clip_on=False)

        lo, q1, med, q3, hi = np.quantile(vals, [0.10, 0.25, 0.50, 0.75, 0.90])
        ann = dat["flat_u50_F_annual"].median()
        mon = dat["flat_u50_F_monthly"].median()
        cv.line(fx(med), yc + 0.7, fx(ann), yc + 0.7, "#92C5AE", 0.65)
        cv.line(fx(lo), yc + 0.7, fx(hi), yc + 0.7, cv.p, 0.95)
        cv.line(fx(q1), yc + 0.7, fx(q3), yc + 0.7, cv.p, 2.9)
        cv.mark(fx(med), yc + 0.7, "o", 3.6, cv.p, "white", 0.5)
        cv.mark(fx(mon), yc + 0.7, "D", 3.5, cv.accent, "white", 0.4)
        cv.mark(fx(ann), yc + 0.7, "o", 3.9, "white", INK, 0.85)

    # --- Panel c (bottom-right): Deficits in sufficient years horizontal bar chart ---
    cv.heading(104.0, 72.4, "c", "Deficits in sufficient years", "Median % of complete years\n(surplus & ≥30 deficit d)")
    cx0, cx1 = 105.0, 145.5
    fc = lambda q: cx0 + (cx1 - cx0) * q
    ax_c = cv.axes(cx0, 84, cx1 - cx0, 30.2)
    ax_c.set_facecolor("none")
    ax_c.set(xlim=(0, 100), ylim=(5, 0), xticks=[0, 50, 100], yticks=[])
    ax_c.grid(axis="x", color="#E1E6E9", linewidth=0.48, linestyle=":")
    ax_c.set_xlabel("Complete years (%)", labelpad=1.5)

    for i, name in enumerate(REGIONS):
        dat = d.b if i == 0 else d.b[d.b.continent == name]
        yc = row_ys[i] + 0.4
        val = dat["flat_u50_drought_blindness"].median()
        bar_col = cv.accent if i == 0 else "#BA572F"
        cv.rect(cx0, yc - 1.35, fc(val) - cx0, 2.7, bar_col)
        cv.t(fc(val) + 1.5, yc, f"{100 * val:.1f}%", NOTE_PT, INK, bold=(i == 0), align="left")


def fig2(a, b, d):
    cm = LinearSegmentedColormap.from_list("grey_storage_share", HEAT)
    a.heading(0, 4.9, "a", "Flat municipal demand", "2,478 catchments at u = 0.50")
    b.heading(0, 4.9, "b", "Seasonal irrigation demand", "Equal annual volume · local monthly PET raised to 1.5")
    for p, regime in [(a, "flat_u50"), (b, "seas_irr_u50")]:
        data = d.phase[(d.phase.scope == "GLOBAL") & (d.phase.regime == regime)].set_index(["aridity_bin", "alpha"])
        bins = BINS[::-1]
        x, y, cw, ch = 16.2, 19, (p.w - 16.8) / 6, 6.20
        p.t(0, 15, "Aridity φ", LABEL_PT)
        counts = data.zone.value_counts().to_dict()
        assert counts == ({"II": 26, "III": 4} if p is a else {"III": 30})
        subtitle = "26 Zone II  /  4 Zone III" if p is a else "Zone III in 30/30 cells"
        p.t(p.w - 0.3, 15, subtitle, 8, p.p, True, "right")
        ax = p.axes(x, y, 6 * cw, 5 * ch)
        ax.set_xlim(x, x + 6 * cw)
        ax.set_ylim(y + 5 * ch, y)
        ax.set_xticks([x + (j + 0.5) * cw for j in range(6)], ["0", ".05", ".15", ".30", ".50", "1.00"])
        ax.set_yticks([y + (j + 0.5) * ch for j in range(5)], [pretty(rr) for rr in bins])
        ax.tick_params(length=0)
        ax.set_xlabel("Storage ratio α", labelpad=2.5)
        allzones = np.array([[data.loc[(rr, al), "zone"] for al in ALPHA] for rr in bins])
        for row, rr in enumerate(bins):
            for col, al in enumerate(ALPHA):
                val = 100 * data.loc[(rr, al), "GMS_median"]
                rgb = cm(np.clip(val / 52, 0, 1))[:3]
                gap = 0.15
                left, top = x + col * cw, y + row * ch
                ax.add_patch(Rectangle((left + gap, top + gap), cw - 2 * gap, ch - 2 * gap,
                                       facecolor=rgb, edgecolor="none"))
                lin = np.where(np.array(rgb) <= 0.04045, np.array(rgb) / 12.92, ((np.array(rgb) + 0.055) / 1.055) ** 2.4)
                lum = lin @ np.array([0.2126, 0.7152, 0.0722])
                fg = "#FFFFFF" if lum < 0.179 else "#101518"
                ax.text(left + cw / 2, top + ch * 0.50, f"{val:.1f}%", color=fg,
                        ha="center", va="center")
                if allzones[row, col] == "III":
                    for dr, dc, edge in [(-1, 0, (0, 0, 1, 0)), (1, 0, (0, 1, 1, 1)), (0, -1, (0, 0, 0, 1)), (0, 1, (1, 0, 1, 1))]:
                        r, c = row + dr, col + dc
                        if not (0 <= r < 5 and 0 <= c < 6 and allzones[r, c] == "III"):
                            x0, y0, x1, y1 = edge
                            if (dc == -1 and col == 0) or (dr == 1 and row == 4):
                                continue  # The outer spine provides the boundary at these edges.
                            ax.plot([left + x0 * cw, left + x1 * cw],
                                    [top + y0 * ch, top + y1 * ch], color=SPINE,
                                    lw=SPINE_PT, solid_capstyle="butt", zorder=5)
        if p is a:
            xx = lambda al: x + (np.interp(al, ALPHA, np.arange(6)) + 0.5) * cw
            yy = y + (bins.index(BINS[0]) + 1) * ch - 1.0
            start, end = xx(d.anchor["alpha"]), xx(d.design["alpha"])
            ax.plot([start, end], [yy, yy], color=INK, lw=0.85, zorder=6)
            ax.plot(start, yy, "o", ms=2.8, mfc="white", mec=INK, mew=0.6, zorder=7)
            ax.plot(end, yy, "D", ms=2.8, mfc=INK, mec=INK, mew=0.5, zorder=7)
    a.mark(1.1, 62, "o", 3.3, "white", INK)
    a.mark(4.5, 62, "D", 3, INK, INK)
    a.t(7.4, 62, "Hangzhou: operating 0.102 to design 0.965", NOTE_PT)
    b.t(0, 62, "≥30% in 30/30 for E_time and 20/30 for GMS", NOTE_PT)
    a.t(39, 67.5, "Median GMS (%)", LABEL_PT, align="right")
    a.ramp(46, 66.4, 62, 2.1, cm)
    for pos, val in [(45, "0"), (110, "52")]:
        a.t(pos, 67.5, val, 8, align="right" if val == "0" else "left")
    med = [100 * d.b[f"{r}_GMS_a030"].median() for r in ["flat_u50", "seas_urb_u50", "seas_irr_u50"]]
    a.t(0, 73.1, f"Equal-gauge median GMS at α = 0.30: {med[0]:.1f}% flat → {med[1]:.1f}% seasonal urban → {med[2]:.1f}% seasonal irrigation.", 8)
    a.t(0, 77.1, f"Hangzhou comparator (φ = {d.hz['placement']['phi']:.2f}): {100 * d.anchor['GMS']:.1f}% at operating storage ratio (α = 0.102).", 8, MUTED)


def fig3(cv, d):
    """2x2 panorama: (a) CONUS 205 dams map, (b) metered drawdown scatter, (c) active storage regime ribbon, (d) Global GRS swings."""
    zones = {"I": cv.neutral, "II": cv.p, "III": cv.accent}

    # --- Panel a (top-left): CONUS Albers map of 205 ResOpsUS dams with physiography ---
    cv.heading(3.0, 4.4, "a", "Observed US reservoir regimes", "205 ResOpsUS dams · 7,246 dam-years")
    ax_m = cv.axes(-4.5, 11.8, 74.5, 34.5)
    ax_m.set_axis_off()
    ax_m.set(xlim=(-2.35e6, 2.25e6), ylim=(-1.35e6, 1.55e6), aspect="equal")
    for path in d.neigh_paths:
        ax_m.add_patch(PathPatch(path, facecolor="#F7F9FA", edgecolor="#E1E7EB", lw=0.35, zorder=0))
    for path in d.conus_paths:
        ax_m.add_patch(PathPatch(path, facecolor="#EFF2F4", edgecolor="#C3D5E0", lw=0.52, zorder=1))

    # Balanced Nature Water pure-vector mountain relief, Great Lakes, and major rivers
    mtn_col = "#C3D5E0"
    riv_col = "#C3D5E0"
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
        ax_m.add_patch(PathPatch(path, facecolor="none", edgecolor="#C3D5E0", lw=0.50, zorder=2.2))

    # Plot dams sized by log10 annual outflow and colored by Zone (I -> II -> III so Zone III pops)
    outflow = np.clip(d.d["mean_annual_outflow_MCM"].to_numpy(), 10.0, 1e5)
    sizes = 7.0 + 9.5 * (np.log10(outflow) - 1.0)
    dx, dy = d.to_aea.transform(d.d["LONG"].to_numpy(), d.d["LAT"].to_numpy())
    for z in ("I", "II", "III"):
        mask = (d.d["zone"] == z).to_numpy()
        ax_m.scatter(
            dx[mask], dy[mask], s=sizes[mask], c=zones[z], marker="o",
            alpha=1, edgecolors="white", linewidths=0.32, zorder={"I": 3.0, "II": 3.2, "III": 3.4}[z],
        )

    # Compact legend strip directly beneath CONUS map
    zc = d.d["zone"].value_counts().to_dict()
    ly = 52.8
    for z, xpos in [("I", 4.5), ("II", 23.0), ("III", 42.5)]:
        cv.mark(xpos, ly, "o", 4.2, zones[z], "white", 0.35)
        cv.t(xpos + 3.0, ly, f"Zone {z} ({zc[z]})", NOTE_PT, INK)
    # Compact size legend at right side of bottom legend
    cv.t(65.0, ly, "Size by flow", NOTE_PT, MUTED)

    # --- Panel b (top-right): Common-date GMS vs Paired storage drawdown ---
    cv.heading(84.0, 4.4, "b", "Paired storage drawdown", "Common dates · 13 ratios >100% off scale")
    ax_s = cv.axes(95.5, 11.8, 59.5, 34.5)
    for z in ("I", "II", "III"):
        grp = d.draw[(d.draw.zone == z) & d.draw.GMS_stor_drawdown.le(1.0)]
        ax_s.scatter(
            grp.GMS_obs_storage_matched * 100, grp.GMS_stor_drawdown * 100, c=zones[z], s=12.5, alpha=1,
            linewidths=0.25, edgecolors="white", zorder=2,
        )
    ax_s.plot([0, 105], [0, 105], ls=(0, (3, 2.5)), lw=0.8, color="#ACB9C2", zorder=1)
    ax_s.set(xlim=(0, 105), ylim=(0, 105), xticks=[0, 25, 50, 75, 100], yticks=[0, 25, 50, 75, 100])
    ax_s.set_xlabel("Common-date GMS (%)", labelpad=2.0)
    ax_s.set_ylabel("Drawdown (%)", labelpad=2.0)
    rho_draw, p_draw = spearmanr(d.draw.GMS_obs_storage_matched, d.draw.GMS_stor_drawdown)
    primary = d.obs["primary"]
    cv.t(84, 56.5, f"n = 183 · medians {100*d.draw.GMS_obs_storage_matched.median():.1f}% vs {100*d.draw.GMS_stor_drawdown.median():.1f}% · ρ = {rho_draw:.3f}")
    qc = d.draw[d.draw.utilization_obs.between(.8,1.2)]
    cv.t(84, 61, f"0.8 ≤ O/I ≤ 1.2 · n = {len(qc)} · ρ = {qc.GMS_obs.corr(qc.GMS_stor_drawdown,method='spearman'):.3f} · r = {qc.GMS_obs.corr(qc.GMS_stor_drawdown):.3f}")
    cv.t(3, 61, f"QC on full records · all 205 dams: {100*d.d.GMS_obs.median():.1f}% GMS", NOTE_PT, MUTED)

    cv.line(3.0, 64.0, WIDTH_MM - 3.0, 64.0, RULE, 0.5)

    # --- Panel c (bottom-left): Active storage ratio vs Observed GMS with shaded zone bands & IQR ribbon ---
    cv.heading(3.0, 72.8, "c", "Active storage and release excess", "181 climate-matched dams · binned median & IQR")
    ax_a = cv.axes(13.5, 80.4, 63.5, 40.5)
    ax_a.set_xscale("log")
    ax_a.set(
        xlim=(0.005, 10), ylim=(0, 100), yticks=[0, 25, 50, 75, 100],
        xticks=[0.005, 0.03, 0.15, 0.6, 3, 10], xticklabels=[".005", ".03", ".15", ".60", "3", "10"],
    )
    ax_a.xaxis.set_minor_locator(mpl.ticker.NullLocator())
    ax_a.tick_params(axis="x", pad=3.8)
    ax_a.set_xlabel("Active storage ratio α", labelpad=2.2)
    ax_a.set_ylabel("Observed GMS (%)", labelpad=2.0)

    # Soft translucent Zone I/II/III bands
    ax_a.axhspan(0, 10, facecolor=zones["I"], alpha=0.07, zorder=0)
    ax_a.axhspan(10, 30, facecolor=zones["II"], alpha=0.07, zorder=0)
    ax_a.axhspan(30, 100, facecolor=zones["III"], alpha=0.06, zorder=0)
    for yth in (10, 30):
        ax_a.axhline(yth, lw=0.65, ls=(0, (4, 2.5)), color="#ACB9C2", zorder=1)

    matched = d.matched
    for z in ("I", "II", "III"):
        grp = matched[matched.zone == z]
        for mark, mask in [
            ("o", grp.alpha_obs_active.between(0.005, 10)),
            ("<", grp.alpha_obs_active.lt(0.005)),
            (">", grp.alpha_obs_active.gt(10)),
        ]:
            sub = grp[mask]
            ax_a.scatter(
                sub.alpha_obs_active.clip(0.005, 10), sub.GMS_obs * 100, s=11.5, marker=mark,
                facecolors=zones[z], edgecolors="white" if mark == "o" else INK,
                linewidths=0.25, alpha=1 if mark == "o" else 1.0, clip_on=(mark == "o"), zorder=2,
            )

    grouped = matched.groupby("alpha_bin")
    order = ["<0.15", "0.15-0.30", "0.30-0.60", ">=0.60"]
    xs = grouped.alpha_obs_active.median().loc[order].values
    lo, md, hi = [grouped.GMS_obs.quantile(q).loc[order].values * 100 for q in (0.25, 0.50, 0.75)]
    ribbon_col = cv.p
    ax_a.fill_between(xs, lo, hi, facecolor=ribbon_col, alpha=0.18, zorder=3)
    ax_a.plot(xs, lo, ls="--", lw=0.55, color=ribbon_col, alpha=0.7, zorder=3)
    ax_a.plot(xs, hi, ls="--", lw=0.55, color=ribbon_col, alpha=0.7, zorder=3)
    ax_a.plot(xs, md, color=INK, marker="D", mfc="white", ms=3.8, lw=1.2, zorder=5)

    # Crisp inline annotations inside empty upper-left and right margins
    outside = matched.zone.ne("I").sum()
    rho_a = spearmanr(matched.alpha_obs_active, matched.GMS_obs).statistic
    ax_a.text(0.0062, 95.0, f"{100 * outside / len(matched):.1f}% outside Zone I", color=INK, va="top")
    ax_a.text(0.0062, 84.5, f"ρ(α, GMS) = {rho_a:+.3f}", color=INK, va="top")
    ax_a.text(0.0062, 74.0, f"{100 * primary['pooled_blind_dam_years']['30']['fraction']:.1f}% flagged dam-yr", color="#617077", va="top")
    ax_a.text(0.0062, 63.5, "Edge: 6 < .005, 1 > 10", color="#617077", va="top")
    for zlab, yv in [("III", 89), ("II", 25), ("I", 5)]:
        ax_a.text(8.8, yv, f"Zone {zlab}", color=zones[zlab], ha="right", va="center")

    # --- Panel d (bottom-right): Global GRS 7,115 reservoirs annual swing distribution & volume sum ---
    cv.heading(84.0, 72.8, "d", "Global satellite storage swings", "7,115 GRS reservoirs · 1999–2018")
    pub_pct = d.grs_df["annual_swing_pct_of_max"].dropna().to_numpy()
    ni_pct = d.grs_df["noninterpolated_annual_swing_pct_of_max"].dropna().to_numpy()
    grs = d.obs["GRS"]
    pub_sum = grs["published_product"]["sum_median_annual_swing_km3_per_year"]
    ni_sum = grs["noninterpolated_only"]["sum_median_annual_swing_km3_per_year"]
    common_sum = grs["published_swing_sum_on_noninterpolated_contributors_km3_per_year"]

    # Upper sub-panel: annual swing % density curves (Published vs Non-interpolated)
    ax_g1 = cv.axes(95.5, 80.4, 59.5, 40.5)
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
    ax_g1.axvline(np.median(pub_pct), ymax=.52, color=cv.p, lw=0.8, ls=":")
    ax_g1.axvline(np.median(ni_pct), ymax=.52, color=cv.accent, lw=0.8, ls=":")
    ax_g1.set(xlim=(0, 100), ylim=(0, 2.05), xticks=[0, 25, 50, 75, 100], yticks=[])
    ax_g1.set_xlabel("Annual swing (% of max storage)", labelpad=1.5)
    ax_g1.set_ylabel("Density", labelpad=2.0)
    ax_g1.text(99, 1.98, f"Pub. 7,115 (med. {np.median(pub_pct):.1f}%)", color=cv.p, ha="right", va="top")
    ax_g1.text(99, 1.73, f"Non-int. 1,635 (med. {np.median(ni_pct):.1f}%)", color=cv.accent, ha="right", va="top")

    ax_g1.text(99, 1.48, f"Summed medians (km³): {pub_sum:,.1f} vs {ni_sum:.1f}", ha="right")
    ax_g1.text(99, 1.23, f"Published on same 1,635: {common_sum:.1f} km³", ha="right", color="#617077")


def fig4(a, b, d):
    a.heading(0, 4.9, "a", "Catchment associations", "Flat demand, u = 0.50, α = 0.30 · 2° × 2° block-clustered 95% CIs")
    b.heading(0, 4.9, "b", "Hangzhou accounting anchor", "L1 municipal replay · Asia, φ = 0.51")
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
        a.t(0, top, title, NOTE_PT, bold=True)
        if top > 16:
            a.line(0, top - 2.65, a.w - 0.4, top - 2.65, RULE, 0.5)
        a.line(fx(0), top + 2.0, fx(0), top + 4.1 + (len(rows) - 1) * 4.0 + 1.7, "#8B969D", 0.7, ls=(0, (2, 2)))
        for i, (spec, scope, term, label) in enumerate(rows):
            y = top + 4.15 + 4 * i
            row = sub.loc[(spec, scope, term)]
            sig = row.cluster_p < 0.05
            color = ("#155854" if row.estimate_pp < 0 else "#BA572F") if sig else "#39434D"
            a.t(0, y, label, 8)
            lo, hi = row.cluster_CI95_low, row.cluster_CI95_high
            a.line(fx(lo), y, fx(hi), y, color, 1.1)
            a.mark(fx(row.estimate_pp), y, "o", 4.2 if sig else 3.8, color if sig else "white", color, 0.75)
            a.t(a.w - 0.4, y, f"{row.estimate_pp:+.2f}".replace("-", "−"), NOTE_PT, color, align="right")
    for top, bottom in [(17.7, 28.9), (34.1, 49.6)]:
        group_axis = a.axes(x0, top, x1 - x0, bottom - top)
        group_axis.set_facecolor("none")
        group_axis.set(xticks=[], yticks=[])
        group_axis.spines["bottom"].set_visible(False)
    ax = a.axes(x0, 54.8, x1 - x0, 21.2)
    ax.set_facecolor("none")
    ax.set(xlim=(-8, 6), ylim=(76, 54.8), xticks=[-8, -4, 0, 4], yticks=[])
    ax.set_xlabel("GMS slope (pp per SD)", labelpad=2.5)

    h = d.hz
    sp = h["spatial"]
    series = h["temporal_full"]
    units = pd.read_csv(DATA/"spatial_units.csv")
    costs = pd.read_csv(DATA/"utility_valuation.csv").set_index("metric")
    def shares(key):
        values = []
        for scope in ("S01_PRIMARY","SIX_DOMAIN_UNION"):
            rows = units[units.scope==scope]
            outside = rows.IS_OUT_OF_ZHEJIANG_PROVINCE.astype(str).eq("True")
            values.append(100*rows.loc[outside,key].sum()/rows[key].sum())
        primary, union = values
        return f"{primary:.1f}% → {union:.1f}%   ({primary/union:.2f}×)"
    x, w = 24, b.w - 24 - 14
    def bar(y, label, value, maxval, unit, fill, fmt, start=0):
        b.t(0, y, label, NOTE_PT)
        left = x + w * start / maxval
        right = x + w * value / maxval
        b.rect(left, y - 0.73, right - left, 1.46, fill)
        b.t(right + 1.2, y, fmt + unit, NOTE_PT)
    b.t(0, 15, "Delivery relative to direct daily supply", LABEL_PT, bold=True)
    capped = series["annual_delivered_m3"]/series["green_m3"]
    fu = series["Fu_volume_m3"]/series["green_m3"]
    bar(20, "Annual capped", capped, 12, "×", b.p, f"{capped:.3f}")
    bar(25, "Fu gross yield", fu, 12, "×", b.accent, f"{fu:.2f}")
    b.line(0, 28, b.w, 28)
    b.t(0, 32, "Six domains relative to their union", LABEL_PT, bold=True)
    for y, label, key in [(37,"Area","area_multiple"),(42,"Blended yield","yield_blend_mm_gross_multiple")]:
        v = sp[key]
        bar(y, label, v, 4, "×", b.accent, f"{v:.2f}")
    b.t(0, 48, "Outside-ZJ composite share", LABEL_PT, bold=True)
    b.t(0, 53, "Primary → union    " + shares("base_total_share"))
    b.t(0, 58, "Flow only                " + shares("flow_weighted_share"))
    b.line(0, 61, b.w, 61)
    b.t(0, 65, "Equal output · central cost assumptions", LABEL_PT, bold=True)
    low, high = h["utility_VA_over_conditional_delta_range"]
    w -= 5
    bar(70, "VA / savings", high, 60, "×", b.p, f"{low:.1f}–{high:.1f}",low)
    left, right = costs.loc["signed_equal_output_net", ["low","high"]]/1e6
    b.t(0, 76, f"Signed ΔIC: {left:.2f} to {right:+.2f}M CNY/yr;".replace("-", "−"))
    b.t(0, 81, "statutory CC = NOT_ESTIMABLE", NOTE_PT, MUTED)

def compose(number, data):
    fig = plt.figure(figsize=(WIDTH_MM / 25.4, HEIGHTS[number - 1] / 25.4), dpi=144)
    if number in (1, 3):
        (fig1 if number == 1 else fig3)(Canvas(fig), data)
    else:
        ratio = (1, 1) if number == 2 else (1.18, 0.92)
        grid = fig.add_gridspec(
            1, 2, left=3 / WIDTH_MM, right=1 - 3 / WIDTH_MM, bottom=0, top=1,
            width_ratios=ratio, wspace=8 / (WIDTH_MM - 10),
        )
        (fig2 if number == 2 else fig4)(Canvas(fig, grid[0, 0]), Canvas(fig, grid[0, 1]), data)
    return fig


def export_figure(number, data, pdf_only=False):
    name = NAMES[number - 1]
    path = OUT / f"{name}.pdf"
    fig = compose(number, data)
    try:
        with warnings.catch_warnings():
            warnings.filterwarnings("error", message=r"Glyph .* missing from font")
            fig.savefig(path, format="pdf", metadata={"Title": name.replace("_", " "),
                                                      "Creator": "Matplotlib", "CreationDate": None})
    finally:
        plt.close(fig)
    if not pdf_only:
        export_png(path)
    return path


def export_png(path):
    with mu.open(path) as document:
        pix = document[0].get_pixmap(dpi=600, alpha=False, colorspace=mu.csRGB)
        with Image.frombytes("RGB", (pix.width, pix.height), pix.samples) as image:
            image.save(path.with_suffix(".png"), dpi=(600, 600))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf-only", action="store_true", help="Build PDFs for layout iteration.")
    global OUT, DATA
    parser.add_argument("--data", type=Path, default=os.getenv("PAPER_DATA", DATA))
    parser.add_argument("--out", type=Path, default=os.getenv("FIGURE_DIR", OUT))
    args = parser.parse_args()
    DATA, OUT = args.data, args.out
    OUT.mkdir(exist_ok=True, parents=True)
    apply_style()
    data = Data()
    paths = []
    for number in range(1, 5):
        path = export_figure(number, data, pdf_only=args.pdf_only)
        paths.append(path)
        print(f"Exported {path.name}", flush=True)

if __name__ == "__main__":
    main()
