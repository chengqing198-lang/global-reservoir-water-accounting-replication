# Annual Water Balances Mask Daily Supply Deficits and Reservoir Storage Dependence Across Four Continents

Chenchen Wang 1,2,3,*

1 Center for Integrative Conservation & Yunnan Key Laboratory for Conservation of Tropical Rainforests and Asian Elephants, Xishuangbanna Tropical Botanical Garden, Chinese Academy of Sciences, Xishuangbanna 666303, China

2 Yunnan International Joint Laboratory of Southeast Asia Biodiversity Conservation, Menglun 666303, China

3 University of Chinese Academy of Sciences, Beijing 100049, China

ORCID 0009-0005-4884-3861

Corresponding author email: wangchengzhi22@mails.ucas.ac.cn

## Abstract

A river can meet annual demand yet fall short on many days. We benchmarked annual water balances directly against same-date daily river discharge across 2,478 catchments on four continents. With steady demand set to half of mean annual runoff, median coverage fell from 100.0% annually to 86.4% monthly and 81.3% daily. At the median catchment, 90.5% of complete years combined annual demand sufficiency with at least 30 individual daily deficits. With capacity set to 30% of mean annual runoff, the equal-gauge median share of delivery gained through idealized storage was 18.3% under steady demand and 36.5% under seasonal irrigation. Timing error alone reached 30 percentage points in all 30 irrigation cells. Across 205 US dams, a median 33.7% of releases exceeded concurrent inflow. Release excess can reflect both storage use and measurement imbalance. Daily records distinguish annual resource availability from supply on the dates users need water.

## Introduction

A winter storm can pass a river gauge months before a household needs water in July. An annual sum cannot tell whether the water spilled over a weir, entered a reservoir or reached the intake.

Water enters natural resource accounts through estimates of ecosystem supply and use.<sup>1–3</sup> Gross ecosystem product (GEP) expresses services in monetary terms. The System of Environmental-Economic Accounting—Ecosystem Accounting (SEEA-EA) links flows of services to spatial assets and beneficiaries. Studies of annual yield models such as InVEST compare predicted runoff with gauge records.<sup>4–5</sup> A different question arises when an analyst uses annual yield to screen the supply available for dated withdrawals.

Annual water balances reflect long-term coupling among precipitation, evaporative demand and vegetation across climatic gradients.<sup>6–9</sup> Multi-decadal storage changes and shifts in land evapotranspiration can further alter that partition over successive decades.<sup>10–12</sup> Even an annual model reproducing observed yearly discharge with zero volume error can still miss severe dry-season shortages whenever storm arrivals lag peak demand.

Reservoir operators can reserve inflow for future withdrawals. Their decisions alter downstream hydrographs and the risk of shortage during drought.<sup>13–14</sup> Satellite observations document changes in surface storage, and inventories locate the dams capable of holding water between seasons.<sup>15–17</sup> An inventory change alone cannot identify the recipient of a release.

Soils, aquifers, and seasonal snowpacks sustain river baseflow long after rainfall ends. Forest cover simultaneously shifts total evapotranspiration and seasonal runoff timing, yet by the time streamflow reaches a downstream gauge, natural catchment retention is already blended with upstream reservoir regulation before water enters an intake.<sup>18–19</sup> Same-day intake discharge bounds unstored supply without downstream carryover; isolating ecological origin inside that daily flow still requires upstream source attribution.

How much demand can a river meet on the day of withdrawal? We separate the effect of averaging flows over time from the gain in delivery under an idealized storage rule. A third quantity, the volume released in excess of concurrent inflow, comes from operating records. The analysis tests screening metrics and physical balances without examining individual statutory SEEA-EA or GEP entries.

Our global benchmark compares annual, monthly and daily balances across 26,657,218 scored basin-days on four continents. Three demand calendars move withdrawals across seasons at fixed annual volume. Observed US dam releases, satellite reservoir swings and catchment covariates test those physical patterns across regimes. A municipal benchmark in Hangzhou, China, separates delivery timing from source territory and cost valuation.<sup>20</sup>

## Results

### Annual sufficiency often coincides with daily deficits

At half of mean annual runoff, annual water balances reported 100.0% demand coverage at the median catchment. On identical gauges, dates and annual volumes, monthly aggregation met 86.4% of flat demand before direct daily matching dropped median coverage to 81.3% (Fig. 1 and Table 1). Shortening the accounting period removes implicit permission to offset dry-week deficits with earlier wet-week flows across all 72,985 basin-years in Caravan.

A partial delivery contributes to volume coverage even when the daily target is missed. The median catchment met the entire target on 56.2% of days. When we counted years with enough runoff for annual demand and at least 30 days below target, the median frequency was 90.5% of complete years. The count includes isolated days and gives no measure of the longest uninterrupted shortage.

**Figure 1. Global catchment coverage and delivery across time scales. a, Equal Earth map of 2,478 Caravan catchments coloured by five discrete storage-share classes at flat u = 0.50 and α = 0.30, with the global frequency histogram inset and the modeled Hangzhou comparator (diamond). b, Annual and monthly medians alongside direct daily (α = 0) kernel densities, medians, interquartile ranges and 10th–90th percentiles. c, Median percentage of all complete years in which annual supply met demand and at least 30 individual days fell short.**

Europe had the highest median direct coverage (88.7%) and the highest fraction of flagged years (96.9%). Oceania had lower values for both quantities (50.0% and 71.2%). Years with insufficient annual runoff remain in the denominator but cannot enter the numerator.

Static annual water-yield models reproduced broad runoff gradients across the 2,478 catchments without capturing daily delivery continuity. Uncalibrated Fu and Zhang curves correlated positively with mean annual gauged discharge. Among the four annual estimators, the fixed-Z basin adaptation of InVEST gave the lowest global root mean squared error (Table 1). Annual errors still tell nothing about delivery dates. Dynamic-Z InVEST annual yield exceeded same-day delivery by a median factor of 1.59 because wet-season surplus above demand sits alongside dry-season shortfalls.

**Table 1. Demand met across time scales and validation against annual runoff.**

| Cohort | Basins | Years | Annual % | Month % | Daily % | Flagged % |
| --- | --- | --- | --- | --- | --- | --- |
| Global | 2,478 | 72,985 | 100.0 | 86.4 | 81.3 | 90.5 |
| North America | 895 | 26,135 | 99.8 | 77.3 | 72.0 | 93.9 |
| South America | 564 | 15,477 | 99.5 | 91.2 | 87.9 | 80.3 |
| Europe | 871 | 27,451 | 100.0 | 92.1 | 88.7 | 96.9 |
| Oceania | 148 | 3,922 | 88.2 | 58.3 | 50.0 | 71.2 |
| Annual model | N | r | r² | Pred. R² | RMSE¹ |  |
| Fu, ω = 2.6 | 2,478 | 0.777 | 0.603 | 0.429 | 436.6 |  |
| Zhang, w = 1 | 2,478 | 0.775 | 0.600 | 0.452 | 427.6 |  |
| InVEST, Z = 10 | 2,478 | 0.758 | 0.574 | 0.460 | 424.7 |  |
| InVEST, dynamic Z | 2,478 | 0.757 | 0.573 | 0.374 | 457.4 |  |

¹ RMSE in mm/yr. Coverage and flagged-year frequency are basin medians for flat u = 0.50. The lower panel compares annual predictions with gauged mean runoff.

The median within-catchment loss from annual to daily coverage was 17.4 percentage points. Separate gauges can determine the two marginal medians. Across 2,150 catchments with at least ten complete years during 2001–2020, recent and full-record daily coverage had a Spearman correlation above 0.98. The paired median shift was below 0.1 percentage points. Overlap between windows limits what the comparison can establish about record length.

North America and Europe supplied 71.3% of the gauges. Under steady demand at u = 0.50 and added capacity α = 0.30, the equal-gauge sample median storage share (GMS) was 18.3% across the 2,478 four-continent catchments. The fraction with GMS ≥ 30% rose from 25.46% under equal gauge weights to 33.88% under equal continent weights and 46.38% under equal 2° block weights (Supplementary Table S1b).

### Timing alone puts every pooled irrigation cell in Zone III

We define GMS as the gain from idealized carryover divided by total delivery with storage. Holding annual demand and capacity fixed at u = 0.50 and α = 0.30, the equal-gauge median rose from 18.3% under flat demand to 20.8% under seasonal urban demand and 36.5% under seasonal irrigation (Fig. 2).

The median change within gauges from flat demand to irrigation was 14.4 percentage points. The timing error E_time measures a separate loss, the drop in demand coverage from annual to direct daily matching. That loss can be large even where a reservoir would add little supply.

**Figure 2. Aridity and storage under equal-volume demand calendars. a, Flat municipal demand. b, Seasonal irrigation demand. Numbers give median GMS in percent, with one vote per catchment. The screen uses the larger of median GMS and median timing error. At zero capacity, Zone III reflects timing error alone. The humid-row markers locate the operating and design capacities of the Hangzhou comparison.**

Each cell takes the higher of median E_time and median GMS. The lower and upper cutoffs are 10% and 30%. Under flat demand, 26 cells fell in Zone II and four in Zone III. With seasonal irrigation at u = 0.50, all 30/30 cells reached E_time ≥ 30% and 20/30 also reached GMS ≥ 30%. Timing alone put the remaining ten in Zone III, including all five zero-capacity cells.

Pooling gauges obscures regional differences. In South America, the 0.85–1.15 aridity band (n = 207) fell in Zone I at α = 0.30 under irrigation, with E_time = 8.44% and GMS = 8.92%. Across the pooled irrigation grid, raising the upper cutoff from 30% to 35% reduced the number of flagged cells to 14 (Supplementary Table S3).

**Table 2. Demand calendars, catalogued regulation and screening zones.**

| Scenario | Basins | α | Direct % | Gap, pp | GMS % | I/II/III |
| --- | --- | --- | --- | --- | --- | --- |
| Flat, u = 0.25 | 2,478 | 0.30 | 95.1 | 4.7 | 4.9 | 18/12/0 |
| Flat, u = 0.50 | 2,478 | 0.30 | 81.3 | 17.4 | 18.3 | 0/26/4 |
| Flat, u = 0.70 | 2,478 | 0.30 | 72.1 | 24.3 | 26.2 | 0/24/6 |
| Seasonal urban | 2,478 | 0.30 | 78.6 | 19.9 | 20.8 | 0/27/3 |
| Seasonal irrigation | 2,478 | 0.30 | 62.2 | 34.9 | 36.5 | 0/0/30 |
| DOR ≥5%, flat | 157 | 0.258 | — | — | 14.0 | — |
| DOR ≥5%, urban | 157 | 0.258 | — | — | 17.3 | — |
| DOR ≥20%, flat | 90 | 0.407 | — | — | 13.5 | — |
| DOR ≥20%, urban | 90 | 0.407 | — | — | 16.4 | — |

Seasonal and catalogued cases use u = 0.50. Zone counts span all six capacity settings within five aridity classes. Catalogued α is the subset median. Dashes indicate comparisons outside this grid. For irrigation, 30/30 cells meet the 30% timing cutoff, 20/30 meet both cutoffs and 10/30 qualify on timing alone, including five with zero storage.

HydroATLAS degree-of-regulation records supply an infrastructure-indexed capacity benchmark across gauged rivers.<sup>21</sup> Among the 157 catchments with at least 5% catalogued regulation, median GMS reached 14.0% under flat demand and 17.3% under seasonal urban demand; tightening the threshold to 20% retained 90 catchments whose median shares edged down to 13.5% and 16.4% (Table 2). Because the two regulated subsets sample different basins, that cross-sectional difference does not measure the marginal yield gain from expanding an individual reservoir.

### Release excess and the paired storage-drawdown cross-check

The 205 ResOpsUS dams contributed 7,246 complete dam-years.<sup>22–23</sup> Median inflow coverage was 98.7% with equal weights for positive-release years and 98.61% with annual release-volume weights. Volume-weighted monthly and daily coverage had dam medians of 83.2% and 66.3%. Positive same-day release excess (GMS_obs) accounted for a median 33.7% of releases and 19.6% of pooled release volume.

Requiring ten complete years retained 180 dams with median GMS_obs of 34.5%. Across the primary cohort, 77.3% of dam-years met the annual inflow criterion yet had at least 30 days below the daily threshold. Releases include spills and water routed through turbines. A deficit in concurrent inflow tells us little about unmet customer demand.

**Figure 3. Dam releases, drawdown and satellite storage. a, All 205 dams by observed zone and mean annual release. b, Common-date release excess and drawdown for 183 dams. All 13 off-scale ratios above 100% enter the statistics. The closure annotation uses full flow records for the 156 retained pairs. c, Active storage and full-record release excess in 181 climate matches. Diamonds and shading show binned medians and interquartile ranges. d, Relative densities of annual storage ranges and sums of reservoir medians for published and non-interpolated series.**

The paired storage-drawdown cross-check yielded a median drawdown ratio D_obs of 32.3% across 183 dams. Full-record GMS_obs correlated with D_obs at Spearman ρ = 0.782 and Pearson r = 0.151. On strictly common dates the medians were 30.69% and 32.34% (ρ = 0.783). At 151 of 183 dams the same agency reported inflow and storage. Back-calculation of inflow from storage change can couple both indicators algebraically.

Jim Woodruff Dam (1916) alone contributed 5.88% of pooled excess with a release-to-inflow ratio (O/I) of 479.02. Excluding it left 204 dams, median GMS_obs of 33.69%, pooled excess of 18.65% and ρ = 0.810. Restricting O/I to 0.8–1.2 retained 177 dams and 156 pairs. Median GMS_obs was 32.55% and pooled excess was 18.53%. Full-record correlations rose to ρ = 0.942 and r = 0.929 (Supplementary Table S4b).

Of 181 climate matches, 161 (89.0%) fell outside Zone I. Annual coverage cannot exceed one, so E_time,obs ≤ GMS_obs at all 205 dams. The observed classification therefore reduces to GMS_obs ≥ 10% for Zones II and III combined. Median observed utilization was O/I = 0.968. Only six dams lay between 0.4 and 0.6.

At fixed u = 0.50 the four-continent grid matched 79/181 labels (43.65%). The earlier archive grid matched 37.02%. Both fell below the 50.28% achieved by always predicting Zone III. The observations support a positive rank gradient with active storage (ρ = 0.562) but provide little support for predicting individual zones at fixed utilization.

Global Reservoir Storage (GRS) records cover 1999–2018.<sup>24</sup> Across 7,115 reservoirs, the sum of median annual swings was 1,096.2 km³ and the median normalized swing was 32.8% of maximum storage. Removing interpolated months left 1,635 complete-year contributors with a sum of 526.4 km³. The published series gave 510.4 km³ on those same reservoirs (Fig. 3d).

The strict non-interpolated filter retained 22.98% of GRS reservoirs with an average of 4.35 complete years per basin. Matching reservoir lists still leaves different calendar years sampled at each site. Individual annual maxima and minima also occur on non-synchronous dates, so the summed amplitude represents neither simultaneous drawdown nor total reservoir throughput.

### Catchment associations and municipal supply boundaries

The adjusted model explained 45.1% of GMS variance across 2,478 catchments at u = 0.50 and α = 0.30. A standard deviation increase in soil water was associated with a 6.07 percentage point decrease in GMS (slope −6.07, 95% CI −7.77 to −4.37). Slopes for snow fraction and forest cover were −2.61 (−3.87 to −1.35) and −2.16 (−3.42 to −0.91), respectively. The intervals allow for spatial dependence within 428 blocks (Fig. 4a and Table 3).

The global forest slope was near zero with only aridity and seasonality as controls. In adjusted continental fits, the North American slope was −2.89 percentage points per standard deviation (95% CI −4.61 to −1.17). Intervals included zero in Europe (−0.53) and Oceania (−2.33). The South American slope was positive at +3.12 (95% CI +0.82 to +5.43 across 86 blocks).

**Figure 4. Catchment associations and Hangzhou scenarios. a, Standardized GMS slopes with nominal 95% intervals clustered by 2° block. Open symbols indicate intervals spanning zero. b, Delivery ratios in the L1 replay, spatial overlap, outside-Zhejiang composite and flow-only shares, and utility value added (VA) relative to conditional savings at equal output. Each group has its own denominator.**

Forest-cover point estimates stayed negative across all five aridity strata, though confidence intervals crossed zero in the two driest bands (Table 3); cross-sectional basin contrasts do not identify the hydrological effect of afforestation.

Under the common demand rule (u = 0.50), Hangzhou had a modeled GMS of 14.5% at operating α = 0.102, between humid-cell medians of 12.4% and 17.6%. The modeled low-pressure municipal demand replay (L1 scenario benchmark driven by reanalysis forcing) used a different calendar. Annual demand-bounded delivery exceeded direct same-day delivery by a factor of only 1.010, and uncalibrated Fu gross annual water yield exceeded direct delivery 11.10-fold.

**Table 3. Natural storage associations at flat demand and α = 0.30.**

| Sample | Predictor | Basins | Blocks | pp/SD | 95% interval |
| --- | --- | --- | --- | --- | --- |
| Global | Forest cover | 2,478 | 428 | −2.16 | −3.42 to −0.91 |
| Global | Snow fraction | 2,478 | 428 | −2.61 | −3.87 to −1.35 |
| Global | Soil water | 2,478 | 428 | −6.07 | −7.77 to −4.37 |
| North America | Forest cover | 895 | 272 | −2.89 | −4.61 to −1.17 |
| South America | Forest cover | 564 | 86 | 3.12 | 0.82 to 5.43 |
| Europe | Forest cover | 871 | 27 | −0.53 | −2.44 to 1.39 |
| Oceania | Forest cover | 148 | 43 | −2.33 | −6.27 to 1.61 |
| <0.60 | Forest cover | 502 | 66 | −4.59 | −6.81 to −2.36 |
| 0.60–0.85 | Forest cover | 574 | 102 | −3.55 | −5.24 to −1.87 |
| 0.85–1.15 | Forest cover | 812 | 192 | −2.05 | −3.92 to −0.18 |
| 1.15–1.65 | Forest cover | 351 | 144 | −0.97 | −3.73 to 1.79 |
| ≥1.65 | Forest cover | 239 | 106 | −3.15 | −7.19 to 0.88 |

Coefficients express percentage points of GMS per within-sample standard deviation. Intervals allow dependence within 2° × 2° blocks. Aridity strata use their own reduced adjustment set.

Summing six overlapping domains gave 3.86 times the area and 3.87 times the gross blended yield of their disjoint union. During 2021–2025, the outside-Zhejiang share of the three-mechanism composite service allocation (46.6% flow, 43.4% soil retention, 10.0% water-quality proxy) reached 59.2% inside the operating primary catchment and fell 3.30-fold to 17.9% across the six-domain union. The normalized flow-only component similarly declined 3.77-fold from 57.9% to 15.4% (Supplementary Table S6).

At equal output, utility value added was 42.9–58.0 times the central estimate of cost savings, assuming zero raw-water price spread and mid-range exposure to energy and treatment costs. Signed savings ranged from −4.13 to +26.11 million CNY/yr. The breakeven spread B* was −0.0571 CNY/m³ at central exposure and −0.0285 at low exposure. The raw-water spread (F10) accounted for 63.66% of the span. Formal statutory CC remains NOT_ESTIMABLE pending review on 2027-01-31.

## Discussion

A year with a surplus can contain many shortfalls. Whether a store can bridge them depends on their sequence. Thirty isolated days separated by replenishing flows and thirty consecutive dry days contribute equally to the annual flag, yet the two sequences can require very different capacities.

What a water account must resolve depends on the decision it supports. While an annual yield map screens aggregate runoff volume at a catchment outlet, any claim of dependable municipal or irrigation supply also requires a dated withdrawal calendar, a defined intake location, and an explicit operating rule. Our four-continent benchmarks bound the bias introduced when analysts substitute annual runoff for dated delivery without auditing the error rate inside individual statutory SEEA-EA or GEP filings.

In Zone I both cell medians stay below 10%, though individual gauges can still exceed either cutoff. Hangzhou shows why a low annual-to-daily delivery ratio under mild demand cannot identify a utility's screening zone. The 1.010× ratio tracks demand-bounded deliveries alone. By contrast, the 11.10× Fu ratio counts wet-season gross yield far above municipal withdrawals.

In Zone II a monthly balance is a useful minimum step for separating wet and dry seasons. In heavily managed conveyance networks, opposite branch transfers can cancel within a month. The Hangzhou switching scenarios in the companion analysis (ref. 20, v3.3) gave 0% detection of zero-net intra-month bidirectional switching from monthly totals, masking 12–120 daily delivery-breach days per year.<sup>20</sup> Daily discharge or dispatch logs remain necessary to audit daily delivery floors.

Even at zero added storage, Zone III flags severe seasonal timing mismatch between runoff and withdrawal. In actively regulated basins, separating carryover delivery from flood spills requires coupled logs of opening reservoir inventory, daily inflow, outlet releases, and intake abstractions, especially because diminishing hydrological returns from new dam construction weaken installed capacity as a proxy for realized water service.<sup>25</sup>

In Hangzhou the outside-Zhejiang composite share fell from 59.2% to 17.9% as the source boundary widened. Flow alone fell from 57.9% to 15.4%. Neither comparison measures a change in benefits received by households. Affordability depends on consumption, tariffs and drought restrictions, and pollution can constrain usable supply.<sup>26–29</sup> Investment decisions can involve both distributional and economic outcomes.<sup>30</sup> Because equal-output savings cross zero, the valuation ratio has no stable bound. Its denominator also differs from those of the timing and territorial comparisons.

Transfer to poorly gauged regions depends on access to local records.<sup>31</sup> Asia enters here only through Hangzhou, and the sample contains no African gauges. Nested catchments share runoff. Even where gauge identifiers differ, equal weighting gives densely instrumented rivers more influence. Static climate normals and a selected HYSETS subset further limit geographic inference.

Observed discharge can already include upstream regulation. The simulated gain refers to an additional lossless reservoir with no dead storage, environmental releases or competing operating objectives. Half-full starts and resets after gaps can introduce water whose origin is unknown. Those assumptions matter most when storage is large relative to runoff and flow records are fragmented.

Daily matching isolates one source of uncertainty in annual supply screens. Determining who received stored water still requires records that follow releases from the outlet to the intake.

## Methods

### Gauges, periods and climate

The Caravan community archive harmonizes daily discharge and static basin attributes across national hydrometric networks.<sup>32–33</sup> Our inventory combines CAMELS-US and HYSETS in North America, CAMELS-BR and CAMELS-CL in South America, CAMELS-GB and LamaH in Europe, and CAMELS-AUS in Oceania across 1981–2020.<sup>34–40</sup> In North America, 636 of 4,621 available HYSETS stations were present in the archived selection prior to complete-year filtering. Duplicate checks between CAMELS-US and HYSETS compared normalized station codes and flagged coordinate pairs within 0.008 degrees whose drainage areas differed by less than 5% of the larger basin. Neither check returned a match, while distinct nested gauges along shared rivers remained in the cohort.

Daily river discharge enters as runoff depth (mm d⁻¹) indexed to exact calendar dates, including leap days. Scoring admits a calendar year only if every day contains a finite, nonnegative flow value. Requiring at least eight complete (not necessarily consecutive) years and mean annual runoff above 0.5 mm removed 367 basins, yielding 2,478 admitted catchments across 72,985 complete basin-years and 26,657,218 scored days (Supplementary Table S1). For the 2001–2020 stability test, we retained the 2,150 basins holding at least ten complete years and recomputed mean runoff, demand, storage capacity, and opening stock strictly inside that 20-year window. Regional and global medians weight admitted gauges equally outside the spatial-weighting sensitivity checks (Supplementary Table S1b).

Static basin aridity φ equals HydroATLAS annual FAO-56 reference potential evapotranspiration divided by annual precipitation normal P. Those climate normals define the five aridity bins and supply precipitation to every annual water-yield model. Daily ERA5-Land precipitation sets rain-day counts on scored dates only. The dimensionless HydroATLAS precipitation seasonality index sums absolute monthly departures from one twelfth of annual rainfall divided by the annual total, and monthly potential evapotranspiration sets local seasonal demand phasing.<sup>41</sup>

### Annual water yield

Four uncalibrated annual models predict long-term mean annual runoff depth at each catchment outlet using shared HydroATLAS climate inputs. The Fu curve applies ω = 2.6 with climate ratio x = φ. The rational Zhang curve uses w = 1, with w = 2 retained as a sensitivity estimate in Supplementary Table S2, and zero parameters fitted to validation discharge.

> Y = P [(1 + x<sup>ω</sup>)<sup>(1)/(ω)</sup> − x]

> Y = (P)/(1 + φ + wφ<sup>2</sup>)

Our basin-scale adaptation of InVEST 3.17 evaluates the Fu curve with x equal to φ times an effective crop coefficient. Normalized basin shares of forest, cropland, urban land and positive residual cover receive coefficients of 1.00, 0.75, 0.30 and 0.65, respectively. Plant available water capacity A in millimetres equals three times soil water percentage bounded between 50 and 350 mm. Fixed Z equals 10, whereas dynamic Z equals 0.2 times annual rain days (≥ 1 mm, bounded between 1 and 30), with predicted yield floored at zero.

> ω = min(20, 1.25 + (ZA)/(P))

This lumped basin implementation caps ω at 20, whereas the native pixel-based InVEST 3.17 user guide caps ω at 5 and separates vegetated from other land covers. Aggregating land cover before evaluating the curve therefore shifts its physical interpretation. Predictive R² equals one minus residual sum of squares divided by total sum of squares of observed runoff, contrasting with squared Pearson r². Root mean squared error retains mm/yr depth units, and the ratio of annual yield to same-day delivery compares potential runoff against demand-bounded abstraction. The replication archive links the model guide and HydroATLAS attribute catalogue.

### Daily supply and seasonal demand

Mean complete-year runoff Q̄ scales annual demand uQ̄ and storage capacity K = αQ̄ in each admitted catchment. Flat demand spans withdrawal fractions u of 0.25, 0.50 and 0.70. Seasonal urban and irrigation calendars fix u = 0.50. With r equal to monthly potential evapotranspiration divided by its twelve-month mean, monthly weights equal 1 (flat), 0.65 + 0.35r (urban) and r raised to the power 1.5 after bounding r between 0.05 and 5 (irrigation). Local evaporative demand automatically aligns each calendar to warm-season peaks without crop maps.

> d<sub>t</sub> = (uQ̄ w<sub>m(t)</sub>)/(∑<sub>j</sub> n<sub>j</sub> w<sub>j</sub>)

Here n counts calendar days per month and w is the monthly weight. Inside each month, daily demand d stays constant except for a year-end rounding closure ensuring exact summation to uQ̄ across common and leap years; annual and monthly benchmarks aggregate runoff and demand within each period, sum period-wise minima of supply and demand, and normalize by total demand over identical scored dates.

Direct watershed delivery g equals min(q, d) on every day. When an idealized reservoir of capacity K operates, total delivery y draws on opening storage S plus same-day runoff q, any residual inflow refills storage up to K, and overflow leaves as spill e under exact daily mass conservation.

> g<sub>t</sub> = min(q<sub>t</sub>, d<sub>t</sub>)

> y<sub>t</sub> = min(d<sub>t</sub>, S<sub>t−1</sub> + q<sub>t</sub>)

> S<sub>t</sub> = min(K, S<sub>t−1</sub> + q<sub>t</sub> − y<sub>t</sub>)

> e<sub>t</sub> = max(0, S<sub>t−1</sub> + q<sub>t</sub> − y<sub>t</sub> − K)

Every continuous flow segment starts half full at 0.5 K and steps through observed dates across incomplete years. Storage resets to 0.5 K only after a missing-flow break, and performance metrics score complete calendar years alone. Daily mass-balance residuals verify inflow plus opening stock against delivery, spill and closing stock on all scored days. Modeled storage share (GMS) divides reservoir delivery gain by total serviced delivery. Timing error subtracts direct daily coverage from annual coverage.

> GMS = (∑(y<sub>t</sub> − g<sub>t</sub>))/(∑y<sub>t</sub>)

> E<sub>time</sub> = F<sub>annual</sub> − (∑g<sub>t</sub>)/(∑d<sub>t</sub>)

Daily reliability measures the share of scored days on which direct runoff meets full demand d, with all threshold checks allowing a 10⁻¹² mm numerical tolerance. Flagged-year frequency divides complete years pairing annual sufficiency with at least 30 direct deficit days by total complete years. On the five-by-six aridity–capacity grid (α = 0, 0.05, 0.15, 0.30, 0.50 and 1.00), each cell takes the larger of median E_time and median GMS to assign Zone II at 0.10 and Zone III at 0.30. For infrastructure-indexed capacity checks, HydroATLAS degree of regulation (DOR, stored as percent times ten) divides by 1,000, caps between 0 and 5, and screens basins at ≥ 5% (raw ≥ 50) and ≥ 20% (raw ≥ 200).

### Observed dam fluxes and satellite inventories

ResOpsUS version 2 records daily inflows and releases (m³/s) alongside end-of-day storage (million m³). We converted mean daily flow rates into daily volumes prior to date alignment, dropped exact duplicate rows, and discarded any date with conflicting records. Admitting dams with at least five complete calendar years of paired nonnegative flows and mean annual release above 0.1 million m³ yielded 205 dams across 7,246 dam-years; parallel sensitivity cohorts required ten complete years (180 dams) or unscaled years holding at least 360 paired days.

Observed GMS_obs divides summed positive daily release excess by total release. We averaged annual coverage across years with positive release and repeated the calculation with release-volume weights. Monthly and daily fractions use release-volume weights. A dam-year qualified for the deficit flag if annual inflow reached 98% of release and daily inflow fell below 99% of release on at least 30 days. All admitted years entered the denominator.

We calculated D_obs as the sum of positive daily storage declines divided by release on the same transitions. For the paired analysis we restricted both sums in GMS_obs to those dates. Full-flow results use every paired flow date in complete years. A diagnostic closure screen retained dams with 0.8 ≤ O/I ≤ 1.2 across their full records. The screen can mechanically increase agreement and cannot certify measurement quality.

> GMS<sub>obs</sub> = (∑ max(0, O<sub>t</sub> − I<sub>t</sub>))/(∑O<sub>t</sub>)

Here O and I denote daily release and inflow volumes, and T contains paired-flow days bracketed by valid consecutive-day storage observations.

> D<sub>obs</sub> = (∑<sub>t ∈ T</sub> max(0, S<sub>t−1</sub> − S<sub>t</sub>))/(∑<sub>t ∈ T</sub> O<sub>t</sub>)

We divided the 99th-minus-1st percentile storage range by mean annual inflow. The nearest Caravan centroid within 75 km supplied an aridity proxy. Each eligible dam was matched to the nearest tabulated capacity in its own class (<0.15, 0.15–0.30, 0.30–0.60 or ≥0.60), with ties resolved downwards. We compared individual observed zones with cell classifications at fixed demand.

We used monthly GRS records for 1999–2018 after removing non-positive (≤ 0) volumes and flagged impoundment periods. Each contributor needed at least 60 valid months and one year with twelve distinct valid months. We took the median of annual maximum-minus-minimum ranges for each reservoir before summing. The archive label km³/yr denotes annual sampling of this range. We report km³ of median annual storage amplitude. The strict series excludes interpolated months and reapplies both eligibility criteria.

### Spatial inference and the municipal comparison

Ordinary least squares regressions model GMS and timing error in percentage points. Continuous predictors are centered and scaled by their within-sample population standard deviations. Adjusted pooled models include aridity, rainfall seasonality, forest cover, snow fraction (frac_snow from Caravan attributes), log(1 + area) in km², terrain slope, soil water, permafrost and log(1 + raw regulation index). Continent dummies enter unstandardized and drop out of continental fits. Within aridity strata we retain forest cover, rainfall seasonality, snow fraction, slope and continent dummies.

We assigned gauges to 2° × 2° blocks by floor(latitude/2) and floor(longitude/2). Clustered intervals used G − 1 degrees of freedom for G blocks (428 overall). Correlation across blocks and dependence between nested catchments may persist.

> y<sub>i</sub> = b + ∑<sub>j</sub> β<sub>j</sub> (x<sub>ij</sub> − μ<sub>j</sub>)/(σ<sub>j</sub>) + δ<sub>c(i)</sub> + ε<sub>i</sub>

Here y is GMS or timing error in percentage points, β is a within-sample standardized slope and δ is the continent intercept adjustment where applicable.

In Oceania, invariant snow and permafrost drop out of the adjusted model, and while the clustered regression retains the sole regulated gauge, the HC3 sensitivity omits that hat-value-one observation together with its resulting constant regulation term. Confidence intervals and tests remain nominal across the regression grid, whereas process-guided architectures offer an independent route for testing hydrological mechanisms.<sup>42</sup>

In Hangzhou we paired a common u = 0.50 replay with an L1 low-pressure municipal demand scenario driven by reanalysis forcing over 2015–2025. Both annual demand-bounded delivery and Fu gross annual yield are divided by same-day direct delivery. For 2021–2025, six overlapping supply domains are partitioned into 148 disjoint units. Outside-Zhejiang composite allocation weights flow at 46.6%, soil retention at 43.4% and the water-quality proxy at 10.0%, and flow-only shares are normalized inside each territory. Equal-output cost runs evaluate PRIMARY60 at unit price multipliers with raw-water spread and exposure varied independently (Supplementary Table S6).

## Data Availability

Caravan (https://doi.org/10.5281/zenodo.7540792), ResOpsUS v2 (https://doi.org/10.5281/zenodo.6612040) and GRS (https://doi.org/10.5281/zenodo.7855477) supply the upstream records. The Hangzhou comparison follows ref. 20, v3.3 (https://doi.org/10.5281/zenodo.24811803). The replication archive includes the comparator tables and their SHA-256 checksums.

## Code Availability

Open replication code and derived data accompany v1.2.0 on GitHub (https://github.com/chengqing198-lang/global-reservoir-water-accounting-replication) and Zenodo (https://doi.org/10.5281/zenodo.24886554). The archived basin, dam, satellite and comparator tables support figure generation, phase calculations, regression refits and numerical checks. Reconstructing those inputs from daily discharge, reservoir operations and satellite inventories requires the upstream Caravan, ResOpsUS and GRS archives.

## Declarations

### Funding

This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

### Competing interests

The author declares no competing interests.

### Author contributions

C.W. conceived the study, compiled the global catchment and reservoir datasets, performed the hydrological and statistical analyses, prepared all figures, and wrote the manuscript.

### Acknowledgements

The author thanks the maintainers of the public Caravan, ResOpsUS, GRS and HydroATLAS archives. Automated editorial assistance was used for programming, copy-editing and numerical checks, and the author takes full responsibility for the analysis and text.

## References

1. Zhang, H. et al. Natural resource accounting for urban ecosystem: A case study in Central China based on the System of Environmental-Economic Accounting. Ecological Economics 247, 109022 (2026). https://doi.org/10.1016/j.ecolecon.2026.109022

2. Younesi, M., Saadatpour, M., Afshar, A. Integration of the system of environmental economic accounting-ecosystem accounting (SEEA-EA) framework with a semi-distributed hydrological and water quality simulation model. Ecosystem Services 70, 101672 (2024). https://doi.org/10.1016/j.ecoser.2024.101672

3. Ouyang, Z. et al. Using gross ecosystem product (GEP) to value nature in decision making. Proceedings of the National Academy of Sciences 117, 14593-14601 (2020). https://doi.org/10.1073/pnas.1911439117

4. Redhead, J. W. et al. Empirical validation of the InVEST water yield ecosystem service model at a national scale. Science of The Total Environment 569-570, 1418-1426 (2016). https://doi.org/10.1016/j.scitotenv.2016.06.227

5. Hamel, P., Guswa, A. J. Uncertainty analysis of a spatially explicit annual water-balance model: case study of the Cape Fear basin, North Carolina. Hydrology and Earth System Sciences 19, 839-853 (2015). https://doi.org/10.5194/hess-19-839-2015

6. Peel, M. C., McMahon, T. A., Finlayson, B. L. Vegetation impact on mean annual evapotranspiration at a global catchment scale. Water Resources Research 46 (2010). https://doi.org/10.1029/2009wr008233

7. Yang, H., Yang, D., Lei, Z., Sun, F. New analytical derivation of the mean annual water‐energy balance equation. Water Resources Research 44 (2008). https://doi.org/10.1029/2007wr006135

8. Zhang, L. et al. A rational function approach for estimating mean annual evapotranspiration. Water Resources Research 40 (2004). https://doi.org/10.1029/2003wr002710

9. Zhang, L., Dawes, W. R., Walker, G. R. Response of mean annual evapotranspiration to vegetation changes at catchment scale. Water Resources Research 37, 701-708 (2001). https://doi.org/10.1029/2000wr900325

10. Rotenberg, E., Tatarinov, F., Muller, J. D., Yakir, D. Evapotranspiration saturation amplifies climate sensitivity of terrestrial water yield. Nature Communications 16 (2025). https://doi.org/10.1038/s41467-025-66570-6

11. Ibrahim, M., Coenders-Gerrits, M., van der Ent, R., Hrachowitz, M. Catchments do not strictly follow Budyko curves over multiple decades, but deviations are minor and predictable. Hydrology and Earth System Sciences 29, 1703-1723 (2025). https://doi.org/10.5194/hess-29-1703-2025

12. Wu, C. et al. Controlling Factors of Evapotranspiration Predictability Under Diverse Climates With the Effects of Water Storage Change in the Budyko Framework. Water Resources Research 60 (2024). https://doi.org/10.1029/2023wr034499

13. Wan, W. et al. Integrating Drought Warning Water Level With Analytical Hedging for Reservoir Water Supply Operation. Water Resources Research 61 (2025). https://doi.org/10.1029/2024wr038680

14. Salwey, S., Coxon, G., Pianosi, F., Singer, M. B., Hutton, C. National‐Scale Detection of Reservoir Impacts Through Hydrological Signatures. Water Resources Research 59 (2023). https://doi.org/10.1029/2022wr033893

15. Cooley, S. W., Ryan, J. C., Smith, L. C. Human alteration of global surface water storage variability. Nature 591, 78-81 (2021). https://doi.org/10.1038/s41586-021-03262-3

16. Yao, F. et al. Satellites reveal widespread decline in global lake water storage. Science 380, 743-749 (2023). https://doi.org/10.1126/science.abo2812

17. Lehner, B. et al. High‐resolution mapping of the world's reservoirs and dams for sustainable river‐flow management. Frontiers in Ecology and the Environment 9, 494-502 (2011). https://doi.org/10.1890/100125

18. Hoek van Dijke, A. J. et al. Shifts in regional water availability due to global tree restoration. Nature Geoscience 15, 363-368 (2022). https://doi.org/10.1038/s41561-022-00935-0

19. Ellison, D. et al. Trees, forests and water: Cool insights for a hot world. Global Environmental Change 43, 51-61 (2017). https://doi.org/10.1016/j.gloenvcha.2017.01.002

20. Wang, C. Finite-Set Delivery Identifiability and Synthetic Sensor Value in a Regulated Municipal Watershed. Preprint at Zenodo, v3.3, https://doi.org/10.5281/zenodo.24811803 (2026)

21. Linke, S. et al. Global hydro-environmental sub-basin and river reach characteristics at high spatial resolution. Scientific Data 6 (2019). https://doi.org/10.1038/s41597-019-0300-6

22. Steyaert, J. C., Condon, L. E., Turner, S. W. D., Voisin, N. ResOpsUS, a dataset of historical reservoir operations in the contiguous United States. Scientific Data 9, 34 (2022). https://doi.org/10.1038/s41597-022-01134-7

23. Steyaert, J., Condon, L., Turner, S., Voisin, N. ResOpsUS. Zenodo Version 2 (2021). https://doi.org/10.5281/zenodo.6612040

24. Li, Y. Global Reservoir Storage (GRS) dataset. Zenodo (2023). https://doi.org/10.5281/zenodo.7855477

25. Li, Y., Zhao, G., Allen, G. H., Gao, H. Diminishing storage returns of reservoir construction. Nature Communications 14 (2023). https://doi.org/10.1038/s41467-023-38843-5

26. Savelli, E., Mazzoleni, M., Di Baldassarre, G., Cloke, H., Rusca, M. Urban water crises driven by elites’ unsustainable consumption. Nature Sustainability 6, 929-940 (2023). https://doi.org/10.1038/s41893-023-01100-0

27. Jones, E. R. et al. Sub-Saharan Africa will increasingly become the dominant hotspot of surface water pollution. Nature Water 1, 602-613 (2023). https://doi.org/10.1038/s44221-023-00105-5

28. Rachunok, B., Fletcher, S. Socio-hydrological drought impacts on urban water affordability. Nature Water 1, 83-94 (2023). https://doi.org/10.1038/s44221-022-00009-w

29. Nayak, A., Rachunok, B., Thompson, B., Fletcher, S. Socio-hydrological impacts of rate design on water affordability during drought. Environmental Research Letters 18, 124027 (2023). https://doi.org/10.1088/1748-9326/ad0994

30. Johnson, J. A. et al. Investing in nature can improve equity and economic returns. Proceedings of the National Academy of Sciences 120 (2023). https://doi.org/10.1073/pnas.2220401120

31. Lin, J. et al. Making China’s water data accessible, usable and shareable. Nature Water 1, 328-335 (2023). https://doi.org/10.1038/s44221-023-00039-y

32. Kratzert, F. et al. Caravan - A global community dataset for large-sample hydrology. Scientific Data 10 (2023). https://doi.org/10.1038/s41597-023-01975-w

33. Kratzert, F. et al. Caravan - A global community dataset for large-sample hydrology. Zenodo Version 1.0 (2022). https://doi.org/10.5281/zenodo.7540792

34. Addor, N., Newman, A. J., Mizukami, N., Clark, M. P. The CAMELS data set: catchment attributes and meteorology for large-sample studies. Hydrology and Earth System Sciences 21, 5293-5313 (2017). https://doi.org/10.5194/hess-21-5293-2017

35. Arsenault, R. et al. A comprehensive, multisource database for hydrometeorological modeling of 14,425 North American watersheds. Scientific Data 7 (2020). https://doi.org/10.1038/s41597-020-00583-2

36. Chagas, V. B. P. et al. CAMELS-BR: hydrometeorological time series and landscape attributes for 897 catchments in Brazil. Earth System Science Data 12, 2075-2096 (2020). https://doi.org/10.5194/essd-12-2075-2020

37. Alvarez-Garreton, C. et al. The CAMELS-CL dataset: catchment attributes and meteorology for large sample studies – Chile dataset. Hydrology and Earth System Sciences 22, 5817-5846 (2018). https://doi.org/10.5194/hess-22-5817-2018

38. Coxon, G. et al. CAMELS-GB: hydrometeorological time series and landscape attributes for 671 catchments in Great Britain. Earth System Science Data 12, 2459-2483 (2020). https://doi.org/10.5194/essd-12-2459-2020

39. Klingler, C., Schulz, K., Herrnegger, M. LamaH-CE: LArge-SaMple DAta for Hydrology and Environmental Sciences for Central Europe. Earth System Science Data 13, 4529-4565 (2021). https://doi.org/10.5194/essd-13-4529-2021

40. Fowler, K. J. A., Acharya, S. C., Addor, N., Chou, C., Peel, M. C. CAMELS-AUS: hydrometeorological time series and landscape attributes for 222 catchments in Australia. Earth System Science Data 13, 3847-3867 (2021). https://doi.org/10.5194/essd-13-3847-2021

41. Walsh, R. P. D., Lawler, D. M. Rainfall seasonality: description, spatial patterns and change through time. Weather 36, 201-208 (1981). https://doi.org/10.1002/j.1477-8696.1981.tb05400.x

42. Höge, M., Scheidegger, A., Baity-Jesi, M., Albert, C., Fenicia, F. Improving hydrologic models for predictions and process understanding using neural ODEs. Hydrology and Earth System Sciences 26, 5085-5102 (2022). https://doi.org/10.5194/hess-26-5085-2022
