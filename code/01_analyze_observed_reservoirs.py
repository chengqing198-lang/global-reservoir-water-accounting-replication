"""CPU-only reservoir benchmark. Run with -B. Use --prepare-centroids once for a fresh cache."""
from __future__ import annotations

import calendar
import hashlib
import io
import json
import platform
import struct
import subprocess
import sys
import urllib.request
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import scipy
import statsmodels
import statsmodels.api as sm
from scipy.stats import pearsonr, spearmanr


OUT = Path(__file__).resolve().parent
CACHE = Path(r"E:\hydrology_open_cache")
RES = CACHE / "resopsus_v2/ResOpsUS"
GRS = CACHE / "grs/Global_Reservoir_Storage_dataset"
PHASE = OUT.parents[1] / "paper1_hydrology_multiscale_benchmark_20261206/02_multiscale_empirical_benchmark/PHASE_DIAGRAM_ARIDITY_X_STORAGE.csv"
CENTROIDS = OUT / "CARAVAN_CATCHMENT_CENTROIDS.csv"
ARCHIVE = "https://zenodo.org/api/records/7540792/files/Caravan.zip/content"
PHI = ["<0.60", "0.60-0.85", "0.85-1.15", "1.15-1.65", ">=1.65"]
ALPHA = ["<0.15", "0.15-0.30", "0.30-0.60", ">=0.60"]
ZONES = ["I", "II", "III"]


def prepare_centroids():
    """Read only the two polygon layers from the version-pinned remote ZIP into RAM."""
    import geopandas as gpd

    index = json.loads((CACHE / "caravan_7540792_zip_index.json").read_text())
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
    results = []
    for region in ("camels", "hysets"):
        base = f"Caravan/shapefiles/{region}/{region}_basin_shapes"
        entries = {base + ext: index[base + ext] for ext in (".shp", ".shx", ".dbf", ".prj")}
        start = min(e[0] for e in entries.values())
        end = max(e[0] + 512 + e[1] for e in entries.values())
        request = urllib.request.Request(ARCHIVE, headers={"Range": f"bytes={start}-{end}"})
        with opener.open(request, timeout=180) as response:
            assert response.status == 206 and response.headers["Content-Range"].startswith(f"bytes {start}-{end}/")
            raw = response.read()
        pack = io.BytesIO()
        with zipfile.ZipFile(pack, "w") as archive:
            for name, (offset, compressed, size, method) in entries.items():
                pos = offset - start
                assert raw[pos:pos+4] == b"PK\x03\x04" and method == 8
                length, extra = struct.unpack_from("<HH", raw, pos + 26)
                assert raw[pos+30:pos+30+length].decode() == name
                begin = pos + 30 + length + extra
                data = zlib.decompress(raw[begin:begin+compressed], -15)
                assert len(data) == size
                crc = struct.unpack_from("<I", raw, pos + 14)[0]
                if struct.unpack_from("<H", raw, pos + 6)[0] & 8:
                    desc = begin + compressed
                    if raw[desc:desc+4] == b"PK\x07\x08":
                        desc += 4
                    crc = struct.unpack_from("<I", raw, desc)[0]
                assert crc == zlib.crc32(data)
                archive.writestr(Path(name).name, data)
        shapes = gpd.read_file(pack.getvalue(), engine="pyogrio")
        assert shapes.crs is not None and not shapes.geometry.is_empty.any()
        # North America Albers Equal Area Conic, then return coordinates to WGS84.
        center = shapes.to_crs("ESRI:102008").geometry.centroid.to_crs(4326)
        ids = shapes["gauge_id"].astype(str)
        results.append(pd.DataFrame(dict(gauge_id=ids, centroid_lat=center.y, centroid_lon=center.x)))
    centers = pd.concat(results, ignore_index=True).sort_values("gauge_id")
    assert centers.gauge_id.is_unique and np.isfinite(centers.iloc[:, 1:]).all().all()
    centers.to_csv(CENTROIDS, index=False)
    print(f"Computed {len(centers)} catchment centroids", flush=True)


if __name__ == "__main__" and sys.argv[1:] == ["--prepare-centroids"]:
    prepare_centroids()
    sys.exit(0)


def ratio(a, b):
    return a / b if np.isfinite(b) and b != 0 else np.nan


def quartiles(values):
    series = pd.Series(values, dtype=float).dropna()
    return dict(zip(("p25", "median", "p75"), series.quantile([.25, .5, .75]).tolist()))


def read_daily(path):
    columns = ["date", "inflow", "outflow", "storage"]
    raw = pd.read_csv(path, usecols=columns)
    header = raw.date.eq("date")
    if header.any():
        assert all((raw.loc[header, k].eq(k) | raw.loc[header, k].isna()).all() for k in columns)
        raw = raw.loc[~header].copy()
    raw["date"] = pd.to_datetime(raw.date, format="%Y-%m-%d", errors="raise")
    assert raw.date.notna().all()
    n_raw = len(raw)
    raw = raw.drop_duplicates(subset=columns)
    conflicts = raw.date.duplicated(keep=False)
    qc = dict(raw_rows=n_raw, embedded_header_rows=int(header.sum()), repeat_identical_rows=n_raw-len(raw),
              conflicting_dates=int(raw.loc[conflicts, "date"].nunique()))
    raw = raw.loc[~conflicts].set_index("date").sort_index()
    raw = raw.apply(pd.to_numeric, errors="raise")
    raw = raw.where(np.isfinite(raw) & raw.ge(0))
    raw[["inflow", "outflow"]] = raw[["inflow", "outflow"]] * .0864
    return raw, qc


def flow_metrics(daily, years):
    f = daily.loc[daily.index.year.isin(years)].copy()
    f["green"] = np.minimum(f.inflow, f.outflow)
    f["red"] = (f.outflow - f.inflow).clip(lower=0)
    f["short"] = f.inflow < .99 * f.outflow
    annual = f.groupby(f.index.year).sum(numeric_only=True)
    monthly = f.groupby(f.index.to_period("M"))[["inflow", "outflow"]].sum()
    i, o = f.inflow.sum(), f.outflow.sum()
    annual_o = annual.outflow.where(annual.outflow > 0)
    annual_fraction = np.minimum(annual.inflow, annual.outflow) / annual_o
    gms_y = annual.red / annual_o
    green = f.green.sum() / o
    gms = f.red.sum() / o
    np.testing.assert_allclose(gms + green, 1, rtol=0, atol=2e-14)
    clim = f.groupby(f.index.month)[["inflow", "outflow"]].mean()
    phase_rho = clim.inflow.corr(clim.outflow, method="spearman") if clim.nunique().min() > 1 else np.nan
    annual_covered = annual.inflow >= .98 * annual.outflow
    out = dict(n_years=len(years), years_used="|".join(map(str, years)), paired_days=len(f),
               annual_positive_outflow_years=int(annual_o.count()),
               total_inflow_MCM=i, total_outflow_MCM=o, total_green_MCM=f.green.sum(),
               total_release_excess_MCM=f.red.sum(), mean_annual_inflow_MCM=i/len(years),
               mean_annual_outflow_MCM=o/len(years), GMS_obs=gms, F_daily_0_obs=green,
               F_monthly_obs=np.minimum(monthly.inflow, monthly.outflow).sum()/o,
               F_annual_obs=annual_fraction.mean(), E_temp_obs=annual_fraction.mean()-green,
               Rel_daily_0_obs=1-f.short.mean(), utilization_obs=ratio(o, i),
               inflow_outflow_monthly_corr=phase_rho, annual_covered_years=int(annual_covered.sum()))
    for key, v in quartiles(gms_y).items():
        out["annual_GMS_obs_" + key] = v
    out["annual_GMS_obs_IQR"] = out["annual_GMS_obs_p75"] - out["annual_GMS_obs_p25"]
    for days in (30, 60, 90):
        count = int((annual_covered & (annual.short >= days)).sum())
        out[f"blind_years_{days}"] = count
        out[f"drought_blindness_obs_{days}"] = count / len(years)
    out["drought_blindness_obs"] = out["drought_blindness_obs_30"]
    out["zone"] = ZONES[np.digitize(max(gms, out["E_temp_obs"]), [.10, .30])]
    assert out["F_monthly_obs"] >= green - 1e-12
    return out


def storage_metrics(raw, years, mean_inflow):
    # Flow at t is paired with the inventory change between t-1 and t.
    consecutive = raw.index.to_series().diff().eq(pd.Timedelta(days=1))
    change = raw.storage.diff().where(consecutive)
    paired_flow = raw.inflow.notna() & raw.outflow.notna()
    select = raw.index.year.isin(years)
    mask = select & paired_flow & change.notna()
    s = raw.loc[select, "storage"].dropna()
    matched = raw.loc[mask]
    draw = (-change[mask]).clip(lower=0).sum()
    release = matched.outflow.sum()
    result = dict(storage_valid_days=len(s), storage_transition_days=int(mask.sum()),
                  storage_transition_outflow_MCM=release, storage_drawdown_MCM=draw if mask.any() else np.nan,
                  GMS_stor_drawdown=ratio(draw, release),
                  GMS_obs_storage_matched=ratio((matched.outflow-matched.inflow).clip(lower=0).sum(), release),
                  S_max_MCM=s.max(), S_p01_MCM=s.quantile(.01), S_p99_MCM=s.quantile(.99),
                  alpha_obs_max=ratio(s.max(), mean_inflow),
                  alpha_obs_active=ratio(s.quantile(.99)-s.quantile(.01), mean_inflow))
    # Whole-record endpoints may span gaps. Report the denominator and coverage;
    # compute a whole-span ratio only when every intervening day's flux is known.
    s_all = raw.storage.dropna()
    result.update(balance_start=None, balance_end=None, balance_span_days=0,
                  balance_paired_days=0, balance_delta_storage_MCM=np.nan,
                  balance_net_flow_MCM=np.nan, balance_whole_record_ratio=np.nan,
                  balance_whole_record_residual_MCM=np.nan)
    if len(s_all) >= 2:
        start, end = s_all.index[[0, -1]]
        segment = raw.loc[(raw.index > start) & (raw.index <= end) & paired_flow]
        delta = s_all.iloc[-1] - s_all.iloc[0]
        span = (end-start).days
        result.update(balance_start=str(start.date()), balance_end=str(end.date()), balance_span_days=span,
                      balance_paired_days=len(segment), balance_delta_storage_MCM=delta)
        if len(segment) == span:
            net = (segment.inflow - segment.outflow).sum()
            result.update(balance_whole_record_ratio=ratio(net, delta), balance_net_flow_MCM=net,
                          balance_whole_record_residual_MCM=net-delta)
    all_mask = change.notna() & paired_flow
    net = (raw.inflow[all_mask]-raw.outflow[all_mask]).sum()
    delta = change[all_mask].sum()
    result.update(balance_all_matched_transition_days=int(all_mask.sum()),
                  balance_all_matched_net_flow_MCM=net if all_mask.any() else np.nan,
                  balance_all_matched_delta_storage_MCM=delta if all_mask.any() else np.nan,
                  balance_all_matched_transition_ratio=ratio(net, delta),
                  balance_all_matched_residual_MCM=net-delta if all_mask.any() else np.nan)
    return result


def analyze_dam(path):
    dam = int(path.stem.split("_")[1])
    raw, qc = read_daily(path)
    f = raw.dropna(subset=["inflow", "outflow"])[["inflow", "outflow"]]
    counts = f.groupby(f.index.year).size()
    days = np.array([365 + calendar.isleap(int(y)) for y in counts.index])
    years = counts.index[counts == days]
    relaxed = counts.index[counts >= 360]
    qc.update(DAM_ID=dam, valid_paired_days=len(f), exact_years=len(years), ge360_years=len(relaxed))
    records = []
    for selected in (years, relaxed):
        record = None
        if len(selected) >= 5:
            mean_release = f.loc[f.index.year.isin(selected), "outflow"].sum() / len(selected)
            if mean_release > .1:
                record = dict(DAM_ID=dam, **flow_metrics(f, selected))
        records.append(record)
    if records[0] is not None:
        records[0].update(storage_metrics(raw, years, records[0]["mean_annual_inflow_MCM"]))
    return qc, *records


def attach_climate(dams):
    centers = pd.read_csv(CENTROIDS).set_index("gauge_id")
    assert centers.index.is_unique
    month_cols = [f"pre_mm_s{i:02}" for i in range(1, 13)]
    parts = []
    for region in ("camels", "hysets"):
        folder = CACHE / "caravan_attributes" / region
        ha = pd.read_csv(folder / f"attributes_hydroatlas_{region}.csv").set_index("gauge_id")
        other = pd.read_csv(folder / f"attributes_other_{region}.csv").set_index("gauge_id")
        assert ha.index.is_unique and other.index.is_unique and set(ha.index) == set(other.index)
        p = ha[month_cols].where(ha[month_cols] >= 0)
        total = p.sum(axis=1, min_count=12)
        attrs = pd.DataFrame(dict(phi_HA_nearest=ha.pet_mm_syr / ha.pre_mm_syr.where(ha.pre_mm_syr > 0),
                                  SI_P_nearest=p.sub(total/12, axis=0).abs().sum(axis=1, min_count=12)/total,
                                  for_pc_nearest=ha.for_pc_sse, catchment_source=region))
        parts.append(attrs)
    attrs = pd.concat(parts).sort_index()
    assert set(attrs.index) == set(centers.index)
    attrs = attrs.join(centers, validate="one_to_one")
    lat, lon = np.radians(attrs[["centroid_lat", "centroid_lon"]]).to_numpy().T
    rows = []
    for latitude, longitude in dams[["LAT", "LONG"]].itertuples(index=False):
        a, b = np.radians([latitude, longitude])
        h = np.sin((lat-a)/2)**2 + np.cos(a)*np.cos(lat)*np.sin((lon-b)/2)**2
        distances = 2 * 6371.0088 * np.arcsin(np.sqrt(np.clip(h, 0, 1)))
        j = int(np.argmin(distances))
        rows.append(dict(catchment_id=attrs.index[j], match_dist_km=distances[j], **attrs.iloc[j].to_dict()))
    result = pd.concat([dams.reset_index(drop=True), pd.DataFrame(rows)], axis=1)
    result["within_75_km"] = result.match_dist_km <= 75
    result["aridity_bin"] = pd.cut(result.phi_HA_nearest, [-np.inf,.60,.85,1.15,1.65,np.inf], labels=PHI, right=False)
    result["alpha_bin"] = pd.cut(result.alpha_obs_active, [0,.15,.30,.60,np.inf], labels=ALPHA, right=False)
    return result


def storage_swing(storage, normalized, eligible):
    # Calendar matrix contains NaN for each unavailable month. No gap filling.
    valid = np.isfinite(storage) & eligible
    count = int(valid.sum())
    complete = valid.all(axis=1)
    result = dict(n_valid_months=count, n_complete_years=int(complete.sum()), qualifies=count >= 60,
                  S_max_km3=np.nan, median_annual_swing_km3=np.nan, annual_swing_pct_of_max=np.nan,
                  p95_p05_norm_storage_pct=np.nan)
    if count >= 60:
        result["S_max_km3"] = storage[valid].max()
        norm = normalized[valid & np.isfinite(normalized)]
        if len(norm):
            result["p95_p05_norm_storage_pct"] = np.diff(np.quantile(norm, [.05, .95]))[0]
        if complete.any():
            swing = np.median(np.ptp(storage[complete], axis=1))
            result.update(median_annual_swing_km3=swing, annual_swing_pct_of_max=100*swing/result["S_max_km3"])
    return result


def analyze_grs(path):
    df = pd.read_csv(path).dropna(how="all")
    assert df.Month.notna().all()
    month = df.Month
    slash = month.str.contains("/", regex=False)
    if slash.any():
        month = month.copy()
        month.loc[slash] = pd.to_datetime(month[slash], format="%m/%d/%Y").dt.strftime("%Y-%m-%d")
    dates = np.asarray(month, dtype="datetime64[M]").astype(int)
    offset = dates - np.datetime64("1999-01", "M").astype(int)
    assert len(np.unique(offset)) == len(offset) and ((offset >= 0) & (offset < 240)).all(), path
    storage = np.full(240, np.nan)
    norm = np.full(240, np.nan)
    measured = np.zeros(240, dtype=bool)
    values = df["Storage(km3)"].to_numpy(dtype=float)
    valid = np.isfinite(values) & (values > 0)
    if "Impoundment" in df:
        valid &= df.Impoundment.eq("N").fillna(False).to_numpy(dtype=bool)
    storage[offset[valid]] = values[valid]
    norm[offset[valid]] = df["Normalized Storage (%)"].to_numpy(dtype=float)[valid]
    measured[offset] = df.Interpolation.eq("N").fillna(False).to_numpy(dtype=bool)
    result = dict(GRanD_ID=int(path.stem))
    result.update(storage_swing(storage.reshape(20, 12), norm.reshape(20, 12), True))
    direct = storage_swing(storage.reshape(20, 12), norm.reshape(20, 12), measured.reshape(20, 12))
    result.update({"noninterpolated_"+k: v for k, v in direct.items()})
    return result


def summarize_grs(frame, prefix):
    sub = frame.loc[frame[prefix+"qualifies"]]
    swings = sub[prefix+"median_annual_swing_km3"]
    return dict(qualifying_reservoirs=len(sub), complete_year_contributors=int(swings.count()),
                qualified_without_complete_year=int(swings.isna().sum()),
                complete_reservoir_years=int(sub[prefix+"n_complete_years"].sum()),
                valid_reservoir_months=int(sub[prefix+"n_valid_months"].sum()),
                sum_median_annual_swing_km3_per_year=swings.sum(min_count=1),
                annual_swing_pct_of_max=quartiles(sub[prefix+"annual_swing_pct_of_max"]),
                p95_p05_norm_storage_pct=quartiles(sub[prefix+"p95_p05_norm_storage_pct"]))


def association(x, y, method):
    m = np.isfinite(x) & np.isfinite(y)
    a, b = np.asarray(x)[m], np.asarray(y)[m]
    statistic, p = (np.nan, np.nan)
    if len(a) >= 3 and np.ptp(a) > 0 and np.ptp(b) > 0:
        statistic, p = (pearsonr if method == "pearson" else spearmanr)(a, b)
    return dict(n=int(m.sum()), coefficient=statistic, p_two_sided=p)


def regression(dams):
    xnames = ["log1p_alpha_obs_active", "phi_HA_nearest", "SI_P_nearest", "inflow_outflow_monthly_corr"]
    d = dams.loc[dams.within_75_km].assign(log1p_alpha_obs_active=lambda x: np.log1p(x.alpha_obs_active))
    d = d[["GMS_obs", *xnames]].dropna()
    def fit(table):
        x = sm.add_constant(table[xnames], has_constant="add")
        assert np.linalg.matrix_rank(x) == x.shape[1]
        model = sm.OLS(table.GMS_obs, x).fit(cov_type="HC3", use_t=True)
        bounds = model.conf_int()
        return dict(r_squared=model.rsquared, residual_df=model.df_resid, terms={
            k: dict(estimate=model.params[k], se_HC3=model.bse[k], ci95_low=bounds.loc[k, 0],
                    ci95_high=bounds.loc[k, 1], p_two_sided=model.pvalues[k]) for k in x.columns})
    return dict(n=len(d), sample="Dams within 75 km with all four predictors and outcome.",
                HC3_OLS=fit(d), marginal_Spearman={k: association(d[k], d.GMS_obs, "spearman") for k in xnames},
                multivariable_rank_OLS_HC3=fit(d.rank(method="average")),
                inference="Nominal two-sided tests. HC3 addresses heteroskedasticity. Spatial dependence, common gauges and multiple testing can affect inference.")


def validation_grid(dams):
    phase = pd.read_csv(PHASE)
    assert not phase.duplicated(["aridity_bin", "alpha", "u"]).any() and set(phase.aridity_bin) == set(PHI)
    phase["alpha_bin"] = pd.cut(phase.alpha, [0,.15,.30,.60,np.inf], right=False, labels=ALPHA)
    eligible = dams.loc[dams.within_75_km].dropna(subset=["aridity_bin", "alpha_bin"])
    rows = []
    utilizations = sorted(phase.u.unique())
    for arid in PHI:
        for alpha in ALPHA:
            d = eligible.loc[(eligible.aridity_bin == arid) & (eligible.alpha_bin == alpha)]
            row = dict(aridity_bin=arid, alpha_bin=alpha, n_dams=len(d))
            for z in ZONES:
                row["zone_" + z + "_count"] = int((d.zone == z).sum())
            for metric in ("GMS_obs", "E_temp_obs", "drought_blindness_obs", "alpha_obs_active", "utilization_obs"):
                row.update({metric+"_"+k: v for k, v in quartiles(d[metric]).items()})
            # Compare with every published demand scenario. At each dam select the
            # closest tabulated storage ratio in its bin (ties go to lower alpha).
            row["n_above_diagram_alpha_max"] = int((d.alpha_obs_active > phase.alpha.max()).sum())
            for u in utilizations:
                ref = phase.loc[(phase.u == u) & (phase.aridity_bin == arid) & (phase.alpha_bin == alpha)].sort_values("alpha")
                assert len(ref)
                col = f"cf_u{u:.2f}_"
                row[col+"tabulated_alphas"] = "|".join(map(str, ref.alpha))
                j = np.abs(d.alpha_obs_active.to_numpy()[:, None]-ref.alpha.to_numpy()).argmin(axis=1)
                for metric, obs in (("GMS", "GMS_obs"), ("E_temp", "E_temp_obs"), ("drought_blindness_rate", "drought_blindness_obs")):
                    pred = ref[metric+"_median"].to_numpy()[j]
                    row[col+metric+"_median"] = np.median(pred) if len(d) else np.nan
                    row[col+metric+"_median_paired_obs_minus_cf"] = np.median(d[obs]-pred) if len(d) else np.nan
                row[col+"zone_agreement_count"] = int(np.count_nonzero(d.zone.to_numpy() == ref.zone.str.split().str[1].to_numpy()[j]))
            rows.append(row)
    result = pd.DataFrame(rows)
    assert result.n_dams.sum() == len(eligible)
    assert (result[["zone_"+z+"_count" for z in ZONES]].sum(axis=1) == result.n_dams).all()
    comparison = {}
    for u in utilizations:
        col = f"cf_u{u:.2f}_"
        comparison[f"u={u}"] = dict(
            populated_cells=int((result.n_dams > 0).sum()),
            cell_median_GMS_spearman=association(result.GMS_obs_median, result[col+"GMS_median"], "spearman"),
            median_across_populated_cell_GMS_differences=(result.GMS_obs_median-result[col+"GMS_median"]).median(),
            dam_zone_agreement_fraction=result[col+"zone_agreement_count"].sum()/len(eligible))
    return result, comparison


def cohort_summary(d):
    out = dict(dams=len(d), dam_years=int(d.n_years.sum()), paired_days=int(d.paired_days.sum()),
               pooled_release_weighted_GMS=d.total_release_excess_MCM.sum()/d.total_outflow_MCM.sum(),
               zone_counts={z: int((d.zone == z).sum()) for z in ZONES})
    for col in ("GMS_obs", "F_daily_0_obs", "F_monthly_obs", "F_annual_obs", "E_temp_obs",
                "Rel_daily_0_obs", "utilization_obs", "drought_blindness_obs_30",
                "drought_blindness_obs_60", "drought_blindness_obs_90"):
        out[col] = quartiles(d[col])
    out["pooled_blind_dam_years"] = {
        str(k): dict(count=int(d[f"blind_years_{k}"].sum()), fraction=d[f"blind_years_{k}"].sum()/d.n_years.sum())
        for k in (30, 60, 90)}
    return out


def storage_summary(d):
    out = dict(dams_with_any_storage=int((d.storage_valid_days > 0).sum()),
               GMS_stor_drawdown=quartiles(d.GMS_stor_drawdown),
               storage_transition_days=int(d.storage_transition_days.sum()),
               whole_record_full_flow_span=int(d.balance_net_flow_MCM.count()),
               whole_record_finite_ratios=int(d.balance_whole_record_ratio.count()),
               whole_record_ratio=quartiles(d.balance_whole_record_ratio),
               all_matched_transition_ratio=quartiles(d.balance_all_matched_transition_ratio),
               whole_record_residual_MCM=quartiles(d.balance_whole_record_residual_MCM))
    for col in ("GMS_obs", "GMS_obs_storage_matched"):
        out[col+"_vs_drawdown"] = {kind: association(d[col], d.GMS_stor_drawdown, kind) for kind in ("pearson", "spearman")}
    return out


def acl_audit(paths):
    # Read native NTFS DACL metadata. Creation/writes elsewhere and renames are unnecessary.
    command = """
    $ErrorActionPreference = 'Stop'
    [Console]::OutputEncoding = [Text.UTF8Encoding]::new($false)
    $records = foreach ($f in @(%s)) {
        $acl = Get-Acl -LiteralPath $f
        [PSCustomObject]@{file=$f; inherited_aces=@($acl.Access | Where-Object IsInherited).Count;
          explicit_aces=@($acl.Access | Where-Object { -not $_.IsInherited }).Count;
          inheritance_protected=$acl.AreAccessRulesProtected}
    }
    ConvertTo-Json -InputObject @($records) -Compress
    """ % ",".join("'" + path.name.replace("'", "''") + "'" for path in paths)
    run = subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
                         cwd=OUT, capture_output=True, encoding="utf-8", check=True)
    records = json.loads(run.stdout)
    ok = all(r["inherited_aces"] > 0 and not r["inheritance_protected"] and not r["explicit_aces"] for r in records)
    return dict(all_files_inherit_folder_acl=ok, files=records)


def json_safe(value):
    if isinstance(value, dict):
        return {str(k): json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(v) for v in value]
    if isinstance(value, np.generic):
        return json_safe(value.item())
    if isinstance(value, float) and not np.isfinite(value):
        return None
    return value


def main():
    folder = RES / "attributes"
    attrs = pd.read_csv(folder/"reservoir_attributes.csv")
    inv = pd.read_csv(folder/"time_series_inventory.csv")
    units = pd.read_csv(folder/"time_series_variables.csv").set_index("Variable")["Unit Text"].to_dict()
    assert all(units[k].lower() == "cubic meters per second" for k in ("IN", "OUT"))
    assert units["STOR"].lower() == "million cubic meters"
    files = sorted((RES/"time_series_all").glob("ResOpsUS_*.csv"))
    assert len(files) == len(attrs) == 678 and attrs.DAM_ID.is_unique
    assert {int(p.stem.split("_")[1]) for p in files} == set(attrs.DAM_ID)
    # Inventory metadata is descriptive. Its IDs include one duplicate and one omission.
    for col, name in (("DATA_SOURCE","storage_source"), ("DATA_SOURCE.1","inflow_source"), ("DATA_SOURCE.2","outflow_source")):
        lookup = inv.groupby("DAM_ID")[col].agg(lambda x: "|".join(sorted(set(x.dropna().astype(str)))))
        attrs[name] = attrs.DAM_ID.map(lookup)
    results = []
    print("Reading daily series for 678 ResOpsUS dams...", flush=True)
    for n, path in enumerate(files, 1):
        results.append(analyze_dam(path))
        if n % 150 == 0:
            print(f"  {n} daily files checked", flush=True)
    qc = pd.DataFrame([r[0] for r in results])
    exact = pd.DataFrame([r[1] for r in results if r[1] is not None])
    relaxed = pd.DataFrame([r[2] for r in results if r[2] is not None])
    dams = exact.merge(attrs, on="DAM_ID", validate="one_to_one").sort_values("DAM_ID")
    dams = attach_climate(dams)
    dams["strict_10_years"] = dams.n_years >= 10
    core = ["GMS_obs", "F_daily_0_obs", "F_monthly_obs", "F_annual_obs", "E_temp_obs", "Rel_daily_0_obs",
            "annual_GMS_obs_median", "annual_GMS_obs_IQR", "drought_blindness_obs_30", "drought_blindness_obs_60",
            "drought_blindness_obs_90", "mean_annual_outflow_MCM", "mean_annual_inflow_MCM"]
    assert np.isfinite(dams[core]).all().all()
    for col in ("GMS_obs", "F_daily_0_obs", "F_annual_obs", "F_monthly_obs", "Rel_daily_0_obs"):
        assert dams[col].between(-1e-12, 1+1e-12).all()
    assert (dams.blind_years_90 <= dams.blind_years_60).all() and (dams.blind_years_60 <= dams.blind_years_30).all()
    grid, comparison = validation_grid(dams)
    regression_results = regression(dams)
    print(f"{len(dams)} primary dams, {grid.n_dams.sum()} in phase grid. Reading GRS...", flush=True)
    grs_files = sorted(GRS.glob("*.csv"), key=lambda p: int(p.stem))
    assert len(grs_files) == 7245
    grs_rows = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        for n, row in enumerate(pool.map(analyze_grs, grs_files), 1):
            grs_rows.append(row)
            if n % 1500 == 0:
                print(f"  {n} GRS files checked", flush=True)
    grs = pd.DataFrame(grs_rows)
    assert grs.GRanD_ID.is_unique
    assert (grs.noninterpolated_n_valid_months <= grs.n_valid_months).all()
    for prefix in ("", "noninterpolated_"):
        swings = grs[prefix+"annual_swing_pct_of_max"].dropna()
        assert swings.between(0, 100+1e-10).all()
    paths = [OUT / name for name in ("RESOPSUS_OBSERVED_DAM_METRICS.csv", "RESOPSUS_PHASE_VALIDATION_GRID.csv",
                                     "GRS_GLOBAL_7245_STORAGE_SWING.csv", "OBSERVED_RESERVOIRS_SUMMARY.json")]
    for df, path in zip((dams, grid, grs.loc[grs.qualifies]), paths):
        df.to_csv(path, index=False, encoding="utf-8")
        assert len(pd.read_csv(path)) == len(df)
    primary = cohort_summary(dams)
    global_product = summarize_grs(grs, "")
    global_direct = summarize_grs(grs, "noninterpolated_")
    summary = dict(
        runtime=dict(python=sys.version, platform=platform.platform(), numpy=np.__version__, pandas=pd.__version__,
                     scipy=scipy.__version__, statsmodels=statsmodels.__version__, execution="CPU only"),
        sources=dict(ResOpsUS="https://doi.org/10.5281/zenodo.6612040", GRS="https://doi.org/10.5281/zenodo.7855477",
                     Caravan="https://doi.org/10.5281/zenodo.7540792", resops_path=str(RES), grs_path=str(GRS),
                     phase_file=str(PHASE), phase_sha256=hashlib.sha256(PHASE.read_bytes()).hexdigest(),
                     centroid_sha256=hashlib.sha256(CENTROIDS.read_bytes()).hexdigest(), ResOpsUS_unit_text=units),
        methods={
            "QC": "Unique calendar dates, finite nonnegative paired flows. Identical repeated rows deduplicated; conflicting dates excluded. Exact = 365/366 valid days. Relaxed = >=360 valid days with observed partial sums; no scaling or filling. Each cohort requires mean observed annual outflow >0.1 MCM/year.",
            "operators": "Source-reported flows, including agency-derived or back-calculated inflows. GMS is same-day release excess relative to measured inflow. Upstream regulation, diversions, ungauged lateral flows, losses, evaporation, timing and measurement errors prevent unique causal attribution to local concrete storage. Total outflow includes spills and other releases; end use is unobserved.",
            "aggregation": "Day-to-month totals use calendar year-month. Monthly and daily coverage are release-volume weighted. F_annual is an equal-weight mean among years with positive release; annual GMS quartiles use the same positive-release years. Unequal weighting can affect E_temp. Blindness uses all admitted years as denominator. Quartiles use linear interpolation.",
            "storage": "Alpha uses available nonnegative storage in admitted years. Maximum is observed inventory; p99-p01 is operating range. Neither is a surveyed engineering capacity. Storage drawdown uses O(t) and the difference from the preceding calendar day's valid storage; t lies in an admitted year. Storage series may themselves be derived from elevation. Ratios are unclipped.",
            "mass_balance": "Whole-record diagnostic uses first/last valid storage, sums daily flux over (start,end], and requires paired flows on every intervening date. Undefined for absent coverage or zero endpoint change. All-matched transition diagnostics also span the full file, telescope separately across contiguous runs, and never bridge gaps. Small endpoint changes can make ratios unstable.",
            "climate": "Exact spherical Haversine, mean Earth radius 6371.0088 km. All 5103 CAMELS/HYSETS polygon centroids computed in North America Albers Equal Area Conic (ESRI:102008), transformed to WGS84. All candidates searched, ties by gauge_id. Basin-average climate of nearest catchment is a proxy for dam climate. Walsh-Lawler SI_P = sum(abs(P_m - sum(P_m)/12))/sum(P_m).",
            "phase_grid": "Observed grid is 5 x 4, left-closed, distance <=75 km, finite active alpha. Zones use max(GMS_obs,E_temp_obs) thresholds 0.10 and 0.30. Counterfactual columns are taken from the supplied modeled phase diagram at each published demand u and nearest tabulated alpha in the same bin; endpoint used above modeled range and counted. The observed denominators, utilization, demand seasonality and blindness thresholds differ from the simulated scenarios. Comparisons are descriptive.",
            "GRS": "Monthly 1999-2018, positive finite storage and non-impoundment where flagged. Unprefixed fields use the published satellite/bathymetry product including its interpolated months; noninterpolated_ fields additionally require Interpolation=N and independently apply the >=60 month threshold. Swings require 12 distinct qualifying months in a calendar year. A reservoir with no such year retains missing swing; each global sum explicitly counts its contributors. p95-p05 uses the published Normalized Storage (%) column, in percentage points. Sum of median annual ranges is a seasonal amplitude statistic, not throughput or a simultaneous global change."
        },
        QC=dict(files=len(files), inventory_rows=len(inv), inventory_duplicate_ids=inv.loc[inv.DAM_ID.duplicated(),"DAM_ID"].tolist(),
                inventory_missing_ids=sorted(set(attrs.DAM_ID)-set(inv.DAM_ID)), no_paired_flow_dams=int((qc.valid_paired_days==0).sum()),
                exact_lt5_dams=int((qc.exact_years<5).sum()), exact_outflow_threshold_excluded=int((qc.exact_years>=5).sum()-len(dams)),
                daily_QC_by_dam=qc.to_dict("records"), finite_core_metrics=core,
                full_zero_release_dam_years=int((dams.n_years-dams.annual_positive_outflow_years).sum())),
        primary=primary, exact_ge10=cohort_summary(dams.loc[dams.strict_10_years]),
        ge360_ge5=cohort_summary(relaxed), ge360_ge10=cohort_summary(relaxed.loc[relaxed.n_years>=10]),
        storage_crosscheck=storage_summary(dams), regression=regression_results,
        phase_validation=dict(within_75_km=int(dams.within_75_km.sum()), in_grid=int(grid.n_dams.sum()), n_centroids=5103,
                              grid_zone_counts={z: int(grid["zone_"+z+"_count"].sum()) for z in ZONES},
                              match_distance_km=quartiles(dams.match_dist_km), scenario_comparisons=comparison),
        GRS=dict(files_processed=len(grs_files), published_product=global_product, noninterpolated_only=global_direct,
                 published_swing_sum_on_noninterpolated_contributors_km3_per_year=
                 grs.loc[grs.noninterpolated_median_annual_swing_km3.notna(), "median_annual_swing_km3"].sum()))
    # Create the JSON directly before auditing its ACL. Reopen the same file to
    # serialize the audit; this preserves the file object and inherited DACL.
    paths[-1].touch()
    summary["acl_inheritance"] = acl_audit([Path(__file__), CENTROIDS, *paths])
    paths[-1].write_text(json.dumps(json_safe(summary), indent=2, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    saved = json.loads(paths[-1].read_text(encoding="utf-8"))
    assert saved["acl_inheritance"]["all_files_inherit_folder_acl"]
    print("\nCohort                  Dams  Dam-years  Median GMS  Median E_temp  Blind years (30d)")
    for key in ("primary", "exact_ge10", "ge360_ge5", "ge360_ge10"):
        c = saved[key]
        print(f"{key:21s} {c['dams']:6,d} {c['dam_years']:10,d} {c['GMS_obs']['median']:11.2%} {c['E_temp_obs']['median']:14.2%} {c['pooled_blind_dam_years']['30']['fraction']:17.2%}")
    for name, result in saved["GRS"].items():
        if isinstance(result, dict):
            print(f"GRS {name}: {result['complete_year_contributors']:,} contributors, {result['sum_median_annual_swing_km3_per_year']:,.2f} km3/yr")
    print("ACL inheritance verified for all benchmark files.")


if __name__ == "__main__":
    main()
