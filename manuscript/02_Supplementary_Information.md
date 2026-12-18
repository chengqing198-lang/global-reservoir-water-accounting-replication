# Supplementary Information

Annual Water Balances Mask Daily Supply Deficits and Reservoir Storage Dependence Across Four Continents

Chenchen Wang

## Supplementary Note S1. Gauge selection and duplicate screening

An absent date excludes its calendar year from scoring. The available HYSETS subset includes 636 of 4,621 stations (13.76%) before filtering and 413 thereafter. The archived frame identifies selected and omitted gauges. Selection probabilities are unknown. Normalized station codes and the proximity–area test found no duplicate CAMELS-US/HYSETS pairs. Neither test removes upstream–downstream dependence.

**Supplementary Table S1. Gauge inventory and complete-year screening.**

| Collection | Screened | Admitted | Excluded |
| --- | --- | --- | --- |
| CAMELS-US | 482 | 482 | 0 |
| CAMELS-BR | 376 | 376 | 0 |
| CAMELS-CL | 314 | 188 | 126 |
| HYSETS | 636 | 413 | 223 |
| LamaH | 479 | 463 | 16 |
| CAMELS-GB | 408 | 408 | 0 |
| CAMELS-AUS | 150 | 148 | 2 |
| All regions | 2845 | 2478 | 367 |

The admitted sample contributes 72,985 years and 26,657,218 scored days. All exclusions had fewer than eight complete years.

**Supplementary Table S1b. Spatial weights at flat u = 0.50 and α = 0.30.**

| Weight | Median GMS (%) | GMS ≥ 30% (%) |
| --- | --- | --- |
| Gauge | 18.26 | 25.46 |
| Continent | 21.71 | 33.88 |
| 2° block | 27.32 | 46.38 |
| Area | 18.17 | 26.83 |

Equal-gauge results use the ordinary sample median. For a continent or occupied 2° block, each gauge receives the reciprocal of its group size. Area weights use reported drainage area and can count shared land more than once. Weighted medians take the first value reaching half of total weight. Neither weighting scheme defines a population of ungauged rivers.

## Supplementary Note S2. Annual yield and demand calendars

Reference potential evapotranspiration and precipitation normals share the HydroATLAS hydrographic attribute system and enter the annual runoff curves directly, whereas daily ERA5-Land reanalysis precipitation sets rain-day frequency for dynamic Z. Four cover coefficients apply to normalized shares of forest, cropland, urban land and residual cover, yielding one uncalibrated annual prediction per basin and model for comparison against mean annual gauged runoff (Table S2).

> Y = P [(1 + x<sup>ω</sup>)<sup>(1)/(ω)</sup> − x]

> Y = (P)/(1 + φ + wφ<sup>2</sup>)

> ω = min(20, 1.25 + (ZA)/(P))

**Supplementary Table S2. Annual yield against gauged runoff.**

| Region | Annual model | r | r² | Pred. R² | RMSE |
| --- | --- | --- | --- | --- | --- |
| Global | Fu, ω = 2.6 | 0.777 | 0.603 | 0.429 | 436.6 |
| Global | Zhang, w = 1 | 0.775 | 0.600 | 0.452 | 427.6 |
| Global | InVEST, Z = 10 | 0.758 | 0.574 | 0.460 | 424.7 |
| Global | InVEST, dynamic Z | 0.757 | 0.573 | 0.374 | 457.4 |
| Global | Zhang, w = 2 | 0.776 | 0.603 | 0.327 | 474.0 |
| North America | Fu, ω = 2.6 | 0.879 | 0.772 | 0.617 | 370.1 |
| North America | Zhang, w = 1 | 0.876 | 0.768 | 0.635 | 361.0 |
| North America | InVEST, Z = 10 | 0.873 | 0.762 | 0.598 | 379.0 |
| North America | InVEST, dynamic Z | 0.877 | 0.770 | 0.492 | 425.9 |
| North America | Zhang, w = 2 | 0.880 | 0.774 | 0.530 | 409.8 |
| South America | Fu, ω = 2.6 | 0.626 | 0.392 | 0.134 | 633.2 |
| South America | Zhang, w = 1 | 0.617 | 0.381 | 0.171 | 619.6 |
| South America | InVEST, Z = 10 | 0.546 | 0.298 | 0.200 | 608.6 |
| South America | InVEST, dynamic Z | 0.573 | 0.328 | 0.091 | 648.8 |
| South America | Zhang, w = 2 | 0.638 | 0.408 | 0.012 | 676.1 |
| Europe | Fu, ω = 2.6 | 0.792 | 0.628 | 0.412 | 367.7 |
| Europe | Zhang, w = 1 | 0.792 | 0.628 | 0.433 | 361.2 |
| Europe | InVEST, Z = 10 | 0.777 | 0.603 | 0.478 | 346.2 |
| Europe | InVEST, dynamic Z | 0.769 | 0.591 | 0.442 | 358.3 |
| Europe | Zhang, w = 2 | 0.789 | 0.623 | 0.287 | 404.7 |
| Oceania | Fu, ω = 2.6 | 0.855 | 0.732 | 0.703 | 200.0 |
| Oceania | Zhang, w = 1 | 0.855 | 0.732 | 0.681 | 207.6 |
| Oceania | InVEST, Z = 10 | 0.876 | 0.768 | 0.748 | 184.3 |
| Oceania | InVEST, dynamic Z | 0.848 | 0.719 | 0.655 | 215.6 |
| Oceania | Zhang, w = 2 | 0.858 | 0.735 | 0.705 | 199.5 |

RMSE is in mm/yr. Predictive R² uses uncalibrated predictions.

Local monthly potential evapotranspiration fixes the seasonal shape of the urban and irrigation calendars, with both weights equalling unity when a month matches mean monthly potential evapotranspiration. Calendar months with more days naturally claim a larger share of annual demand under identical daily rates. Letting r denote monthly potential evapotranspiration divided by its twelve-month mean yields the three weight functions and daily demand normalization below.

> w<sub>flat</sub> = 1,     w<sub>urban</sub> = 0.65 + 0.35r,     w<sub>irrigation</sub> = min(5, max(0.05, r))<sup>1.5</sup>

> d<sub>t</sub> = (uQ̄ w<sub>m(t)</sub>)/(∑<sub>j</sub> n<sub>j</sub> w<sub>j</sub>)

The same gauges enter every capacity column for an aridity band. E_time is annual coverage minus direct daily coverage, so capacity cannot alter it. GMS is the fraction gained with storage and equals zero at zero capacity. We assign zones before rounding.

**Supplementary Table S3. Global climate–capacity cells by demand calendar.**

Each entry gives median GMS (%), median E_time (percentage points) and zone. Under irrigation E_time meets the 30% threshold in 30/30 cells and GMS in 20/30. Ten qualify through timing alone, including all five zero-capacity cells.

Flat, u = 0.25

| Aridity | N | α = 0 | 0.05 | 0.15 | 0.30 | 0.50 | 1.00 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <0.60 | 502 | 0.0 / 4.4 / I | 4.4 / 4.4 / I | 4.4 / 4.4 / I | 4.4 / 4.4 / I | 4.4 / 4.4 / I | 4.4 / 4.4 / I |
| 0.60–0.85 | 574 | 0.0 / 2.9 / I | 2.9 / 2.9 / I | 2.9 / 2.9 / I | 2.9 / 2.9 / I | 2.9 / 2.9 / I | 2.9 / 2.9 / I |
| 0.85–1.15 | 812 | 0.0 / 3.5 / I | 3.5 / 3.5 / I | 3.5 / 3.5 / I | 3.5 / 3.5 / I | 3.5 / 3.5 / I | 3.5 / 3.5 / I |
| 1.15–1.65 | 351 | 0.0 / 12.2 / II | 9.3 / 12.2 / II | 12.6 / 12.2 / II | 12.6 / 12.2 / II | 12.6 / 12.2 / II | 12.6 / 12.2 / II |
| ≥1.65 | 239 | 0.0 / 20.5 / II | 16.5 / 20.5 / II | 23.1 / 20.5 / II | 25.2 / 20.5 / II | 28.6 / 20.5 / II | 29.1 / 20.5 / II |

Flat, u = 0.50

| Aridity | N | α = 0 | 0.05 | 0.15 | 0.30 | 0.50 | 1.00 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <0.60 | 502 | 0.0 / 17.6 / II | 12.4 / 17.6 / II | 17.6 / 17.6 / II | 17.7 / 17.6 / II | 17.7 / 17.6 / II | 17.7 / 17.6 / II |
| 0.60–0.85 | 574 | 0.0 / 14.5 / II | 10.9 / 14.5 / II | 14.3 / 14.5 / II | 14.5 / 14.5 / II | 14.5 / 14.5 / II | 14.5 / 14.5 / II |
| 0.85–1.15 | 812 | 0.0 / 16.2 / II | 11.2 / 16.2 / II | 16.0 / 16.2 / II | 16.6 / 16.2 / II | 16.8 / 16.2 / II | 17.1 / 16.2 / II |
| 1.15–1.65 | 351 | 0.0 / 24.8 / II | 14.0 / 24.8 / II | 25.6 / 24.8 / II | 29.2 / 24.8 / II | 29.9 / 24.8 / II | 30.5 / 24.8 / III |
| ≥1.65 | 239 | 0.0 / 26.5 / II | 15.3 / 26.5 / II | 29.0 / 26.5 / II | 36.6 / 26.5 / III | 39.3 / 26.5 / III | 40.9 / 26.5 / III |

Flat, u = 0.70

| Aridity | N | α = 0 | 0.05 | 0.15 | 0.30 | 0.50 | 1.00 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <0.60 | 502 | 0.0 / 25.6 / II | 13.4 / 25.6 / II | 23.6 / 25.6 / II | 26.2 / 25.6 / II | 26.4 / 25.6 / II | 26.4 / 25.6 / II |
| 0.60–0.85 | 574 | 0.0 / 22.2 / II | 12.8 / 22.2 / II | 21.2 / 22.2 / II | 23.8 / 22.2 / II | 24.4 / 22.2 / II | 24.5 / 22.2 / II |
| 0.85–1.15 | 812 | 0.0 / 22.7 / II | 12.4 / 22.7 / II | 21.3 / 22.7 / II | 24.8 / 22.7 / II | 25.9 / 22.7 / II | 26.5 / 22.7 / II |
| 1.15–1.65 | 351 | 0.0 / 27.8 / II | 13.3 / 27.8 / II | 25.3 / 27.8 / II | 32.8 / 27.8 / III | 35.4 / 27.8 / III | 37.7 / 27.8 / III |
| ≥1.65 | 239 | 0.0 / 27.1 / II | 14.5 / 27.1 / II | 27.7 / 27.1 / II | 37.0 / 27.1 / III | 42.0 / 27.1 / III | 46.9 / 27.1 / III |

Seasonal urban

| Aridity | N | α = 0 | 0.05 | 0.15 | 0.30 | 0.50 | 1.00 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <0.60 | 502 | 0.0 / 21.3 / II | 13.0 / 21.3 / II | 21.0 / 21.3 / II | 21.3 / 21.3 / II | 21.3 / 21.3 / II | 21.3 / 21.3 / II |
| 0.60–0.85 | 574 | 0.0 / 17.8 / II | 12.2 / 17.8 / II | 17.8 / 17.8 / II | 18.1 / 17.8 / II | 18.1 / 17.8 / II | 18.1 / 17.8 / II |
| 0.85–1.15 | 812 | 0.0 / 18.8 / II | 12.0 / 18.8 / II | 18.7 / 18.8 / II | 19.2 / 18.8 / II | 19.7 / 18.8 / II | 19.8 / 18.8 / II |
| 1.15–1.65 | 351 | 0.0 / 23.9 / II | 13.8 / 23.9 / II | 23.6 / 23.9 / II | 26.7 / 23.9 / II | 27.9 / 23.9 / II | 28.6 / 23.9 / II |
| ≥1.65 | 239 | 0.0 / 26.1 / II | 15.8 / 26.1 / II | 28.5 / 26.1 / II | 34.2 / 26.1 / III | 37.8 / 26.1 / III | 41.2 / 26.1 / III |

Seasonal irrigation

| Aridity | N | α = 0 | 0.05 | 0.15 | 0.30 | 0.50 | 1.00 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| <0.60 | 502 | 0.0 / 43.0 / III | 17.4 / 43.0 / III | 35.3 / 43.0 / III | 43.1 / 43.0 / III | 43.2 / 43.0 / III | 43.2 / 43.0 / III |
| 0.60–0.85 | 574 | 0.0 / 33.9 / III | 16.5 / 33.9 / III | 30.2 / 33.9 / III | 34.5 / 33.9 / III | 34.7 / 33.9 / III | 34.9 / 33.9 / III |
| 0.85–1.15 | 812 | 0.0 / 34.3 / III | 16.4 / 34.3 / III | 30.0 / 34.3 / III | 34.8 / 34.3 / III | 35.1 / 34.3 / III | 35.3 / 34.3 / III |
| 1.15–1.65 | 351 | 0.0 / 33.7 / III | 16.7 / 33.7 / III | 31.1 / 33.7 / III | 36.5 / 33.7 / III | 37.7 / 33.7 / III | 37.7 / 33.7 / III |
| ≥1.65 | 239 | 0.0 / 32.0 / III | 17.7 / 32.0 / III | 33.3 / 32.0 / III | 39.0 / 32.0 / III | 42.3 / 32.0 / III | 47.5 / 32.0 / III |

**Supplementary Table S3b. Counts out of 30 pooled cells at alternative thresholds, u = 0.50.**

| Calendar | Cutoff (%) | Timing | GMS | Timing only | Either |
| --- | --- | --- | --- | --- | --- |
| Flat | 10 | 30 | 25 | 5 | 30 |
| Flat | 20 | 12 | 8 | 4 | 12 |
| Flat | 25 | 6 | 8 | 2 | 10 |
| Flat | 30 | 0 | 4 | 0 | 4 |
| Flat | 35 | 0 | 3 | 0 | 3 |
| Irrigation | 10 | 30 | 25 | 5 | 30 |
| Irrigation | 20 | 30 | 20 | 10 | 30 |
| Irrigation | 25 | 30 | 20 | 10 | 30 |
| Irrigation | 30 | 30 | 20 | 10 | 30 |
| Irrigation | 35 | 6 | 12 | 2 | 14 |

Timing and GMS columns count all exceedances including equality. Either counts their union. At the 30% cutoff the South American 0.85–1.15 band (207 gauges, α = 0.30) is in Zone I under irrigation (E_time 8.44%, GMS 8.92%). Each pooled cell combines gauges across continents before computing medians.

## Supplementary Note S3. Dam water balances and satellite interpolation

For the paired storage-drawdown cross-check we use consecutive storage observations bracketing a paired flow date. When an agency estimates inflow as I = O + ΔS + L, release excess reduces to max(0, −ΔS − L), with L denoting net losses. If losses vanish, both numerators coincide on matched dates. After trimming whitespace, 151 of 183 inflow and storage agency labels agree. The labels cannot establish which inflows were measured independently.

> GMS<sub>obs</sub> = (∑ max(0, O<sub>t</sub> − I<sub>t</sub>))/(∑O<sub>t</sub>)

Full-record continuous balances integrated paired fluxes from the initial valid inventory date through the final valid inventory date, disqualifying any series with an intervening missing date. Only twelve dams maintained continuous flow coverage with a finite ratio to endpoint storage change, and small endpoint differences made that ratio sensitive to minor cumulative errors. Consecutive-day drawdown therefore sums declines exclusively within uninterrupted daily runs without bridging missing dates, retaining all thirteen ratios above 100% in rank tests.

Each climate match uses a nearby catchment as a proxy for the reservoir climate. The observed table has five aridity classes and four active-storage bins. For GRS the strict screen removes interpolated months before counting qualifying years.

**Supplementary Table S4. Observed operations, climate matching and satellite coverage.**

US flow cohorts. Coverage and GMS are dam medians in percent. Annual values weight positive-release years equally.

| Cohort | Dams | Years | GMS | Annual | Month | Daily |
| --- | --- | --- | --- | --- | --- | --- |
| Complete, ≥5 yr | 205 | 7,246 | 33.7 | 98.7 | 83.2 | 66.3 |
| Complete, ≥10 yr | 180 | 7,083 | 34.5 | 98.7 | 82.8 | 65.5 |
| ≥360 d, ≥5 yr | 233 | 8,723 | 32.0 | 98.7 | 82.7 | 68.0 |
| ≥360 d, ≥10 yr | 216 | 8,606 | 32.3 | 98.7 | 82.7 | 67.7 |

Climate-matched dams by observed active storage.

| Aridity | Active α | Dams | I | II | III | GMS % |
| --- | --- | --- | --- | --- | --- | --- |
| <0.60 | <0.15 | 1 | 0 | 0 | 1 | 31.3 |
| <0.60 | 0.15–0.30 | 1 | 0 | 1 | 0 | 22.1 |
| <0.60 | 0.30–0.60 | 1 | 0 | 0 | 1 | 38.9 |
| <0.60 | ≥0.60 | 2 | 0 | 0 | 2 | 58.9 |
| 0.60–0.85 | <0.15 | 1 | 0 | 1 | 0 | 23.3 |
| 0.60–0.85 | 0.15–0.30 | 0 | 0 | 0 | 0 | — |
| 0.60–0.85 | 0.30–0.60 | 1 | 0 | 0 | 1 | 38.4 |
| 0.60–0.85 | ≥0.60 | 1 | 0 | 1 | 0 | 15.3 |
| 0.85–1.15 | <0.15 | 27 | 6 | 17 | 4 | 19.7 |
| 0.85–1.15 | 0.15–0.30 | 14 | 0 | 4 | 10 | 36.2 |
| 0.85–1.15 | 0.30–0.60 | 24 | 1 | 3 | 20 | 43.5 |
| 0.85–1.15 | ≥0.60 | 12 | 0 | 0 | 12 | 53.3 |
| 1.15–1.65 | <0.15 | 6 | 2 | 3 | 1 | 14.6 |
| 1.15–1.65 | 0.15–0.30 | 10 | 0 | 6 | 4 | 26.7 |
| 1.15–1.65 | 0.30–0.60 | 11 | 0 | 5 | 6 | 32.6 |
| 1.15–1.65 | ≥0.60 | 17 | 0 | 4 | 13 | 61.4 |
| ≥1.65 | <0.15 | 11 | 9 | 2 | 0 | 5.0 |
| ≥1.65 | 0.15–0.30 | 9 | 0 | 8 | 1 | 17.8 |
| ≥1.65 | 0.30–0.60 | 11 | 2 | 4 | 5 | 30.0 |
| ≥1.65 | ≥0.60 | 21 | 0 | 11 | 10 | 29.2 |

Satellite series report km³ of median annual storage amplitude summed over contributing reservoirs.

| Product | Eligible | With range | Years | Swing | Swing/max % |
| --- | --- | --- | --- | --- | --- |
| Published | 7,115 | 7,115 | 138,924 | 1,096.2 | 32.8 |
| Non-interpolated | 7,030 | 1,635 | 7,108 | 526.4 | 38.6 |

**Supplementary Table S4b. Flow closure, date matching and extreme imbalances.**

| Cohort | Dams / pairs | GMS % | Pooled % | D_obs % | ρ | r |
| --- | --- | --- | --- | --- | --- | --- |
| Full flows | 205 / 183 | 33.73 | 19.59 | 32.34 | 0.782 | 0.151 |
| Exclude 1916 | 204 / 182 | 33.69 | 18.65 | 32.47 | 0.810 | 0.162 |
| Closure | 177 / 156 | 32.55 | 18.53 | 30.62 | 0.942 | 0.929 |
| Common dates | 183 / 183 | 30.69 | — | 32.34 | 0.783 | 0.150 |
| Common + closure | 156 / 156 | 29.39 | — | 30.62 | 0.938 | 0.921 |

GMS and D_obs columns report dam medians. Correlations use only paired dams. Pooled shares divide summed positive daily excess by summed release on full flow records. Common dates use GMS_obs_storage_matched and D_obs on storage transitions. The closure sensitivity uses 0.8 ≤ O/I ≤ 1.2 on full flows. The other 32 agency pairs cannot be presumed independent.

| Dam | DAM_ID | Diagnostic | Value |
| --- | --- | --- | --- |
| Jim Woodruff Dam | 1916 | O/I | 479.02× |
| Sam Rayburn | 1275 | Drawdown / release | 2,499.11% |
| O.C. Fisher | 1258 | Drawdown / release | 917.50% |
| Elwood Dam | 931 | Drawdown / release | 317.59% |

Jim Woodruff contributed 5.88% of pooled release excess. The source files cannot resolve inconsistent control boundaries, timing, unrecorded losses or diversion volumes at individual sites. A decline larger than outlet release is possible when water also leaves by other routes. Retaining all pairs exposes the sensitivity of Pearson correlation to extreme ratios.

Equal-year annual coverage averages min(I_y,O_y)/O_y across positive-release years at each dam. The median was 98.65% (98.7% rounded). Of 7,246 admitted dam-years, 60 had zero release. Weighting by release gives Σ min(I_y,O_y)/Σ O_y, with a dam median of 98.61% and a pooled value of 95.40%. Monthly and daily coverage use the analogous volume weights.

**Supplementary Table S4c. Predicted rows and observed columns at flat u = 0.50.**

| Grid zone | Observed I | Observed II | Observed III |
| --- | --- | --- | --- |
| I | 0 | 0 | 0 |
| II | 18 | 51 | 63 |
| III | 2 | 19 | 28 |

The four-continent grid gives 79/181 correct (43.65%) and macro-average recall of 34.54%. Always predicting III yields 91/181 (50.28%). The earlier PHASE_DIAGRAM_ARIDITY_X_STORAGE table gives 67/181 (37.02%), with ρ = 0.3594 and p = 0.1307 across 19 occupied cells. The median O/I was 0.968 and only six dams fell within 0.4–0.6. For all 205 dams E_time,obs = F_annual,obs − 1 + GMS_obs ≤ GMS_obs. Thus 161/181 outside Zone I means exactly 161 matched dams with GMS_obs ≥ 10%.

## Supplementary Note S4. Spatially clustered estimates

Continuous predictors use population standard deviations within each fit. Continent dummies are unstandardized with the first represented continent alphabetically as reference. Snow fraction is the Caravan attribute frac_snow. Area enters as log(1 + area). The clustered fit retains every eligible gauge. The HC3 sensitivity drops the unit-leverage observation in adjusted Oceania fits. The field singleton_dependent_term marks both the centered intercept and regulation slope there. The table suppresses inference for both terms. Invariant snow and permafrost are absent from that design.

**Supplementary Table S5. Coefficients across demand regimes and storage capacities.**

Entries give estimate (SE) [95% confidence interval], p. The three R² values follow column order. All demand regimes use u = 0.50. Standard errors and nominal two-sided tests use 2° spatial blocks. No correction for multiple comparisons was applied.

Global · Climate-adjusted · Timing gap. N = 2,478, blocks = 428, R² = 0.003 / 0.003 / 0.051.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 19.512 (0.918) [17.707, 21.317], 6.82e-69 | 21.202 (1.058) [19.122, 23.283], 2.05e-63 | 33.208 (1.481) [30.296, 36.119], 3.77e-74 |
| Aridity | 0.843 (0.932) [−0.989, 2.675], 0.366 | 0.596 (0.861) [−1.096, 2.288], 0.489 | 0.129 (0.848) [−1.539, 1.796], 0.879 |
| Rainfall seasonality | −0.128 (0.813) [−1.725, 1.470], 0.875 | −0.767 (0.912) [−2.560, 1.026], 0.401 | −4.136 (1.360) [−6.810, −1.462], 0.00251 |
| Forest cover | 0.381 (0.836) [−1.261, 2.024], 0.648 | −0.259 (0.932) [−2.090, 1.572], 0.781 | −0.505 (1.266) [−2.994, 1.984], 0.69 |

Global · Climate-adjusted · GMS at α = 0.05. N = 2,478, blocks = 428, R² = 0.018 / 0.026 / 0.040.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.543 (0.584) [12.395, 14.692], 1.61e-77 | 13.899 (0.603) [12.713, 15.086], 6.84e-77 | 17.631 (0.585) [16.482, 18.781], 8.69e-108 |
| Aridity | 1.183 (0.812) [−0.413, 2.780], 0.146 | 1.218 (0.817) [−0.388, 2.823], 0.137 | 1.282 (0.792) [−0.275, 2.838], 0.106 |
| Rainfall seasonality | −1.000 (0.503) [−1.988, −0.012], 0.0474 | −1.214 (0.500) [−2.196, −0.232], 0.0155 | −1.991 (0.540) [−3.052, −0.929], 0.000256 |
| Forest cover | −0.575 (0.528) [−1.613, 0.462], 0.276 | −0.898 (0.529) [−1.938, 0.141], 0.0901 | −0.735 (0.459) [−1.636, 0.166], 0.11 |

Global · Climate-adjusted · GMS at α = 0.15. N = 2,478, blocks = 428, R² = 0.010 / 0.010 / 0.038.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 19.542 (0.912) [17.749, 21.335], 1.12e-69 | 20.940 (1.015) [18.945, 22.936], 4.47e-66 | 29.437 (1.158) [27.160, 31.713], 1.76e-87 |
| Aridity | 1.535 (1.212) [−0.848, 3.918], 0.206 | 1.381 (1.145) [−0.871, 3.632], 0.229 | 1.356 (1.065) [−0.736, 3.449], 0.203 |
| Rainfall seasonality | −0.228 (0.798) [−1.796, 1.340], 0.775 | −0.868 (0.852) [−2.542, 0.806], 0.309 | −3.225 (1.047) [−5.284, −1.166], 0.00221 |
| Forest cover | 0.057 (0.823) [−1.561, 1.675], 0.945 | −0.607 (0.882) [−2.340, 1.126], 0.491 | −0.524 (0.922) [−2.336, 1.288], 0.57 |

Global · Climate-adjusted · GMS at α = 0.30. N = 2,478, blocks = 428, R² = 0.017 / 0.011 / 0.030.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 21.426 (1.041) [19.380, 23.471], 6.45e-66 | 23.109 (1.163) [20.822, 25.395], 1.13e-62 | 34.888 (1.520) [31.901, 37.875], 1.51e-76 |
| Aridity | 1.991 (1.514) [−0.985, 4.968], 0.189 | 1.751 (1.418) [−1.035, 4.537], 0.217 | 1.346 (1.238) [−1.088, 3.780], 0.278 |
| Rainfall seasonality | 0.383 (0.936) [−1.457, 2.223], 0.683 | −0.258 (1.012) [−2.247, 1.732], 0.799 | −3.602 (1.385) [−6.325, −0.880], 0.00963 |
| Forest cover | 0.208 (0.926) [−1.613, 2.028], 0.823 | −0.436 (0.999) [−2.399, 1.528], 0.663 | −0.686 (1.260) [−3.162, 1.790], 0.586 |

Global · Climate-adjusted · GMS at α = 0.50. N = 2,478, blocks = 428, R² = 0.022 / 0.015 / 0.025.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 22.039 (1.082) [19.911, 24.166], 6.57e-65 | 23.732 (1.201) [21.371, 26.092], 3.3e-62 | 35.765 (1.565) [32.689, 38.841], 4.3e-76 |
| Aridity | 2.305 (1.676) [−0.990, 5.600], 0.17 | 2.064 (1.574) [−1.031, 5.158], 0.191 | 1.633 (1.368) [−1.057, 4.322], 0.233 |
| Rainfall seasonality | 0.616 (0.979) [−1.309, 2.541], 0.53 | −0.020 (1.050) [−2.085, 2.044], 0.984 | −3.375 (1.436) [−6.197, −0.553], 0.0192 |
| Forest cover | 0.175 (0.957) [−1.706, 2.057], 0.855 | −0.465 (1.025) [−2.479, 1.549], 0.65 | −0.723 (1.290) [−3.259, 1.813], 0.575 |

Global · Climate-adjusted · GMS at α = 1.00. N = 2,478, blocks = 428, R² = 0.028 / 0.020 / 0.022.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 22.515 (1.116) [20.322, 24.709], 4.61e-64 | 24.209 (1.230) [21.791, 26.628], 8.08e-62 | 36.240 (1.584) [33.128, 39.353], 3.13e-76 |
| Aridity | 2.605 (1.833) [−0.998, 6.208], 0.156 | 2.362 (1.727) [−1.032, 5.757], 0.172 | 1.916 (1.494) [−1.021, 4.853], 0.2 |
| Rainfall seasonality | 0.833 (1.018) [−1.168, 2.834], 0.414 | 0.193 (1.083) [−1.936, 2.323], 0.859 | −3.173 (1.456) [−6.035, −0.311], 0.0299 |
| Forest cover | 0.119 (0.981) [−1.810, 2.048], 0.904 | −0.522 (1.044) [−2.574, 1.530], 0.617 | −0.775 (1.298) [−3.325, 1.776], 0.551 |

Global · Fully adjusted · Timing gap. N = 2,478, blocks = 428, R² = 0.386 / 0.383 / 0.408.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.795 (1.028) [11.775, 15.815], 1.63e-34 | 16.255 (1.140) [14.013, 18.496], 5.51e-38 | 32.735 (1.814) [29.170, 36.301], 1.64e-54 |
| Aridity | −1.758 (0.428) [−2.599, −0.917], 4.8e-05 | −1.657 (0.464) [−2.568, −0.745], 0.000392 | −1.299 (0.692) [−2.658, 0.060], 0.061 |
| Rainfall seasonality | 0.230 (0.751) [−1.247, 1.707], 0.76 | 0.372 (0.787) [−1.175, 1.918], 0.637 | 0.181 (1.085) [−1.952, 2.314], 0.868 |
| Forest cover | −1.915 (0.602) [−3.099, −0.731], 0.00158 | −2.098 (0.698) [−3.470, −0.727], 0.00279 | −1.514 (1.074) [−3.625, 0.596], 0.159 |
| Snow fraction | −2.021 (0.584) [−3.168, −0.874], 0.000588 | −3.252 (0.645) [−4.519, −1.985], 6.71e-07 | −3.888 (0.936) [−5.728, −2.049], 3.93e-05 |
| log(1 + area) | −0.318 (0.284) [−0.877, 0.241], 0.265 | −0.646 (0.292) [−1.219, −0.073], 0.0273 | −1.348 (0.353) [−2.042, −0.653], 0.000156 |
| Slope | −0.856 (0.623) [−2.081, 0.369], 0.17 | −1.638 (0.642) [−2.900, −0.376], 0.0111 | −3.894 (1.115) [−6.086, −1.703], 0.000528 |
| Soil water | −2.730 (0.741) [−4.185, −1.274], 0.000257 | −2.188 (0.758) [−3.678, −0.698], 0.00409 | −0.759 (1.097) [−2.915, 1.396], 0.489 |
| Permafrost | 2.260 (0.260) [1.750, 2.770], 7.09e-17 | 1.042 (0.247) [0.556, 1.528], 3.03e-05 | −1.700 (0.370) [−2.426, −0.973], 5.7e-06 |
| log(1 + DOR index) | −0.190 (0.278) [−0.737, 0.357], 0.495 | −0.029 (0.283) [−0.585, 0.528], 0.919 | 0.231 (0.321) [−0.400, 0.863], 0.472 |
| North America contrast | 14.358 (1.624) [11.166, 17.551], 2.53e-17 | 13.736 (1.696) [10.402, 17.070], 5.95e-15 | 8.935 (2.433) [4.154, 13.716], 0.00027 |
| Oceania contrast | 17.944 (2.316) [13.392, 22.497], 6.93e-14 | 16.389 (2.178) [12.108, 20.670], 3.15e-13 | 7.728 (2.435) [2.942, 12.514], 0.00161 |
| South America contrast | −2.377 (1.754) [−5.824, 1.070], 0.176 | −4.360 (1.965) [−8.223, −0.497], 0.027 | −14.131 (3.048) [−20.123, −8.140], 4.73e-06 |

Global · Fully adjusted · GMS at α = 0.05. N = 2,478, blocks = 428, R² = 0.333 / 0.370 / 0.422.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.967 (0.840) [8.315, 11.619], 3.04e-28 | 10.806 (0.757) [9.318, 12.293], 4.33e-38 | 16.752 (0.680) [15.416, 18.087], 4.51e-84 |
| Aridity | −0.768 (0.235) [−1.231, −0.306], 0.00117 | −0.762 (0.238) [−1.230, −0.295], 0.00146 | −0.632 (0.313) [−1.248, −0.016], 0.0443 |
| Rainfall seasonality | −1.172 (0.525) [−2.203, −0.141], 0.026 | −1.182 (0.502) [−2.169, −0.196], 0.0189 | −1.088 (0.489) [−2.049, −0.127], 0.0266 |
| Forest cover | −2.157 (0.426) [−2.994, −1.320], 6.11e-07 | −2.088 (0.417) [−2.909, −1.268], 8.23e-07 | −1.243 (0.423) [−2.074, −0.411], 0.00348 |
| Snow fraction | −1.813 (0.422) [−2.643, −0.984], 2.16e-05 | −2.166 (0.405) [−2.962, −1.370], 1.46e-07 | −2.381 (0.389) [−3.145, −1.617], 2.02e-09 |
| log(1 + area) | −0.101 (0.202) [−0.497, 0.295], 0.616 | −0.163 (0.195) [−0.546, 0.220], 0.404 | −0.372 (0.179) [−0.725, −0.019], 0.0388 |
| Slope | 0.011 (0.434) [−0.843, 0.865], 0.979 | −0.534 (0.381) [−1.283, 0.215], 0.162 | −1.437 (0.364) [−2.153, −0.721], 9.27e-05 |
| Soil water | −2.476 (0.614) [−3.683, −1.269], 6.54e-05 | −2.595 (0.586) [−3.747, −1.443], 1.22e-05 | −2.701 (0.568) [−3.818, −1.584], 2.73e-06 |
| Permafrost | 0.215 (0.140) [−0.061, 0.491], 0.127 | 0.069 (0.135) [−0.197, 0.334], 0.612 | −0.541 (0.159) [−0.854, −0.229], 0.000715 |
| log(1 + DOR index) | 0.102 (0.237) [−0.365, 0.568], 0.668 | 0.143 (0.226) [−0.302, 0.588], 0.527 | 0.085 (0.207) [−0.322, 0.491], 0.682 |
| North America contrast | 9.168 (1.201) [6.807, 11.528], 1.51e-13 | 8.377 (1.108) [6.199, 10.554], 2.46e-13 | 5.115 (1.024) [3.103, 7.126], 8.51e-07 |
| Oceania contrast | 11.992 (2.263) [7.545, 16.440], 1.86e-07 | 11.239 (2.125) [7.062, 15.417], 1.98e-07 | 7.698 (1.850) [4.062, 11.334], 3.82e-05 |
| South America contrast | −1.983 (1.301) [−4.540, 0.574], 0.128 | −2.649 (1.244) [−5.093, −0.205], 0.0337 | −6.271 (1.210) [−8.651, −3.892], 3.41e-07 |

Global · Fully adjusted · GMS at α = 0.15. N = 2,478, blocks = 428, R² = 0.414 / 0.427 / 0.480.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 14.177 (1.066) [12.083, 16.272], 5.05e-34 | 16.400 (1.079) [14.280, 18.520], 5.03e-42 | 29.057 (1.172) [26.753, 31.361], 1.1e-84 |
| Aridity | −1.856 (0.411) [−2.663, −1.048], 8.09e-06 | −1.760 (0.420) [−2.586, −0.934], 3.45e-05 | −1.442 (0.531) [−2.485, −0.399], 0.00685 |
| Rainfall seasonality | −0.635 (0.725) [−2.059, 0.790], 0.382 | −0.572 (0.728) [−2.003, 0.860], 0.433 | −0.811 (0.809) [−2.401, 0.780], 0.317 |
| Forest cover | −2.256 (0.578) [−3.393, −1.119], 0.000111 | −2.395 (0.636) [−3.645, −1.146], 0.000187 | −1.268 (0.754) [−2.750, 0.215], 0.0937 |
| Snow fraction | −2.338 (0.572) [−3.462, −1.214], 5.2e-05 | −3.302 (0.594) [−4.470, −2.134], 4.86e-08 | −3.428 (0.650) [−4.706, −2.150], 2.14e-07 |
| log(1 + area) | −0.194 (0.274) [−0.732, 0.344], 0.479 | −0.453 (0.273) [−0.991, 0.085], 0.0984 | −0.818 (0.271) [−1.352, −0.285], 0.00273 |
| Slope | −0.227 (0.620) [−1.444, 0.991], 0.715 | −1.092 (0.586) [−2.244, 0.061], 0.0633 | −3.008 (0.775) [−4.532, −1.485], 0.000121 |
| Soil water | −4.463 (0.769) [−5.974, −2.952], 1.26e-08 | −4.093 (0.758) [−5.583, −2.604], 1.1e-07 | −3.731 (0.842) [−5.386, −2.076], 1.19e-05 |
| Permafrost | 1.460 (0.250) [0.968, 1.951], 1.04e-08 | 0.685 (0.215) [0.264, 1.107], 0.0015 | −1.329 (0.307) [−1.931, −0.726], 1.82e-05 |
| log(1 + DOR index) | −0.038 (0.285) [−0.598, 0.523], 0.895 | 0.133 (0.281) [−0.419, 0.685], 0.637 | 0.267 (0.251) [−0.227, 0.761], 0.289 |
| North America contrast | 13.606 (1.589) [10.483, 16.729], 2.01e-16 | 12.724 (1.559) [9.660, 15.788], 3.74e-15 | 7.128 (1.643) [3.899, 10.358], 1.8e-05 |
| Oceania contrast | 19.459 (2.609) [14.331, 24.587], 4.94e-13 | 17.851 (2.412) [13.110, 22.591], 7.22e-13 | 10.474 (1.948) [6.644, 14.303], 1.26e-07 |
| South America contrast | −3.126 (1.777) [−6.619, 0.366], 0.0792 | −4.927 (1.864) [−8.592, −1.263], 0.00852 | −12.393 (2.221) [−16.758, −8.028], 4.27e-08 |

Global · Fully adjusted · GMS at α = 0.30. N = 2,478, blocks = 428, R² = 0.451 / 0.453 / 0.462.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 15.725 (1.179) [13.407, 18.042], 3.74e-34 | 18.178 (1.192) [15.835, 20.522], 3.28e-42 | 34.457 (1.655) [31.203, 37.710], 5.98e-67 |
| Aridity | −2.376 (0.490) [−3.339, −1.413], 1.73e-06 | −2.276 (0.513) [−3.284, −1.268], 1.16e-05 | −1.922 (0.700) [−3.298, −0.546], 0.00629 |
| Rainfall seasonality | −0.282 (0.835) [−1.923, 1.358], 0.735 | −0.138 (0.851) [−1.810, 1.534], 0.871 | −0.390 (1.073) [−2.499, 1.720], 0.717 |
| Forest cover | −2.165 (0.637) [−3.417, −0.913], 0.000737 | −2.342 (0.709) [−3.737, −0.948], 0.00104 | −1.764 (1.029) [−3.788, 0.259], 0.0873 |
| Snow fraction | −2.615 (0.641) [−3.874, −1.355], 5.39e-05 | −3.846 (0.681) [−5.184, −2.509], 2.91e-08 | −4.428 (0.900) [−6.198, −2.658], 1.25e-06 |
| log(1 + area) | −0.192 (0.307) [−0.796, 0.413], 0.533 | −0.523 (0.312) [−1.136, 0.089], 0.094 | −1.192 (0.354) [−1.889, −0.495], 0.000839 |
| Slope | −0.540 (0.696) [−1.907, 0.827], 0.438 | −1.337 (0.670) [−2.654, −0.021], 0.0465 | −3.536 (1.039) [−5.578, −1.495], 0.000726 |
| Soil water | −6.071 (0.863) [−7.767, −4.375], 7.99e-12 | −5.540 (0.856) [−7.222, −3.859], 2.6e-10 | −4.255 (1.089) [−6.394, −2.115], 0.000108 |
| Permafrost | 2.107 (0.272) [1.571, 2.642], 7.48e-14 | 0.949 (0.259) [0.441, 1.458], 0.000275 | −1.767 (0.366) [−2.485, −1.049], 1.87e-06 |
| log(1 + DOR index) | −0.077 (0.308) [−0.683, 0.530], 0.803 | 0.082 (0.306) [−0.521, 0.684], 0.79 | 0.363 (0.315) [−0.256, 0.983], 0.25 |
| North America contrast | 14.610 (1.784) [11.104, 18.116], 3.04e-15 | 13.990 (1.771) [10.509, 17.472], 2.43e-14 | 9.073 (2.283) [4.585, 13.561], 8.32e-05 |
| Oceania contrast | 23.024 (2.935) [17.255, 28.794], 3.54e-14 | 21.464 (2.694) [16.170, 26.758], 1.47e-14 | 12.995 (2.353) [8.370, 17.620], 5.82e-08 |
| South America contrast | −4.178 (2.000) [−8.110, −0.246], 0.0373 | −6.171 (2.107) [−10.313, −2.030], 0.00358 | −15.913 (2.939) [−21.689, −10.136], 1.03e-07 |

Global · Fully adjusted · GMS at α = 0.50. N = 2,478, blocks = 428, R² = 0.468 / 0.470 / 0.470.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 16.325 (1.227) [13.914, 18.737], 4.81e-34 | 18.787 (1.219) [16.392, 21.183], 6.08e-43 | 35.297 (1.666) [32.023, 38.572], 1.3e-68 |
| Aridity | −2.536 (0.495) [−3.509, −1.563], 4.58e-07 | −2.437 (0.521) [−3.461, −1.412], 3.94e-06 | −2.096 (0.727) [−3.524, −0.668], 0.00411 |
| Rainfall seasonality | −0.278 (0.865) [−1.978, 1.423], 0.748 | −0.140 (0.877) [−1.864, 1.584], 0.874 | −0.347 (1.107) [−2.524, 1.830], 0.754 |
| Forest cover | −2.225 (0.655) [−3.512, −0.938], 0.000743 | −2.408 (0.723) [−3.829, −0.988], 0.000936 | −1.850 (1.052) [−3.917, 0.217], 0.0792 |
| Snow fraction | −2.794 (0.660) [−4.091, −1.497], 2.82e-05 | −4.028 (0.697) [−5.399, −2.657], 1.47e-08 | −4.675 (0.929) [−6.500, −2.850], 7.09e-07 |
| log(1 + area) | −0.177 (0.317) [−0.800, 0.445], 0.576 | −0.509 (0.321) [−1.139, 0.121], 0.113 | −1.215 (0.367) [−1.937, −0.494], 0.00102 |
| Slope | −0.487 (0.717) [−1.896, 0.921], 0.497 | −1.264 (0.685) [−2.611, 0.083], 0.0658 | −3.496 (1.053) [−5.565, −1.426], 0.000976 |
| Soil water | −6.943 (0.891) [−8.694, −5.192], 4.96e-14 | −6.417 (0.886) [−8.159, −4.675], 2.1e-12 | −5.090 (1.130) [−7.311, −2.870], 8.56e-06 |
| Permafrost | 2.161 (0.282) [1.607, 2.714], 1.14e-13 | 0.948 (0.267) [0.422, 1.473], 0.000434 | −1.799 (0.369) [−2.523, −1.074], 1.52e-06 |
| log(1 + DOR index) | −0.065 (0.318) [−0.691, 0.561], 0.838 | 0.094 (0.315) [−0.527, 0.714], 0.767 | 0.358 (0.322) [−0.274, 0.990], 0.267 |
| North America contrast | 14.787 (1.850) [11.150, 18.424], 1.25e-14 | 14.163 (1.816) [10.593, 17.734], 4.88e-14 | 9.369 (2.322) [4.804, 13.934], 6.49e-05 |
| Oceania contrast | 24.320 (3.027) [18.371, 30.270], 9.25e-15 | 22.791 (2.774) [17.339, 28.244], 2.53e-15 | 14.338 (2.415) [9.592, 19.084], 5.99e-09 |
| South America contrast | −4.745 (2.083) [−8.838, −0.652], 0.0232 | −6.732 (2.168) [−10.994, −2.470], 0.00203 | −16.574 (3.000) [−22.470, −10.678], 5.73e-08 |

Global · Fully adjusted · GMS at α = 1.00. N = 2,478, blocks = 428, R² = 0.483 / 0.485 / 0.481.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 16.825 (1.273) [14.322, 19.328], 1.16e-33 | 19.286 (1.247) [16.836, 21.737], 3.49e-43 | 35.790 (1.651) [32.545, 39.036], 8.22e-71 |
| Aridity | −2.674 (0.496) [−3.649, −1.699], 1.16e-07 | −2.574 (0.523) [−3.601, −1.546], 1.23e-06 | −2.227 (0.728) [−3.658, −0.796], 0.00236 |
| Rainfall seasonality | −0.294 (0.892) [−2.047, 1.458], 0.742 | −0.158 (0.899) [−1.926, 1.610], 0.86 | −0.367 (1.117) [−2.562, 1.828], 0.743 |
| Forest cover | −2.327 (0.669) [−3.642, −1.012], 0.000555 | −2.511 (0.732) [−3.950, −1.072], 0.000661 | −1.938 (1.052) [−4.006, 0.129], 0.0661 |
| Snow fraction | −2.924 (0.678) [−4.257, −1.591], 2.01e-05 | −4.159 (0.710) [−5.556, −2.763], 9.54e-09 | −4.803 (0.929) [−6.629, −2.976], 3.65e-07 |
| log(1 + area) | −0.159 (0.325) [−0.797, 0.480], 0.626 | −0.490 (0.329) [−1.136, 0.156], 0.136 | −1.198 (0.374) [−1.932, −0.464], 0.00144 |
| Slope | −0.376 (0.737) [−1.825, 1.073], 0.61 | −1.154 (0.701) [−2.533, 0.224], 0.1 | −3.401 (1.054) [−5.472, −1.330], 0.00134 |
| Soil water | −7.769 (0.917) [−9.571, −5.967], 3.9e-16 | −7.238 (0.918) [−9.043, −5.433], 2.73e-14 | −5.870 (1.160) [−8.150, −3.591], 6.19e-07 |
| Permafrost | 2.134 (0.288) [1.569, 2.700], 6.24e-13 | 0.918 (0.274) [0.379, 1.456], 0.000876 | −1.824 (0.371) [−2.554, −1.094], 1.3e-06 |
| log(1 + DOR index) | −0.032 (0.331) [−0.683, 0.619], 0.924 | 0.128 (0.327) [−0.514, 0.770], 0.696 | 0.391 (0.326) [−0.250, 1.031], 0.231 |
| North America contrast | 14.883 (1.903) [11.143, 18.623], 4.13e-14 | 14.259 (1.852) [10.620, 17.899], 9.48e-14 | 9.452 (2.315) [4.903, 14.002], 5.3e-05 |
| Oceania contrast | 25.434 (3.177) [19.191, 31.678], 1.13e-14 | 23.919 (2.905) [18.210, 29.628], 2.21e-15 | 15.435 (2.440) [10.639, 20.231], 6.38e-10 |
| South America contrast | −5.292 (2.160) [−9.537, −1.047], 0.0147 | −7.275 (2.224) [−11.647, −2.903], 0.00116 | −17.074 (3.007) [−22.984, −11.163], 2.53e-08 |

North America · Climate-adjusted · Timing gap. N = 895, blocks = 272, R² = 0.132 / 0.082 / 0.005.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 27.303 (0.726) [25.874, 28.733], 1.44e-109 | 28.380 (0.776) [26.852, 29.907], 8.11e-107 | 39.881 (1.025) [37.862, 41.900], 6.82e-113 |
| Aridity | 2.146 (0.882) [0.409, 3.883], 0.0157 | 1.405 (0.875) [−0.317, 3.127], 0.109 | −0.899 (1.035) [−2.936, 1.138], 0.386 |
| Rainfall seasonality | 1.390 (0.830) [−0.245, 3.024], 0.0953 | 1.480 (0.919) [−0.330, 3.289], 0.109 | 0.781 (1.258) [−1.697, 3.258], 0.536 |
| Forest cover | −3.511 (0.761) [−5.008, −2.013], 6.06e-06 | −2.755 (0.816) [−4.362, −1.148], 0.000847 | −0.572 (1.079) [−2.695, 1.551], 0.596 |

North America · Climate-adjusted · GMS at α = 0.05. N = 895, blocks = 272, R² = 0.212 / 0.208 / 0.178.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 18.042 (0.508) [17.041, 19.042], 6.73e-104 | 18.094 (0.505) [17.100, 19.088], 8.63e-105 | 21.228 (0.523) [20.199, 22.257], 2.93e-117 |
| Aridity | 3.289 (0.796) [1.723, 4.855], 4.76e-05 | 3.263 (0.787) [1.712, 4.813], 4.58e-05 | 3.104 (0.773) [1.582, 4.627], 7.73e-05 |
| Rainfall seasonality | 0.098 (0.407) [−0.702, 0.899], 0.809 | 0.108 (0.409) [−0.696, 0.913], 0.791 | 0.038 (0.479) [−0.904, 0.981], 0.936 |
| Forest cover | −3.115 (0.626) [−4.348, −1.882], 1.17e-06 | −3.009 (0.619) [−4.227, −1.791], 1.96e-06 | −2.481 (0.627) [−3.716, −1.246], 9.72e-05 |

North America · Climate-adjusted · GMS at α = 0.15. N = 895, blocks = 272, R² = 0.215 / 0.171 / 0.083.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 26.940 (0.683) [25.596, 28.285], 2.69e-114 | 27.780 (0.710) [26.381, 29.178], 1.84e-113 | 35.443 (0.768) [33.930, 36.956], 2.52e-130 |
| Aridity | 4.151 (0.941) [2.297, 6.004], 1.5e-05 | 3.666 (0.933) [1.830, 5.503], 0.000108 | 2.722 (0.927) [0.897, 4.546], 0.0036 |
| Rainfall seasonality | 1.554 (0.696) [0.182, 2.925], 0.0265 | 1.534 (0.734) [0.088, 2.980], 0.0376 | 1.007 (0.829) [−0.626, 2.640], 0.226 |
| Forest cover | −3.462 (0.753) [−4.945, −1.979], 6.59e-06 | −2.933 (0.777) [−4.464, −1.403], 0.000198 | −1.469 (0.852) [−3.146, 0.209], 0.0859 |

North America · Climate-adjusted · GMS at α = 0.30. N = 895, blocks = 272, R² = 0.256 / 0.200 / 0.056.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 29.852 (0.776) [28.324, 31.380], 9.25e-112 | 30.940 (0.826) [29.314, 32.565], 3.31e-109 | 42.177 (1.025) [40.158, 44.195], 1.52e-118 |
| Aridity | 5.263 (1.065) [3.167, 7.359], 1.35e-06 | 4.550 (1.051) [2.481, 6.619], 2.11e-05 | 2.465 (1.128) [0.245, 4.685], 0.0297 |
| Rainfall seasonality | 2.494 (0.833) [0.854, 4.134], 0.003 | 2.596 (0.914) [0.797, 4.395], 0.00484 | 1.912 (1.199) [−0.448, 4.272], 0.112 |
| Forest cover | −3.987 (0.840) [−5.641, −2.334], 3.34e-06 | −3.247 (0.890) [−4.998, −1.495], 0.000315 | −1.068 (1.082) [−3.199, 1.062], 0.324 |

North America · Climate-adjusted · GMS at α = 0.50. N = 895, blocks = 272, R² = 0.285 / 0.230 / 0.076.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 30.712 (0.805) [29.127, 32.297], 5.45e-111 | 31.791 (0.851) [30.115, 33.467], 7.23e-109 | 43.330 (1.059) [41.245, 45.416], 5.78e-118 |
| Aridity | 5.923 (1.108) [3.742, 8.104], 1.91e-07 | 5.202 (1.088) [3.059, 7.344], 2.88e-06 | 3.005 (1.162) [0.717, 5.293], 0.0102 |
| Rainfall seasonality | 2.885 (0.850) [1.210, 4.559], 0.000797 | 2.979 (0.924) [1.160, 4.799], 0.00142 | 2.343 (1.237) [−0.092, 4.778], 0.0592 |
| Forest cover | −4.258 (0.873) [−5.977, −2.539], 1.85e-06 | −3.494 (0.920) [−5.305, −1.683], 0.00018 | −1.307 (1.127) [−3.525, 0.912], 0.247 |

North America · Climate-adjusted · GMS at α = 1.00. N = 895, blocks = 272, R² = 0.314 / 0.259 / 0.099.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 31.360 (0.825) [29.736, 32.985], 1.35e-110 | 32.437 (0.870) [30.724, 34.149], 1.03e-108 | 43.961 (1.067) [41.860, 46.062], 1.15e-118 |
| Aridity | 6.570 (1.142) [4.322, 8.818], 2.37e-08 | 5.835 (1.120) [3.629, 8.041], 3.78e-07 | 3.579 (1.175) [1.265, 5.892], 0.00256 |
| Rainfall seasonality | 3.262 (0.857) [1.575, 4.950], 0.000174 | 3.353 (0.924) [1.533, 5.173], 0.000343 | 2.678 (1.227) [0.262, 5.094], 0.0299 |
| Forest cover | −4.480 (0.892) [−6.237, −2.724], 9.33e-07 | −3.720 (0.936) [−5.563, −1.876], 9.13e-05 | −1.532 (1.133) [−3.763, 0.699], 0.178 |

North America · Fully adjusted · Timing gap. N = 895, blocks = 272, R² = 0.197 / 0.192 / 0.242.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 27.303 (0.702) [25.922, 28.685], 6.06e-113 | 28.380 (0.728) [26.947, 29.813], 3.81e-113 | 39.881 (0.896) [38.117, 41.645], 1.24e-126 |
| Aridity | −1.880 (2.180) [−6.172, 2.411], 0.389 | −1.796 (2.162) [−6.052, 2.461], 0.407 | −0.976 (2.171) [−5.250, 3.298], 0.653 |
| Rainfall seasonality | 0.919 (1.001) [−1.051, 2.890], 0.359 | 1.517 (1.039) [−0.529, 3.563], 0.145 | 2.723 (1.191) [0.379, 5.067], 0.023 |
| Forest cover | −2.326 (0.808) [−3.917, −0.735], 0.00431 | −1.809 (0.810) [−3.405, −0.214], 0.0264 | 0.191 (0.961) [−1.701, 2.082], 0.843 |
| Snow fraction | −1.877 (0.951) [−3.749, −0.005], 0.0494 | −3.320 (1.000) [−5.288, −1.351], 0.00102 | −3.395 (1.159) [−5.678, −1.113], 0.00369 |
| log(1 + area) | −0.823 (0.495) [−1.798, 0.153], 0.0981 | −1.390 (0.485) [−2.345, −0.435], 0.0045 | −2.350 (0.503) [−3.340, −1.360], 4.69e-06 |
| Slope | −1.834 (0.858) [−3.523, −0.145], 0.0335 | −2.409 (0.886) [−4.154, −0.664], 0.00701 | −4.252 (1.117) [−6.451, −2.054], 0.000173 |
| Soil water | −4.245 (2.290) [−8.752, 0.263], 0.0648 | −2.788 (2.276) [−7.268, 1.693], 0.222 | 1.453 (2.237) [−2.951, 5.857], 0.517 |
| Permafrost | 2.899 (0.375) [2.161, 3.637], 2.09e-13 | 1.233 (0.382) [0.482, 1.985], 0.00138 | −2.325 (0.500) [−3.309, −1.341], 5.19e-06 |
| log(1 + DOR index) | −0.641 (0.542) [−1.707, 0.425], 0.238 | −0.617 (0.545) [−1.690, 0.456], 0.259 | −0.636 (0.533) [−1.685, 0.414], 0.234 |

North America · Fully adjusted · GMS at α = 0.05. N = 895, blocks = 272, R² = 0.268 / 0.292 / 0.340.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 18.042 (0.502) [17.054, 19.029], 3.75e-105 | 18.094 (0.485) [17.139, 19.049], 1.01e-108 | 21.228 (0.467) [20.308, 22.147], 8.6e-129 |
| Aridity | 2.730 (2.418) [−2.030, 7.489], 0.26 | 2.862 (2.339) [−1.744, 7.467], 0.222 | 3.075 (2.118) [−1.096, 7.245], 0.148 |
| Rainfall seasonality | 0.316 (0.743) [−1.146, 1.778], 0.671 | 0.409 (0.730) [−1.029, 1.846], 0.576 | 0.717 (0.693) [−0.647, 2.081], 0.302 |
| Forest cover | −2.811 (0.629) [−4.049, −1.572], 1.16e-05 | −2.733 (0.600) [−3.915, −1.551], 8.03e-06 | −2.171 (0.556) [−3.265, −1.077], 0.000118 |
| Snow fraction | −2.073 (0.605) [−3.264, −0.881], 0.000712 | −2.493 (0.587) [−3.648, −1.337], 2.97e-05 | −2.946 (0.555) [−4.038, −1.853], 2.29e-07 |
| log(1 + area) | −0.371 (0.333) [−1.026, 0.285], 0.266 | −0.458 (0.319) [−1.086, 0.170], 0.153 | −0.795 (0.290) [−1.365, −0.224], 0.0065 |
| Slope | −1.135 (0.553) [−2.223, −0.047], 0.041 | −1.264 (0.531) [−2.310, −0.217], 0.0181 | −1.838 (0.527) [−2.875, −0.801], 0.000563 |
| Soil water | −0.041 (2.288) [−4.546, 4.465], 0.986 | 0.265 (2.225) [−4.115, 4.644], 0.905 | 0.927 (2.017) [−3.045, 4.898], 0.646 |
| Permafrost | −0.116 (0.235) [−0.578, 0.346], 0.621 | −0.371 (0.226) [−0.816, 0.073], 0.101 | −0.992 (0.248) [−1.480, −0.504], 8.09e-05 |
| log(1 + DOR index) | −0.045 (0.479) [−0.988, 0.897], 0.925 | 0.002 (0.474) [−0.931, 0.935], 0.997 | −0.031 (0.460) [−0.936, 0.875], 0.946 |

North America · Fully adjusted · GMS at α = 0.15. N = 895, blocks = 272, R² = 0.262 / 0.265 / 0.309.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 26.940 (0.663) [25.635, 28.246], 3e-117 | 27.780 (0.666) [26.469, 29.090], 5.33e-120 | 35.443 (0.664) [34.135, 36.750], 8.56e-146 |
| Aridity | 0.512 (2.617) [−4.639, 5.664], 0.845 | 0.821 (2.556) [−4.212, 5.854], 0.748 | 2.040 (2.265) [−2.420, 6.500], 0.369 |
| Rainfall seasonality | 0.956 (0.954) [−0.922, 2.834], 0.317 | 1.443 (0.971) [−0.468, 3.354], 0.138 | 2.289 (0.942) [0.436, 4.143], 0.0157 |
| Forest cover | −2.788 (0.788) [−4.339, −1.238], 0.000471 | −2.295 (0.762) [−3.795, −0.795], 0.00284 | −0.919 (0.735) [−2.366, 0.529], 0.213 |
| Snow fraction | −2.398 (0.869) [−4.110, −0.687], 0.00619 | −3.376 (0.881) [−5.109, −1.642], 0.000157 | −3.299 (0.812) [−4.897, −1.701], 6.34e-05 |
| log(1 + area) | −0.545 (0.457) [−1.444, 0.354], 0.234 | −1.012 (0.442) [−1.882, −0.141], 0.0229 | −1.558 (0.391) [−2.328, −0.788], 8.76e-05 |
| Slope | −1.270 (0.823) [−2.890, 0.351], 0.124 | −1.929 (0.810) [−3.524, −0.334], 0.018 | −3.347 (0.813) [−4.948, −1.746], 5.13e-05 |
| Soil water | −3.651 (2.561) [−8.692, 1.390], 0.155 | −2.365 (2.532) [−7.350, 2.621], 0.351 | 0.595 (2.246) [−3.827, 5.018], 0.791 |
| Permafrost | 1.471 (0.310) [0.861, 2.081], 3.39e-06 | 0.512 (0.317) [−0.112, 1.136], 0.107 | −2.058 (0.410) [−2.865, −1.251], 9.42e-07 |
| log(1 + DOR index) | −0.420 (0.540) [−1.484, 0.644], 0.438 | −0.354 (0.524) [−1.385, 0.677], 0.5 | −0.276 (0.461) [−1.183, 0.631], 0.55 |

North America · Fully adjusted · GMS at α = 0.30. N = 895, blocks = 272, R² = 0.315 / 0.309 / 0.299.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 29.852 (0.741) [28.393, 31.311], 2.01e-116 | 30.940 (0.760) [29.444, 32.436], 1.6e-117 | 42.177 (0.880) [40.444, 43.910], 2.56e-134 |
| Aridity | −0.399 (2.754) [−5.822, 5.023], 0.885 | −0.231 (2.719) [−5.583, 5.121], 0.932 | 0.924 (2.578) [−4.151, 5.999], 0.72 |
| Rainfall seasonality | 1.585 (1.067) [−0.516, 3.686], 0.139 | 2.220 (1.105) [0.046, 4.395], 0.0454 | 3.452 (1.208) [1.075, 5.830], 0.00458 |
| Forest cover | −2.891 (0.874) [−4.612, −1.171], 0.00107 | −2.356 (0.863) [−4.054, −0.657], 0.00675 | −0.361 (0.936) [−2.204, 1.482], 0.7 |
| Snow fraction | −2.639 (0.954) [−4.518, −0.759], 0.00609 | −4.057 (0.999) [−6.023, −2.091], 6.36e-05 | −4.031 (1.112) [−6.220, −1.842], 0.000344 |
| log(1 + area) | −0.700 (0.520) [−1.724, 0.325], 0.18 | −1.283 (0.509) [−2.285, −0.280], 0.0123 | −2.197 (0.504) [−3.189, −1.205], 1.84e-05 |
| Slope | −1.909 (0.897) [−3.675, −0.143], 0.0342 | −2.516 (0.912) [−4.311, −0.721], 0.00618 | −4.319 (1.085) [−6.456, −2.182], 8.87e-05 |
| Soil water | −5.906 (2.739) [−11.299, −0.514], 0.0319 | −4.395 (2.726) [−9.761, 0.971], 0.108 | −0.049 (2.563) [−5.095, 4.997], 0.985 |
| Permafrost | 2.458 (0.383) [1.704, 3.212], 6.19e-10 | 0.894 (0.390) [0.126, 1.662], 0.0227 | −2.630 (0.490) [−3.594, −1.665], 1.72e-07 |
| log(1 + DOR index) | −0.575 (0.563) [−1.683, 0.533], 0.308 | −0.567 (0.560) [−1.669, 0.535], 0.312 | −0.556 (0.507) [−1.554, 0.443], 0.274 |

North America · Fully adjusted · GMS at α = 0.50. N = 895, blocks = 272, R² = 0.350 / 0.344 / 0.325.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 30.712 (0.761) [29.214, 32.211], 1.38e-116 | 31.791 (0.775) [30.264, 33.318], 3.35e-118 | 43.330 (0.902) [41.554, 45.106], 1.33e-134 |
| Aridity | −0.668 (2.812) [−6.205, 4.869], 0.813 | −0.529 (2.783) [−6.008, 4.950], 0.849 | 0.486 (2.667) [−4.763, 5.736], 0.855 |
| Rainfall seasonality | 1.804 (1.094) [−0.350, 3.958], 0.1 | 2.413 (1.130) [0.189, 4.637], 0.0336 | 3.701 (1.244) [1.251, 6.151], 0.0032 |
| Forest cover | −3.074 (0.901) [−4.847, −1.300], 0.000743 | −2.550 (0.884) [−4.290, −0.810], 0.00422 | −0.556 (0.968) [−2.462, 1.351], 0.567 |
| Snow fraction | −2.877 (0.962) [−4.770, −0.983], 0.00304 | −4.322 (1.005) [−6.299, −2.344], 2.36e-05 | −4.395 (1.132) [−6.623, −2.166], 0.00013 |
| log(1 + area) | −0.675 (0.532) [−1.722, 0.373], 0.206 | −1.252 (0.520) [−2.277, −0.228], 0.0168 | −2.230 (0.522) [−3.259, −1.202], 2.7e-05 |
| Slope | −2.135 (0.909) [−3.924, −0.346], 0.0195 | −2.702 (0.920) [−4.513, −0.890], 0.0036 | −4.528 (1.100) [−6.695, −2.362], 5.12e-05 |
| Soil water | −6.884 (2.800) [−12.397, −1.372], 0.0146 | −5.392 (2.792) [−10.889, 0.106], 0.0546 | −1.053 (2.647) [−6.264, 4.157], 0.691 |
| Permafrost | 2.527 (0.396) [1.747, 3.307], 7.72e-10 | 0.870 (0.399) [0.085, 1.655], 0.03 | −2.702 (0.494) [−3.673, −1.730], 9.99e-08 |
| log(1 + DOR index) | −0.576 (0.565) [−1.687, 0.536], 0.309 | −0.562 (0.562) [−1.669, 0.545], 0.318 | −0.585 (0.514) [−1.597, 0.428], 0.256 |

North America · Fully adjusted · GMS at α = 1.00. N = 895, blocks = 272, R² = 0.380 / 0.375 / 0.350.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 31.360 (0.776) [29.832, 32.888], 9.94e-117 | 32.437 (0.787) [30.887, 33.987], 1.07e-118 | 43.961 (0.903) [42.184, 45.738], 4.92e-136 |
| Aridity | −0.741 (2.895) [−6.441, 4.959], 0.798 | −0.633 (2.871) [−6.284, 5.018], 0.826 | 0.254 (2.738) [−5.137, 5.645], 0.926 |
| Rainfall seasonality | 2.022 (1.122) [−0.187, 4.231], 0.0726 | 2.623 (1.156) [0.347, 4.898], 0.024 | 3.858 (1.257) [1.383, 6.333], 0.00236 |
| Forest cover | −3.275 (0.914) [−5.074, −1.476], 0.000401 | −2.755 (0.892) [−4.512, −0.999], 0.00222 | −0.753 (0.964) [−2.650, 1.145], 0.435 |
| Snow fraction | −3.056 (0.962) [−4.951, −1.162], 0.00167 | −4.504 (1.003) [−6.479, −2.529], 1.06e-05 | −4.581 (1.124) [−6.794, −2.368], 6.04e-05 |
| log(1 + area) | −0.621 (0.542) [−1.688, 0.446], 0.253 | −1.194 (0.530) [−2.237, −0.150], 0.0251 | −2.164 (0.528) [−3.204, −1.123], 5.57e-05 |
| Slope | −2.250 (0.920) [−4.061, −0.439], 0.0151 | −2.819 (0.927) [−4.644, −0.993], 0.0026 | −4.659 (1.094) [−6.814, −2.505], 2.86e-05 |
| Soil water | −7.641 (2.876) [−13.303, −1.980], 0.00834 | −6.166 (2.874) [−11.824, −0.507], 0.0328 | −1.904 (2.713) [−7.245, 3.438], 0.484 |
| Permafrost | 2.461 (0.405) [1.664, 3.258], 4.06e-09 | 0.797 (0.407) [−0.004, 1.599], 0.0511 | −2.763 (0.496) [−3.739, −1.786], 6.12e-08 |
| log(1 + DOR index) | −0.519 (0.571) [−1.643, 0.605], 0.364 | −0.502 (0.566) [−1.617, 0.613], 0.376 | −0.522 (0.506) [−1.519, 0.474], 0.303 |

South America · Climate-adjusted · Timing gap. N = 564, blocks = 86, R² = 0.034 / 0.056 / 0.136.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.634 (1.096) [11.456, 15.813], 7.6e-21 | 14.338 (1.265) [11.822, 16.854], 1.13e-18 | 19.524 (1.955) [15.637, 23.412], 5.49e-16 |
| Aridity | −0.516 (0.626) [−1.760, 0.728], 0.412 | −0.482 (0.707) [−1.888, 0.923], 0.497 | −0.001 (1.140) [−2.269, 2.266], 0.999 |
| Rainfall seasonality | −0.461 (1.229) [−2.904, 1.982], 0.708 | −0.183 (1.386) [−2.939, 2.573], 0.895 | 0.150 (1.992) [−3.811, 4.111], 0.94 |
| Forest cover | 1.579 (1.015) [−0.439, 3.596], 0.124 | 2.552 (1.200) [0.166, 4.939], 0.0364 | 5.928 (1.868) [2.214, 9.642], 0.0021 |

South America · Climate-adjusted · GMS at α = 0.05. N = 564, blocks = 86, R² = 0.080 / 0.083 / 0.103.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.592 (0.584) [8.431, 10.752], 4.12e-28 | 9.751 (0.604) [8.550, 10.952], 1.28e-27 | 11.608 (0.699) [10.219, 12.998], 2.01e-28 |
| Aridity | 0.158 (0.347) [−0.531, 0.848], 0.649 | 0.217 (0.358) [−0.494, 0.929], 0.545 | 0.427 (0.463) [−0.494, 1.349], 0.359 |
| Rainfall seasonality | −1.729 (0.750) [−3.220, −0.238], 0.0235 | −1.651 (0.764) [−3.170, −0.132], 0.0335 | −1.382 (0.810) [−2.992, 0.228], 0.0916 |
| Forest cover | 0.588 (0.546) [−0.497, 1.673], 0.284 | 0.837 (0.568) [−0.293, 1.966], 0.144 | 1.629 (0.629) [0.379, 2.879], 0.0112 |

South America · Climate-adjusted · GMS at α = 0.15. N = 564, blocks = 86, R² = 0.028 / 0.046 / 0.111.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.803 (1.042) [11.730, 15.875], 2.29e-22 | 14.297 (1.151) [12.009, 16.585], 8.31e-21 | 18.110 (1.545) [15.038, 21.182], 1.92e-19 |
| Aridity | −0.209 (0.660) [−1.521, 1.103], 0.752 | −0.138 (0.718) [−1.566, 1.290], 0.848 | 0.460 (1.045) [−1.618, 2.537], 0.661 |
| Rainfall seasonality | −0.649 (1.164) [−2.963, 1.664], 0.578 | −0.477 (1.261) [−2.984, 2.030], 0.706 | −0.476 (1.580) [−3.617, 2.665], 0.764 |
| Forest cover | 1.360 (0.955) [−0.540, 3.259], 0.158 | 2.143 (1.071) [0.014, 4.271], 0.0486 | 4.325 (1.391) [1.559, 7.092], 0.00256 |

South America · Climate-adjusted · GMS at α = 0.30. N = 564, blocks = 86, R² = 0.016 / 0.034 / 0.109.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 15.146 (1.217) [12.725, 17.566], 7.68e-21 | 15.828 (1.367) [13.110, 18.546], 3.7e-19 | 20.856 (2.002) [16.875, 24.836], 7.45e-17 |
| Aridity | −0.073 (0.860) [−1.784, 1.638], 0.933 | −0.039 (0.940) [−1.908, 1.830], 0.967 | 0.462 (1.382) [−2.285, 3.209], 0.739 |
| Rainfall seasonality | −0.106 (1.320) [−2.730, 2.519], 0.936 | 0.160 (1.462) [−2.748, 3.067], 0.913 | 0.421 (2.002) [−3.561, 4.402], 0.834 |
| Forest cover | 1.501 (1.086) [−0.659, 3.660], 0.171 | 2.463 (1.245) [−0.013, 4.939], 0.0512 | 5.684 (1.834) [2.038, 9.330], 0.00263 |

South America · Climate-adjusted · GMS at α = 0.50. N = 564, blocks = 86, R² = 0.011 / 0.028 / 0.099.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 15.660 (1.287) [13.101, 18.219], 2.61e-20 | 16.367 (1.436) [13.511, 19.222], 8.37e-19 | 21.560 (2.099) [17.387, 25.732], 1.45e-16 |
| Aridity | 0.148 (1.008) [−1.856, 2.152], 0.884 | 0.182 (1.090) [−1.985, 2.348], 0.868 | 0.676 (1.542) [−2.390, 3.741], 0.662 |
| Rainfall seasonality | 0.152 (1.367) [−2.567, 2.870], 0.912 | 0.434 (1.510) [−2.569, 3.437], 0.774 | 0.776 (2.079) [−3.358, 4.910], 0.71 |
| Forest cover | 1.447 (1.122) [−0.783, 3.677], 0.201 | 2.418 (1.277) [−0.121, 4.958], 0.0617 | 5.777 (1.890) [2.019, 9.534], 0.00299 |

South America · Climate-adjusted · GMS at α = 1.00. N = 564, blocks = 86, R² = 0.009 / 0.024 / 0.091.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 16.084 (1.362) [13.375, 18.792], 1.31e-19 | 16.791 (1.503) [13.802, 19.780], 2.37e-18 | 21.988 (2.157) [17.698, 26.278], 2.11e-16 |
| Aridity | 0.368 (1.177) [−1.971, 2.708], 0.755 | 0.404 (1.258) [−2.096, 2.904], 0.749 | 0.890 (1.700) [−2.490, 4.271], 0.602 |
| Rainfall seasonality | 0.411 (1.410) [−2.391, 3.214], 0.771 | 0.693 (1.547) [−2.383, 3.769], 0.655 | 1.038 (2.109) [−3.155, 5.231], 0.624 |
| Forest cover | 1.373 (1.150) [−0.915, 3.660], 0.236 | 2.347 (1.297) [−0.233, 4.926], 0.074 | 5.721 (1.899) [1.945, 9.498], 0.00341 |

South America · Fully adjusted · Timing gap. N = 564, blocks = 86, R² = 0.132 / 0.171 / 0.257.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.634 (0.968) [11.710, 15.558], 5.98e-24 | 14.338 (1.113) [12.126, 16.551], 1.09e-21 | 19.524 (1.730) [16.085, 22.964], 1.38e-18 |
| Aridity | −2.678 (0.841) [−4.351, −1.005], 0.00204 | −2.983 (0.944) [−4.860, −1.107], 0.00218 | −3.686 (1.435) [−6.539, −0.833], 0.012 |
| Rainfall seasonality | −2.597 (1.455) [−5.491, 0.296], 0.0779 | −2.732 (1.554) [−5.822, 0.358], 0.0824 | −3.703 (2.064) [−7.807, 0.401], 0.0764 |
| Forest cover | 2.826 (1.105) [0.629, 5.022], 0.0123 | 3.948 (1.278) [1.407, 6.488], 0.00271 | 7.806 (1.958) [3.913, 11.698], 0.000141 |
| Snow fraction | −1.160 (0.915) [−2.979, 0.660], 0.208 | −1.389 (0.938) [−3.255, 0.477], 0.143 | −0.349 (1.298) [−2.931, 2.232], 0.788 |
| log(1 + area) | 0.004 (0.557) [−1.103, 1.112], 0.994 | −0.014 (0.637) [−1.280, 1.252], 0.982 | −0.088 (0.909) [−1.895, 1.719], 0.923 |
| Slope | −2.695 (1.149) [−4.979, −0.411], 0.0213 | −3.143 (1.315) [−5.758, −0.527], 0.0191 | −3.841 (2.014) [−7.845, 0.164], 0.0599 |
| Soil water | −5.649 (1.413) [−8.458, −2.840], 0.000136 | −6.730 (1.414) [−9.541, −3.918], 7.89e-06 | −9.848 (1.656) [−13.141, −6.555], 5.9e-08 |
| Permafrost | 1.541 (0.663) [0.224, 2.859], 0.0224 | 1.260 (0.679) [−0.089, 2.610], 0.0667 | −0.317 (0.844) [−1.995, 1.362], 0.709 |
| log(1 + DOR index) | 0.054 (0.456) [−0.853, 0.960], 0.907 | −0.124 (0.410) [−0.940, 0.692], 0.763 | −0.654 (0.438) [−1.524, 0.217], 0.139 |

South America · Fully adjusted · GMS at α = 0.05. N = 564, blocks = 86, R² = 0.148 / 0.174 / 0.226.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.592 (0.545) [8.509, 10.675], 4.24e-30 | 9.751 (0.556) [8.646, 10.856], 5.58e-30 | 11.608 (0.631) [10.353, 12.863], 2.29e-31 |
| Aridity | −1.004 (0.456) [−1.911, −0.098], 0.0304 | −1.087 (0.461) [−2.003, −0.171], 0.0206 | −1.167 (0.582) [−2.324, −0.010], 0.0482 |
| Rainfall seasonality | −3.088 (0.931) [−4.939, −1.238], 0.00134 | −3.205 (0.917) [−5.028, −1.382], 0.000754 | −3.308 (0.918) [−5.133, −1.482], 0.000529 |
| Forest cover | 1.131 (0.633) [−0.129, 2.391], 0.0778 | 1.429 (0.641) [0.154, 2.704], 0.0284 | 2.311 (0.686) [0.946, 3.676], 0.00114 |
| Snow fraction | −0.977 (0.628) [−2.226, 0.272], 0.124 | −1.286 (0.606) [−2.491, −0.080], 0.0369 | −1.200 (0.546) [−2.286, −0.114], 0.0307 |
| log(1 + area) | −0.065 (0.299) [−0.659, 0.529], 0.829 | −0.041 (0.304) [−0.645, 0.564], 0.894 | −0.058 (0.341) [−0.737, 0.621], 0.866 |
| Slope | −1.023 (0.605) [−2.226, 0.180], 0.0944 | −1.155 (0.607) [−2.362, 0.051], 0.0604 | −1.287 (0.681) [−2.641, 0.067], 0.0622 |
| Soil water | −3.172 (0.958) [−5.077, −1.267], 0.00137 | −3.643 (0.911) [−5.455, −1.831], 0.000136 | −4.486 (0.851) [−6.178, −2.793], 1.02e-06 |
| Permafrost | 0.655 (0.470) [−0.280, 1.591], 0.167 | 0.661 (0.482) [−0.298, 1.620], 0.174 | 0.206 (0.517) [−0.821, 1.233], 0.691 |
| log(1 + DOR index) | 0.268 (0.378) [−0.483, 1.020], 0.48 | 0.221 (0.355) [−0.485, 0.926], 0.535 | 0.101 (0.282) [−0.459, 0.661], 0.72 |

South America · Fully adjusted · GMS at α = 0.15. N = 564, blocks = 86, R² = 0.141 / 0.180 / 0.266.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.803 (0.898) [12.017, 15.588], 2.88e-26 | 14.297 (0.989) [12.331, 16.262], 1.25e-24 | 18.110 (1.330) [15.465, 20.755], 4.6e-23 |
| Aridity | −2.670 (0.813) [−4.288, −1.053], 0.00149 | −2.886 (0.865) [−4.607, −1.166], 0.00126 | −3.163 (1.142) [−5.434, −0.893], 0.00688 |
| Rainfall seasonality | −3.251 (1.408) [−6.051, −0.451], 0.0234 | −3.453 (1.450) [−6.335, −0.570], 0.0195 | −4.506 (1.672) [−7.831, −1.182], 0.00848 |
| Forest cover | 2.640 (1.030) [0.591, 4.689], 0.0122 | 3.531 (1.124) [1.296, 5.765], 0.00231 | 5.998 (1.426) [3.162, 8.833], 6.43e-05 |
| Snow fraction | −1.225 (0.931) [−3.077, 0.626], 0.192 | −1.504 (0.933) [−3.360, 0.352], 0.111 | −0.857 (1.101) [−3.046, 1.332], 0.438 |
| log(1 + area) | −0.031 (0.506) [−1.036, 0.975], 0.952 | −0.033 (0.547) [−1.121, 1.055], 0.952 | −0.011 (0.668) [−1.338, 1.317], 0.987 |
| Slope | −2.399 (1.062) [−4.510, −0.288], 0.0264 | −2.705 (1.152) [−4.996, −0.414], 0.0212 | −2.928 (1.497) [−5.905, 0.049], 0.0538 |
| Soil water | −6.396 (1.469) [−9.316, −3.476], 3.7e-05 | −7.325 (1.431) [−10.170, −4.479], 1.89e-06 | −9.679 (1.450) [−12.562, −6.797], 2.39e-09 |
| Permafrost | 1.407 (0.713) [−0.011, 2.826], 0.0518 | 1.172 (0.731) [−0.282, 2.626], 0.113 | −0.206 (0.864) [−1.924, 1.512], 0.812 |
| log(1 + DOR index) | 0.276 (0.504) [−0.726, 1.277], 0.585 | 0.142 (0.458) [−0.769, 1.054], 0.757 | −0.158 (0.386) [−0.925, 0.608], 0.683 |

South America · Fully adjusted · GMS at α = 0.30. N = 564, blocks = 86, R² = 0.152 / 0.187 / 0.270.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 15.146 (1.010) [13.137, 17.155], 1.37e-25 | 15.828 (1.142) [13.557, 18.099], 1.6e-23 | 20.856 (1.704) [17.467, 24.244], 1.92e-20 |
| Aridity | −3.334 (0.942) [−5.206, −1.461], 0.000653 | −3.633 (1.032) [−5.686, −1.581], 0.000696 | −4.297 (1.470) [−7.220, −1.374], 0.00444 |
| Rainfall seasonality | −3.624 (1.594) [−6.793, −0.455], 0.0255 | −3.773 (1.675) [−7.103, −0.442], 0.0269 | −4.840 (2.095) [−9.006, −0.674], 0.0233 |
| Forest cover | 3.124 (1.161) [0.815, 5.434], 0.0086 | 4.229 (1.304) [1.636, 6.822], 0.00169 | 7.894 (1.884) [4.149, 11.640], 6.78e-05 |
| Snow fraction | −1.438 (1.034) [−3.494, 0.618], 0.168 | −1.683 (1.056) [−3.782, 0.416], 0.115 | −0.748 (1.378) [−3.487, 1.992], 0.589 |
| log(1 + area) | −0.076 (0.580) [−1.229, 1.077], 0.896 | −0.100 (0.652) [−1.396, 1.197], 0.879 | −0.190 (0.886) [−1.950, 1.571], 0.831 |
| Slope | −2.802 (1.199) [−5.186, −0.418], 0.0218 | −3.242 (1.345) [−5.917, −0.567], 0.0181 | −3.822 (1.963) [−7.725, 0.081], 0.0548 |
| Soil water | −8.418 (1.705) [−11.809, −5.028], 3.92e-06 | −9.496 (1.692) [−12.859, −6.132], 2.44e-07 | −12.590 (1.819) [−16.206, −8.973], 7.92e-10 |
| Permafrost | 1.612 (0.881) [−0.139, 3.364], 0.0707 | 1.324 (0.901) [−0.468, 3.116], 0.146 | −0.267 (1.050) [−2.355, 1.820], 0.8 |
| log(1 + DOR index) | 0.410 (0.588) [−0.760, 1.579], 0.488 | 0.237 (0.538) [−0.832, 1.307], 0.66 | −0.263 (0.488) [−1.233, 0.708], 0.592 |

South America · Fully adjusted · GMS at α = 0.50. N = 564, blocks = 86, R² = 0.160 / 0.191 / 0.270.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 15.660 (1.040) [13.593, 17.727], 1.02e-25 | 16.367 (1.173) [14.034, 18.699], 1.07e-23 | 21.560 (1.760) [18.061, 25.058], 1.79e-20 |
| Aridity | −3.558 (0.952) [−5.450, −1.665], 0.000336 | −3.867 (1.044) [−5.943, −1.791], 0.000378 | −4.582 (1.519) [−7.603, −1.561], 0.00338 |
| Rainfall seasonality | −3.962 (1.655) [−7.252, −0.672], 0.0189 | −4.099 (1.739) [−7.557, −0.640], 0.0208 | −5.101 (2.178) [−9.432, −0.770], 0.0215 |
| Forest cover | 3.192 (1.191) [0.824, 5.559], 0.00883 | 4.312 (1.332) [1.664, 6.960], 0.00172 | 8.155 (1.938) [4.301, 12.008], 6.37e-05 |
| Snow fraction | −1.525 (1.064) [−3.641, 0.591], 0.155 | −1.763 (1.090) [−3.930, 0.404], 0.109 | −0.752 (1.429) [−3.594, 2.089], 0.6 |
| log(1 + area) | −0.169 (0.600) [−1.363, 1.025], 0.779 | −0.190 (0.673) [−1.529, 1.149], 0.779 | −0.275 (0.923) [−2.110, 1.560], 0.767 |
| Slope | −2.710 (1.236) [−5.167, −0.253], 0.031 | −3.154 (1.382) [−5.901, −0.407], 0.025 | −3.832 (2.027) [−7.863, 0.199], 0.0621 |
| Soil water | −9.532 (1.804) [−13.119, −5.945], 9.64e-07 | −10.623 (1.795) [−14.193, −7.054], 6.69e-08 | −13.810 (1.934) [−17.654, −9.965], 2.91e-10 |
| Permafrost | 1.560 (0.978) [−0.384, 3.505], 0.114 | 1.285 (1.002) [−0.708, 3.278], 0.203 | −0.294 (1.138) [−2.555, 1.968], 0.797 |
| log(1 + DOR index) | 0.507 (0.630) [−0.746, 1.759], 0.423 | 0.329 (0.579) [−0.821, 1.480], 0.571 | −0.199 (0.523) [−1.239, 0.841], 0.705 |

South America · Fully adjusted · GMS at α = 1.00. N = 564, blocks = 86, R² = 0.170 / 0.199 / 0.274.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 16.084 (1.068) [13.960, 18.207], 1.03e-25 | 16.791 (1.198) [14.409, 19.172], 8.12e-24 | 21.988 (1.778) [18.452, 25.524], 1.08e-20 |
| Aridity | −3.773 (0.953) [−5.669, −1.878], 0.000156 | −4.082 (1.041) [−6.153, −2.011], 0.000179 | −4.797 (1.512) [−7.802, −1.791], 0.0021 |
| Rainfall seasonality | −4.306 (1.708) [−7.701, −0.911], 0.0135 | −4.447 (1.792) [−8.010, −0.883], 0.0151 | −5.435 (2.224) [−9.858, −1.012], 0.0166 |
| Forest cover | 3.222 (1.209) [0.817, 5.627], 0.00924 | 4.345 (1.343) [1.675, 7.014], 0.00173 | 8.204 (1.937) [4.352, 12.055], 5.76e-05 |
| Snow fraction | −1.629 (1.109) [−3.834, 0.576], 0.146 | −1.870 (1.143) [−4.143, 0.402], 0.105 | −0.863 (1.503) [−3.850, 2.125], 0.567 |
| log(1 + area) | −0.291 (0.629) [−1.542, 0.959], 0.644 | −0.314 (0.699) [−1.703, 1.076], 0.655 | −0.400 (0.942) [−2.273, 1.473], 0.672 |
| Slope | −2.551 (1.276) [−5.087, −0.015], 0.0487 | −2.996 (1.415) [−5.809, −0.182], 0.0372 | −3.685 (2.049) [−7.759, 0.388], 0.0756 |
| Soil water | −10.615 (1.926) [−14.444, −6.787], 3.72e-07 | −11.712 (1.924) [−15.538, −7.886], 3.21e-08 | −14.881 (2.062) [−18.981, −10.780], 2.08e-10 |
| Permafrost | 1.526 (1.068) [−0.598, 3.651], 0.157 | 1.248 (1.091) [−0.921, 3.418], 0.256 | −0.319 (1.215) [−2.735, 2.097], 0.793 |
| log(1 + DOR index) | 0.618 (0.689) [−0.751, 1.988], 0.372 | 0.440 (0.637) [−0.826, 1.705], 0.492 | −0.091 (0.563) [−1.212, 1.029], 0.872 |

Europe · Climate-adjusted · Timing gap. N = 871, blocks = 27, R² = 0.240 / 0.366 / 0.441.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.916 (0.674) [11.530, 14.302], 7.43e-17 | 15.871 (0.944) [13.931, 17.812], 1.73e-15 | 33.400 (1.856) [29.584, 37.216], 3.41e-16 |
| Aridity | −2.278 (0.539) [−3.385, −1.171], 0.000256 | −1.577 (0.831) [−3.285, 0.131], 0.0688 | 0.457 (1.944) [−3.538, 4.453], 0.816 |
| Rainfall seasonality | 0.471 (0.752) [−1.075, 2.018], 0.537 | 0.624 (0.999) [−1.430, 2.677], 0.538 | 0.895 (1.515) [−2.220, 4.009], 0.56 |
| Forest cover | −4.564 (0.720) [−6.044, −3.084], 1.03e-06 | −7.316 (1.065) [−9.506, −5.127], 2.72e-07 | −11.928 (1.936) [−15.907, −7.950], 1.62e-06 |

Europe · Climate-adjusted · GMS at α = 0.05. N = 871, blocks = 27, R² = 0.258 / 0.317 / 0.277.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.811 (0.493) [8.798, 10.824], 2.91e-17 | 10.572 (0.575) [9.390, 11.755], 2.05e-16 | 16.188 (0.737) [14.673, 17.703], 2.62e-18 |
| Aridity | −2.029 (0.440) [−2.934, −1.124], 9.46e-05 | −1.234 (0.532) [−2.329, −0.140], 0.0285 | 0.097 (0.814) [−1.576, 1.769], 0.906 |
| Rainfall seasonality | 0.758 (0.529) [−0.328, 1.845], 0.163 | 0.693 (0.588) [−0.515, 1.901], 0.249 | 0.770 (0.545) [−0.349, 1.889], 0.169 |
| Forest cover | −3.269 (0.553) [−4.405, −2.133], 3.07e-06 | −4.061 (0.670) [−5.438, −2.684], 2.09e-06 | −3.940 (0.710) [−5.400, −2.480], 7.95e-06 |

Europe · Climate-adjusted · GMS at α = 0.15. N = 871, blocks = 27, R² = 0.245 / 0.373 / 0.412.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.776 (0.657) [11.426, 14.126], 5.16e-17 | 15.354 (0.894) [13.517, 17.191], 1.03e-15 | 28.095 (1.447) [25.121, 31.069], 5.35e-17 |
| Aridity | −2.251 (0.528) [−3.335, −1.166], 0.000233 | −1.549 (0.789) [−3.172, 0.073], 0.0605 | 0.899 (1.542) [−2.271, 4.069], 0.565 |
| Rainfall seasonality | 0.633 (0.735) [−0.879, 2.145], 0.397 | 0.783 (0.947) [−1.163, 2.730], 0.415 | 0.658 (1.110) [−1.624, 2.939], 0.559 |
| Forest cover | −4.540 (0.699) [−5.977, −3.104], 6.9e-07 | −6.996 (1.014) [−9.080, −4.913], 2.51e-07 | −8.470 (1.495) [−11.542, −5.398], 5.83e-06 |

Europe · Climate-adjusted · GMS at α = 0.30. N = 871, blocks = 27, R² = 0.222 / 0.355 / 0.444.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.193 (0.685) [11.785, 14.601], 6.54e-17 | 16.130 (0.947) [14.183, 18.077], 1.28e-15 | 33.388 (1.834) [29.619, 37.158], 2.56e-16 |
| Aridity | −1.987 (0.547) [−3.110, −0.863], 0.0012 | −1.303 (0.828) [−3.005, 0.400], 0.128 | 0.712 (1.918) [−3.231, 4.655], 0.713 |
| Rainfall seasonality | 0.518 (0.759) [−1.042, 2.079], 0.501 | 0.680 (1.001) [−1.377, 2.737], 0.503 | 0.936 (1.493) [−2.133, 4.006], 0.536 |
| Forest cover | −4.634 (0.719) [−6.111, −3.156], 7.85e-07 | −7.379 (1.058) [−9.553, −5.205], 2.08e-07 | −11.806 (1.908) [−15.727, −7.884], 1.52e-06 |

Europe · Climate-adjusted · GMS at α = 0.50. N = 871, blocks = 27, R² = 0.214 / 0.350 / 0.444.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.292 (0.689) [11.876, 14.707], 6.22e-17 | 16.242 (0.947) [14.296, 18.189], 1.08e-15 | 33.758 (1.848) [29.960, 37.557], 2.36e-16 |
| Aridity | −1.872 (0.551) [−3.005, −0.738], 0.00221 | −1.177 (0.829) [−2.881, 0.526], 0.167 | 0.846 (1.932) [−3.124, 4.816], 0.665 |
| Rainfall seasonality | 0.485 (0.755) [−1.068, 2.038], 0.526 | 0.642 (0.998) [−1.409, 2.694], 0.525 | 0.918 (1.511) [−2.188, 4.024], 0.549 |
| Forest cover | −4.640 (0.719) [−6.117, −3.163], 7.63e-07 | −7.392 (1.055) [−9.561, −5.223], 1.94e-07 | −12.004 (1.920) [−15.950, −8.057], 1.29e-06 |

Europe · Climate-adjusted · GMS at α = 1.00. N = 871, blocks = 27, R² = 0.211 / 0.349 / 0.446.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.341 (0.687) [11.928, 14.754], 5.4e-17 | 16.296 (0.943) [14.357, 18.234], 9.01e-16 | 33.826 (1.842) [30.041, 37.612], 2.07e-16 |
| Aridity | −1.811 (0.550) [−2.942, −0.681], 0.00285 | −1.111 (0.825) [−2.807, 0.585], 0.19 | 0.928 (1.928) [−3.034, 4.891], 0.634 |
| Rainfall seasonality | 0.464 (0.749) [−1.075, 2.003], 0.541 | 0.617 (0.992) [−1.422, 2.656], 0.54 | 0.893 (1.506) [−2.202, 3.988], 0.558 |
| Forest cover | −4.652 (0.715) [−6.121, −3.183], 6.71e-07 | −7.405 (1.051) [−9.564, −5.245], 1.75e-07 | −12.020 (1.916) [−15.959, −8.082], 1.22e-06 |

Europe · Fully adjusted · Timing gap. N = 871, blocks = 27, R² = 0.311 / 0.479 / 0.707.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.916 (0.581) [11.722, 14.110], 1.92e-18 | 15.871 (0.640) [14.556, 17.187], 1.27e-19 | 33.400 (0.789) [31.778, 35.022], 1.63e-25 |
| Aridity | −10.496 (1.971) [−14.547, −6.445], 1.42e-05 | −13.322 (2.381) [−18.217, −8.427], 7.06e-06 | −17.886 (3.481) [−25.040, −10.731], 2.33e-05 |
| Rainfall seasonality | 0.737 (0.598) [−0.492, 1.967], 0.229 | 0.809 (0.737) [−0.706, 2.323], 0.283 | 0.845 (1.031) [−1.274, 2.963], 0.42 |
| Forest cover | −0.341 (0.933) [−2.260, 1.578], 0.718 | 0.118 (1.055) [−2.049, 2.286], 0.912 | 1.492 (1.412) [−1.411, 4.394], 0.3 |
| Snow fraction | −1.113 (0.647) [−2.443, 0.216], 0.097 | −2.747 (0.728) [−4.244, −1.250], 0.000844 | −5.689 (1.433) [−8.636, −2.743], 0.000506 |
| log(1 + area) | −0.826 (0.362) [−1.569, −0.082], 0.0309 | −0.725 (0.364) [−1.473, 0.023], 0.0569 | −0.606 (0.369) [−1.364, 0.152], 0.112 |
| Slope | −1.868 (1.103) [−4.135, 0.398], 0.102 | −4.130 (1.114) [−6.419, −1.840], 0.000996 | −8.581 (1.402) [−11.464, −5.699], 1.81e-06 |
| Soil water | −8.267 (2.210) [−12.810, −3.724], 0.000916 | −10.281 (2.776) [−15.988, −4.574], 0.00101 | −13.575 (3.973) [−21.742, −5.407], 0.0021 |
| Permafrost | 1.506 (0.362) [0.761, 2.250], 0.000312 | 0.719 (0.427) [−0.159, 1.598], 0.104 | −1.808 (0.732) [−3.312, −0.303], 0.0204 |
| log(1 + DOR index) | −0.774 (0.252) [−1.292, −0.255], 0.00498 | −0.564 (0.265) [−1.107, −0.020], 0.0428 | −0.065 (0.362) [−0.809, 0.680], 0.86 |

Europe · Fully adjusted · GMS at α = 0.05. N = 871, blocks = 27, R² = 0.335 / 0.443 / 0.574.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.811 (0.412) [8.964, 10.658], 3.54e-19 | 10.572 (0.393) [9.764, 11.381], 1.7e-20 | 16.188 (0.335) [15.500, 16.876], 5.28e-27 |
| Aridity | −8.482 (1.534) [−11.635, −5.329], 8.35e-06 | −8.346 (1.470) [−11.367, −5.325], 5.66e-06 | −5.662 (1.273) [−8.278, −3.047], 0.000144 |
| Rainfall seasonality | 0.877 (0.419) [0.016, 1.738], 0.0461 | 0.792 (0.443) [−0.119, 1.702], 0.0856 | 0.787 (0.381) [0.004, 1.570], 0.049 |
| Forest cover | −0.236 (0.630) [−1.531, 1.059], 0.711 | 0.409 (0.590) [−0.804, 1.622], 0.495 | 1.065 (0.511) [0.016, 2.114], 0.0469 |
| Snow fraction | −0.723 (0.433) [−1.613, 0.168], 0.107 | −1.549 (0.454) [−2.482, −0.616], 0.00211 | −2.505 (0.480) [−3.492, −1.517], 1.92e-05 |
| log(1 + area) | −0.598 (0.258) [−1.129, −0.068], 0.0286 | −0.522 (0.245) [−1.026, −0.017], 0.0432 | −0.493 (0.197) [−0.899, −0.088], 0.019 |
| Slope | −1.110 (0.725) [−2.600, 0.379], 0.138 | −2.589 (0.661) [−3.949, −1.230], 0.000582 | −3.590 (0.576) [−4.774, −2.407], 1.35e-06 |
| Soil water | −6.313 (1.614) [−9.630, −2.996], 0.000588 | −6.170 (1.619) [−9.498, −2.843], 0.000763 | −3.528 (1.325) [−6.253, −0.804], 0.0131 |
| Permafrost | −0.055 (0.213) [−0.492, 0.382], 0.798 | 0.341 (0.252) [−0.177, 0.858], 0.188 | −0.582 (0.244) [−1.084, −0.081], 0.0245 |
| log(1 + DOR index) | −0.438 (0.202) [−0.853, −0.024], 0.039 | −0.305 (0.182) [−0.680, 0.070], 0.106 | −0.127 (0.220) [−0.580, 0.326], 0.569 |

Europe · Fully adjusted · GMS at α = 0.15. N = 871, blocks = 27, R² = 0.318 / 0.490 / 0.710.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.776 (0.563) [11.620, 13.932], 1.13e-18 | 15.354 (0.597) [14.128, 16.581], 5.04e-20 | 28.095 (0.579) [26.904, 29.286], 5.01e-27 |
| Aridity | −10.468 (1.920) [−14.415, −6.522], 1.02e-05 | −12.823 (2.244) [−17.434, −8.211], 5.15e-06 | −12.142 (2.504) [−17.290, −6.994], 5.01e-05 |
| Rainfall seasonality | 0.890 (0.575) [−0.293, 2.072], 0.134 | 0.963 (0.689) [−0.454, 2.380], 0.174 | 0.619 (0.740) [−0.902, 2.140], 0.41 |
| Forest cover | −0.395 (0.884) [−2.211, 1.422], 0.659 | 0.125 (0.970) [−1.870, 2.119], 0.899 | 1.810 (1.012) [−0.270, 3.891], 0.0854 |
| Snow fraction | −1.052 (0.654) [−2.395, 0.292], 0.12 | −2.639 (0.714) [−4.106, −1.172], 0.00102 | −4.648 (1.107) [−6.924, −2.373], 0.000278 |
| log(1 + area) | −0.805 (0.355) [−1.535, −0.075], 0.0319 | −0.692 (0.347) [−1.405, 0.021], 0.0565 | −0.546 (0.291) [−1.144, 0.052], 0.0718 |
| Slope | −1.787 (1.053) [−3.951, 0.376], 0.101 | −3.902 (1.035) [−6.029, −1.775], 0.000848 | −6.924 (1.097) [−9.179, −4.669], 1.11e-06 |
| Soil water | −8.287 (2.152) [−12.712, −3.863], 0.00069 | −9.928 (2.615) [−15.304, −4.552], 0.000795 | −9.044 (2.777) [−14.753, −3.335], 0.00313 |
| Permafrost | 1.385 (0.330) [0.708, 2.062], 0.000275 | 0.739 (0.408) [−0.098, 1.577], 0.0812 | −1.254 (0.589) [−2.465, −0.043], 0.043 |
| log(1 + DOR index) | −0.761 (0.251) [−1.277, −0.245], 0.00542 | −0.520 (0.253) [−1.040, 0.001], 0.0502 | 0.006 (0.286) [−0.583, 0.594], 0.984 |

Europe · Fully adjusted · GMS at α = 0.30. N = 871, blocks = 27, R² = 0.289 / 0.462 / 0.706.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.193 (0.591) [11.978, 14.407], 1.73e-18 | 16.130 (0.648) [14.799, 17.462], 1.15e-19 | 33.388 (0.781) [31.784, 34.993], 1.25e-25 |
| Aridity | −10.095 (2.003) [−14.212, −5.978], 3.02e-05 | −12.945 (2.390) [−17.857, −8.033], 1.12e-05 | −17.326 (3.400) [−24.315, −10.338], 2.61e-05 |
| Rainfall seasonality | 0.797 (0.607) [−0.451, 2.044], 0.201 | 0.877 (0.741) [−0.647, 2.401], 0.248 | 0.892 (1.013) [−1.190, 2.975], 0.386 |
| Forest cover | −0.525 (0.931) [−2.438, 1.388], 0.577 | −0.054 (1.056) [−2.225, 2.118], 0.96 | 1.374 (1.393) [−1.489, 4.237], 0.333 |
| Snow fraction | −1.129 (0.728) [−2.625, 0.367], 0.133 | −2.765 (0.796) [−4.402, −1.128], 0.00182 | −5.645 (1.433) [−8.590, −2.699], 0.000548 |
| log(1 + area) | −0.842 (0.394) [−1.652, −0.033], 0.042 | −0.737 (0.393) [−1.545, 0.071], 0.0721 | −0.601 (0.376) [−1.373, 0.172], 0.122 |
| Slope | −1.678 (1.161) [−4.064, 0.708], 0.16 | −3.943 (1.165) [−6.337, −1.549], 0.00227 | −8.321 (1.410) [−11.220, −5.423], 3.18e-06 |
| Soil water | −8.248 (2.259) [−12.892, −3.604], 0.00115 | −10.269 (2.806) [−16.036, −4.501], 0.00113 | −13.401 (3.894) [−21.405, −5.397], 0.00197 |
| Permafrost | 1.512 (0.369) [0.753, 2.271], 0.000367 | 0.726 (0.433) [−0.163, 1.615], 0.105 | −1.795 (0.731) [−3.298, −0.292], 0.0211 |
| log(1 + DOR index) | −0.796 (0.260) [−1.330, −0.261], 0.00507 | −0.587 (0.271) [−1.144, −0.030], 0.0397 | −0.058 (0.353) [−0.785, 0.668], 0.87 |

Europe · Fully adjusted · GMS at α = 0.50. N = 871, blocks = 27, R² = 0.279 / 0.452 / 0.698.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.292 (0.596) [12.067, 14.516], 1.77e-18 | 16.242 (0.652) [14.901, 17.583], 1.16e-19 | 33.758 (0.793) [32.129, 35.388], 1.41e-25 |
| Aridity | −9.856 (2.016) [−14.000, −5.712], 4.51e-05 | −12.695 (2.396) [−17.619, −7.770], 1.53e-05 | −17.333 (3.449) [−24.423, −10.242], 3.15e-05 |
| Rainfall seasonality | 0.770 (0.607) [−0.478, 2.019], 0.216 | 0.847 (0.741) [−0.677, 2.370], 0.264 | 0.887 (1.025) [−1.220, 2.994], 0.395 |
| Forest cover | −0.601 (0.929) [−2.510, 1.307], 0.523 | −0.139 (1.057) [−2.311, 2.034], 0.897 | 1.255 (1.417) [−1.658, 4.167], 0.384 |
| Snow fraction | −1.163 (0.759) [−2.724, 0.398], 0.138 | −2.796 (0.824) [−4.490, −1.102], 0.00222 | −5.731 (1.453) [−8.717, −2.745], 0.000539 |
| log(1 + area) | −0.861 (0.405) [−1.695, −0.028], 0.0432 | −0.758 (0.403) [−1.587, 0.071], 0.0713 | −0.631 (0.393) [−1.438, 0.176], 0.12 |
| Slope | −1.567 (1.188) [−4.008, 0.874], 0.199 | −3.832 (1.191) [−6.281, −1.383], 0.00346 | −8.292 (1.435) [−11.241, −5.343], 4.36e-06 |
| Soil water | −8.165 (2.276) [−12.844, −3.487], 0.00136 | −10.185 (2.821) [−15.985, −4.386], 0.00128 | −13.544 (3.976) [−21.716, −5.372], 0.00215 |
| Permafrost | 1.516 (0.370) [0.756, 2.276], 0.000361 | 0.729 (0.433) [−0.160, 1.619], 0.104 | −1.802 (0.730) [−3.302, −0.303], 0.0204 |
| log(1 + DOR index) | −0.798 (0.263) [−1.339, −0.257], 0.00547 | −0.589 (0.274) [−1.152, −0.027], 0.0408 | −0.095 (0.361) [−0.837, 0.647], 0.795 |

Europe · Fully adjusted · GMS at α = 1.00. N = 871, blocks = 27, R² = 0.274 / 0.449 / 0.697.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.341 (0.597) [12.113, 14.569], 1.71e-18 | 16.296 (0.653) [14.954, 17.638], 1.08e-19 | 33.826 (0.790) [32.202, 35.451], 1.23e-25 |
| Aridity | −9.688 (1.998) [−13.794, −5.582], 5e-05 | −12.515 (2.367) [−17.381, −7.649], 1.58e-05 | −17.110 (3.411) [−24.122, −10.098], 3.23e-05 |
| Rainfall seasonality | 0.754 (0.603) [−0.487, 1.994], 0.223 | 0.825 (0.735) [−0.686, 2.336], 0.272 | 0.867 (1.016) [−1.222, 2.955], 0.401 |
| Forest cover | −0.669 (0.925) [−2.570, 1.232], 0.476 | −0.209 (1.050) [−2.368, 1.950], 0.844 | 1.168 (1.407) [−1.725, 4.061], 0.414 |
| Snow fraction | −1.178 (0.761) [−2.743, 0.387], 0.134 | −2.811 (0.823) [−4.502, −1.120], 0.00209 | −5.748 (1.449) [−8.726, −2.771], 0.000508 |
| log(1 + area) | −0.870 (0.409) [−1.710, −0.030], 0.0429 | −0.769 (0.406) [−1.604, 0.066], 0.0695 | −0.648 (0.393) [−1.456, 0.160], 0.111 |
| Slope | −1.507 (1.195) [−3.962, 0.949], 0.219 | −3.768 (1.200) [−6.234, −1.302], 0.00417 | −8.220 (1.442) [−11.185, −5.255], 5.38e-06 |
| Soil water | −8.075 (2.254) [−12.708, −3.442], 0.00137 | −10.091 (2.792) [−15.830, −4.352], 0.00127 | −13.424 (3.942) [−21.528, −5.320], 0.00216 |
| Permafrost | 1.518 (0.366) [0.765, 2.271], 0.000322 | 0.731 (0.427) [−0.147, 1.610], 0.0989 | −1.798 (0.725) [−3.288, −0.308], 0.0199 |
| log(1 + DOR index) | −0.806 (0.264) [−1.348, −0.263], 0.00516 | −0.596 (0.274) [−1.159, −0.032], 0.0391 | −0.100 (0.360) [−0.839, 0.640], 0.784 |

Oceania · Climate-adjusted · Timing gap. N = 148, blocks = 43, R² = 0.533 / 0.489 / 0.192.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 33.607 (0.964) [31.661, 35.553], 1.26e-32 | 35.329 (0.898) [33.518, 37.140], 8.8e-35 | 43.865 (0.903) [42.044, 45.687], 1.51e-38 |
| Aridity | 2.241 (1.240) [−0.261, 4.742], 0.0778 | 1.850 (1.185) [−0.542, 4.242], 0.126 | 0.350 (1.132) [−1.934, 2.634], 0.759 |
| Rainfall seasonality | 6.795 (0.905) [4.969, 8.622], 2.74e-09 | 6.343 (0.904) [4.519, 8.167], 1.37e-08 | 3.682 (0.950) [1.765, 5.600], 0.000368 |
| Forest cover | −3.104 (1.230) [−5.585, −0.623], 0.0155 | −2.837 (1.239) [−5.338, −0.336], 0.0272 | −1.212 (1.290) [−3.814, 1.390], 0.353 |

Oceania · Climate-adjusted · GMS at α = 0.05. N = 148, blocks = 43, R² = 0.586 / 0.593 / 0.614.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 23.365 (1.161) [21.022, 25.708], 3.48e-23 | 23.924 (1.138) [21.626, 26.221], 6.59e-24 | 27.329 (1.006) [25.299, 29.358], 2.81e-28 |
| Aridity | 6.745 (0.947) [4.834, 8.656], 9.69e-09 | 6.715 (0.952) [4.794, 8.636], 1.22e-08 | 6.627 (1.143) [4.320, 8.934], 7.76e-07 |
| Rainfall seasonality | 1.219 (0.796) [−0.388, 2.825], 0.133 | 1.061 (0.805) [−0.564, 2.686], 0.195 | −0.104 (0.856) [−1.831, 1.622], 0.904 |
| Forest cover | −2.497 (0.925) [−4.363, −0.630], 0.00996 | −2.569 (0.906) [−4.397, −0.740], 0.00701 | −2.971 (1.033) [−5.055, −0.886], 0.0063 |

Oceania · Climate-adjusted · GMS at α = 0.15. N = 148, blocks = 43, R² = 0.645 / 0.632 / 0.571.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 36.494 (1.111) [34.253, 38.736], 1.37e-31 | 37.777 (1.077) [35.602, 39.951], 9.84e-33 | 44.174 (0.976) [42.203, 46.144], 2.91e-37 |
| Aridity | 7.201 (1.426) [4.323, 10.080], 9.09e-06 | 6.936 (1.369) [4.173, 9.700], 8.62e-06 | 6.222 (1.408) [3.382, 9.063], 6.81e-05 |
| Rainfall seasonality | 3.723 (0.922) [1.861, 5.584], 0.000226 | 3.371 (0.930) [1.494, 5.249], 0.000778 | 1.271 (0.986) [−0.719, 3.261], 0.204 |
| Forest cover | −4.191 (1.150) [−6.511, −1.871], 0.000729 | −4.032 (1.137) [−6.327, −1.736], 0.00098 | −3.480 (1.262) [−6.027, −0.934], 0.00856 |

Oceania · Climate-adjusted · GMS at α = 0.30. N = 148, blocks = 43, R² = 0.663 / 0.645 / 0.524.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 42.851 (1.205) [40.419, 45.283], 5.57e-33 | 44.566 (1.143) [42.260, 46.872], 1.28e-34 | 53.108 (1.063) [50.962, 55.254], 4.89e-39 |
| Aridity | 7.708 (2.052) [3.567, 11.850], 0.000525 | 7.317 (1.960) [3.361, 11.273], 0.000563 | 5.864 (1.721) [2.390, 9.338], 0.00146 |
| Rainfall seasonality | 5.410 (1.123) [3.144, 7.675], 1.91e-05 | 4.934 (1.132) [2.649, 7.219], 8.3e-05 | 2.127 (1.160) [−0.213, 4.468], 0.0737 |
| Forest cover | −5.635 (1.515) [−8.693, −2.577], 0.000587 | −5.461 (1.519) [−8.527, −2.395], 0.000846 | −4.308 (1.534) [−7.403, −1.213], 0.00751 |

Oceania · Climate-adjusted · GMS at α = 0.50. N = 148, blocks = 43, R² = 0.665 / 0.649 / 0.539.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 45.374 (1.268) [42.815, 47.934], 4.35e-33 | 47.136 (1.198) [44.717, 49.555], 9.09e-35 | 55.962 (1.103) [53.736, 58.188], 2.56e-39 |
| Aridity | 8.119 (2.408) [3.259, 12.979], 0.00161 | 7.725 (2.314) [3.056, 12.394], 0.00177 | 6.242 (2.046) [2.113, 10.370], 0.00394 |
| Rainfall seasonality | 5.460 (1.180) [3.079, 7.841], 3.54e-05 | 4.980 (1.191) [2.577, 7.383], 0.000143 | 2.134 (1.233) [−0.355, 4.623], 0.0909 |
| Forest cover | −6.291 (1.681) [−9.682, −2.899], 0.000546 | −6.108 (1.681) [−9.501, −2.714], 0.000758 | −4.901 (1.708) [−8.349, −1.454], 0.00642 |

Oceania · Climate-adjusted · GMS at α = 1.00. N = 148, blocks = 43, R² = 0.669 / 0.656 / 0.565.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 47.525 (1.377) [44.747, 50.303], 1.84e-32 | 49.297 (1.294) [46.686, 51.909], 3.34e-34 | 58.068 (1.111) [55.825, 60.311], 7.62e-40 |
| Aridity | 8.473 (2.729) [2.966, 13.979], 0.0034 | 8.081 (2.627) [2.780, 13.382], 0.00368 | 6.586 (2.297) [1.949, 11.222], 0.00646 |
| Rainfall seasonality | 5.306 (1.241) [2.801, 7.811], 0.000108 | 4.822 (1.247) [2.305, 7.338], 0.000377 | 2.011 (1.259) [−0.530, 4.551], 0.118 |
| Forest cover | −7.076 (1.855) [−10.821, −3.332], 0.000442 | −6.881 (1.844) [−10.601, −3.160], 0.000565 | −5.553 (1.799) [−9.183, −1.923], 0.00357 |

Oceania · Fully adjusted · Timing gap. N = 148, blocks = 43, R² = 0.564 / 0.519 / 0.220.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 33.607 (—) | 35.329 (—) | 43.865 (—) |
| Aridity | −0.164 (1.028) [−2.238, 1.911], 0.874 | −0.039 (0.970) [−1.996, 1.918], 0.968 | 0.214 (1.030) [−1.864, 2.293], 0.836 |
| Rainfall seasonality | 5.307 (1.124) [3.039, 7.575], 2.62e-05 | 4.998 (1.110) [2.759, 7.237], 5.23e-05 | 2.992 (1.102) [0.769, 5.216], 0.00955 |
| Forest cover | −1.009 (1.817) [−4.675, 2.657], 0.582 | −0.889 (1.910) [−4.743, 2.965], 0.644 | −0.060 (2.187) [−4.474, 4.353], 0.978 |
| log(1 + area) | 1.106 (0.639) [−0.183, 2.395], 0.0908 | 0.977 (0.602) [−0.238, 2.192], 0.112 | 0.609 (0.609) [−0.619, 1.838], 0.323 |
| Slope | −2.349 (1.334) [−5.041, 0.342], 0.0854 | −2.512 (1.518) [−5.576, 0.552], 0.105 | −2.394 (2.139) [−6.709, 1.922], 0.269 |
| Soil water | −3.005 (1.768) [−6.572, 0.562], 0.0965 | −2.187 (1.788) [−5.795, 1.421], 0.228 | 0.438 (2.180) [−3.961, 4.837], 0.842 |
| log(1 + DOR index) | −0.220 (—) | −0.127 (—) | 0.176 (—) |

Oceania · Fully adjusted · GMS at α = 0.05. N = 148, blocks = 43, R² = 0.597 / 0.605 / 0.635.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 23.365 (—) | 23.924 (—) | 27.329 (—) |
| Aridity | 6.872 (1.739) [3.361, 10.382], 0.000293 | 6.740 (1.722) [3.266, 10.214], 0.000326 | 5.835 (1.658) [2.489, 9.181], 0.00105 |
| Rainfall seasonality | 0.811 (1.046) [−1.300, 2.922], 0.443 | 0.597 (1.053) [−1.528, 2.723], 0.574 | −0.961 (1.077) [−3.135, 1.214], 0.378 |
| Forest cover | −2.123 (1.426) [−5.002, 0.755], 0.144 | −2.089 (1.385) [−4.884, 0.707], 0.139 | −1.828 (1.386) [−4.624, 0.968], 0.194 |
| log(1 + area) | 0.490 (0.727) [−0.978, 1.957], 0.504 | 0.364 (0.726) [−1.102, 1.829], 0.619 | −0.024 (0.684) [−1.404, 1.356], 0.972 |
| Slope | −1.406 (1.030) [−3.485, 0.674], 0.18 | −1.533 (0.980) [−3.510, 0.444], 0.125 | −2.149 (0.870) [−3.904, −0.394], 0.0176 |
| Soil water | 0.644 (2.821) [−5.048, 6.336], 0.82 | 0.505 (2.841) [−5.227, 6.238], 0.86 | −0.646 (2.851) [−6.400, 5.108], 0.822 |
| log(1 + DOR index) | −0.903 (—) | −0.872 (—) | −0.750 (—) |

Oceania · Fully adjusted · GMS at α = 0.15. N = 148, blocks = 43, R² = 0.663 / 0.650 / 0.597.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 36.494 (—) | 37.777 (—) | 44.174 (—) |
| Aridity | 4.652 (1.400) [1.827, 7.477], 0.00185 | 4.793 (1.397) [1.974, 7.612], 0.00136 | 4.456 (1.460) [1.509, 7.404], 0.00394 |
| Rainfall seasonality | 2.287 (1.224) [−0.183, 4.756], 0.0687 | 2.026 (1.229) [−0.453, 4.505], 0.107 | −0.028 (1.227) [−2.504, 2.447], 0.982 |
| Forest cover | −2.292 (1.684) [−5.690, 1.106], 0.181 | −2.222 (1.676) [−5.605, 1.162], 0.192 | −1.620 (1.774) [−5.199, 1.959], 0.366 |
| log(1 + area) | 0.553 (0.711) [−0.882, 1.988], 0.441 | 0.474 (0.688) [−0.915, 1.862], 0.495 | 0.093 (0.655) [−1.229, 1.414], 0.888 |
| Slope | −1.994 (1.301) [−4.620, 0.631], 0.133 | −2.199 (1.339) [−4.901, 0.504], 0.108 | −2.648 (1.531) [−5.737, 0.441], 0.091 |
| Soil water | −3.344 (2.220) [−7.825, 1.137], 0.14 | −2.676 (2.329) [−7.376, 2.024], 0.257 | −2.027 (2.641) [−7.357, 3.303], 0.447 |
| log(1 + DOR index) | −0.697 (—) | −0.653 (—) | −0.499 (—) |

Oceania · Fully adjusted · GMS at α = 0.30. N = 148, blocks = 43, R² = 0.694 / 0.675 / 0.555.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 42.851 (—) | 44.566 (—) | 53.108 (—) |
| Aridity | 2.761 (1.417) [−0.098, 5.621], 0.058 | 2.853 (1.348) [0.133, 5.574], 0.0403 | 2.876 (1.351) [0.149, 5.603], 0.0392 |
| Rainfall seasonality | 3.004 (1.385) [0.208, 5.800], 0.0358 | 2.651 (1.389) [−0.152, 5.453], 0.0632 | 0.384 (1.386) [−2.414, 3.182], 0.783 |
| Forest cover | −2.327 (1.952) [−6.266, 1.611], 0.24 | −2.267 (2.014) [−6.332, 1.798], 0.267 | −1.756 (2.165) [−6.125, 2.614], 0.422 |
| log(1 + area) | 0.667 (0.763) [−0.873, 2.207], 0.387 | 0.513 (0.721) [−0.942, 1.969], 0.48 | 0.100 (0.660) [−1.233, 1.432], 0.881 |
| Slope | −2.669 (1.609) [−5.916, 0.578], 0.105 | −2.879 (1.773) [−6.457, 0.699], 0.112 | −2.851 (2.302) [−7.496, 1.795], 0.222 |
| Soil water | −6.870 (2.157) [−11.223, −2.517], 0.00273 | −6.091 (2.152) [−10.434, −1.748], 0.0071 | −3.874 (2.408) [−8.733, 0.985], 0.115 |
| log(1 + DOR index) | −0.624 (—) | −0.535 (—) | −0.286 (—) |

Oceania · Fully adjusted · GMS at α = 0.50. N = 148, blocks = 43, R² = 0.701 / 0.685 / 0.578.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 45.374 (—) | 47.136 (—) | 55.962 (—) |
| Aridity | 1.921 (1.588) [−1.283, 5.125], 0.233 | 2.005 (1.510) [−1.043, 5.052], 0.192 | 2.026 (1.457) [−0.914, 4.967], 0.172 |
| Rainfall seasonality | 2.630 (1.435) [−0.265, 5.525], 0.0739 | 2.270 (1.439) [−0.633, 5.173], 0.122 | −0.067 (1.437) [−2.967, 2.832], 0.963 |
| Forest cover | −2.382 (2.013) [−6.443, 1.680], 0.243 | −2.312 (2.078) [−6.505, 1.882], 0.272 | −1.683 (2.272) [−6.267, 2.901], 0.463 |
| log(1 + area) | 0.606 (0.819) [−1.046, 2.259], 0.463 | 0.469 (0.766) [−1.078, 2.016], 0.544 | 0.066 (0.669) [−1.284, 1.416], 0.922 |
| Slope | −2.730 (1.715) [−6.191, 0.731], 0.119 | −2.938 (1.876) [−6.724, 0.849], 0.125 | −3.072 (2.428) [−7.973, 1.828], 0.213 |
| Soil water | −8.793 (2.316) [−13.467, −4.119], 0.000466 | −8.021 (2.266) [−12.594, −3.447], 0.000996 | −5.718 (2.387) [−10.535, −0.901], 0.0211 |
| log(1 + DOR index) | −0.608 (—) | −0.528 (—) | −0.251 (—) |

Oceania · Fully adjusted · GMS at α = 1.00. N = 148, blocks = 43, R² = 0.713 / 0.700 / 0.613.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 47.525 (—) | 49.297 (—) | 58.068 (—) |
| Aridity | 1.227 (1.710) [−2.224, 4.678], 0.477 | 1.311 (1.626) [−1.970, 4.592], 0.425 | 1.395 (1.535) [−1.704, 4.493], 0.369 |
| Rainfall seasonality | 2.021 (1.492) [−0.991, 5.032], 0.183 | 1.661 (1.488) [−1.343, 4.665], 0.271 | −0.583 (1.452) [−3.513, 2.347], 0.69 |
| Forest cover | −2.532 (2.050) [−6.669, 1.605], 0.224 | −2.454 (2.101) [−6.694, 1.787], 0.249 | −1.788 (2.234) [−6.297, 2.721], 0.428 |
| log(1 + area) | 0.657 (0.869) [−1.098, 2.411], 0.454 | 0.520 (0.810) [−1.115, 2.154], 0.525 | 0.129 (0.679) [−1.241, 1.499], 0.85 |
| Slope | −3.122 (1.730) [−6.614, 0.369], 0.0783 | −3.312 (1.869) [−7.084, 0.461], 0.0837 | −3.317 (2.365) [−8.090, 1.457], 0.168 |
| Soil water | −10.302 (2.478) [−15.303, −5.301], 0.000155 | −9.539 (2.393) [−14.369, −4.709], 0.000263 | −7.155 (2.386) [−11.971, −2.339], 0.00455 |
| log(1 + DOR index) | −0.687 (—) | −0.593 (—) | −0.287 (—) |

<0.60 · Aridity-stratified · Timing gap. N = 502, blocks = 66, R² = 0.389 / 0.697 / 0.872.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 14.722 (0.980) [12.764, 16.679], 8.16e-23 | 16.823 (0.952) [14.922, 18.724], 1.62e-26 | 32.039 (1.071) [29.900, 34.177], 1e-39 |
| Forest cover | −4.583 (1.111) [−6.802, −2.363], 0.000108 | −5.042 (1.008) [−7.054, −3.030], 4.52e-06 | −4.602 (1.095) [−6.789, −2.415], 8.23e-05 |
| Rainfall seasonality | 1.591 (1.003) [−0.412, 3.594], 0.118 | 2.903 (0.943) [1.021, 4.786], 0.00303 | 4.681 (1.128) [2.429, 6.933], 9.84e-05 |
| Snow fraction | −1.864 (1.262) [−4.384, 0.657], 0.145 | −4.528 (1.088) [−6.702, −2.355], 9.5e-05 | −9.241 (1.288) [−11.813, −6.669], 8.49e-10 |
| Slope | −0.850 (1.242) [−3.331, 1.630], 0.496 | −3.301 (1.118) [−5.534, −1.067], 0.00439 | −9.162 (1.104) [−11.367, −6.958], 8.51e-12 |
| North America contrast | 8.916 (2.541) [3.841, 13.992], 0.000823 | 10.698 (2.570) [5.565, 15.831], 9.45e-05 | 13.418 (2.956) [7.515, 19.321], 2.5e-05 |
| Oceania contrast | 13.837 (2.417) [9.010, 18.664], 2.86e-07 | 13.877 (2.363) [9.157, 18.596], 1.61e-07 | 10.142 (2.740) [4.669, 15.615], 0.000444 |
| South America contrast | 0.668 (2.325) [−3.976, 5.312], 0.775 | −2.047 (2.280) [−6.600, 2.506], 0.373 | −8.739 (2.488) [−13.708, −3.771], 0.000812 |

<0.60 · Aridity-stratified · GMS at α = 0.05. N = 502, blocks = 66, R² = 0.453 / 0.655 / 0.769.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 11.068 (0.772) [9.525, 12.610], 8.65e-22 | 10.524 (0.650) [9.225, 11.823], 1.75e-24 | 15.451 (0.511) [14.431, 16.471], 5.22e-40 |
| Forest cover | −3.153 (0.645) [−4.441, −1.865], 6.97e-06 | −3.483 (0.557) [−4.596, −2.370], 3.56e-08 | −1.424 (0.529) [−2.481, −0.368], 0.00903 |
| Rainfall seasonality | 0.016 (0.569) [−1.121, 1.153], 0.978 | 0.138 (0.525) [−0.911, 1.188], 0.793 | 1.037 (0.490) [0.058, 2.016], 0.0383 |
| Snow fraction | −0.994 (0.509) [−2.010, 0.022], 0.0551 | −1.746 (0.469) [−2.684, −0.809], 0.000418 | −2.769 (0.581) [−3.929, −1.609], 1.09e-05 |
| Slope | −0.906 (0.682) [−2.267, 0.456], 0.189 | −1.654 (0.584) [−2.820, −0.488], 0.00612 | −3.931 (0.569) [−5.067, −2.794], 2.52e-09 |
| North America contrast | 4.882 (1.610) [1.666, 8.098], 0.00349 | 6.259 (1.421) [3.420, 9.097], 4.06e-05 | 2.996 (1.270) [0.461, 5.532], 0.0213 |
| Oceania contrast | 10.318 (2.626) [5.073, 15.563], 0.000209 | 11.319 (2.626) [6.076, 16.563], 5.63e-05 | 6.644 (2.770) [1.111, 12.177], 0.0194 |
| South America contrast | −0.395 (1.482) [−3.354, 2.564], 0.791 | 0.208 (1.344) [−2.477, 2.893], 0.877 | −3.598 (1.385) [−6.363, −0.833], 0.0116 |

<0.60 · Aridity-stratified · GMS at α = 0.15. N = 502, blocks = 66, R² = 0.399 / 0.707 / 0.862.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 14.417 (0.970) [12.479, 16.355], 1.39e-22 | 15.957 (0.905) [14.149, 17.765], 1.88e-26 | 26.160 (0.814) [24.535, 27.785], 1.26e-41 |
| Forest cover | −4.415 (1.062) [−6.537, −2.294], 9.65e-05 | −5.009 (0.929) [−6.865, −3.153], 1.05e-06 | −3.216 (0.871) [−4.956, −1.475], 0.00046 |
| Rainfall seasonality | 1.216 (0.916) [−0.615, 3.046], 0.189 | 2.177 (0.830) [0.519, 3.835], 0.0109 | 2.947 (0.847) [1.255, 4.638], 0.000903 |
| Snow fraction | −1.938 (1.096) [−4.127, 0.251], 0.0817 | −4.058 (0.874) [−5.804, −2.312], 1.73e-05 | −6.276 (0.989) [−8.251, −4.302], 2.42e-08 |
| Slope | −0.688 (1.165) [−3.015, 1.638], 0.557 | −2.943 (0.986) [−4.911, −0.974], 0.00399 | −7.358 (0.857) [−9.069, −5.647], 2.63e-12 |
| North America contrast | 8.767 (2.439) [3.895, 13.639], 0.000628 | 10.400 (2.277) [5.853, 14.947], 2.25e-05 | 10.140 (2.063) [6.019, 14.260], 6.34e-06 |
| Oceania contrast | 13.662 (2.273) [9.122, 18.202], 9.3e-08 | 14.310 (2.220) [9.875, 18.745], 1.64e-08 | 10.499 (2.798) [4.911, 16.087], 0.000376 |
| South America contrast | 0.833 (2.191) [−3.543, 5.208], 0.705 | −1.172 (1.981) [−5.128, 2.784], 0.556 | −5.189 (1.889) [−8.961, −1.417], 0.00776 |

<0.60 · Aridity-stratified · GMS at α = 0.30. N = 502, blocks = 66, R² = 0.387 / 0.694 / 0.872.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 14.785 (0.986) [12.816, 16.754], 8.84e-23 | 16.879 (0.957) [14.967, 18.791], 1.84e-26 | 31.745 (1.061) [29.627, 33.864], 9.96e-40 |
| Forest cover | −4.586 (1.116) [−6.815, −2.358], 0.000113 | −5.050 (1.012) [−7.071, −3.028], 4.82e-06 | −4.566 (1.089) [−6.740, −2.392], 8.45e-05 |
| Rainfall seasonality | 1.667 (1.010) [−0.349, 3.683], 0.104 | 2.975 (0.946) [1.086, 4.864], 0.0025 | 4.528 (1.106) [2.319, 6.737], 0.00012 |
| Snow fraction | −1.837 (1.264) [−4.361, 0.688], 0.151 | −4.493 (1.093) [−6.675, −2.310], 0.000112 | −9.058 (1.253) [−11.562, −6.555], 6.89e-10 |
| Slope | −0.868 (1.246) [−3.357, 1.620], 0.489 | −3.317 (1.122) [−5.559, −1.076], 0.00434 | −9.039 (1.093) [−11.222, −6.857], 9.59e-12 |
| North America contrast | 8.781 (2.552) [3.684, 13.878], 0.00102 | 10.575 (2.578) [5.427, 15.723], 0.000116 | 13.382 (2.873) [7.644, 19.120], 1.63e-05 |
| Oceania contrast | 14.144 (2.322) [9.507, 18.782], 6.74e-08 | 14.177 (2.251) [9.683, 18.672], 2.94e-08 | 10.607 (2.608) [5.398, 15.815], 0.000131 |
| South America contrast | 0.862 (2.331) [−3.794, 5.518], 0.713 | −1.883 (2.262) [−6.400, 2.635], 0.408 | −8.275 (2.386) [−13.041, −3.509], 0.000937 |

<0.60 · Aridity-stratified · GMS at α = 0.50. N = 502, blocks = 66, R² = 0.386 / 0.693 / 0.870.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 14.804 (0.987) [12.833, 16.775], 8.75e-23 | 16.906 (0.958) [14.992, 18.820], 1.79e-26 | 32.118 (1.072) [29.977, 34.259], 9.22e-40 |
| Forest cover | −4.597 (1.118) [−6.829, −2.364], 0.000112 | −5.056 (1.014) [−7.082, −3.031], 4.85e-06 | −4.614 (1.098) [−6.806, −2.422], 8.19e-05 |
| Rainfall seasonality | 1.689 (1.013) [−0.334, 3.712], 0.1 | 3.002 (0.948) [1.108, 4.896], 0.00235 | 4.774 (1.123) [2.530, 7.017], 6.98e-05 |
| Snow fraction | −1.820 (1.270) [−4.356, 0.716], 0.157 | −4.485 (1.094) [−6.670, −2.299], 0.000118 | −9.201 (1.286) [−11.769, −6.633], 9.18e-10 |
| Slope | −0.875 (1.249) [−3.368, 1.619], 0.486 | −3.325 (1.124) [−5.570, −1.080], 0.00432 | −9.182 (1.105) [−11.390, −6.974], 8.34e-12 |
| North America contrast | 8.751 (2.553) [3.653, 13.849], 0.00106 | 10.531 (2.581) [5.376, 15.685], 0.000125 | 13.261 (2.961) [7.348, 19.175], 3.11e-05 |
| Oceania contrast | 14.275 (2.301) [9.680, 18.871], 4.3e-08 | 14.315 (2.207) [9.907, 18.722], 1.39e-08 | 10.572 (2.577) [5.425, 15.719], 0.000116 |
| South America contrast | 0.873 (2.335) [−3.790, 5.536], 0.71 | −1.844 (2.273) [−6.382, 2.695], 0.42 | −8.569 (2.452) [−13.465, −3.672], 0.00086 |

<0.60 · Aridity-stratified · GMS at α = 1.00. N = 502, blocks = 66, R² = 0.385 / 0.693 / 0.870.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 14.807 (0.987) [12.835, 16.779], 8.82e-23 | 16.908 (0.959) [14.994, 18.823], 1.79e-26 | 32.124 (1.072) [29.984, 34.264], 8.87e-40 |
| Forest cover | −4.597 (1.118) [−6.830, −2.363], 0.000113 | −5.056 (1.014) [−7.082, −3.030], 4.88e-06 | −4.615 (1.098) [−6.808, −2.423], 8.16e-05 |
| Rainfall seasonality | 1.690 (1.013) [−0.332, 3.713], 0.0999 | 3.003 (0.948) [1.110, 4.897], 0.00234 | 4.781 (1.123) [2.538, 7.024], 6.82e-05 |
| Snow fraction | −1.819 (1.270) [−4.355, 0.717], 0.157 | −4.484 (1.094) [−6.670, −2.299], 0.000118 | −9.197 (1.285) [−11.763, −6.631], 9.14e-10 |
| Slope | −0.874 (1.249) [−3.368, 1.620], 0.487 | −3.324 (1.124) [−5.569, −1.079], 0.00433 | −9.186 (1.105) [−11.393, −6.979], 8.13e-12 |
| North America contrast | 8.745 (2.552) [3.648, 13.843], 0.00107 | 10.527 (2.581) [5.373, 15.681], 0.000126 | 13.247 (2.961) [7.334, 19.160], 3.16e-05 |
| Oceania contrast | 14.273 (2.302) [9.676, 18.870], 4.35e-08 | 14.313 (2.208) [9.904, 18.722], 1.41e-08 | 10.578 (2.576) [5.434, 15.722], 0.000114 |
| South America contrast | 0.868 (2.334) [−3.793, 5.530], 0.711 | −1.847 (2.272) [−6.385, 2.691], 0.419 | −8.539 (2.457) [−13.445, −3.632], 0.000913 |

0.60–0.85 · Aridity-stratified · Timing gap. N = 574, blocks = 102, R² = 0.326 / 0.333 / 0.416.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.613 (0.905) [7.817, 11.408], 3.85e-18 | 12.745 (1.043) [10.676, 14.814], 1.26e-21 | 31.252 (1.438) [28.400, 34.105], 7.27e-40 |
| Forest cover | −3.505 (0.826) [−5.144, −1.866], 4.92e-05 | −3.092 (0.875) [−4.828, −1.356], 0.00062 | −1.257 (1.210) [−3.657, 1.143], 0.301 |
| Rainfall seasonality | 0.484 (1.325) [−2.145, 3.113], 0.716 | 0.809 (1.455) [−2.076, 3.694], 0.579 | 1.364 (1.988) [−2.580, 5.308], 0.494 |
| Snow fraction | 0.178 (1.285) [−2.371, 2.726], 0.89 | −2.066 (1.527) [−5.095, 0.963], 0.179 | −4.991 (2.146) [−9.247, −0.734], 0.022 |
| Slope | −0.218 (0.842) [−1.887, 1.451], 0.796 | −1.887 (0.971) [−3.814, 0.040], 0.0548 | −5.850 (1.423) [−8.674, −3.026], 8.07e-05 |
| North America contrast | 16.291 (2.401) [11.528, 21.053], 8.01e-10 | 17.059 (2.697) [11.709, 22.409], 6.96e-09 | 14.966 (3.628) [7.770, 22.163], 7.61e-05 |
| Oceania contrast | 17.656 (2.369) [12.956, 22.356], 3.21e-11 | 16.419 (2.630) [11.201, 21.637], 1.02e-08 | 10.717 (4.132) [2.521, 18.913], 0.0109 |
| South America contrast | 4.703 (2.124) [0.490, 8.917], 0.0291 | 1.146 (2.326) [−3.467, 5.760], 0.623 | −11.746 (3.268) [−18.230, −5.263], 0.000506 |

0.60–0.85 · Aridity-stratified · GMS at α = 0.05. N = 574, blocks = 102, R² = 0.293 / 0.300 / 0.277.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 7.531 (0.609) [6.323, 8.739], 6.15e-22 | 8.750 (0.585) [7.588, 9.911], 2.43e-27 | 15.808 (0.475) [14.865, 16.751], 3.15e-56 |
| Forest cover | −1.344 (0.480) [−2.296, −0.392], 0.00611 | −1.397 (0.455) [−2.299, −0.495], 0.00274 | −0.100 (0.483) [−1.058, 0.859], 0.837 |
| Rainfall seasonality | −1.269 (0.672) [−2.602, 0.064], 0.0618 | −1.177 (0.673) [−2.513, 0.159], 0.0834 | −0.827 (0.693) [−2.201, 0.548], 0.236 |
| Snow fraction | −0.050 (0.776) [−1.591, 1.490], 0.948 | −0.663 (0.767) [−2.184, 0.857], 0.389 | −1.514 (0.861) [−3.222, 0.195], 0.0818 |
| Slope | −0.451 (0.514) [−1.470, 0.568], 0.382 | −0.911 (0.506) [−1.916, 0.093], 0.075 | −1.752 (0.522) [−2.788, −0.716], 0.00112 |
| North America contrast | 8.092 (1.427) [5.261, 10.923], 1.36e-07 | 7.603 (1.383) [4.859, 10.347], 2.93e-07 | 3.914 (1.445) [1.048, 6.781], 0.00793 |
| Oceania contrast | 7.723 (1.739) [4.274, 11.173], 2.29e-05 | 7.087 (1.623) [3.868, 10.306], 3.05e-05 | 2.167 (1.450) [−0.709, 5.044], 0.138 |
| South America contrast | 4.729 (1.214) [2.320, 7.138], 0.000177 | 3.211 (1.185) [0.861, 5.560], 0.0079 | −2.076 (1.185) [−4.426, 0.275], 0.0829 |

0.60–0.85 · Aridity-stratified · GMS at α = 0.15. N = 574, blocks = 102, R² = 0.331 / 0.344 / 0.407.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.507 (0.879) [7.763, 11.252], 1.47e-18 | 12.307 (0.976) [10.370, 14.244], 1.9e-22 | 27.071 (1.014) [25.060, 29.082], 1.43e-47 |
| Forest cover | −3.178 (0.754) [−4.674, −1.683], 5.4e-05 | −2.924 (0.789) [−4.489, −1.358], 0.000344 | −0.394 (0.893) [−2.165, 1.378], 0.66 |
| Rainfall seasonality | 0.024 (1.209) [−2.374, 2.422], 0.984 | 0.137 (1.272) [−2.388, 2.661], 0.915 | 0.231 (1.460) [−2.665, 3.128], 0.874 |
| Snow fraction | 0.147 (1.178) [−2.190, 2.484], 0.901 | −1.605 (1.327) [−4.237, 1.028], 0.229 | −3.540 (1.519) [−6.554, −0.526], 0.0218 |
| Slope | −0.288 (0.779) [−1.833, 1.256], 0.712 | −1.699 (0.866) [−3.416, 0.018], 0.0525 | −4.422 (1.016) [−6.438, −2.405], 3.26e-05 |
| North America contrast | 15.038 (2.186) [10.701, 19.375], 5.16e-10 | 15.291 (2.339) [10.651, 19.931], 2.59e-09 | 9.733 (2.589) [4.596, 14.869], 0.000286 |
| Oceania contrast | 17.098 (2.165) [12.804, 21.393], 3.57e-12 | 15.753 (2.259) [11.272, 20.233], 3.25e-10 | 7.891 (2.714) [2.507, 13.275], 0.00448 |
| South America contrast | 5.123 (1.963) [1.229, 9.017], 0.0104 | 2.013 (2.058) [−2.068, 6.095], 0.33 | −7.889 (2.417) [−12.684, −3.094], 0.0015 |

0.60–0.85 · Aridity-stratified · GMS at α = 0.30. N = 574, blocks = 102, R² = 0.324 / 0.333 / 0.419.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.770 (0.941) [7.903, 11.638], 1.32e-17 | 12.893 (1.073) [10.765, 15.021], 3.44e-21 | 31.213 (1.430) [28.378, 34.049], 4.91e-40 |
| Forest cover | −3.555 (0.848) [−5.238, −1.872], 5.98e-05 | −3.144 (0.895) [−4.920, −1.368], 0.000669 | −1.235 (1.202) [−3.619, 1.149], 0.306 |
| Rainfall seasonality | 0.598 (1.380) [−2.140, 3.336], 0.666 | 0.906 (1.499) [−2.068, 3.880], 0.547 | 1.317 (1.964) [−2.578, 5.212], 0.504 |
| Snow fraction | 0.094 (1.314) [−2.512, 2.699], 0.943 | −2.136 (1.553) [−5.217, 0.946], 0.172 | −4.927 (2.120) [−9.133, −0.722], 0.0221 |
| Slope | −0.219 (0.860) [−1.925, 1.486], 0.799 | −1.885 (0.986) [−3.841, 0.072], 0.0588 | −5.809 (1.403) [−8.593, −3.025], 7.24e-05 |
| North America contrast | 16.565 (2.456) [11.693, 21.437], 9.76e-10 | 17.320 (2.740) [11.884, 22.756], 7.14e-09 | 14.868 (3.563) [7.800, 21.936], 6.38e-05 |
| Oceania contrast | 19.697 (2.449) [14.839, 24.555], 1.74e-12 | 18.387 (2.728) [12.976, 23.797], 9.91e-10 | 12.430 (4.127) [4.242, 20.618], 0.00328 |
| South America contrast | 4.994 (2.190) [0.649, 9.339], 0.0247 | 1.442 (2.370) [−3.260, 6.145], 0.544 | −11.214 (3.214) [−17.589, −4.839], 0.000719 |

0.60–0.85 · Aridity-stratified · GMS at α = 0.50. N = 574, blocks = 102, R² = 0.322 / 0.333 / 0.415.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.810 (0.956) [7.913, 11.707], 2.4e-17 | 12.941 (1.087) [10.784, 15.098], 6.17e-21 | 31.446 (1.464) [28.543, 34.349], 1.87e-39 |
| Forest cover | −3.570 (0.858) [−5.272, −1.869], 6.64e-05 | −3.156 (0.906) [−4.954, −1.359], 0.000733 | −1.324 (1.232) [−3.768, 1.121], 0.285 |
| Rainfall seasonality | 0.709 (1.410) [−2.089, 3.507], 0.616 | 1.033 (1.532) [−2.006, 4.072], 0.502 | 1.585 (2.028) [−2.437, 5.607], 0.436 |
| Snow fraction | 0.083 (1.319) [−2.532, 2.699], 0.95 | −2.160 (1.561) [−5.255, 0.936], 0.169 | −5.081 (2.174) [−9.393, −0.769], 0.0214 |
| Slope | −0.252 (0.870) [−1.977, 1.474], 0.773 | −1.920 (0.997) [−3.898, 0.057], 0.0569 | −5.888 (1.436) [−8.737, −3.038], 8.39e-05 |
| North America contrast | 16.686 (2.475) [11.776, 21.596], 9.89e-10 | 17.454 (2.762) [11.975, 22.933], 7.17e-09 | 15.362 (3.664) [8.093, 22.631], 5.93e-05 |
| Oceania contrast | 20.669 (2.525) [15.660, 25.678], 8.55e-13 | 19.419 (2.790) [13.885, 24.954], 3.47e-10 | 13.593 (4.227) [5.207, 21.978], 0.00175 |
| South America contrast | 4.991 (2.220) [0.587, 9.396], 0.0268 | 1.435 (2.401) [−3.328, 6.198], 0.551 | −11.469 (3.291) [−17.998, −4.939], 0.000731 |

0.60–0.85 · Aridity-stratified · GMS at α = 1.00. N = 574, blocks = 102, R² = 0.322 / 0.333 / 0.416.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 9.834 (0.964) [7.922, 11.746], 3.22e-17 | 12.966 (1.095) [10.794, 15.139], 8.39e-21 | 31.474 (1.471) [28.557, 34.392], 2.58e-39 |
| Forest cover | −3.592 (0.863) [−5.304, −1.879], 6.67e-05 | −3.178 (0.912) [−4.987, −1.370], 0.000727 | −1.344 (1.237) [−3.798, 1.111], 0.28 |
| Rainfall seasonality | 0.793 (1.438) [−2.059, 3.645], 0.582 | 1.118 (1.557) [−1.972, 4.207], 0.475 | 1.676 (2.043) [−2.377, 5.729], 0.414 |
| Snow fraction | 0.088 (1.315) [−2.521, 2.696], 0.947 | −2.155 (1.558) [−5.246, 0.935], 0.17 | −5.082 (2.173) [−9.393, −0.771], 0.0213 |
| Slope | −0.284 (0.872) [−2.014, 1.446], 0.745 | −1.954 (0.999) [−3.936, 0.029], 0.0534 | −5.917 (1.439) [−8.772, −3.063], 8e-05 |
| North America contrast | 16.782 (2.483) [11.856, 21.708], 9.14e-10 | 17.549 (2.768) [12.057, 23.041], 6.54e-09 | 15.461 (3.668) [8.185, 22.736], 5.44e-05 |
| Oceania contrast | 20.961 (2.564) [15.875, 26.046], 8.94e-13 | 19.719 (2.811) [14.142, 25.295], 2.68e-10 | 14.003 (4.237) [5.598, 22.409], 0.00132 |
| South America contrast | 4.951 (2.233) [0.522, 9.380], 0.0288 | 1.395 (2.410) [−3.386, 6.175], 0.564 | −11.504 (3.295) [−18.041, −4.967], 0.000715 |

0.85–1.15 · Aridity-stratified · Timing gap. N = 812, blocks = 192, R² = 0.345 / 0.325 / 0.414.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 11.252 (1.225) [8.835, 13.669], 7.05e-17 | 14.852 (1.430) [12.031, 17.674], 2.61e-20 | 34.250 (1.963) [30.378, 38.123], 2.18e-41 |
| Forest cover | −1.972 (0.895) [−3.736, −0.207], 0.0287 | −1.637 (0.955) [−3.520, 0.246], 0.088 | −0.868 (1.217) [−3.269, 1.533], 0.477 |
| Rainfall seasonality | 1.066 (0.976) [−0.858, 2.990], 0.276 | 0.706 (1.062) [−1.389, 2.801], 0.507 | −0.764 (1.378) [−3.483, 1.955], 0.58 |
| Snow fraction | −0.268 (0.821) [−1.888, 1.352], 0.745 | −1.032 (0.865) [−2.739, 0.675], 0.234 | −0.865 (1.097) [−3.029, 1.298], 0.431 |
| Slope | 0.086 (0.829) [−1.549, 1.720], 0.918 | −0.568 (0.997) [−2.534, 1.399], 0.57 | −1.727 (1.638) [−4.959, 1.505], 0.293 |
| North America contrast | 18.032 (2.085) [13.920, 22.144], 2.09e-15 | 16.033 (2.232) [11.630, 20.437], 1.49e-11 | 7.997 (2.717) [2.638, 13.356], 0.00365 |
| Oceania contrast | 18.937 (3.134) [12.755, 25.119], 7.82e-09 | 17.008 (3.190) [10.717, 23.300], 2.72e-07 | 8.444 (3.743) [1.061, 15.826], 0.0252 |
| South America contrast | −3.376 (2.376) [−8.062, 1.310], 0.157 | −6.030 (2.606) [−11.171, −0.890], 0.0217 | −19.084 (3.436) [−25.862, −12.307], 9.24e-08 |

0.85–1.15 · Aridity-stratified · GMS at α = 0.05. N = 812, blocks = 192, R² = 0.317 / 0.317 / 0.394.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 7.447 (1.016) [5.443, 9.451], 6.3e-12 | 9.080 (1.008) [7.092, 11.068], 2.15e-16 | 15.652 (0.898) [13.880, 17.424], 2.57e-41 |
| Forest cover | −1.334 (0.671) [−2.658, −0.010], 0.0483 | −1.189 (0.651) [−2.474, 0.096], 0.0695 | −0.882 (0.622) [−2.109, 0.345], 0.158 |
| Rainfall seasonality | −0.299 (0.564) [−1.412, 0.814], 0.597 | −0.313 (0.558) [−1.414, 0.788], 0.575 | −0.530 (0.569) [−1.653, 0.593], 0.353 |
| Snow fraction | −0.724 (0.512) [−1.734, 0.287], 0.159 | −0.907 (0.492) [−1.877, 0.063], 0.0667 | −1.038 (0.478) [−1.981, −0.096], 0.031 |
| Slope | −0.349 (0.486) [−1.308, 0.611], 0.474 | −0.571 (0.506) [−1.570, 0.428], 0.261 | −0.894 (0.586) [−2.050, 0.261], 0.129 |
| North America contrast | 11.030 (1.649) [7.777, 14.283], 2.43e-10 | 9.598 (1.607) [6.428, 12.769], 1.12e-08 | 6.423 (1.438) [3.587, 9.258], 1.35e-05 |
| Oceania contrast | 10.363 (1.933) [6.551, 14.175], 2.36e-07 | 9.082 (1.849) [5.435, 12.730], 1.93e-06 | 5.606 (1.652) [2.347, 8.864], 0.000841 |
| South America contrast | −0.592 (1.608) [−3.763, 2.579], 0.713 | −2.009 (1.584) [−5.133, 1.115], 0.206 | −6.485 (1.521) [−9.485, −3.484], 3.17e-05 |

0.85–1.15 · Aridity-stratified · GMS at α = 0.15. N = 812, blocks = 192, R² = 0.346 / 0.334 / 0.455.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 10.973 (1.195) [8.615, 13.331], 7.2e-17 | 14.239 (1.325) [11.626, 16.852], 2.24e-21 | 29.024 (1.378) [26.306, 31.743], 1.1e-51 |
| Forest cover | −1.803 (0.848) [−3.476, −0.130], 0.0349 | −1.504 (0.867) [−3.214, 0.205], 0.0842 | −0.733 (0.910) [−2.527, 1.061], 0.421 |
| Rainfall seasonality | 0.657 (0.875) [−1.070, 2.384], 0.454 | 0.336 (0.915) [−1.469, 2.140], 0.714 | −0.627 (1.037) [−2.673, 1.418], 0.546 |
| Snow fraction | −0.489 (0.743) [−1.955, 0.976], 0.511 | −0.965 (0.755) [−2.455, 0.525], 0.203 | −1.070 (0.804) [−2.657, 0.516], 0.185 |
| Slope | 0.048 (0.756) [−1.443, 1.540], 0.949 | −0.510 (0.881) [−2.247, 1.228], 0.563 | −1.389 (1.237) [−3.830, 1.051], 0.263 |
| North America contrast | 16.642 (1.999) [12.699, 20.586], 1.6e-14 | 14.426 (2.064) [10.355, 18.497], 4.5e-11 | 7.112 (2.013) [3.141, 11.083], 0.000516 |
| Oceania contrast | 18.692 (2.665) [13.436, 23.948], 3.89e-11 | 16.648 (2.664) [11.394, 21.902], 2.62e-09 | 9.025 (2.639) [3.819, 14.231], 0.000768 |
| South America contrast | −2.602 (2.226) [−6.994, 1.789], 0.244 | −5.051 (2.336) [−9.659, −0.443], 0.0318 | −15.242 (2.582) [−20.335, −10.149], 1.6e-08 |

0.85–1.15 · Aridity-stratified · GMS at α = 0.30. N = 812, blocks = 192, R² = 0.348 / 0.333 / 0.425.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 11.868 (1.248) [9.407, 14.330], 8.41e-18 | 15.427 (1.430) [12.607, 18.247], 1.67e-21 | 34.511 (1.892) [30.779, 38.242], 1.04e-43 |
| Forest cover | −2.052 (0.948) [−3.922, −0.181], 0.0318 | −1.715 (0.992) [−3.671, 0.241], 0.0854 | −0.898 (1.184) [−3.234, 1.437], 0.449 |
| Rainfall seasonality | 1.260 (1.045) [−0.800, 3.321], 0.229 | 0.896 (1.120) [−1.313, 3.105], 0.425 | −0.591 (1.376) [−3.305, 2.124], 0.668 |
| Snow fraction | −0.589 (0.849) [−2.264, 1.087], 0.489 | −1.323 (0.887) [−3.073, 0.427], 0.137 | −1.126 (1.073) [−3.242, 0.989], 0.295 |
| Slope | 0.047 (0.848) [−1.626, 1.719], 0.956 | −0.613 (1.009) [−2.604, 1.377], 0.544 | −1.736 (1.607) [−4.906, 1.433], 0.281 |
| North America contrast | 18.724 (2.172) [14.441, 23.008], 2.49e-15 | 16.722 (2.284) [12.218, 21.227], 6.61e-12 | 8.475 (2.643) [3.262, 13.688], 0.00157 |
| Oceania contrast | 22.752 (3.071) [16.694, 28.809], 4e-12 | 20.817 (3.105) [14.694, 26.941], 2.21e-10 | 12.211 (3.562) [5.186, 19.237], 0.000744 |
| South America contrast | −3.690 (2.547) [−8.713, 1.332], 0.149 | −6.292 (2.738) [−11.693, −0.891], 0.0226 | −19.135 (3.404) [−25.849, −12.421], 6.64e-08 |

0.85–1.15 · Aridity-stratified · GMS at α = 0.50. N = 812, blocks = 192, R² = 0.349 / 0.336 / 0.420.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.102 (1.253) [9.631, 14.572], 3.11e-18 | 15.690 (1.431) [12.868, 18.511], 5.08e-22 | 35.039 (1.905) [31.281, 38.797], 3.86e-44 |
| Forest cover | −2.119 (0.982) [−4.056, −0.182], 0.0322 | −1.783 (1.022) [−3.799, 0.232], 0.0826 | −1.013 (1.229) [−3.438, 1.412], 0.411 |
| Rainfall seasonality | 1.398 (1.073) [−0.718, 3.515], 0.194 | 1.038 (1.151) [−1.232, 3.307], 0.368 | −0.436 (1.444) [−3.284, 2.413], 0.763 |
| Snow fraction | −0.742 (0.867) [−2.452, 0.967], 0.393 | −1.500 (0.904) [−3.284, 0.284], 0.0988 | −1.315 (1.114) [−3.512, 0.882], 0.239 |
| Slope | 0.007 (0.863) [−1.694, 1.709], 0.993 | −0.647 (1.023) [−2.666, 1.371], 0.528 | −1.808 (1.650) [−5.063, 1.446], 0.275 |
| North America contrast | 19.095 (2.225) [14.707, 23.484], 3.2e-15 | 17.097 (2.327) [12.507, 21.688], 5.76e-12 | 9.067 (2.700) [3.741, 14.393], 0.000947 |
| Oceania contrast | 24.282 (3.035) [18.295, 30.269], 1.17e-13 | 22.354 (3.080) [16.280, 28.429], 9.6e-12 | 13.873 (3.651) [6.672, 21.074], 0.000194 |
| South America contrast | −4.041 (2.609) [−9.187, 1.106], 0.123 | −6.680 (2.802) [−12.207, −1.153], 0.0181 | −19.684 (3.539) [−26.665, −12.704], 8.9e-08 |

0.85–1.15 · Aridity-stratified · GMS at α = 1.00. N = 812, blocks = 192, R² = 0.352 / 0.339 / 0.422.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.210 (1.237) [9.770, 14.650], 7.86e-19 | 15.810 (1.410) [13.029, 18.591], 9.54e-23 | 35.209 (1.877) [31.506, 38.912], 3.48e-45 |
| Forest cover | −2.146 (1.001) [−4.120, −0.173], 0.0332 | −1.811 (1.037) [−3.857, 0.234], 0.0824 | −1.041 (1.237) [−3.481, 1.400], 0.401 |
| Rainfall seasonality | 1.499 (1.081) [−0.634, 3.632], 0.167 | 1.140 (1.158) [−1.144, 3.423], 0.326 | −0.328 (1.450) [−3.189, 2.532], 0.821 |
| Snow fraction | −0.790 (0.871) [−2.507, 0.928], 0.366 | −1.554 (0.907) [−3.344, 0.236], 0.0884 | −1.388 (1.115) [−3.588, 0.812], 0.215 |
| Slope | −0.049 (0.868) [−1.761, 1.663], 0.955 | −0.703 (1.027) [−2.728, 1.323], 0.495 | −1.862 (1.652) [−5.119, 1.396], 0.261 |
| North America contrast | 19.226 (2.241) [14.805, 23.647], 3.31e-15 | 17.228 (2.335) [12.623, 21.833], 4.76e-12 | 9.191 (2.690) [3.886, 14.496], 0.000773 |
| Oceania contrast | 25.694 (3.015) [19.747, 31.641], 4.67e-15 | 23.770 (3.057) [17.739, 29.801], 4.57e-13 | 15.241 (3.630) [8.082, 22.401], 4.1e-05 |
| South America contrast | −4.209 (2.618) [−9.372, 0.954], 0.11 | −6.864 (2.804) [−12.396, −1.332], 0.0153 | −19.920 (3.534) [−26.890, −12.949], 6.15e-08 |

1.15–1.65 · Aridity-stratified · Timing gap. N = 351, blocks = 144, R² = 0.427 / 0.414 / 0.403.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.383 (2.609) [7.227, 17.540], 4.96e-06 | 15.383 (2.795) [9.857, 20.908], 1.68e-07 | 33.559 (3.458) [26.725, 40.394], 2.02e-17 |
| Forest cover | −0.140 (1.234) [−2.580, 2.300], 0.91 | 0.137 (1.228) [−2.290, 2.563], 0.912 | 2.273 (1.306) [−0.309, 4.854], 0.084 |
| Rainfall seasonality | 3.142 (1.054) [1.058, 5.227], 0.00338 | 2.720 (1.113) [0.521, 4.919], 0.0157 | 1.187 (1.414) [−1.608, 3.982], 0.403 |
| Snow fraction | −0.144 (1.453) [−3.017, 2.729], 0.921 | −1.870 (1.398) [−4.635, 0.894], 0.183 | −2.621 (1.396) [−5.381, 0.140], 0.0626 |
| Slope | −3.516 (1.381) [−6.247, −0.786], 0.012 | −3.726 (1.381) [−6.457, −0.995], 0.00784 | −4.837 (1.714) [−8.226, −1.448], 0.00547 |
| North America contrast | 20.005 (3.023) [14.029, 25.981], 6.83e-10 | 15.761 (3.146) [9.542, 21.981], 1.59e-06 | 1.907 (3.656) [−5.319, 9.134], 0.603 |
| Oceania contrast | 24.910 (3.237) [18.512, 31.308], 2.1e-12 | 21.821 (3.385) [15.130, 28.512], 1.65e-09 | 7.783 (3.904) [0.067, 15.499], 0.0481 |
| South America contrast | 2.940 (3.821) [−4.613, 10.494], 0.443 | 0.376 (3.992) [−7.515, 8.268], 0.925 | −11.441 (4.826) [−20.980, −1.903], 0.0191 |

1.15–1.65 · Aridity-stratified · GMS at α = 0.05. N = 351, blocks = 144, R² = 0.422 / 0.434 / 0.478.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 6.833 (1.139) [4.582, 9.085], 1.55e-08 | 8.151 (1.078) [6.019, 10.282], 4.45e-12 | 14.215 (1.030) [12.179, 16.251], 4.54e-28 |
| Forest cover | −1.807 (0.876) [−3.539, −0.075], 0.041 | −1.782 (0.867) [−3.496, −0.068], 0.0417 | −1.314 (0.849) [−2.993, 0.365], 0.124 |
| Rainfall seasonality | 0.395 (0.674) [−0.938, 1.727], 0.559 | 0.264 (0.677) [−1.074, 1.602], 0.697 | −0.146 (0.737) [−1.603, 1.310], 0.843 |
| Snow fraction | −1.572 (0.861) [−3.275, 0.130], 0.07 | −2.042 (0.855) [−3.732, −0.352], 0.0183 | −2.411 (0.748) [−3.890, −0.932], 0.00157 |
| Slope | −1.686 (0.782) [−3.231, −0.140], 0.0328 | −1.886 (0.778) [−3.423, −0.348], 0.0166 | −2.340 (0.760) [−3.842, −0.838], 0.00248 |
| North America contrast | 14.055 (1.851) [10.395, 17.714], 3.72e-12 | 12.441 (1.808) [8.867, 16.016], 1.73e-10 | 8.119 (1.797) [4.567, 11.670], 1.3e-05 |
| Oceania contrast | 18.528 (2.210) [14.160, 22.896], 4.38e-14 | 17.317 (2.161) [13.045, 21.588], 3.58e-13 | 13.628 (1.922) [9.830, 17.427], 5.6e-11 |
| South America contrast | 2.796 (1.951) [−1.060, 6.652], 0.154 | 1.594 (1.881) [−2.124, 5.311], 0.398 | −2.333 (1.806) [−5.902, 1.236], 0.198 |

1.15–1.65 · Aridity-stratified · GMS at α = 0.15. N = 351, blocks = 144, R² = 0.457 / 0.451 / 0.476.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 11.225 (2.088) [7.098, 15.352], 3.03e-07 | 13.898 (2.173) [9.602, 18.193], 2.13e-09 | 27.713 (2.291) [23.184, 32.242], 1.23e-23 |
| Forest cover | −1.043 (1.184) [−3.384, 1.298], 0.38 | −0.944 (1.184) [−3.285, 1.396], 0.427 | 0.413 (1.175) [−1.910, 2.736], 0.726 |
| Rainfall seasonality | 1.954 (0.968) [0.041, 3.866], 0.0453 | 1.639 (1.003) [−0.343, 3.622], 0.104 | 0.609 (1.189) [−1.741, 2.960], 0.609 |
| Snow fraction | −0.947 (1.341) [−3.598, 1.704], 0.481 | −2.163 (1.328) [−4.789, 0.463], 0.106 | −2.675 (1.210) [−5.066, −0.284], 0.0286 |
| Slope | −2.960 (1.302) [−5.534, −0.386], 0.0245 | −3.273 (1.320) [−5.882, −0.663], 0.0143 | −4.303 (1.445) [−7.161, −1.446], 0.00342 |
| North America contrast | 20.324 (2.653) [15.080, 25.568], 2.55e-12 | 16.834 (2.691) [11.514, 22.154], 4.35e-09 | 6.191 (2.732) [0.791, 11.592], 0.0249 |
| Oceania contrast | 28.453 (2.945) [22.631, 34.274], 2.63e-17 | 25.713 (2.985) [19.813, 31.613], 1.18e-14 | 15.416 (2.879) [9.725, 21.107], 3.35e-07 |
| South America contrast | 3.919 (3.373) [−2.747, 10.586], 0.247 | 1.533 (3.432) [−5.251, 8.316], 0.656 | −7.660 (3.604) [−14.784, −0.536], 0.0353 |

1.15–1.65 · Aridity-stratified · GMS at α = 0.30. N = 351, blocks = 144, R² = 0.478 / 0.475 / 0.466.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 12.837 (2.626) [7.647, 18.027], 2.69e-06 | 15.764 (2.780) [10.269, 21.259], 7.6e-08 | 33.552 (3.278) [27.073, 40.031], 8.66e-19 |
| Forest cover | −0.969 (1.397) [−3.730, 1.791], 0.489 | −0.730 (1.403) [−3.504, 2.044], 0.604 | 1.180 (1.457) [−1.699, 4.059], 0.419 |
| Rainfall seasonality | 3.166 (1.187) [0.820, 5.512], 0.00852 | 2.748 (1.248) [0.282, 5.215], 0.0292 | 1.176 (1.510) [−1.810, 4.161], 0.438 |
| Snow fraction | −0.877 (1.588) [−4.017, 2.263], 0.582 | −2.570 (1.566) [−5.665, 0.525], 0.103 | −3.271 (1.564) [−6.363, −0.179], 0.0383 |
| Slope | −3.985 (1.557) [−7.063, −0.906], 0.0116 | −4.210 (1.578) [−7.330, −1.090], 0.00852 | −5.264 (1.877) [−8.974, −1.554], 0.00574 |
| North America contrast | 23.401 (3.170) [17.135, 29.667], 1.18e-11 | 19.268 (3.261) [12.823, 25.714], 2.41e-08 | 5.752 (3.608) [−1.379, 12.883], 0.113 |
| Oceania contrast | 34.813 (3.495) [27.904, 41.722], 4.47e-18 | 31.832 (3.608) [24.699, 38.965], 3.57e-15 | 18.359 (3.900) [10.650, 26.069], 5.87e-06 |
| South America contrast | 4.094 (4.167) [−4.144, 12.331], 0.328 | 1.572 (4.303) [−6.933, 10.078], 0.715 | −10.167 (4.894) [−19.842, −0.493], 0.0396 |

1.15–1.65 · Aridity-stratified · GMS at α = 0.50. N = 351, blocks = 144, R² = 0.495 / 0.492 / 0.477.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.142 (2.769) [7.669, 18.616], 4.97e-06 | 16.117 (2.923) [10.340, 21.894], 1.59e-07 | 34.248 (3.484) [27.362, 41.134], 9.62e-18 |
| Forest cover | −1.264 (1.469) [−4.168, 1.641], 0.391 | −1.003 (1.480) [−3.930, 1.923], 0.499 | 1.045 (1.556) [−2.031, 4.121], 0.503 |
| Rainfall seasonality | 3.351 (1.252) [0.875, 5.827], 0.00833 | 2.924 (1.317) [0.322, 5.527], 0.0279 | 1.343 (1.611) [−1.842, 4.527], 0.406 |
| Snow fraction | −1.157 (1.653) [−4.425, 2.110], 0.485 | −2.869 (1.646) [−6.122, 0.384], 0.0835 | −3.603 (1.674) [−6.911, −0.294], 0.033 |
| Slope | −4.229 (1.624) [−7.439, −1.019], 0.0102 | −4.442 (1.651) [−7.705, −1.179], 0.00798 | −5.539 (1.984) [−9.462, −1.617], 0.00596 |
| North America contrast | 24.886 (3.333) [18.299, 31.474], 7.37e-12 | 20.665 (3.420) [13.904, 27.426], 1.25e-08 | 6.871 (3.810) [−0.660, 14.403], 0.0734 |
| Oceania contrast | 37.716 (3.686) [30.429, 45.002], 8.89e-19 | 34.701 (3.797) [27.196, 42.206], 5.63e-16 | 21.125 (4.155) [12.912, 29.338], 1.14e-06 |
| South America contrast | 4.165 (4.390) [−4.513, 12.842], 0.344 | 1.628 (4.527) [−7.320, 10.576], 0.72 | −10.151 (5.196) [−20.423, 0.120], 0.0527 |

1.15–1.65 · Aridity-stratified · GMS at α = 1.00. N = 351, blocks = 144, R² = 0.511 / 0.510 / 0.494.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 13.171 (2.815) [7.608, 18.735], 6.59e-06 | 16.159 (2.962) [10.305, 22.013], 2.09e-07 | 34.319 (3.522) [27.356, 41.282], 1.62e-17 |
| Forest cover | −1.629 (1.515) [−4.624, 1.366], 0.284 | −1.362 (1.529) [−4.384, 1.660], 0.374 | 0.735 (1.605) [−2.438, 3.908], 0.648 |
| Rainfall seasonality | 3.370 (1.295) [0.812, 5.929], 0.0102 | 2.937 (1.359) [0.250, 5.625], 0.0324 | 1.365 (1.654) [−1.904, 4.634], 0.411 |
| Snow fraction | −1.354 (1.705) [−4.725, 2.016], 0.428 | −3.081 (1.704) [−6.449, 0.287], 0.0727 | −3.822 (1.729) [−7.239, −0.405], 0.0286 |
| Slope | −4.415 (1.671) [−7.717, −1.112], 0.00915 | −4.623 (1.701) [−7.986, −1.261], 0.00738 | −5.739 (2.033) [−9.757, −1.721], 0.00543 |
| North America contrast | 26.151 (3.418) [19.395, 32.908], 2.7e-12 | 21.919 (3.500) [15.001, 28.837], 4.17e-09 | 8.080 (3.882) [0.407, 15.754], 0.0392 |
| Oceania contrast | 40.798 (3.814) [33.258, 48.338], 5.54e-20 | 37.781 (3.912) [30.048, 45.513], 2.68e-17 | 24.060 (4.228) [15.703, 32.417], 6.89e-08 |
| South America contrast | 4.378 (4.486) [−4.489, 13.244], 0.331 | 1.830 (4.617) [−7.296, 10.957], 0.692 | −9.947 (5.280) [−20.385, 0.491], 0.0616 |

≥1.65 · Aridity-stratified · Timing gap. N = 239, blocks = 106, R² = 0.373 / 0.391 / 0.451.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 32.797 (2.004) [28.823, 36.771], 1.18e-30 | 32.272 (1.966) [28.374, 36.170], 9.22e-31 | 37.378 (1.756) [33.897, 40.860], 6.92e-40 |
| Forest cover | −1.104 (1.548) [−4.173, 1.965], 0.477 | −1.173 (1.522) [−4.192, 1.846], 0.443 | −0.696 (1.385) [−3.442, 2.049], 0.616 |
| Rainfall seasonality | 1.882 (1.829) [−1.744, 5.509], 0.306 | 1.365 (1.805) [−2.214, 4.944], 0.451 | −0.714 (1.692) [−4.068, 2.640], 0.674 |
| Snow fraction | −0.356 (1.764) [−3.854, 3.141], 0.84 | −2.197 (1.651) [−5.470, 1.076], 0.186 | −4.293 (1.341) [−6.953, −1.634], 0.00181 |
| Slope | −2.951 (2.021) [−6.958, 1.057], 0.147 | −2.059 (1.909) [−5.844, 1.727], 0.283 | −0.275 (1.741) [−3.726, 3.177], 0.875 |
| Oceania contrast | 8.560 (2.924) [2.762, 14.359], 0.00419 | 9.241 (2.835) [3.618, 14.863], 0.00151 | 7.371 (2.502) [2.411, 12.332], 0.00396 |
| South America contrast | −19.588 (4.188) [−27.893, −11.284], 8.7e-06 | −18.569 (4.114) [−26.727, −10.411], 1.67e-05 | −17.466 (3.843) [−25.085, −9.847], 1.47e-05 |

≥1.65 · Aridity-stratified · GMS at α = 0.05. N = 239, blocks = 106, R² = 0.358 / 0.373 / 0.419.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 26.454 (2.095) [22.301, 30.607], 8.53e-23 | 26.311 (2.066) [22.215, 30.408], 5.02e-23 | 28.611 (1.979) [24.687, 32.534], 9.86e-27 |
| Forest cover | −3.772 (1.553) [−6.852, −0.692], 0.0169 | −3.848 (1.524) [−6.869, −0.827], 0.0131 | −3.767 (1.427) [−6.596, −0.938], 0.00956 |
| Rainfall seasonality | −0.861 (1.566) [−3.967, 2.245], 0.584 | −1.080 (1.538) [−4.130, 1.970], 0.484 | −1.622 (1.461) [−4.519, 1.275], 0.27 |
| Snow fraction | −4.386 (1.837) [−8.028, −0.745], 0.0187 | −5.032 (1.825) [−8.651, −1.412], 0.00689 | −5.806 (1.721) [−9.218, −2.394], 0.00104 |
| Slope | −0.664 (1.617) [−3.871, 2.543], 0.682 | −0.475 (1.586) [−3.620, 2.670], 0.765 | 0.152 (1.591) [−3.002, 3.306], 0.924 |
| Oceania contrast | 7.411 (3.463) [0.544, 14.278], 0.0347 | 7.911 (3.371) [1.228, 14.595], 0.0208 | 9.559 (3.004) [3.602, 15.516], 0.00193 |
| South America contrast | −17.203 (4.002) [−25.138, −9.269], 3.85e-05 | −16.682 (3.956) [−24.525, −8.838], 5.26e-05 | −16.520 (3.858) [−24.169, −8.871], 4.11e-05 |

≥1.65 · Aridity-stratified · GMS at α = 0.15. N = 239, blocks = 106, R² = 0.415 / 0.432 / 0.498.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 38.060 (2.481) [33.140, 42.980], 1.44e-28 | 37.758 (2.472) [32.856, 42.659], 1.95e-28 | 42.419 (2.357) [37.745, 47.093], 7.41e-34 |
| Forest cover | −3.375 (1.842) [−7.027, 0.277], 0.0697 | −3.447 (1.818) [−7.051, 0.157], 0.0606 | −3.186 (1.628) [−6.413, 0.042], 0.053 |
| Rainfall seasonality | 0.230 (2.045) [−3.825, 4.286], 0.911 | −0.218 (2.033) [−4.249, 3.812], 0.915 | −1.731 (1.955) [−5.607, 2.145], 0.378 |
| Snow fraction | −3.946 (2.048) [−8.007, 0.114], 0.0567 | −5.350 (2.034) [−9.383, −1.317], 0.00982 | −7.084 (1.735) [−10.524, −3.643], 8.72e-05 |
| Slope | −0.990 (2.273) [−5.496, 3.517], 0.664 | −0.435 (2.240) [−4.876, 4.006], 0.846 | 0.934 (2.214) [−3.456, 5.323], 0.674 |
| Oceania contrast | 13.542 (3.509) [6.585, 20.499], 0.000196 | 14.055 (3.427) [7.259, 20.851], 8.14e-05 | 13.599 (3.021) [7.610, 19.588], 1.75e-05 |
| South America contrast | −23.905 (5.297) [−34.408, −13.403], 1.67e-05 | −23.063 (5.270) [−33.513, −12.613], 2.86e-05 | −22.590 (5.117) [−32.736, −12.445], 2.46e-05 |

≥1.65 · Aridity-stratified · GMS at α = 0.30. N = 239, blocks = 106, R² = 0.427 / 0.444 / 0.508.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 44.537 (2.793) [38.998, 50.075], 8.29e-30 | 44.109 (2.809) [38.539, 49.679], 2.58e-29 | 49.612 (2.694) [44.271, 54.953], 1.15e-34 |
| Forest cover | −3.154 (2.036) [−7.191, 0.883], 0.124 | −3.216 (2.013) [−7.207, 0.776], 0.113 | −2.922 (1.809) [−6.508, 0.664], 0.109 |
| Rainfall seasonality | 1.192 (2.413) [−3.593, 5.976], 0.622 | 0.697 (2.418) [−4.097, 5.490], 0.774 | −1.400 (2.337) [−6.033, 3.234], 0.55 |
| Snow fraction | −4.096 (2.263) [−8.584, 0.391], 0.0732 | −5.902 (2.236) [−10.336, −1.467], 0.00959 | −8.229 (1.908) [−12.013, −4.446], 3.65e-05 |
| Slope | −0.792 (2.757) [−6.259, 4.674], 0.774 | 0.063 (2.727) [−5.345, 5.470], 0.982 | 2.009 (2.678) [−3.301, 7.319], 0.455 |
| Oceania contrast | 17.091 (3.560) [10.031, 24.150], 5.28e-06 | 17.832 (3.488) [10.916, 24.748], 1.44e-06 | 16.393 (3.122) [10.203, 22.584], 7.97e-07 |
| South America contrast | −27.994 (6.243) [−40.373, −15.615], 1.88e-05 | −27.093 (6.281) [−39.547, −14.639], 3.64e-05 | −26.565 (6.156) [−38.772, −14.358], 3.62e-05 |

≥1.65 · Aridity-stratified · GMS at α = 0.50. N = 239, blocks = 106, R² = 0.423 / 0.440 / 0.501.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 47.854 (2.942) [42.020, 53.687], 1.87e-30 | 47.382 (2.963) [41.507, 53.258], 6.73e-30 | 52.944 (2.859) [47.274, 58.613], 7.46e-35 |
| Forest cover | −3.440 (2.125) [−7.653, 0.773], 0.108 | −3.504 (2.100) [−7.667, 0.659], 0.0981 | −3.151 (1.893) [−6.904, 0.601], 0.0989 |
| Rainfall seasonality | 1.321 (2.588) [−3.810, 6.453], 0.611 | 0.788 (2.595) [−4.357, 5.933], 0.762 | −1.278 (2.518) [−6.271, 3.715], 0.613 |
| Snow fraction | −5.000 (2.351) [−9.662, −0.337], 0.0358 | −6.903 (2.326) [−11.515, −2.291], 0.00371 | −9.209 (2.028) [−13.231, −5.188], 1.5e-05 |
| Slope | 0.078 (3.002) [−5.875, 6.031], 0.979 | 1.044 (2.964) [−4.834, 6.922], 0.725 | 3.043 (2.911) [−2.730, 8.816], 0.298 |
| Oceania contrast | 17.901 (3.652) [10.660, 25.142], 3.47e-06 | 18.727 (3.586) [11.616, 25.838], 9.03e-07 | 17.382 (3.221) [10.995, 23.769], 4.24e-07 |
| South America contrast | −29.928 (6.708) [−43.228, −16.627], 2.05e-05 | −28.970 (6.759) [−42.372, −15.568], 4.05e-05 | −28.433 (6.648) [−41.615, −15.251], 4.19e-05 |

≥1.65 · Aridity-stratified · GMS at α = 1.00. N = 239, blocks = 106, R² = 0.418 / 0.435 / 0.494.

| Term | Flat | Seasonal urban | Seasonal irrigation |
| --- | --- | --- | --- |
| Intercept | 51.186 (3.114) [45.012, 57.360], 8.3e-31 | 50.670 (3.134) [44.456, 56.884], 2.91e-30 | 55.973 (2.995) [50.033, 61.912], 3.58e-35 |
| Forest cover | −4.046 (2.215) [−8.438, 0.346], 0.0706 | −4.119 (2.187) [−8.456, 0.218], 0.0624 | −3.720 (1.964) [−7.615, 0.174], 0.0609 |
| Rainfall seasonality | 1.367 (2.776) [−4.136, 6.871], 0.623 | 0.822 (2.785) [−4.700, 6.344], 0.769 | −1.301 (2.690) [−6.636, 4.033], 0.63 |
| Snow fraction | −6.200 (2.441) [−11.041, −1.359], 0.0126 | −8.093 (2.417) [−12.885, −3.302], 0.00113 | −10.306 (2.115) [−14.499, −6.113], 3.91e-06 |
| Slope | 1.319 (3.280) [−5.185, 7.823], 0.688 | 2.262 (3.241) [−4.164, 8.689], 0.487 | 4.153 (3.154) [−2.101, 10.407], 0.191 |
| Oceania contrast | 18.053 (3.728) [10.661, 25.445], 4.44e-06 | 18.883 (3.661) [11.623, 26.142], 1.19e-06 | 17.484 (3.257) [11.026, 23.942], 4.79e-07 |
| South America contrast | −32.278 (7.242) [−46.638, −17.919], 2.09e-05 | −31.258 (7.296) [−45.726, −16.791], 4.08e-05 | −30.360 (7.116) [−44.469, −16.250], 4.36e-05 |

## Supplementary Note S5. Hangzhou intake, source territory and value

The common-demand replay fixes u at 0.50. A separate low-pressure L1 scenario follows modeled withdrawals under reanalysis forcing during 2015–2025. Of 0.541 Gm³ in opening inventory, 0.197 Gm³ subsequently reached the intake without a traced source history.

The 2021–2025 composite weights flow at 46.6%, soil retention at 43.4% and the water-quality proxy at 10.0%. We summed the outside-Zhejiang allocation within each scope and normalized by the corresponding total. The flow-only calculation uses flow_weighted_share in both numerator and denominator. Unresolved units remain in the denominator. These are allocation shares, not measured runoff fractions.

**Supplementary Table S6. Hangzhou water and attribution ledgers.**

| Boundary | Quantity | Estimate | Unit |
| --- | --- | --- | --- |
| Climate | PET/P | 0.508 | ratio |
| Storage | Operating / design capacity ratios | 0.102 / 0.965 | ratio |
| Common use | Operating GMS | 14.5 | % |
| Humid bracket | GMS at α = 0.05 / 0.15 | 12.4 / 17.6 | % |
| L1 scenario | Demand / terminal use | 10.395 / 10.340 | Gm³ |
| Reservoir | Opening / closing inventory | 0.541 / 1.081 | Gm³ |
| Intake | Unknown-history cumulative withdrawal | 0.197 | Gm³ |
| Intake | First intake with traced history | 10.198 | Gm³ |
| Timing | Demand-bounded annual / direct | 1.010 | × |
| Timing | Gross Fu yield / direct | 11.10 | × |
| Territory | Disjoint units / union area | 148 / 42,795 | count / km² |
| Overlap | Six-domain area / blended yield multiples | 3.86 / 3.87 | × |
| Composite | Outside Zhejiang, primary / union | 59.21 / 17.92 | % |
| Flow only | Outside Zhejiang, primary / union | 57.94 / 15.39 | % |
| Dilution | Composite / flow-only factors | 3.30 / 3.77 | × |
| Central case | Utility VA / equal-output savings | 42.9–58.0 | × |
| Sensitivity | Signed ΔIC | −4.13 to +26.11 | million CNY/yr |
| Breakeven | B* at mid / low exposure | −0.0571 / −0.0285 | CNY/m³ |
| Cost spread | F10 contribution to span | 63.66 | % |

In PRIMARY60, the 27 combinations use exposure fractions of 0.25, 0.50 and 0.75 for electricity and treatment chemicals, with price multipliers of one and raw-water spreads B of −0.05, 0 and +0.05 CNY per switched m³. At mid-range exposure and B = 0, savings are 10.9913 million CNY/yr. With switched volume V fixed, B* = B − ΔIC/V. Across the broader 750 cases, 77 yield negative and ten yield zero savings. The counts carry no probability weights. Statutory CC remains NOT_ESTIMABLE pending the 2027-01-31 review.

In the companion switching test (ref. 20, v3.3), offsetting branch transfers left monthly net totals unchanged. Monthly detection was 0%, despite 12–120 breach days per year at the 95% delivery floor.
