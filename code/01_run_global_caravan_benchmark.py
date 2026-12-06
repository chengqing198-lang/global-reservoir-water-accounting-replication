"""CPU-only Caravan benchmark. Run this file with the requested Python and -B."""
import os
import sys

sys.dont_write_bytecode = True
for variable in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[variable] = "1"

import argparse
import calendar
import json
import platform
import subprocess
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

OUT = Path(__file__).resolve().parent
CACHE = Path("E:/hydrology_open_cache")
FLOW = CACHE / "caravan_csv_4col"
ATTR = CACHE / "caravan_attributes"
RESOPS = OUT.parent / "02_observed_reservoirs_resopsus/OBSERVED_RESERVOIRS_SUMMARY.json"
MULTI = OUT.parents[1] / "paper1_hydrology_multiscale_benchmark_20261206/02_multiscale_empirical_benchmark/MULTISCALE_BENCHMARK_SUMMARY.json"
REGIONS = {"camels": "North America", "hysets": "North America", "camelsbr": "South America",
           "camelscl": "South America", "camelsgb": "Europe", "lamah": "Europe", "camelsaus": "Oceania"}
CONTINENTS = list(dict.fromkeys(REGIONS.values()))
ALPHA = np.array([0., .05, .15, .30, .50, 1.])
REGIMES = ["flat_u25", "flat_u50", "flat_u70", "seas_urb_u50", "seas_irr_u50"]
U = np.array([.25, .50, .70, .50, .50])
BINS = ["<0.60", "0.60-0.85", "0.85-1.15", "1.15-1.65", ">=1.65"]
FOREST_BINS = ["0-20", "20-50", "50-80", ">=80"]
DATES = pd.date_range("1981-01-01", "2020-12-31", freq="D")
YEARS = np.arange(1981, 2021)
MONTH_START = np.flatnonzero(DATES.day == 1)
YEAR_START = MONTH_START[::12]
MONTH_DAYS = np.diff(np.r_[MONTH_START, len(DATES)]).reshape(-1, 12)
YEAR_DAYS = MONTH_DAYS.sum(axis=1)
PET = [f"pet_mm_s{i:02}" for i in range(1, 13)]
PREC = [f"pre_mm_s{i:02}" for i in range(1, 13)]
MODELS = ["Y_fu_mm_yr", "Y_zhang_w1_mm_yr", "Y_zhang_w2_mm_yr", "Y_invest317_dynZ_mm_yr", "Y_invest317_Z10_mm_yr"]
STEM = "CARAVAN_GLOBAL_BASIN_METRICS"
PHASE = "CARAVAN_GLOBAL_PHASE_DIAGRAM.csv"
REG = "CARAVAN_FOREST_BUFFERING_REGRESSIONS.csv"
SUMMARY = "CARAVAN_GLOBAL_SUMMARY.json"


def suffix(alpha):
    return f"a{int(round(100*alpha)):03}"


def inventory():
    ha = ("pre_mm_syr pet_mm_syr aet_mm_syr for_pc_sse crp_pc_sse ire_pc_sse urb_pc_sse "
          "dor_pc_pva rev_mc_usu pop_ct_usu ele_mt_sav slp_dg_sav swc_pc_syr prm_pc_sse kar_pc_sse snw_pc_syr").split()
    families = {"hydroatlas": ha + PREC + PET, "caravan": "p_mean pet_mean aridity frac_snow seasonality".split(),
                "other": "gauge_name country gauge_lat gauge_lon area".split()}
    frames = []
    for region, continent in REGIONS.items():
        ids = sorted(p.name[:-7] for p in (FLOW / region).glob("*.csv.gz"))
        frame = pd.DataFrame({"gauge_id": ids, "region": region, "continent": continent})
        for family, cols in families.items():
            attrs = pd.read_csv(ATTR / region / f"attributes_{family}_{region}.csv", usecols=["gauge_id", *cols])
            frame = frame.merge(attrs, on="gauge_id", how="left", validate="one_to_one", indicator=True)
            assert frame.pop("_merge").eq("both").all()
        frames.append(frame)
    data = pd.concat(frames, ignore_index=True)
    assert len(data) == 2845 and data.gauge_id.is_unique
    data["phi_HA"] = data.pet_mm_syr / data.pre_mm_syr
    assert (data[["pre_mm_syr", "phi_HA", "area"]] > 0).all().all()
    assert np.isfinite(data.select_dtypes("number")).all().all()
    usa, north = (data[data.region == name] for name in ("camels", "hysets"))
    def codes(frame):
        return {s.split("_", 1)[1].upper().lstrip("0") for s in frame.gauge_id}
    shared = sorted(codes(usa) & codes(north))
    def grid(col):
        return np.abs(usa[col].to_numpy()[:, None] - north[col].to_numpy())
    area_diff = grid("area") / np.maximum(usa.area.to_numpy()[:, None], north.area.to_numpy())
    pairs = (grid("gauge_lat") < .008) & (grid("gauge_lon") < .008) & (area_diff < .05)
    assert not shared and not pairs.any(), "Cross-source duplicates in raw cache"
    data["area_km2"] = data.area
    data["log1p_area_km2"] = np.log1p(data.area)
    data["log1p_dor_pc_pva"] = np.log1p(data.dor_pc_pva)
    data["alpha_obs_dor"] = (data.dor_pc_pva / 100).clip(0, 5)
    data["dor_percent_catalog"] = data.dor_pc_pva / 10
    data["alpha_dor_catalog"] = (data.dor_percent_catalog / 100).clip(0, 5)
    monthly = data[PREC].to_numpy()
    data["SI_P"] = np.abs(monthly-monthly.mean(axis=1, keepdims=True)).sum(axis=1) / monthly.sum(axis=1)
    data["aridity_bin"] = pd.cut(data.phi_HA, [-np.inf, .60, .85, 1.15, 1.65, np.inf], labels=BINS, right=False)
    data["forest_bin"] = pd.cut(data.for_pc_sse, [0, 20, 50, 80, np.inf], labels=FOREST_BINS, right=False)
    return data, {"normalized_code_matches": len(shared), "coordinate_and_area_matches": int(pairs.sum()),
                  "criterion": "Both absolute coordinate differences <0.008 degrees, absolute area difference / larger area <0.05."}


def read_basin(row):
    path = FLOW / row["region"] / (row["gauge_id"] + ".csv.gz")
    f = pd.read_csv(path, usecols=["date", "streamflow", "total_precipitation_sum", "potential_evaporation_sum"],
                    parse_dates=["date"], date_format="%Y-%m-%d").set_index("date")
    assert isinstance(f.index, pd.DatetimeIndex) and f.index.notna().all() and f.index.is_unique, path
    f = f.reindex(DATES)
    q = f.streamflow.to_numpy(copy=True, dtype="float64")
    negative = int((q < 0).sum())
    valid = np.isfinite(q) & (q >= 0)
    q[~valid] = np.nan
    complete = np.add.reduceat(valid.astype(int), YEAR_START) == YEAR_DAYS
    yearly = np.add.reduceat(q, YEAR_START)
    n = int(complete.sum())
    qbar = float(yearly[complete].mean()) if n else None
    audit = dict(gauge_id=row["gauge_id"], region=row["region"], n_complete_years=n, Q_bar_yr=qbar,
                 negative_q_days=negative, valid_q_days=int(valid.sum()))
    if n < 8 or qbar <= .5:
        audit["reason"] = "fewer_than_8_complete_years" if n < 8 else "Q_bar_yr_at_or_below_0.5"
        return audit, None
    p = f.total_precipitation_sum.to_numpy()
    mask = np.repeat(complete, YEAR_DAYS)
    assert np.isfinite(p[mask]).all(), f"Missing precipitation on complete-Q days: {path}"
    row.update(audit, complete_years=",".join(map(str, YEARS[complete])), scored_days=int(mask.sum()),
               N_rain_days=float((p[mask] >= 1).sum()/n),
               n_recent_complete_years=int(complete[20:].sum()),
               observed_segments=int(np.sum(valid & ~np.r_[False, valid[:-1]])))
    return audit, (row, q, complete, yearly)


def water_yields(row):
    p, phi = row["pre_mm_syr"], row["phi_HA"]
    covers = np.array([row[k] for k in ("for_pc_sse", "crp_pc_sse", "urb_pc_sse")]) / 100
    assert (covers >= 0).all()
    fractions = np.r_[covers, max(0., 1-covers.sum())]
    fractions /= fractions.sum()
    kc = fractions @ [1., .75, .30, .65]
    awc = np.clip(3 * row["swc_pc_syr"], 50, 350)
    z = np.clip(.2 * row["N_rain_days"], 1, 30)
    row.update(Kc=kc, AWC_mm=awc, Z_dyn=z)
    def fu(x, w):
        # Stable evaluation of (1+x**w)**(1/w)-x, including the dry tail.
        return p * x * np.expm1(np.logaddexp(0., -w*np.log(x)) / w)
    row[MODELS[0]] = fu(phi, 2.6)
    for idx, w in [(1, 1.), (2, 2.)]:
        row[MODELS[idx]] = p / (1 + phi + w*phi**2)
    for name, z_value, field in [(MODELS[3], z, "omega_dyn"), (MODELS[4], 10., "omega_Z10")]:
        row[field] = min(1.25 + z_value*awc/p, 20.)
        row[name] = max(0., fu(kc*phi, row[field]))


def demand_calendar(row, qbar, recent):
    pet = np.array([row[c] for c in PET])
    assert (pet >= 0).all() and pet.mean() > 0
    ratio = pet / pet.mean()
    weights = np.vstack([np.ones((3, 12)), .65 + .35*ratio, np.clip(ratio, .05, 5.)**1.5])
    uses = U
    if recent:
        weights, uses = weights[[1]], U[[1]]
    target = qbar * uses
    days = MONTH_DAYS[[0, 3]]  # 1981 (common) and 1984 (leap)
    rates = target[None, :, None] * weights / (days @ weights.T)[:, :, None]
    # Use the last day's rounding remainder, with a correctly rounded annual sum.
    from math import fsum
    last = np.empty((2, len(uses)))
    for leap, counts in enumerate(days):
        for k, annual in enumerate(target):
            daily = np.repeat(rates[leap, k], counts)
            last[leap, k] = daily[-1] + fsum([annual, *(-daily)])
            daily[-1] = last[leap, k]
            assert fsum(daily) == annual
    return rates, last


def run_window(items, recent=False):
    """Simulate every observed day, scoring identical complete years across scenarios."""
    start = 20 if recent else 0
    names = ["recent_flat_u50"] if recent else REGIMES
    uses = U[[1]] if recent else U
    basin_count = len(items)
    q = np.ascontiguousarray(np.stack([x[1] for x in items], axis=1))
    complete = np.stack([x[2] for x in items], axis=1)
    annual_q = np.stack([x[3] for x in items], axis=1)
    n = complete[start:].sum(axis=0)
    qbar = np.nansum(annual_q[start:], axis=0) / n
    targets = qbar[:, None] * uses
    if recent:
        group = np.array([0, 0])
        capacities = qbar[:, None] * np.array([0., .30])
        zero = [0]
    else:
        group = np.r_[np.repeat(np.arange(5), 6), 1, 3, 1, 3]
        cap_frac = np.tile(np.tile(ALPHA, 5), (basin_count, 1))
        dor = np.array([x[0]["alpha_obs_dor"] for x in items])
        catalog = np.array([x[0]["alpha_dor_catalog"] for x in items])
        capacities = qbar[:, None] * np.column_stack([cap_frac, dor, dor, catalog, catalog])
        zero = [0, 6, 12, 18, 24]
    cals = [demand_calendar(x[0], mean, recent) for x, mean in zip(items, qbar)]
    rates = np.stack([c[0] for c in cals], axis=1)
    last = np.stack([c[1] for c in cals], axis=1)
    # Each finite run starts half full. Missing-day arithmetic is discarded and
    # the next day's opening state is reset. Missing flows never enter a score.
    opening = capacities * .5
    stock = opening.copy()
    residual = np.zeros_like(stock)
    delivered = np.zeros_like(stock)
    monthly = np.zeros_like(targets)
    short = np.zeros_like(targets, dtype=int)
    blind = np.zeros_like(short)
    annual = np.zeros_like(targets)
    for y in range(start, len(YEARS)):
        keep = complete[y, :, None]
        leap = int(calendar.isleap(YEARS[y]))
        annual += np.where(keep, np.minimum(annual_q[y, :, None], targets), 0.)
        year_del = np.zeros_like(delivered)
        year_short = np.zeros_like(short)
        for m, length in enumerate(MONTH_DAYS[y]):
            offset = MONTH_START[12*y + m]
            qm = q[offset:offset+length]
            rate = rates[leap, :, :, m]
            dm = rate * length
            if m == 11:
                dm = dm + (last[leap] - rate)
            monthly += np.where(keep, np.minimum(qm.sum(axis=0)[:, None], dm), 0.)
            # Counts on incomplete years are discarded; NaN comparisons are false.
            # 1e-12 mm tolerance prevents IEEE-754 representation error on exact ties (e.g. 0.03 mm/day).
            year_short += (qm[:, :, None] < rate - 1e-12).sum(axis=0)
            if m == 11:
                year_short += (qm[-1, :, None] < last[leap] - 1e-12).astype(int) - (qm[-1, :, None] < rate - 1e-12)
            demand = np.ascontiguousarray(rate[:, group])
            for day, flow in enumerate(qm):
                if m == 11 and day == length-1:
                    demand = np.ascontiguousarray(last[leap][:, group])
                available = stock + flow[:, None]
                delivery = np.minimum(available, demand)
                remaining = available - delivery
                end = np.minimum(remaining, capacities)
                spill = np.maximum(0., remaining - capacities)
                np.fmax(residual, np.abs(remaining - spill - end), out=residual)
                year_del += delivery
                stock = np.where(np.isfinite(flow[:, None]), end, opening)
        delivered += np.where(keep, year_del, 0.)
        short += np.where(keep, year_short, 0)
        blind += keep & (annual_q[y, :, None] + 1e-12 >= targets) & (year_short >= 30)
    days = np.sum(complete[start:] * YEAR_DAYS[start:, None], axis=0)
    assert np.isfinite(delivered).all() and np.max(residual) < 1e-10
    annual_delivery = delivered / n[:, None]
    green = annual_delivery[:, zero]
    assert (green > 0).all()
    gms = (annual_delivery - green[:, group]) / annual_delivery
    full = annual_delivery / targets[:, group]
    assert (full <= 1+1e-10).all() and (gms >= -1e-10).all()
    if not recent:
        assert (np.diff(annual_delivery[:, :30].reshape(basin_count, 5, 6), axis=2) >= -1e-10).all()
    f_ann = annual / (targets * n[:, None])
    f_mon = monthly / (targets * n[:, None])
    assert (f_ann >= f_mon-1e-10).all() and (f_mon >= full[:, zero]-1e-10).all()
    for b, (row, *_) in enumerate(items):
        if recent:
            row["recent_Q_bar_yr"] = qbar[b]
        row["max_abs_mass_residual_mm"] = max(row.get("max_abs_mass_residual_mm", 0.), residual[b].max())
        for k, name in enumerate(names):
            for field, value in {"D_yr": targets[b, k], "F_annual": f_ann[b, k], "F_monthly": f_mon[b, k],
                                 "F_daily_0": full[b, zero[k]], "Rel_daily_0": 1-short[b, k]/days[b],
                                 "E_temp": f_ann[b, k]-full[b, zero[k]], "drought_blindness": blind[b, k]/n[b],
                                 "Y_green": green[b, k], "OF_Fu": row[MODELS[0]]/green[b, k],
                                 "OF_InVEST317": row[MODELS[3]]/green[b, k]}.items():
                row[f"{name}_{field}"] = value
        for j, k in enumerate(group):
            if not recent and j >= 30:
                tag = "obs_dor" if j < 32 else "dor_catalog"
            else:
                tag = suffix(([0., .30] if recent else ALPHA)[j % 6])
            for field, value in [("GMS", gms[b, j]), ("Y_deliv", annual_delivery[b, j]), ("F_daily", full[b, j])]:
                row[f"{names[k]}_{field}_{tag}"] = value


def analyze_batch(records):
    audits, retained = [], []
    for row in records:
        audit, basin = read_basin(row)
        audits.append(audit)
        if basin is not None:
            water_yields(row)
            retained.append(basin)
    if retained:
        run_window(retained)
        recent = [x for x in retained if x[0]["n_recent_complete_years"] >= 10]
        if recent:
            run_window(recent, True)
    return audits, [x[0] for x in retained]


def scopes(data):
    return [("GLOBAL", data)] + [(c, data.loc[data.continent == c]) for c in CONTINENTS]


def zone(gms, error):
    if pd.isna(gms) or pd.isna(error):
        return None
    return ["I", "II", "III"][int(max(gms, error) >= .10) + int(max(gms, error) >= .30)]


def phase_table(data):
    result = []
    for scope, frame in scopes(data):
        for name in REGIMES:
            fields = ["E_temp", "drought_blindness", "OF_InVEST317", "OF_Fu", "F_daily_0", "Rel_daily_0"]
            metrics = fields + ["GMS_" + suffix(a) for a in ALPHA]
            for abin in BINS:
                part = frame.loc[frame.aridity_bin == abin, [name+"_"+m for m in metrics]]
                values = (np.quantile(part, [.05, .25, .50, .75, .95], axis=0).T if len(part)
                          else np.full((len(metrics), 5), np.nan))
                stats = {}
                for metric, (p05, p25, median, p75, p95) in zip(metrics, values):
                    stats[metric] = dict(median=median, p25=p25, p75=p75, IQR=p75-p25, p05=p05, p95=p95)
                for a in ALPHA:
                    row = dict(scope=scope, regime=name, aridity_bin=abin, alpha=a, N=len(part))
                    for label in [*fields, "GMS"]:
                        key = "GMS_"+suffix(a) if label == "GMS" else label
                        row.update({f"{label}_{s}": v for s, v in stats[key].items()})
                    row["zone"] = zone(row["GMS_median"], row["E_temp_median"])
                    result.append(row)
    return pd.DataFrame(result)


def regression_table(data):
    from statsmodels.regression.linear_model import OLS
    core = ["phi_HA", "SI_P", "for_pc_sse"]
    controls = core + ["frac_snow", "log1p_area_km2", "slp_dg_sav", "swc_pc_syr", "prm_pc_sse", "log1p_dor_pc_pva"]
    designs = [("A", "GLOBAL", data, core, False), ("B", "GLOBAL", data, controls, True)]
    for scope, frame in scopes(data)[1:]:
        designs.extend([("C_A", scope, frame, core, False), ("C_B", scope, frame, controls, False)])
    for abin in BINS:
        designs.append(("D", abin, data.loc[data.aridity_bin == abin],
                        ["for_pc_sse", "SI_P", "frac_snow", "slp_dg_sav"], True))
    rows = []
    for spec, scope, frame, predictors, fe in designs:
        x = frame[predictors]
        sd = x.std(ddof=0)
        constant = sd.index[sd == 0].tolist()
        x = (x.drop(columns=constant)-x.mean().drop(constant)) / sd.drop(constant)
        reference = None
        if fe:
            levels = sorted(frame.continent.unique())
            reference = levels[0]
            for level in levels[1:]:
                x[f"continent[{level}]"] = (frame.continent == level).astype(float)
        x.insert(0, "intercept", 1.)
        assert np.linalg.matrix_rank(x) == x.shape[1] and len(x) > x.shape[1]
        blocks = np.floor(frame[["gauge_lat", "gauge_lon"]].to_numpy()/2).astype(int)
        _, groups = np.unique(blocks, axis=0, return_inverse=True)
        clusters = int(groups.max()+1)
        assert clusters >= 2
        for name in (REGIMES[1], *REGIMES[3:]):
            for measure, a in [("E_temp", None)] + [("GMS", v) for v in ALPHA[1:]]:
                field = f"{name}_{measure}" + ("_"+suffix(a) if a is not None else "")
                fit = OLS(100*frame[field], x, missing="raise").fit()
                spatial = fit.get_robustcov_results(cov_type="cluster", groups=groups, use_t=True,
                                                    use_correction=True, df_correction=True)
                singleton = fit.get_influence().hat_matrix_diag >= 1-1e-12
                leverage_one = bool(singleton.any())
                hc_fit, hc_terms = fit, list(x.columns)
                unsupported = set()
                if leverage_one:
                    # The sole regulated Oceania basin saturates its DOR control.
                    # Removing that row leaves the other slopes and residual df
                    # unchanged. Centered intercept and DOR depend on that row.
                    reduced = x.loc[~singleton]
                    redundant = [c for c in reduced if c != "intercept" and reduced[c].nunique() == 1]
                    hc_terms = reduced.columns.drop(redundant).tolist()
                    hc_fit = OLS(100*frame.loc[~singleton, field], reduced[hc_terms]).fit()
                    assert hc_fit.df_resid == fit.df_resid
                    depends = np.abs(fit.model.pinv_wexog[:, singleton]).max(axis=1) > 1e-10
                    unsupported = set(x.columns[depends]) | set(redundant)
                    common = [c for c in hc_terms if c not in unsupported]
                    np.testing.assert_allclose(hc_fit.params[common], fit.params[common], rtol=1e-10, atol=1e-10)
                hc = hc_fit.get_robustcov_results(cov_type="HC3", use_t=True)
                hc_ci, spatial_ci = hc.conf_int(), spatial.conf_int()
                for i, term in enumerate(x.columns):
                    row = dict(spec=spec, scope=scope, regime=name, outcome=measure, alpha=a, term=term,
                               estimate_pp=fit.params.iloc[i], predictor_SD=sd.get(term, None), N=len(frame),
                               N_clusters=clusters, R2=fit.rsquared, FE_reference=reference,
                               dropped_constant_terms=",".join(constant), HC3_unit_leverage=leverage_one,
                               singleton_dependent_term=term in unsupported, HC3_N=int(hc_fit.nobs))
                    for method, robust, ci in [("HC3", hc, hc_ci), ("cluster", spatial, spatial_ci)]:
                        if method == "HC3" and term in unsupported:
                            values = [None]*4
                        else:
                            pos = hc_terms.index(term) if method == "HC3" else i
                            values = [robust.bse[pos], *ci[pos], robust.pvalues[pos]]
                        row.update({method+"_"+k: v for k, v in zip(["SE", "CI95_low", "CI95_high", "p"], values)})
                    rows.append(row)
    return pd.DataFrame(rows)


def validations(data):
    from scipy.stats import pearsonr, spearmanr
    result = {}
    for scope, frame in scopes(data):
        q = frame.Q_bar_yr.to_numpy()
        models = {}
        for model in MODELS:
            y = frame[model].to_numpy()
            r = pearsonr(y, q).statistic
            models[model] = dict(Pearson_r=r, Pearson_r_squared=r*r,
                                 predictive_R2=1-np.sum((q-y)**2)/np.sum((q-q.mean())**2),
                                 RMSE_mm_yr=np.sqrt(np.mean((q-y)**2)))
        result[scope] = dict(N=len(frame), Spearman_rho_Q_over_P_vs_phi=spearmanr(q/frame.pre_mm_syr, frame.phi_HA).statistic,
                             models=models)
    return result


def paired(full, other):
    from scipy.stats import spearmanr
    return dict(N=len(other), baseline_median=float(full.median()), comparison_median=float(other.median()),
                median_paired_difference=float((other-full).median()),
                paired_difference_p25=float((other-full).quantile(.25)), paired_difference_p75=float((other-full).quantile(.75)),
                paired_Spearman=(float(spearmanr(full, other).statistic) if full.nunique()>1 and other.nunique()>1 else None))


def comparisons(data):
    summaries, seasonal, observed_dor, sensitivity = {}, {}, {}, {}
    for scope, frame in scopes(data):
        metrics = ["F_annual", "F_monthly", "F_daily_0", "Rel_daily_0", "E_temp", "drought_blindness",
                   "OF_Fu", "OF_InVEST317", "GMS_a030"]
        summaries[scope] = dict(N=len(frame), basin_years=int(frame.n_complete_years.sum()),
                                Q_bar_yr_median=float(frame.Q_bar_yr.median()),
                                regime_medians={name: {m: frame[f"{name}_{m}"].median() for m in metrics} for name in REGIMES})
        seasonal[scope] = {name: {m: paired(frame["flat_u50_"+m], frame[name+"_"+m]) for m in
                           ["E_temp", "drought_blindness", "Rel_daily_0", *["GMS_"+suffix(a) for a in ALPHA]]}
                           for name in REGIMES[3:]}
        observed_dor[scope] = {}
        for label, col, alpha_col, tag in [
                ("requested_raw_index", "dor_pc_pva", "alpha_obs_dor", "obs_dor"),
                ("catalog_percent", "dor_percent_catalog", "alpha_dor_catalog", "dor_catalog")]:
            by_threshold = {}
            for threshold in [0, 5, 20]:
                part = frame.loc[frame[col] >= threshold]
                by_threshold[f"at_least_{threshold}"] = dict(N=len(part), alpha_median=part[alpha_col].median(),
                    regime_medians={name: {m: part[f"{name}_{m}_{tag}"].median() for m in ["GMS", "F_daily", "Y_deliv"]}
                                    for name in [REGIMES[1], REGIMES[3]]})
            observed_dor[scope][label] = by_threshold
        subset = frame[frame.n_recent_complete_years >= 10]
        sensitivity[scope] = {m: paired(subset["flat_u50_"+m], subset["recent_flat_u50_"+m]) for m in
                              ["F_annual", "F_monthly", "E_temp", "F_daily_0", "Rel_daily_0", "drought_blindness",
                               "GMS_a000", "GMS_a030", "F_daily_a030", "Y_deliv_a000", "Y_deliv_a030"]}
    return summaries, seasonal, observed_dor, sensitivity


def nonlinear(data):
    rows = []
    for abin in BINS:
        for forest in FOREST_BINS:
            part = data[(data.aridity_bin == abin) & (data.forest_bin == forest)]
            for name in [REGIMES[1], *REGIMES[3:]]:
                for a in ALPHA:
                    rows.append(dict(aridity_bin=abin, forest_cover_pct=forest, regime=name, alpha=a, N=len(part),
                                     E_temp_median=part[f"{name}_E_temp"].median(),
                                     GMS_median=part[f"{name}_GMS_{suffix(a)}"].median()))
    return rows


def references(phase):
    source = json.loads(MULTI.read_text(encoding="utf-8-sig"))
    place = source["hangzhou"]["placement"]
    replays = []
    for run in place["same_utilization_replay"]:
        name = f"flat_u{int(100*run['u'])}"
        cells = phase[(phase.scope == "GLOBAL") & (phase.regime == name) & (phase.aridity_bin == place["aridity_bin"])]
        a = run["alpha"]
        bounds = [cells[cells.alpha <= a].iloc[-1], cells[cells.alpha >= a].iloc[0]]
        replays.append(dict(u=run["u"], capacity_basis=run["capacity_basis"], alpha=a, GMS=run["GMS"],
                            E_temp=run["E_temp"], zone=run["zone"],
                            Caravan_global_brackets=[r[["alpha", "N", "GMS_median", "E_temp_median", "zone"]].to_dict() for r in bounds]))
    res = json.loads(RESOPS.read_text(encoding="utf-8-sig"))
    return dict(Hangzhou_S01=dict(continent="Asia", period="2015-2025", phi=place["phi"], aridity_bin=place["aridity_bin"],
                                  basis=source["hangzhou"]["evidence"], placements=replays),
                ResOpsUS=dict(source=res["sources"]["ResOpsUS"], primary=res["primary"],
                              interpretation="Observed inflow/outflow comparison, with source-specific periods and denominators."))


def acl_check(files):
    # UTF-8 stdout avoids code-page loss in the user's Chinese path. No file redirection.
    names = ",".join("'"+p.name.replace("'", "''")+"'" for p in files)
    command = ("[Console]::OutputEncoding=[Text.UTF8Encoding]::new($false); $ErrorActionPreference='Stop'; "
               "$r=foreach($n in @("+names+")) { $a=Get-Acl -LiteralPath $n; "
               "[pscustomobject]@{file=$n;protected=$a.AreAccessRulesProtected;"
               "inherited_aces=@($a.Access|Where-Object IsInherited).Count;"
               "explicit_aces=@($a.Access|Where-Object { !$_.IsInherited }).Count} }; "
               "ConvertTo-Json -InputObject @($r) -Compress")
    evidence = json.loads(subprocess.check_output(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", command],
                                                 encoding="utf-8-sig", cwd=OUT))
    passed = all(not r["protected"] and r["inherited_aces"] > 0 for r in evidence)
    assert passed and len(evidence) == len(files), evidence
    return dict(all_files_inherit_folder_acl=passed, files=evidence)


def json_ready(value):
    if isinstance(value, dict):
        return {str(k): json_ready(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_ready(v) for v in value]
    if isinstance(value, np.generic):
        value = value.item()
    return None if isinstance(value, float) and not np.isfinite(value) else value


def verify_exports(data, phase, regressions):
    # Round-trip both wide tables in their entirety, including noneligible recent windows.
    fields = ["complete_years", "aridity_bin", "forest_bin"]
    par = pd.read_parquet(OUT / (STEM+".parquet"))
    csv = pd.read_csv(OUT / (STEM+".csv.gz"), float_precision="round_trip", dtype={c: str for c in fields})
    pd.testing.assert_frame_equal(data, par, check_exact=True)
    pd.testing.assert_frame_equal(data, csv, check_dtype=False, check_exact=True)
    assert len(phase) == 750 and not phase.duplicated(["scope", "regime", "alpha", "aridity_bin"]).any()
    assert phase[(phase.scope == "GLOBAL") & (phase.alpha == 0) & (phase.regime == "flat_u50")].N.sum() == len(data)
    assert len(pd.read_csv(OUT/PHASE)) == len(phase) and len(pd.read_csv(OUT/REG)) == len(regressions)
    fits = ["spec", "scope", "regime", "outcome", "alpha"]
    assert len(regressions[fits].drop_duplicates()) == 270
    forest = regressions.loc[regressions.term == "for_pc_sse"]
    assert len(forest) == 270
    assert np.isfinite(forest[["estimate_pp","HC3_SE","HC3_CI95_low","HC3_CI95_high","HC3_p",
                               "cluster_SE","cluster_CI95_low","cluster_CI95_high","cluster_p"]]).all().all()
    required = data.select_dtypes("number").columns
    core = [c for c in required if not c.startswith("recent_")]
    assert np.isfinite(data[core]).all().all()
    recent = [c for c in required if c.startswith("recent_")]
    eligible = data.n_recent_complete_years >= 10
    assert np.isfinite(data.loc[eligible, recent]).all().all() and data.loc[~eligible, recent].isna().all().all()


def main():
    import scipy
    import statsmodels
    import pyarrow
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers", type=int, default=min(6, os.cpu_count() or 1))
    parser.add_argument("--batch-size", type=int, default=96)
    args = parser.parse_args()
    assert args.workers > 0 and args.batch_size > 0
    start = time.perf_counter()
    meta, duplicates = inventory()
    batches = [meta.iloc[i:i+args.batch_size].to_dict("records") for i in range(0, len(meta), args.batch_size)]
    audits, rows = [], []
    with ProcessPoolExecutor(max_workers=args.workers) as pool:
        for batch_audits, admitted in pool.map(analyze_batch, batches):
            audits.extend(batch_audits)
            rows.extend(admitted)
            print(f"Read {len(audits):4d}/2845, admitted {len(rows):4d}", flush=True)
    data = pd.DataFrame(rows).sort_values("gauge_id", ignore_index=True)
    audit = pd.DataFrame(audits)
    assert len(audit) == 2845 and data.gauge_id.is_unique
    phase = phase_table(data)
    regressions = regression_table(data)
    data.to_parquet(OUT/(STEM+".parquet"), index=False)
    data.to_csv(OUT/(STEM+".csv.gz"), index=False, compression={"method":"gzip", "compresslevel":1, "mtime":0})
    phase.to_csv(OUT/PHASE, index=False)
    regressions.to_csv(OUT/REG, index=False)
    verify_exports(data, phase, regressions)
    headline, seasonal, observed, recent = comparisons(data)
    forest = regressions[(regressions.term == "for_pc_sse") & (regressions.regime == "flat_u50") &
                         ((regressions.alpha == .3) | (regressions.outcome == "E_temp"))]
    summary = dict(runtime=dict(python=sys.version, platform=platform.platform(), numpy=np.__version__, pandas=pd.__version__,
                                scipy=scipy.__version__, statsmodels=statsmodels.__version__, pyarrow=pyarrow.__version__,
                                execution="CPU ProcessPoolExecutor", workers=args.workers, batch_size=args.batch_size),
                   sources=dict(Caravan="https://doi.org/10.5281/zenodo.7540792", flow=str(FLOW), attributes=str(ATTR),
                                reservoir_comparator=str(RESOPS), Hangzhou_comparator=str(MULTI),
                                HydroATLAS_DOR_units="https://data.hydrosheds.org/file/technical-documentation/BasinATLAS_Catalog_v10.pdf#page=8",
                                InVEST_guide="https://storage.googleapis.com/releases.naturalcapitalproject.org/invest/3.17.0/userguide/en/annual_water_yield.html"),
                   methods=dict(cohort="1981-2020 inclusive. Unique calendar dates, finite nonnegative Q, >=8 exact years and mean annual sum >0.5 mm. No infilling. Equal basin weights in summaries. Gauge-code and coordinate checks target duplicate stations; nested basins may remain.",
                        forcing="Daily Q in mm/day is gauged runoff. Daily precipitation is ERA5-Land reanalysis. HydroATLAS climate normals are static covariates, not synchronous basin precipitation observations.",
                        static="Fu omega 2.6; rational Zhang Y=P/(1+phi+w*phi^2). Basin-scale InVEST-equation adaptations use the requested omega cap 20, normalized cover mixture, SWC-based AWC and rain-day or fixed Z. The 3.17 guide describes pixel-specific branches and a cap of 5.",
                        calendar="Daily seasonal weights depend on local monthly PET. Normalize by actual calendar-day weights; December 31 absorbs roundoff. Annual demand sums checked with math.fsum. All observed days simulated, complete years scored; half-full opening and reset after missing Q. DOR is a capacity proxy; delivery at each setting is a scenario.",
                        DOR="Requested alpha_obs_dor=clip(raw/100,0,5) uses raw-index thresholds 5 and 20. Catalog DOR is percent x10, so physically scaled alpha_dor_catalog=clip(raw/1000,0,5) and thresholds 5% and 20% correspond to raw 50 and 200. Both flat and urban series are supplied. Spec B uses the requested log1p(raw index).",
                        metrics="F = sum of demand met / sum demand at annual, month or daily resolution. Monthly demand is the sum of daily demand in each calendar month. Reliability = fraction of days fully served. Blindness = surplus years with >=30 zero-storage shortage days / all complete years. Y_green and Y_deliv are annualized deliveries in mm/year. GMS is the storage increment divided by scenario delivery. OFs divide static predictions by green delivery.",
                        phase="Equal-basin linear quantiles. IQR=p75-p25. Zone uses max(median GMS,median E_temp), cut points 0.10 and 0.30, equality enters higher zone. Empty cells have N=0 and undefined statistics.",
                        regression="Outcomes in percentage points. Continuous terms centered and divided by population SD in each estimation sample. Intercept and unscaled treatment-coded continent effects. HC3 t intervals and finite-sample-corrected cluster t intervals (G-1 df); groups are floor(latitude/2),floor(longitude/2). Nominal two-sided inference. Oceania has constant snow and permafrost and a single positive DOR. HC3 uses the equivalent nonsaturated design for identifiable slopes, retaining their original scaling and residual df. HC3 is undefined for the singleton-dependent DOR coefficient and centered intercept; cluster inference for these two terms lacks independent support. Associations can share cross-block dependence and residual confounding.",
                        recent="For eligible basins rerun 2001-2020 independently, including new opening storage and recent mean annual runoff for both capacity and demand. Paired differences are recent minus full record on the same basins.",
                        scope="Four-continent Caravan cohort. Asia enters only via the separate 2015-2025 Hangzhou S01 modeled case. Sample summaries describe the cached basins."),
                   QC=dict(raw=len(audit), admitted=len(data), duplicate_checks=duplicates,
                           raw_by_region=audit.region.value_counts().to_dict(), admitted_by_region=data.region.value_counts().to_dict(),
                           exclusion_counts=audit.reason.value_counts().to_dict(), excluded=[a for a in audits if "reason" in a],
                           negative_q_days_raw=int(audit.negative_q_days.sum()), total_complete_basin_years=int(data.n_complete_years.sum()),
                           scored_basin_days=int(data.scored_days.sum()), recent_eligible=int((data.n_recent_complete_years>=10).sum()),
                           max_abs_mass_residual_mm=data.max_abs_mass_residual_mm.max(), all_raw_positive_finite_phi=True),
                   headline=headline, static_validation=validations(data), seasonal_minus_flat=seasonal, observed_DOR=observed,
                   recent_vs_full=recent, forest_highlights=forest.to_dict("records"), spec_E=nonlinear(data),
                   comparators=references(phase), verification=dict(basin_rows=len(data), columns=len(data.columns), phase_rows=len(phase),
                   regression_rows=len(regressions), fitted_models=270, forest_slopes_with_both_covariances=270,
                   spec_E_cells=360, finite_core=True, both_basin_exports_exact_roundtrip=True))
    out = OUT/SUMMARY
    def save():
        out.write_text(json.dumps(json_ready(summary), ensure_ascii=False, allow_nan=False, indent=2)+"\n", encoding="utf-8")
    save()
    files = [Path(__file__).resolve(), OUT/(STEM+".parquet"), OUT/(STEM+".csv.gz"), OUT/PHASE, OUT/REG, out]
    summary["acl_inheritance"] = acl_check(files)
    summary["runtime"]["seconds_through_acl_check"] = round(time.perf_counter()-start, 3)
    save()
    assert json.loads(out.read_text(encoding="utf-8"))["acl_inheritance"] == acl_check(files)
    print("\nFlat u=0.50, alpha=0.30, equal-basin medians\n")
    print(pd.DataFrame([dict(scope=s, N=v["N"], Q_mm_yr=v["Q_bar_yr_median"], **{k:v["regime_medians"]["flat_u50"][k]
          for k in ["F_annual","F_daily_0","E_temp","GMS_a030","drought_blindness"]}) for s,v in headline.items()]).round(4).to_string(index=False))
    print(f"Max balance residual {data.max_abs_mass_residual_mm.max():.4g} mm; {time.perf_counter()-start:.1f} s; 6/6 files inherit ACL.")


if __name__ == "__main__":
    main()
