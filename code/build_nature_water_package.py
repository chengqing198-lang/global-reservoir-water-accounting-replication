"""Build the article, supporting information, editorial correspondence and verification record.
Run with Python 3.11, python-docx, pandas, Pillow and lxml on Windows.
All output streams open directly in this file's directory.
"""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess
from itertools import groupby
from zipfile import ZipFile
from lxml import etree
import pandas as pd
from PIL import Image
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SCRIPT_DIR = Path(__file__).resolve().parent
ROOT = SCRIPT_DIR.parent
if (ROOT / "data").is_dir() and (ROOT / "figures").is_dir():
    DATA_DIR = ROOT / "data"
    GLOBAL = DATA_DIR
    OBS = DATA_DIR
    LOCAL = DATA_DIR
    LOCAL_STOCK = DATA_DIR / "EXP1_SUMMARY.json"
    BIB_PATH = DATA_DIR / "CLEAN_PEER_REVIEWED_BIB_HTTP200.json"
    FIGS = ROOT / "figures"
else:
    GLOBAL = ROOT / "03_global_caravan_benchmark"
    OBS = ROOT / "02_observed_reservoirs_resopsus"
    LOCAL = ROOT.parent / "paper1_hydrology_multiscale_benchmark_20261206" / "02_multiscale_empirical_benchmark"
    LOCAL_STOCK = LOCAL / "_readonly_hz_inputs" / "EXP1_SUMMARY.json"
    BIB_PATH = ROOT / "00_literature_pack" / "CLEAN_PEER_REVIEWED_BIB_HTTP200.json"
    FIGS = ROOT / "04_figures_vector_craft"
OUT = SCRIPT_DIR

def read(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))

g = read(GLOBAL / "CARAVAN_GLOBAL_SUMMARY.json")
o = read(OBS / "OBSERVED_RESERVOIRS_SUMMARY.json")
h = read(LOCAL / "MULTISCALE_BENCHMARK_SUMMARY.json")["hangzhou"]
stock = read(LOCAL_STOCK)["m0"]["natural"]
phase = pd.read_csv(GLOBAL / "CARAVAN_GLOBAL_PHASE_DIAGRAM.csv")
reg = pd.read_csv(GLOBAL / "CARAVAN_FOREST_BUFFERING_REGRESSIONS.csv")
grid = pd.read_csv(OBS / "RESOPSUS_PHASE_VALIDATION_GRID.csv")
dams = pd.read_csv(OBS / "RESOPSUS_OBSERVED_DAM_METRICS.csv")
catalog = read(BIB_PATH)["works"]
figures = sorted(FIGS.glob("Fig*_WINNER.png"))
title = "Global annual water accounting can misattribute engineered reservoir storage to nature"
author = "Chenchen Wang 1,2,3,*"
affiliations = [
    "1 Center for Integrative Conservation & Yunnan Key Laboratory for Conservation of Tropical Rainforests and Asian Elephants, Xishuangbanna Tropical Botanical Garden, Chinese Academy of Sciences, Xishuangbanna 666303, China",
    "2 Yunnan International Joint Laboratory of Southeast Asia Biodiversity Conservation, Menglun 666303, China",
    "3 University of Chinese Academy of Sciences, Beijing 100049, China",
    "ORCID 0009-0005-4884-3861",
    "Corresponding author email: wangchengzhi22@mails.ucas.ac.cn",
]
funding = "This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors."
interests = "The author declares no competing interests."
contributions = "C.W. conceived the study, compiled the global catchment and reservoir datasets, performed the hydrological and statistical analyses, prepared all figures, and wrote the manuscript."
assistance = "Language-polishing and code-formatting assistance were used during preparation; the author independently verified all data, equations, statistical estimates, and interpretations."
headings = [
    "Annual water-yield accounting breaks down across four gauged continents",
    "Seasonal irrigation places all 30 climate–capacity cells in Zone III",
    "Observed reservoir operations verify engineered storage subsidies",
    "Natural storage indicators track lower storage shares in the global model",
]
captions = [
    "Figure 1. Global catchment coverage and delivery across time scales. a, Equal Earth map of 2,478 Caravan catchments coloured by five discrete storage-share classes at flat u = 0.50 and α = 0.30, with the global frequency histogram inset and the modeled Hangzhou comparator (diamond). b, Annual and monthly medians alongside direct daily (α = 0) kernel densities, medians, interquartile ranges and 10th–90th percentiles. c, Median static drought blindness (share of years with annual surplus and at least 30 direct deficit days).",
    "Figure 2. Aridity and storage under equal-volume demand calendars. a, Flat municipal demand. b, Seasonal irrigation demand. Numbers give median GMS in percent, with one vote per catchment. The screen uses the larger of median GMS and median timing error. At zero capacity, Zone III reflects timing error alone. The humid-row markers locate the operating and design capacities of the Hangzhou comparison.",
    "Figure 3. Observed US dam operations and global satellite reservoir swings. a, Spatial distribution of 205 ResOpsUS dams coloured by observed screening zone and scaled by mean annual outflow. b, Flux-derived storage share versus metered storage drawdown on consecutive inventory dates (13 ratios above 100% enter the rank test but lie outside the plotted range). c, Observed storage share by active-storage ratio for 181 climate-matched dams, showing binned medians and interquartile ribbons across Zone I–III bands. d, Global Reservoir Storage (1999–2018) annual swing distributions (% of maximum storage) and summed median swings for the published product (7,115 reservoirs), non-interpolated records (1,635 reservoirs), and published records on those same 1,635 contributors.",
    "Figure 4. Natural storage indicators and municipal accounting boundaries. a, Standardized coefficients for GMS at flat u = 0.50 and α = 0.30, with 95% intervals clustered in 2° × 2° blocks. b, Hangzhou at common demand fraction, six-domain overlap, and outside-province attribution. The economic comparison holds output fixed. The final product illustrates sequential application of boundary ratios.",
]
abstract = """Water reaching a city in summer may have entered its reservoir months earlier. Worldwide, annual water-yield estimates in SEEA-EA and GEP accounts, including InVEST applications, can credit nature for that storage. We compared 2,478 catchments across four continents (72,985 basin-years) with a modeled Asian anchor in Hangzhou. With demand at half of mean runoff, median coverage fell from 100.0% annually to 81.3% from same-day flows. Annual balances missed shortages in 90.5% of years at the median catchment. Switching equal-volume demand from flat to seasonal irrigation raised the median engineered storage share from 18.3% to 36.5%. All 30 aridity–storage cells then met the Zone III threshold. Across 205 US dams (7,246 dam-years), same-day release excess accounted for 33.7% of releases at the median. Metered storage drawdown gave 32.3% and tracked release excess (ρ = 0.782). Among climate-matched dams, 89.0% fell outside Zone I. Annual storage swings across 7,115 satellite reservoirs summed to 1,096.2 km³/yr, or 526.4 km³/yr using non-interpolated records. Across 428 spatial blocks, soil water, snow fraction and forest cover predicted smaller storage shares (−6.07, −2.61 and −2.16 percentage points per standard deviation). The forest association reversed in South America (+3.12)."""
intro = """Water can pass a river gauge in winter and reach a household the following summer. Both events enter the same annual water balance, although only the second delivers water when the household needs it. The interval between them matters when a government credits a watershed for reliable water supply. A flood pulse may replenish a lake, spill across a weir or pass the intake entirely. The year-end sum carries no record of which route the water took.

Ecosystem accounts increasingly place freshwater alongside crops, recreation and other services that sustain economic activity.[[1,7,29]] Gross ecosystem product (GEP) makes the contribution of ecosystems visible in public decisions. The System of Environmental-Economic Accounting—Ecosystem Accounting (SEEA-EA) relates physical services to the assets and users involved. In either setting, an estimate of water yield can enter a supply account. Annual yield maps from InVEST have been evaluated against catchment discharge and tested for parameter sensitivity.[[37,38]] An annual gauge total offers a meaningful test of the estimated volume leaving a basin. A customer buying a dependable supply has an additional interest in the dates of delivery.

The annual water balance reflects the joint influence of climate and vegetation on the share of precipitation that leaves a basin as runoff.[[40,41,42,43]] Long records support comparisons of this partition across basins with very different evaporative demand. Storage change and shifts in evapotranspiration can still alter the balance over successive decades.[[3,5,6]] An annual model could reproduce every annual total exactly and still miss a summer shortage. Whether that error matters depends on the demand calendar and the water available between successive storms.

Reservoir operators face the corresponding problem from the opposite direction. Water released today can draw on inflow accumulated under a very different weather regime. Hedging rules explicitly reserve water for future withdrawals, and downstream gauges can retain signatures of regulation.[[4,16]] Satellite observations also reveal human control over fluctuations in surface storage and regional declines in lake storage.[[25,8]] Capacity inventories locate much of the infrastructure responsible for carrying water through time.[[39]] Its contribution to delivery depends on when users call on that capacity.

Natural storage complicates attribution because soils, aquifers and seasonal snow can sustain runoff after precipitation has ceased. Tree cover changes atmospheric water loss as well as the timing of water release.[[21,35]] A gauge integrates these processes with upstream management before water reaches the hypothetical intake. The quantity accessible there places a practical bound on what an account can credit to same-day supply. Determining its ecological origin would require additional observations upstream.

An attribution test must therefore preserve the water already available on each date. It must also account for the water that can reach a user only after storage. Those quantities can be compared without assigning a monetary value to either one. They provide a physical starting point for tracing who supplies a service and who receives it.

Here we compare the annual, monthly and daily balances on the same discharge records. Setting common demand relative to runoff gives each catchment the same test, while redistributing demand within the year isolates timing. Historical US operations then allow a direct comparison of releases, inflows and changes in stored volume. Satellite storage histories extend the comparison to places without paired daily flow records. Finally, a municipal account in Hangzhou connects the catchment calculation to an identifiable intake and service area.[[2]] The comparison asks where annual volumes suffice for screening and where attributing reliable delivery requires a separate storage account."""
r1 = """At half of mean annual runoff, annual supply covered virtually the entire demand of the median catchment. The same rivers met 86.4% of demand within calendar months and supplied only 81.3% on the day requested. These estimates use identical gauges, dates and annual volumes throughout (Fig. 1 and Table 1). Each shorter interval removes an opportunity to pair an earlier surplus with a later claim on water. No change in precipitation or water use is needed to produce the difference.

Volume coverage still gives a generous impression of continuity at the intake. The median basin could meet flat demand in full on only 56.2% of days. A day with a small deficit counts once here, as does a day with no flow. In the annual account both disappear whenever sufficient water passed the gauge elsewhere in the year. At the median basin, 90.5% of all complete years combined annual sufficiency with at least 30 shortage days. This statistic counts years with repeated shortages even when intervening wet days break the dry spell.

The size of the timing penalty differed substantially across the gauged regions. European rivers supplied 88.7% of daily demand directly, yet their median drought blindness reached 96.9%. In Oceania daily coverage approached only one half, while drought blindness was less frequent. These rankings measure different features of the flow record. A basin can often fall just short of daily demand and still pass the annual test. A basin with a large annual deficit already signals scarcity at the coarsest resolution. That year drops from the numerator of the blindness measure even if shortages persist for months.

Across the same catchments, the long-term yield estimates from both Fu and Zhang correlated positively with measured mean annual discharge. Fixed and rain-day-dependent seasonality parameters also preserved much of the spatial ordering of annual runoff. With fixed Z, the basin adaptation of InVEST had the smallest global root mean squared error among the four principal estimates. Yet its annual agreement supplies no information about the disposition of water between two successive visits to an intake. The dynamic estimate exceeded same-day delivery by a median factor of 1.59. That comparison includes water exceeding demand as well as the mismatch in timing.

A shorter common period gave a further check on the role of record length. Among 2,150 eligible catchments, daily coverage ranked similarly across the full record and the recent window. The rank correlation exceeded 0.98 after demand was reset to recent mean flow. The paired median shift in daily coverage was below one tenth of a percentage point. This comparison holds gauge identity fixed while allowing the mean runoff used for sizing to change. It therefore bears on the stability of the cross-scale comparison within the available records.

Annual sufficiency and the timing penalty also have different aggregation properties. The median within-basin loss from annual to daily matching was 17.4 percentage points. Subtracting the reported global medians gives a different number because each median can select a different basin. The paired calculation preserves the identity of the river at both time scales.

Asia enters the geographic comparison through Hangzhou alone. Its supply system has an explicit intake boundary and a reconstructed inflow history. The global medians describe gauged catchments in North America, South America, Europe and Oceania. The separate Asian comparison tests how the same accounting distinction applies where the beneficiary can be located."""
r2 = """A town drawing steadily and a farmer irrigating seasonally can request the same annual volume. Their need for carryover storage differs even at the same intake. We assigned both calendars to each gauge while holding the annual demand and reservoir capacity fixed. At a capacity of 30% of mean annual runoff, a reservoir supplied a median 18.3% of delivered water through carryover under flat demand. Seasonal urban demand raised this grey-storage misattribution share (GMS) to 20.8%. Seasonal irrigation raised it to 36.5% (Fig. 2 and Table 2). Each percentage expresses the gain in delivery over direct daily abstraction as a share of delivery with storage.

The change was visible within individual catchments as well as across the cohort. Moving from flat to irrigation demand increased GMS by a paired median of 14.4 percentage points. This differs from subtracting the two cohort medians because the calendars reorder catchments. A river with summer snowmelt can deliver water during the growing season without holding spring runoff behind a dam. A river carrying most of its runoff in winter faces a different storage requirement. The experiment preserves those differences in flow timing while applying one local climate rule for demand.

The phase diagram groups catchments by aridity and repeats the comparison at six storage ratios. Each cell receives the higher risk indicated by its median storage share and median timing gap. Under flat demand at half of annual runoff, 26 cells fell in Zone II and four in Zone III. Seasonal irrigation moved the remaining 26 cells into Zone III, placing all 30 cells in Zone III including the humid end. In the zero-capacity column the storage share is zero by construction because the reservoir cannot shift water between days. Those cells cross the threshold through the gap between annual and same-day coverage alone.

Increasing annual use under a flat calendar produced a different pattern. At one quarter of mean runoff, 18 cells qualified for Zone I. At seven tenths, six cells qualified for Zone III and the other 24 remained in Zone II. At the intermediate use level, shifting demand toward local peak evaporative demand had the larger effect on zone counts. These comparisons describe cell medians across a fixed grid. Every aridity class thus contributes equally to the count, even though the classes differ in their number of gauges.

Catalogued regulation provides a second way to assign storage to each catchment. At least 5% regulation identified 157 basins using the physical units in HydroATLAS.[[33]] Their median carryover share was 14.0% under flat demand and 17.3% under seasonal urban demand. At the 20% threshold, 90 basins remained and both median shares were slightly lower. The stricter threshold selects different rivers and changes the distribution of water available on demand days. Its lower median therefore gives no estimate of the effect of enlarging an individual reservoir.

A storage ratio specifies how much runoff a basin could retain under the assumed operating rule. It leaves the purpose of an actual reservoir open. Source inventories distinguish installed capacity more readily than the share reserved for a particular customer. Daily records of inflow and release provide an independent way to examine how much water actually changes hands across dates."""
r3 = """Historical operations showed the timing mismatch directly in releases from US dams. The primary comparison covered 205 dams with 7,246 complete dam-years of paired inflow and outflow.[[23,24]] Median inflow coverage fell from 98.7% for releases matched within calendar years to 83.2% within months and 66.3% within days. At the median dam, 33.7% of release volume exceeded inflow arriving on the same day (Fig. 3). This estimate uses the releases reported by operators and requires no prescribed demand calendar.

Record length and weighting affected the interpretation of the observed share. Requiring at least ten complete years retained 180 dams with a median share of 34.5%. Pooling all releases gave a smaller share of 19.6% because that calculation gives greater influence to dams passing larger volumes. The median release-to-inflow ratio approached unity because most reported inflow eventually passed through the observed outlets. In 77.3% of all admitted dam-years, near-sufficient annual inflow coincided with at least 30 days of releases exceeding concurrent inflow. Those deficits describe the timing of water leaving the dam, including spills.

Inventory records allow a second calculation that uses a different measured quantity. Across 183 dams, cumulative declines on consecutive storage observations equalled a median 32.3% of release on matched days. This estimate tracked the flux-derived share across dams, with a Spearman rank correlation of 0.782. The much weaker Pearson correlation of 0.151 reflects the difference between agreement in rank and agreement in magnitude. At 13 dams cumulative drawdown exceeded the corresponding release volume. All observations enter the rank comparison, although the figure omits those points from the displayed range. Evaporation and diversions can lower storage independently of recorded outlet flow.

The observed operating range also distinguished dams with different timing requirements. Climate matching and sufficient storage data placed 181 dams on the aridity–storage grid. Twenty fell in Zone I, 70 in Zone II and 91 in Zone III. Thus 89.0% lay outside the lowest screening category. The observed storage ratio and release excess had a positive rank correlation of 0.562. These operators faced their own flow sequences, demand calendars and obligations to downstream users. Agreement in the direction of the association provides a descriptive check across distinct operating settings.

Monthly satellite records describe changes in inventory over a wider geographic range.[[20]] For 7,115 reservoirs, the sum of median annual storage ranges reached 1,096.2 km³/yr. Requiring a full year of non-interpolated months reduced the sum to 526.4 km³/yr. Only 1,635 reservoirs still contributed a range under that requirement. On those same reservoirs the published series gave 510.4 km³/yr. The change in contributor coverage therefore explains much of the difference between the two global sums.

Removing interpolation also changed which years remained within each retained record. A single missing month disqualifies a year even when a large rise and fall are visible. This rule protects the comparison from unequal observation windows within years. Its cost is a much smaller sample of seasonal cycles in the strict product.

A reservoir can refill several times within one year, while its maximum minus minimum inventory measures only the amplitude of that cycle. The dates of those extrema also differ from one reservoir to another. Summing the ranges describes the scale of storage movement compatible with seasonal redistribution. Identifying recipients or estimating annual throughput would require release and end-use records at those sites."""
r4 = """At fixed demand and reservoir capacity, catchments with higher soil water content gained less additional delivery from storage. Across 428 geographic blocks, soil water content had the largest negative slope among the three natural storage indicators. A one-standard-deviation increase corresponded to a 6.07 percentage point decrease in GMS under flat demand. The corresponding slopes were −2.61 for snow fraction and −2.16 for forest cover (Fig. 4 and Table 3). All three estimates come from the same fully adjusted global regression. They describe variation in the additional delivery made possible by the simulated reservoir.

Forest cover showed how the inferred association depends on the comparison being made. Adjustment for aridity and precipitation seasonality alone yielded a near-zero global forest slope. Including continent, terrain, soil water, snow, permafrost and regulation changed its sign and magnitude. In North America the adjusted forest slope was negative, with a clustered interval excluding zero. The European and Oceanian estimates also pointed downward, although their intervals included zero. In South America the slope reversed to +3.12 percentage points per standard deviation. Its interval ranged from +0.82 to +5.43 points across 86 spatial blocks.

Stratifying by aridity yielded negative forest coefficients in each climate class. The clearest negative associations occurred toward the humid end of the gradient. Uncertainty widened in the driest class, where the interval extended across zero. These estimates compare different forests, soils and precipitation calendars within each class. Neither a negative global coefficient nor a positive continental coefficient identifies what would follow a specific planting decision. Differences in evaporative loss and the season of streamflow replenishment remain possible explanations.

Hangzhou provides a humid lower-bound comparison with a named municipal beneficiary and a defined intake. At half of annual inflow and an operating storage ratio of 0.102, its modeled storage share reached 14.5%. The neighboring capacities on the global humid grid gave median shares of 12.4% and 17.6%. This agreement places the local replay within the observed-flow benchmark under a common demand rule. The actual municipal demand series defines a separate comparison with much lower pressure on the intake. At that demand the annual benchmark exceeded same-day delivery by a factor of only 1.010.

Changing the geographic boundary produced a larger discrepancy in the same account. Six overlapping supply domains summed to 3.86 times the area of their disjoint union. Gross blended water yield summed over those domains reached 3.87 times the union total. For 2021–2025 the share attributed outside Zhejiang was 59.2% in the operating catchment. Substituting the six-domain union diluted that share to 17.9%, a factor of 3.30. The choice of source territory therefore changes which upstream communities appear to supply the service.

A final boundary concerns the economic activity included in the valuation. Utility value added was 42.9–58.0 times the conditional savings estimated at equal output. Multiplying that range by the physical timing and nested-yield factors gives a hypothetical product of 168–227. The product shows how successive boundary choices can compound in an illustrative calculation. It has no interpretation as an observed overpayment, an aggregate welfare loss or a correction applicable to other cities."""
disc = """An annual water account can describe the amount of water leaving a landscape while obscuring who made it available in summer. The discrepancy begins at the point where an annual surplus is assigned to a dated demand. At that point the accounting period grants an implicit right to move water between dates. Physical storage, its operating rules and the timing of withdrawals determine whether anyone can exercise that right. The gauge comparison measures the gap under common conditions, while the dam records show how often reported releases actually draw ahead of contemporary inflow.

For an accountant, the first practical question is what the entry promises to its reader. A map of annual runoff describes a flow at a stated geographic boundary. An entry for dependable supply to irrigators also specifies beneficiaries and dates of use. SEEA-EA physical supply and use accounts can retain both quantities if the accounting boundary is explicit. A GEP valuation can then apply prices to water delivered to the beneficiary on that basis. Using the gross yield map alone would credit water that exceeded demand or arrived after the crop needed it.

The zones translate this distinction into decisions about what to measure next. In Zone I, both the storage share and the timing gap fall below ten percentage points on their respective scales. An annual estimate can serve as an initial screen at the tested demand fraction. Report the demand calendar, capacity and within-cell variation beside any such estimate. A particularly seasonal customer in a humid basin can face a different classification from the basin median. The zero-capacity irrigation results show why a timing test still matters at sites without a reservoir.

In Zone II, a monthly account is a practical place to begin disaggregating supply. Match demand to runoff in each month and check the resulting coverage against daily records where available. Report any remaining timing gap alongside the annual total. For an agreement on payments for watershed services, identify the upstream area supplying the intake during the payment period. A catchment crossing a provincial boundary requires the same physical tracing as one lying within a single jurisdiction. The Hangzhou calculation shows how adding plausible source areas can dilute the apparent contribution of an upstream province.

In Zone III, a buyer seeking dependable supply needs a dated account of storage and releases. Record opening stock, contemporaneous inflow, changes in inventory and terminal delivery in compatible units. Keep the contribution of carryover visible when assigning returns to land management and reservoir operation. Diminishing storage returns from reservoir construction give a further reason to distinguish withdrawals served from capacity installed.[[12]] A dam may sustain summer delivery even where an annual yield estimate is already accurate. Conversely, an irrigation shortfall can remain large when little active capacity is available to serve peak demand.

Economic interpretation requires a similar distinction at the customer end. Water tariffs and the distribution of consumption can shape exposure to drought and household affordability.[[10,14,18]] Water quality can also constrain usable supply even where sufficient water passes the intake.[[11]] These effects matter when valuing investments in nature and their distribution across users.[[13]] The benchmark measures volumes available against a specified schedule and leaves quality and prices to the application. Utility value added includes labor and built capital used in treatment, conveyance and retail distribution. An account of watershed benefits needs an identifiable change in costs or services at a common output boundary.

Several features of the evidence set limits on transfer. Gauge locations reflect monitoring networks, and complete-year screening further selects rivers with sustained observations. Continental medians give each admitted basin equal weight. Areas with limited public hydrological records need local evidence before the thresholds inform a payment formula.[[15]] Daily measured flow may already contain regulation upstream, so even the direct ledger can include inherited infrastructure effects. Conversely, groundwater and natural lake storage can shift water across dates before it reaches a gauge. Both processes qualify the interpretation of same-day water as a purely ecological contribution.

The demand experiment and the operational evidence also answer different questions about storage. The former compares deliveries under identical rules, without reservoir evaporation, sectoral priorities or environmental release obligations. The latter measures reported flows at actual dams where operating rules and end uses are partly unknown. Satellite ranges extend coverage while offering less temporal detail than the daily records. Land-cover regressions describe associations among monitored basins and cannot identify the effect of restoration on a particular low flow. Better local evidence would pair upstream gauges with dated intake, release and inventory observations across growing seasons.

These distinctions leave annual water yield with a clear place in ecosystem accounts. It supplies the long-term physical context for a claim on water at a specific intake. Where seasonal delivery carries economic value, that claim also needs a date and a record of the water carried into it. Those two entries allow a reader to trace how much the watershed supplied and how much the operator made available when it was needed."""
methods = """### Gauges, periods and climate

The Caravan community archive harmonizes gauge records and basin attributes across national and regional networks.[[9,19]] The inventory used here draws on CAMELS and HYSETS in North America, CAMELS-BR and CAMELS-CL in South America, CAMELS-GB and LamaH in Europe, and CAMELS-AUS in Oceania.[[36,32,31,34,30,27,28]] In North America, 636 of 4,621 available HYSETS stations were screened under a geographically and climatically stratified selection rule before quality control. Coverage refers to the available inventory during 1981–2020. Gauge identifiers had to be unique. The cross-network check for CAMELS-US and HYSETS compared normalized station codes and flagged pairs within 0.008 degrees on both coordinates if their areas differed by less than 5% of the larger area. Neither check returned a match. Distinct outlets on the same river can still drain nested areas.

Daily discharge was expressed as depth over the catchment. Each series was aligned to calendar dates, including leap days. Admitted years contained a finite nonnegative discharge on every date. Basins required at least eight complete years and mean annual runoff above 0.5 mm. Complete years need not be consecutive. Basin means and scoring denominators use only those years. The recent-window sensitivity required ten complete years during 2001–2020 and recalculated mean runoff, demand, capacity and initial stock for that window. Medians weight basins equally throughout the gauge comparison.

Aridity φ divides HydroATLAS annual reference potential evapotranspiration (FAO-56) by its annual precipitation normal P. These static climate normals determine the aridity bins and supply the precipitation input to the static models. Daily ERA5-Land precipitation is a reanalysis estimate. It determines rain-day frequency on scored dates and is distinct from the precipitation normal. The HydroATLAS precipitation seasonality index sums absolute monthly deviations from one twelfth of annual precipitation and divides by the annual total.[[44]] Its scale is dimensionless. Monthly potential evapotranspiration determines the local season of peak demand independently of that precipitation index.

### Annual water yield

Each annual model predicts runoff depth per year at the basin outlet. For the Fu curve we used ω = 2.6 and a climate ratio x equal to φ. The rational Zhang curve uses w = 1, with w = 2 retained as a sensitivity estimate in Supplementary Table S2. Their common precipitation input permits direct comparison against mean annual gauged runoff. No parameter was fitted to the same runoff values used for validation.

@eq fu

@eq zhang

The basin adaptation of InVEST 3.17 applies the Fu function with x equal to φ times an effective crop coefficient. Fractions for forest, cropland and urban cover were divided by 100. Residual cover was the positive part of one minus their sum. We normalized the four fractions to sum to unity and assigned coefficients of 1.00, 0.75, 0.30 and 0.65, respectively. Available water capacity A in millimetres was three times the soil water percentage, bounded between 50 and 350. Fixed Z equalled 10. Dynamic Z was 0.2 times the annual count of days with at least 1 mm precipitation, bounded between 1 and 30. We evaluated the lower limit of zero on the resulting yield.

@eq omega

This basin approximation uses an upper ω bound of 20. The native pixel-based InVEST guide applies a cap of 5 and distinguishes vegetated from other land covers. Aggregating land cover before applying the curve changes its meaning. Predictive R² equals one minus the ratio of residual sum of squares to the total sum of squares for observed runoff. Pearson correlation measures linear association across catchments. Its square generally differs from predictive R². Root mean squared error retains the original depth units. The annual yield divided by same-day delivery compares potential runoff with a demand-limited quantity.

### Daily supply and seasonal demand

For each basin, mean complete-year runoff Q̄ sets both the annual demand uQ̄ and storage capacity K = αQ̄. Demand was flat at demand fractions of 0.25, 0.50 and 0.70. The urban and irrigation calendars both used 0.50. Let r denote monthly potential evapotranspiration divided by its twelve-month mean. Flat weights were one, urban weights were 0.65 + 0.35r, and irrigation weights raised r to the power 1.5 after bounding it between 0.05 and 5. Each local calendar thus follows evaporative demand in its own hemisphere. The scenarios approximate contrasting seasons of use without inferring actual withdrawals or crop areas.

@eq demand

Here n is the number of days in each month and w is the corresponding weight. Demand d is constant within a month apart from a year-end adjustment for floating-point rounding. Annual demand sums to its target in common and leap years. For annual and monthly water-balance benchmarks we first summed flow and demand within each period. We then summed the smaller of the two totals across periods and divided by total demand. All three resolutions score exactly the same dates.

Direct delivery g on day t is the smaller of daily runoff q and demand d. With storage, delivery y can also draw from opening stock S. Remaining water fills the reservoir up to K and any excess spills as e. These equations conserve water separately on every observed day.

@eq green

@eq delivery

@eq stock

@eq spill

Each continuous run starts half full and continues through observed days in incomplete years. A missing flow breaks continuity and resets the next opening inventory to half capacity. Only complete years contribute to scores. The daily balance residual tests inflow plus opening stock against delivery, spill and closing stock. The storage share compares the two delivery ledgers over identical days. Timing error compares annual coverage with direct daily coverage.

@eq share

@eq gap

Daily reliability counts days when direct runoff meets the full request. Drought blindness counts complete years with annual inflow at least as large as demand and at least 30 direct shortage days, divided by all complete years. In each of five aridity classes and six storage settings, the screen takes the larger of the median timing gap and median GMS. Boundaries of 0.10 and 0.30 enter the higher zone. HydroATLAS degree of regulation (DOR) is encoded as percent times ten. Dividing the raw index by 1,000 yields a capacity fraction, bounded here between zero and five. Thus raw values of 50 and 200 implement 5% and 20% regulation. Storage so assigned is a catalog proxy for the gauge catchment.

### Observed dam fluxes and satellite inventories

ResOpsUS version 2 supplies daily flows in cubic metres per second and storage in million cubic metres. We converted each daily mean flow to a daily volume before matching dates. We removed repeated identical records and excluded dates with conflicting entries. The primary cohort required five complete calendar years of paired nonnegative flows and mean annual release exceeding 0.1 million cubic metres. Sensitivities used ten complete years or admitted years with at least 360 paired days. Partial sums use the observed dates without rescaling.

Observed GMS divides the sum of positive daily release excess over reported inflow by total release. Annual coverage averages matched fractions across years with positive release. Daily and monthly coverage weight by release. Observed blindness requires annual inflow of at least 98% of release and at least 30 days with inflow below 99% of release. The denominator includes all admitted years. For consecutive inventory dates, we summed positive declines and divided by release on matched dates. Declines can include evaporation, diversions and discrepancies in the reported balance. Agency estimates can back-calculate inflow from storage and releases, introducing shared measurement error. We retained all drawdown ratios above one for inference.

@eq observed

Here O and I denote outlet and inflow volumes by day. For the drawdown ratio, T contains days with paired flows and valid inventories on successive dates.

@eq drawdown

Observed active storage is the difference between the 99th and first storage percentiles divided by mean annual inflow. A nearby catchment supplies the climate normal when its centroid is within 75 km of the dam. We used great-circle distance and assigned its aridity to the dam. The model-free comparison treats actual releases as the demand proxy, including hydropower releases and spills. It cannot identify deliveries to a particular customer. The observed overlay uses four active-storage classes, with edges at 0.15, 0.30 and 0.60. Its zone counts classify individual dams. The simulated diagram instead classifies cells using their medians.

Global Reservoir Storage (GRS) records cover 1999–2018. We retained positive finite monthly volumes and excluded flagged impoundment periods. Each series needed 60 qualifying months and each annual range needed twelve distinct qualifying months. We interpret the p95–p05 range of the published normalized storage series in percentage points. A reservoir contributes the median of its annual maximum minus minimum volumes to the global sum. The non-interpolated sensitivity reapplies both criteria after excluding interpolated months. A common-contributor comparison evaluates the published product on the reservoirs with complete non-interpolated years.

### Spatial inference and the municipal comparison

We fitted ordinary least squares to GMS and timing error in percentage points. Continuous predictors were centered and scaled by their population standard deviation within each estimation sample. The fully adjusted global regression includes aridity, precipitation seasonality, forest cover, snow fraction, log area, slope, soil water, permafrost, log of one plus the raw regulation index, and continent indicators. Continental models omit continent indicators. Aridity-stratified regressions use forest cover, seasonality, snow and slope with continent indicators. Supplementary Table S5 also reports the climate-adjusted models. We assigned each outlet to a 2° × 2° block by taking the floor of latitude/2 and longitude/2. The snow variable is the fraction of precipitation falling as snow, a proxy for seasonal snow storage. Soil water content is a basin attribute rather than an inventory measured on each demand day. Finite-sample corrections use the number of occupied blocks minus one for interval degrees of freedom.

@eq regression

Here y is the outcome in percentage points, β is a within-sample standardized slope and δ is the continent intercept adjustment where applicable.

Constant snow and permafrost in Oceania drop from the adjusted design. One regulated basin identifies its DOR coefficient. Its coefficient and the centered intercept lack independent support for inference. Removing that saturated observation preserves the other identifiable slopes and residual degrees of freedom for the heteroscedasticity check. Spatial clustering allows dependence inside blocks but spatial correlations can extend across boundaries. Flexible process models offer a complementary route to learning catchment dynamics when additional observations support them.[[22]]

For Hangzhou S01 we applied the common demand fraction rule to reconstructed daily inflows during 2015–2025. A separate replay preserved municipal demand and the documented intake and terminal boundaries. The 0.541 Gm³ opening stock is a dated inventory. The 0.197 Gm³ is cumulative intake drawn from water of unknown prior history. Disjoint spatial units partition the union of six domains and preserve a single assignment of each area. The recent attribution calculation divides the outside-Zhejiang contribution by its own domain total in each comparison. Utility value added and conditional equal-output savings use different economic boundaries. Their sequential product with physical overlap and timing ratios is illustrative. Independent continuous daily intake inflow was unavailable for validating this local replay."""
si = """# Supplementary Information

Global annual water accounting can misattribute engineered reservoir storage to nature

Chenchen Wang

## Supplementary Note S1. Gauge selection and duplicate screening

We aligned each hydrograph to a common calendar and admitted complete years separately for each gauge. An absent date invalidates its year for scoring. A neighboring year can still contribute all of its observations. In HYSETS, 636 of 4,621 available stations were screened under a geographically and climatically stratified rule before complete-year filtering. We tested normalized station codes and checked near-coincident outlet locations against drainage area in the two overlapping North American networks. This procedure identifies candidate duplicate stations while allowing legitimately nested basins to remain. Table S1 traces the regions through selection. These two networks were CAMELS-US and HYSETS. The benchmark gives each gauge equal weight.

@table S1

## Supplementary Note S2. Annual yield and demand calendars

Reference potential evapotranspiration and precipitation normals refer to the same hydrographic attribute system. The annual equations use their ratio. Daily precipitation from reanalysis enters the rain-day estimate of Z. The four cover coefficients apply to the normalized shares of forest, cropland, urban land and residual cover. This design preserves a single annual prediction per basin and model. Table S2 compares it with mean annual gauged runoff on the same cohort.

@eq fu

@eq zhang

@eq omega

@table S2

Local monthly potential evapotranspiration fixes the shape of the urban and irrigation calendars. If a month has the mean potential evapotranspiration, both weights equal one. More days in a month increase its share of annual demand even with identical daily weights. Let r be the ratio of monthly to average monthly potential evapotranspiration. The three weights and their normalization are as follows.

@eq weights

@eq demand

Each cell in Table S3 is a separate comparison at a specified capacity. The zero-capacity case supplies no additional water by construction. A large timing error alone can therefore put it in Zone III. The zone is assigned before rounding the two medians. Each set of six capacity estimates uses the same catchments within its aridity class.

@table S3

## Supplementary Note S3. Dam water balances and satellite interpolation

Paired inflow and release volumes refer to the same calendar day. Direct matching uses the smaller volume each day. Summing positive release excess gives the complementary part of total release. Agency back-calculations can tie the inflow estimate to measured level or storage. A statistical association between the two diagnostics can therefore partly reflect common measurement inputs. Drawdown also responds to evaporation, diversions and errors in the level–storage relation.

@eq observed

For the full-record balance we integrated paired fluxes after the initial inventory date through the last valid inventory date. A missing intervening date prevents a continuous full-record comparison. Only twelve dams had both complete flow coverage and a finite ratio to endpoint storage change. A small endpoint difference can make this ratio unstable even across a long record. The consecutive-day diagnostic instead sums within uninterrupted runs and does not bridge gaps. Thirteen drawdown ratios exceed 100% and retain their measured ranks.

The geographic overlay requires climate proximity and a finite active-storage estimate. Its twenty cells count individual dam classifications. A site's nearest catchment describes regional climate rather than the reservoir's precise drainage area. The satellite sensitivity requires every month of a calendar year to meet its stated coverage rule. A reservoir may meet the overall duration criterion yet have no complete year. Table S4 reports the qualifying and contributing populations separately.

@table S4

## Supplementary Note S4. Spatially clustered estimates

Table S5 gives the full regression coefficient grid. The climate-adjusted comparison includes forest cover, aridity and rainfall seasonality. The fully adjusted comparison adds snow, area, slope, soil water, permafrost and regulation. The pooled fit includes continent indicators. Within aridity strata the comparison holds seasonality, snow, slope and continent fixed. Aridity is the ratio of potential evapotranspiration to precipitation. All standardized slopes refer to a standard deviation within the particular estimation sample.

The daily timing gap has one fit per regime and design because its direct ledger has zero storage. The storage share has a separate fit at each positive capacity. Each entry gives the coefficient, its block-clustered standard error, a nominal 95% interval and a two-sided p-value. The three demand regimes have equal annual volume. Continent contrasts use the alphabetically first represented continent as the reference. An em dash following a coefficient denotes unsupported inference on a term identified by the single regulated Oceanian basin. Snow and permafrost have no within-sample variation there.

@table S5

## Supplementary Note S5. Hangzhou intake, source territory and value

The common-demand fraction replay and the municipal-demand replay use the same reconstructed river arrival series for different questions. The former locates Hangzhou on the aridity–capacity grid. The latter follows dated withdrawals to the municipal delivery boundary. The opening reservoir stock has no observed prior history. Only the portion subsequently taken at the intake enters the unknown-history intake total. Water exported downstream and water remaining in storage have separate entries.

Spatial sums over six source domains can count the same land more than once. Partitioning their union into disjoint units removes this overlap. The out-of-province shares compare the operating source area with the union for identical years. Value added at the utility and conditional equal-output savings measure different economic quantities. Table S6 shows the sequential product solely to identify how these choices compound. It gives no estimate of a realized transfer or a legally payable amount.

@table S6"""
cover = """# Letter to the Chief Editor

Nature Water

Dear Chief Editor,

Please consider my Article, “Global annual water accounting can misattribute engineered reservoir storage to nature”. A city can receive its full annual allocation while relying on a dam for much of its summer supply. When an ecosystem account assigns that delivery to the upstream landscape, the accounting interval determines who receives credit. The manuscript tests this proposition using the same rivers at annual, monthly and daily resolution.

The comparison spans 2,478 gauged catchments, with identical annual demand under flat and seasonal calendars. The annual benchmark reports full median coverage under moderate flat demand. Direct daily abstraction meets 81.3%. Concentrating the same volume in the irrigation season raises the median storage contribution from 18.3% to 36.5%. Every climate class then includes a timing gap large enough to question an annual attribution. These results matter even at zero installed capacity, where an annual surplus can still conceal shortages during peak demand.

Actual dam operations offer a separate test using reported inflows and releases. Among 205 US dams, the median same-day release excess is 33.7%. Inventory declines at the 183 dams with storage records give a similar median and closely related ranks. The satellite comparison extends the physical evidence worldwide and identifies the change in sample coverage when interpolated months are excluded. The paper distinguishes those storage fluctuations from water delivered to a particular customer.

For readers working on water policy, the practical decision is whether annual runoff can support a claim about reliable supply. The manuscript gives three screening categories and identifies the records needed in each. Its forest results also bear on conservation contracts. The association between forest cover and storage dependence changes sign in South America, limiting the transfer of a global coefficient to a local agreement.

The article connects these measurements at the point where a water service changes hands. A watershed account can record the daily flow reaching an intake, while the operator records the stock carried through a dry spell.

My companion preprint, Wang 2026, Zenodo 10.5281/zenodo.24811804, establishes the local Hangzhou accounting framework. The present study retains that municipal example as a humid comparator and supersedes its geographic scope by four continents. It adds 7,300-plus observed reservoir records across the US operations and satellite inventories. The two inventories can include the same dam. Their counts describe complementary evidence, and the manuscript reports their denominators separately. The global catchment experiment, seasonal demand comparison and spatially clustered estimates address questions beyond the local preprint.

I am the sole author and corresponding author. I take responsibility for the analysis, interpretation and manuscript. The data sources, cohort criteria, mathematical definitions and sensitivity estimates accompany the submission so readers can trace each comparison to its physical boundary.

Sincerely,

Chenchen Wang  
wangchengzhi22@mails.ucas.ac.cn

# PNAS transfer card

Proposed classification is Sustainability Science.

For a broad sustainability readership, lead with the attribution of dependable water between ecosystems and infrastructure. Connect seasonal irrigation to the physical accounts used for watershed investment. Suitable editorial expertise spans hydrology, natural capital accounting and reservoir operations.

## Significance Statement

A river can carry enough water over a year and still run short when people need it. Reservoirs bridge that gap, yet an annual account can assign their contribution to the watershed. We compare daily river flows with seasonal water needs and check the result against releases and storage changes at operating dams. The mismatch grows when irrigation concentrates withdrawals in warm months. Catchments with more soil water, snow and forest cover generally show lower storage shares, although the forest association reverses in South America. Recording when water arrives and when users take it would help governments distinguish watershed benefits from the reliable supply that operators provide."""
# Tables are populated from machine-readable records at build time.
regimes = {"flat_u25":"Flat, u = 0.25", "flat_u50":"Flat, u = 0.50", "flat_u70":"Flat, u = 0.70",
           "seas_urb_u50":"Seasonal urban", "seas_irr_u50":"Seasonal irrigation"}
regime_order = ["flat_u50", "seas_urb_u50", "seas_irr_u50"]
models = {"Y_fu_mm_yr":"Fu, ω = 2.6", "Y_zhang_w1_mm_yr":"Zhang, w = 1", "Y_invest317_Z10_mm_yr":"InVEST, Z = 10",
          "Y_invest317_dynZ_mm_yr":"InVEST, dynamic Z", "Y_zhang_w2_mm_yr":"Zhang, w = 2"}
terms = dict(intercept="Intercept", phi_HA="Aridity", SI_P="Rainfall seasonality", for_pc_sse="Forest cover", frac_snow="Snow fraction",
             log1p_area_km2="Log area", slp_dg_sav="Slope", swc_pc_syr="Soil water", prm_pc_sse="Permafrost",
             log1p_dor_pc_pva="Log regulation")
designs = {"A":"Climate-adjusted", "B":"Fully adjusted", "C_A":"Climate-adjusted", "C_B":"Fully adjusted", "D":"Aridity-stratified"}
def region(value):
    return str(value).replace("GLOBAL","Global").replace(">=","≥").replace("-","–")
def number(value, digits=1):
    return f"{value:,.{digits}f}".replace("-", "−")
def pct(value):
    return number(100*value)
def table_text(header, rows):
    def line(cells):
        return "| " + " | ".join(str(v) for v in cells) + " |"
    rows = list(rows)
    assert all(len(r)==len(header) for r in rows)
    return "\n".join([line(header),line(["---"]*len(header)),*(line(row) for row in rows)])
def panel(label, header, rows):
    return label + "\n\n" + table_text(header,rows)
def blocks(*items):
    return "\n\n".join(items)
def table_title(name):
    return "**" + name + "**"

def main_tables():
    rows = []
    for s, v in g["headline"].items():
        m = v["regime_medians"]["flat_u50"]
        rows.append([region(s), f"{v['N']:,}",f"{v['basin_years']:,}",*[pct(m[k]) for k in ("F_annual","F_monthly","F_daily_0","drought_blindness")]])
    rows.append(["Annual model","N","r","r²","Pred. R²","RMSE¹",""])
    for k, name in list(models.items())[:4]:
        m = g["static_validation"]["GLOBAL"]["models"][k]
        rows.append([name,"2,478",number(m["Pearson_r"],3),number(m["Pearson_r_squared"],3),number(m["predictive_R2"],3),number(m["RMSE_mm_yr"]),""])
    one = blocks(table_title("Table 1. Demand met across time scales and validation against annual runoff."),
        table_text(["Cohort","Basins","Years","Annual %","Month %","Daily %","Blind %"],rows),
        "¹ RMSE in mm/yr. Coverage and blindness are basin medians for flat u = 0.50. The lower panel compares annual predictions with gauged mean runoff.")
    rows = []
    for key, name in regimes.items():
        m = g["headline"]["GLOBAL"]["regime_medians"][key]
        zone_counts = phase.loc[(phase.scope=="GLOBAL") & (phase.regime==key),"zone"].value_counts()
        rows.append([name,"2,478","0.30",pct(m["F_daily_0"]),pct(m["E_temp"]),pct(m["GMS_a030"]),"/".join(str(zone_counts.get(z,0)) for z in ("I","II","III"))])
    for threshold in (5,20):
        m = g["observed_DOR"]["GLOBAL"]["catalog_percent"][f"at_least_{threshold}"]
        for key, name in [("flat_u50","flat"),("seas_urb_u50","urban")]:
            rows.append([f"DOR ≥{threshold}%, {name}",m["N"],number(m["alpha_median"],3),"—","—",pct(m["regime_medians"][key]["GMS"]),"—"])
    two = blocks(table_title("Table 2. Demand calendars, catalogued regulation and screening zones."),
        table_text(["Scenario","Basins","α","Direct %","Gap, pp","GMS %","I/II/III"],rows),
        "Seasonal and catalogued cases use u = 0.50. Zone counts span all six capacity settings within five aridity classes. Catalogued α is the subset median. Dashes indicate comparisons outside this grid.")
    rows=[]
    focal=reg[(reg.regime=="flat_u50") & (reg.alpha==.30)]
    for r in focal.itertuples():
        if ((r.spec=="B" and r.term in ["swc_pc_syr","frac_snow","for_pc_sse"]) or
                (r.spec in ("C_B","D") and r.term=="for_pc_sse")):
            rows.append([region(r.scope),terms[r.term],f"{r.N:,}",r.N_clusters,number(r.estimate_pp,2),
                         number(r.cluster_CI95_low,2)+" to "+number(r.cluster_CI95_high,2)])
    three=blocks(table_title("Table 3. Natural storage associations at flat demand and α = 0.30."),
        table_text(["Sample","Predictor","Basins","Blocks","pp/SD","95% interval"],rows),
        "Coefficients express percentage points of GMS per within-sample standard deviation. Intervals allow dependence within 2° × 2° blocks. Aridity strata use their own reduced adjustment set.")
    return one,two,three

def supplementary_tables():
    out = {}
    qc=g["QC"]
    names={"camels":"CAMELS-US","camelsbr":"CAMELS-BR","camelscl":"CAMELS-CL","hysets":"HYSETS","lamah":"LamaH","camelsgb":"CAMELS-GB","camelsaus":"CAMELS-AUS"}
    rows=[[name,qc["raw_by_region"][k],qc["admitted_by_region"][k],qc["raw_by_region"][k]-qc["admitted_by_region"][k]] for k,name in names.items()]
    rows.append(["All regions",qc["raw"],qc["admitted"],len(qc["excluded"])])
    out["S1"]=blocks(table_title("Supplementary Table S1. Gauge inventory and complete-year screening."),
        table_text(["Collection","Screened","Admitted","Excluded"],rows),
        f"The admitted sample contributes {qc['total_complete_basin_years']:,} years and {qc['scored_basin_days']:,} scored days. All exclusions had fewer than eight complete years.")
    out["S2"]=blocks(table_title("Supplementary Table S2. Annual yield against gauged runoff."),
        table_text(["Region","Annual model","r","r²","Pred. R²","RMSE"],(
            [region(s),name,*[number(m[k],3) for k in ("Pearson_r","Pearson_r_squared","predictive_R2")],number(m["RMSE_mm_yr"])]
            for s,v in g["static_validation"].items() for field,name in models.items() for m in [v["models"][field]])),
        "RMSE is in mm/yr. Predictive R² uses uncalibrated predictions.")
    panels=[]
    for key, label in regimes.items():
        subset=phase[(phase.scope=="GLOBAL") & (phase.regime==key)]
        rows=[]
        for abin, group in subset.groupby("aridity_bin",sort=False):
            rows.append([region(abin),int(group.N.iloc[0]),*[f"{pct(r.GMS_median)} / {pct(r.E_temp_median)} / {r.zone}" for r in group.sort_values("alpha").itertuples()]])
        panels.append(panel(label,["Aridity","N","α = 0","0.05","0.15","0.30","0.50","1.00"],rows))
    out["S3"]=blocks(table_title("Supplementary Table S3. Global climate–capacity cells by demand calendar."),
        "Each entry gives median GMS (%), median timing gap (pp) and zone, in that order.",*panels)
    rows=[]
    for k,label in [("primary","Complete, ≥5 yr"),("exact_ge10","Complete, ≥10 yr"),("ge360_ge5","≥360 d, ≥5 yr"),("ge360_ge10","≥360 d, ≥10 yr")]:
        v=o[k]; rows.append([label,v["dams"],f"{v['dam_years']:,}",pct(v["GMS_obs"]["median"]),pct(v["F_annual_obs"]["median"]),pct(v["F_monthly_obs"]["median"]),pct(v["F_daily_0_obs"]["median"])])
    storage_rows=[[region(r.aridity_bin),region(r.alpha_bin),r.n_dams,r.zone_I_count,r.zone_II_count,r.zone_III_count,number(100*r.GMS_obs_median) if r.n_dams else "—"] for r in grid.itertuples()]
    grs_rows=[]
    for k,label in [("published_product","Published"),("noninterpolated_only","Non-interpolated")]:
        v=o["GRS"][k];grs_rows.append([label,f"{v['qualifying_reservoirs']:,}",f"{v['complete_year_contributors']:,}",f"{v['complete_reservoir_years']:,}",number(v["sum_median_annual_swing_km3_per_year"]),number(v["annual_swing_pct_of_max"]["median"])])
    out["S4"]=blocks(table_title("Supplementary Table S4. Observed operations, climate matching and satellite coverage."),
        panel("US flow cohorts. Coverage and GMS are dam medians in percent.",["Cohort","Dams","Years","GMS","Annual","Month","Daily"],rows),
        panel("Climate-matched dams by observed active storage.",["Aridity","Active α","Dams","I","II","III","GMS %"],storage_rows),
        panel("Satellite inventory ranges. Swing is the sum of reservoir medians in km³/yr.",["Product","Eligible","With range","Years","Swing","Swing/max %"],grs_rows))
    panels=[]
    for (design,scope), frame in reg.groupby(["spec","scope"],sort=False):
        for (outcome,alpha), group in frame.groupby(["outcome","alpha"],sort=False,dropna=False):
            rows=[]
            for term, term_rows in group.groupby("term",sort=False):
                label=terms.get(term,term.replace("continent[","").rstrip("]")+" contrast")
                row=[label]
                subset=term_rows.set_index("regime")
                for regime in regime_order:
                    r=subset.loc[regime]
                    if r.singleton_dependent_term:
                        row.append(number(r.estimate_pp,3)+"; —")
                    else:
                        pval=f"{r.cluster_p:.3g}" if r.cluster_p else "<1e−300"
                        row.append(f"{number(r.estimate_pp,3)} ({number(r.cluster_SE,3)}) [{number(r.cluster_CI95_low,3)}, {number(r.cluster_CI95_high,3)}], {pval}")
                rows.append(row)
            header=["Term","Flat","Seasonal urban","Seasonal irrigation"]
            outcome_name="Timing gap" if pd.isna(alpha) else f"GMS at α = {alpha:.2f}"
            fit=group.drop_duplicates("regime").set_index("regime")
            r2=" / ".join(number(fit.loc[k,"R2"],3) for k in regime_order)
            label=f"{region(scope)} · {designs[design]} · {outcome_name}. N = {int(group.N.iloc[0]):,}, blocks = {group.N_clusters.iloc[0]}, R² = {r2}."
            panels.append(panel(label,header,rows))
    out["S5"]=blocks(table_title("Supplementary Table S5. Coefficients across demand regimes and storage capacities."),
        "Entries give estimate (SE) [95% confidence interval], p. The three R² values follow column order. All demand regimes use u = 0.50.",*panels)
    place=h["placement"]; loc=h["temporal_full"]; geo=h["spatial"]; attr=h["attribution"]["2021-2025"]["out_of_Zhejiang"]
    replay=next(v for v in place["same_utilization_replay"] if v["u"]==.5 and v["capacity_basis"]=="M0")
    comp=next(v for v in g["comparators"]["Hangzhou_S01"]["placements"] if v["u"]==.5 and v["capacity_basis"]=="M0")
    rows=[
        ["Climate","PET/P",number(place["phi"],3),"ratio"],
        ["Storage","Operating / design capacity ratios",number(place["alpha_M0"],3)+" / "+number(place["alpha_Qiandao_design_over_M0_inflow"],3),"ratio"],
        ["Common use","Operating GMS",pct(replay["GMS"]),"%"],
        ["Humid bracket","GMS at α = 0.05 / 0.15"," / ".join(pct(v["GMS_median"]) for v in comp["Caravan_global_brackets"]),"%"],
        ["Municipal use","Demand / terminal use"," / ".join(number(loc[k]/1e9,3) for k in ("demand_m3","M0_terminal_use_m3")),"Gm³"],
        ["Reservoir","Opening / closing inventory"," / ".join(number(loc[k]/1e9,3) for k in ("M0_opening_reservoir_stock_m3","M0_closing_reservoir_stock_m3")),"Gm³"],
        ["Intake","Unknown-history cumulative withdrawal",number(stock["unknown_history_intake_m3"]/1e9,3),"Gm³"],
        ["Intake","First intake with traced history",number(loc["first_intake_m3"]/1e9,3),"Gm³"],
        ["Timing","Annual / direct delivery",number(loc["annual_to_daily0"],3),"×"],
        ["Territory","Disjoint units / union area",f"{geo['units']} / {geo['union_area_km2']:,.0f}","count / km²"],
        ["Overlap","Six-domain area / blended yield multiples",number(geo["area_multiple"],2)+" / "+number(geo["yield_blend_mm_gross_multiple"],2),"×"],
        ["Attribution","Outside Zhejiang, operating / union",pct(attr["S01_PRIMARY"])+" / "+pct(attr["SIX_DOMAIN_UNION"]),"%"],
        ["Attribution","Operating share / union share",number(attr["primary_over_union"],2),"×"],
        ["Valuation","Utility value added / conditional savings","–".join(number(v) for v in h["utility_VA_over_conditional_delta_range"]),"×"],
        ["Illustration","Sequential product","–".join(number(h["hypothetical_stacking"]["pure_timing"][k],0) for k in ("times_utility_VA_low","times_utility_VA_high")),"×"],
    ]
    out["S6"]=blocks(table_title("Supplementary Table S6. Hangzhou water and attribution ledgers."),
        table_text(["Boundary","Quantity","Estimate","Unit"],rows),
        "Flows accumulate over 2015–2025. Inventories refer to the first and last dates. Outside-province attribution uses 2021–2025.")
    return out

# Small expression trees preserve editable fractions, indices and exponents in Word.
def sub(a,b): return ("sub",a,b)
def power(a,b): return ("pow",a,b)
def frac(a,b): return ("frac",a,b)
def overbar(a): return ("bar",a,None)
qt,dt,gt,yt,st,et=[sub(v,"t") for v in ("q","d","g","y","S","e")]
prev=sub("S","t−1")
eqs={
    "drawdown":[sub("D","obs")," = ",frac([sub("∑","t ∈ T")," max(0, ",prev," − ",st,")"],[sub("∑","t ∈ T")," ",sub("O","t")])],
    "regression":[sub("y","i")," = b + ",sub("∑","j")," ",sub("β","j")," ",frac([sub("x","ij")," − ",sub("μ","j")],sub("σ","j"))," + ",sub("δ","c(i)")," + ",sub("ε","i")],
    "fu":["Y = P [",power(["(1 + ",power("x","ω"),")"],frac("1","ω"))," − x]"],
    "zhang":["Y = ",frac("P",["1 + φ + w",power("φ","2")])],
    "omega":["ω = min(20, 1.25 + ",frac("ZA","P"),")"],
    "demand":[dt," = ",frac(["u",overbar("Q")," ",sub("w","m(t)")],[sub("∑","j")," ",sub("n","j")," ",sub("w","j")])],
    "green":[gt," = min(",qt,", ",dt,")"],
    "delivery":[yt," = min(",dt,", ",prev," + ",qt,")"],
    "stock":[st," = min(K, ",prev," + ",qt," − ",yt,")"],
    "spill":[et," = max(0, ",prev," + ",qt," − ",yt," − K)"],
    "share":["GMS = ",frac(["∑(",yt," − ",gt,")"],["∑",yt])],
    "gap":[sub("E","time")," = ",sub("F","annual")," − ",frac(["∑",gt],["∑",dt])],
    "observed":[sub("GMS","obs")," = ",frac(["∑ max(0, ",sub("O","t")," − ",sub("I","t"),")"],["∑",sub("O","t")])],
    "weights":[sub("w","flat")," = 1,     ",sub("w","urban")," = 0.65 + 0.35r,     ",sub("w","irrigation")," = ",power("min(5, max(0.05, r))","1.5")],
}
def equation_text(node):
    if isinstance(node,str): return node
    if isinstance(node,list): return "".join(map(equation_text,node))
    kind,a,b=node
    if kind=="bar": return equation_text(a)+"\u0304"
    left,right=equation_text(a),equation_text(b)
    if kind=="frac": return "("+left+")/("+right+")"
    tag="sub" if kind=="sub" else "sup"
    return left+f"<{tag}>"+right+f"</{tag}>"

def word_math(parent,node):
    if isinstance(node,str):
        run=OxmlElement("m:r"); t=OxmlElement("m:t");t.set(qn("xml:space"),"preserve");t.text=node;run.append(t);parent.append(run)
    elif isinstance(node,list):
        for item in node: word_math(parent,item)
    else:
        kind,a,b=node
        if kind=="bar":
            elem=OxmlElement("m:bar");pr=OxmlElement("m:barPr");pos=OxmlElement("m:pos");pos.set(qn("m:val"),"top");pr.append(pos);elem.append(pr)
            e=OxmlElement("m:e");elem.append(e);word_math(e,a);parent.append(elem)
            return
        outer,names={"sub":("sSub",("e","sub")),"pow":("sSup",("e","sup")),"frac":("f",("num","den"))}[kind]
        elem=OxmlElement("m:"+outer);parent.append(elem)
        for name,child in zip(names,(a,b)):
            part=OxmlElement("m:"+name);elem.append(part);word_math(part,child)

# Number references by first citation, independent of bibliography inventory order.
order=[]
def citation(match):
    ids=[int(k) for k in match.group(1).split(",")]
    for k in ids:
        if k not in order: order.append(k)
    numbers=sorted(order.index(k)+1 for k in ids)
    spans=[]
    for _,values in groupby(enumerate(numbers),lambda i:i[1]-i[0]):
        seq=[v for _,v in values];spans.append(str(seq[0]) if len(seq)==1 else f"{seq[0]}–{seq[-1]}")
    return "<sup>"+",".join(spans)+"</sup>"
def cite(s):
    return re.sub(r"\[\[([0-9,]+)\]\]",citation,s)
def reference(index,w):
    names=w["authors"]
    def compact(person):
        family,sep,given=person.partition(",")
        return family+(", "+" ".join(word[0]+"." for word in re.findall(r"[^\W\d_]+",given)) if sep else "")
    authors=", ".join(map(compact,names)) if len(names)<=5 else compact(names[0])+" et al."
    details=", ".join(str(w[k]) for k in ("volume","page") if w[k])
    ver=str(w.get("version") or "").strip()
    if ver: details=(details+", " if details else "")+(ver if ver.lower().startswith("version") else f"Version {ver}")
    clean_t=re.sub(r"\s+"," ",w["title"].strip())
    if clean_t.isupper(): clean_t=clean_t[0]+clean_t[1:].lower()
    return f"{index}. {authors} {clean_t}. {w['journal']}"+(" "+details if details else "")+f" ({w['year']}). https://doi.org/{w['doi']}"
def bib_value(v):
    return str(v).replace("&",r"\&").replace("%",r"\%").replace("_",r"\_")
def bibliography():
    entries=[]
    for i,k in enumerate(order,1):
        w=catalog[k-1]
        fields={"author":" and ".join(w["authors"]),"title":w["title"],"journal":w["journal"],"year":w["year"],
                "volume":w["volume"],"number":w["issue"],"pages":w["page"],"version":w.get("version",""),"doi":w["doi"]}
        entries.append(f"@{'misc' if w['doi'].startswith('10.5281/') else 'article'}{{ref{i:02},\n"+
                       ",\n".join("  "+key+" = {"+bib_value(v)+"}" for key,v in fields.items() if v)+"\n}")
    return blocks(*entries)+"\n"
main_name="01_NatureWater_Main_Manuscript"
si_name="02_Supplementary_Information"
cover_name="03_Cover_Letter_NatureWater_and_PNAS_AdaptCard"
bib_name="04_References_Verified_HTTP200.bib"
audit_name="MANUSCRIPT_BUILD_AUDIT.json"
def expand_equations(s):
    return re.sub(r"(?m)^@eq (\w+)$",lambda m:"> "+equation_text(eqs[m[1]]),s)
def article():
    first=blocks("# "+title,author,*affiliations,"## Abstract",abstract,"## Introduction",cite(intro),"## Results")
    tables=main_tables()
    sections=[]
    for i,content in enumerate([r1,r2,r3,r4]):
        paras=cite(content).split("\n\n")
        paras.insert(2,"**"+captions[i]+"**")
        if i!=2: paras.insert(5,tables[{0:0,1:1,3:2}[i]])
        sections.append(blocks("### "+headings[i],*paras))
    refs_after=cite(disc)
    method_text=expand_equations(cite(methods))
    refs=blocks(*(reference(i,catalog[k-1]) for i,k in enumerate(order,1)))
    return blocks(first,*sections,"## Discussion",refs_after,"## Methods",method_text,"## Data Availability",
        "Caravan daily discharge and attributes are available under doi:10.5281/zenodo.7540792. ResOpsUS version 2 is available under doi:10.5281/zenodo.6612040. Monthly Global Reservoir Storage records are available under doi:10.5281/zenodo.7855477. The Hangzhou comparator is documented under doi:10.5281/zenodo.24811804. The supplementary tables report the derived estimates and their denominators.",
        "## Code Availability","The accompanying Python builder reproduces the article, tables and document checks from the benchmark outputs. The catchment and reservoir analysis scripts are maintained with those outputs. Requests for the analysis materials can be addressed to the corresponding author.",
        "## Declarations","### Funding",funding,"### Competing interests",interests,"### Author contributions",contributions,"### Editorial assistance",assistance,
        "## References",refs)+"\n"
def supporting():
    content=si
    for name,value in supplementary_tables().items():
        content=content.replace("@table "+name,value)
    return expand_equations(content)+"\n"

def set_font(style,size,bold=False,color="20292E"):
    style.font.name="Arial";style.font.size=Pt(size);style.font.bold=bold;style.font.color.rgb=RGBColor.from_string(color)
def field(p,instruction):
    item=OxmlElement("w:fldSimple");item.set(qn("w:instr"),instruction);p._p.append(item)
def write_runs(p,s):
    for part in re.split(r"(<sup>.*?</sup>)",s):
        if part.startswith("<sup>"):
            run=p.add_run(part[5:-6]);run.font.superscript=True
        elif part: p.add_run(part)
def rule(parent,name,weight):
    el=OxmlElement("w:"+name);el.set(qn("w:val"),"single");el.set(qn("w:sz"),str(weight));el.set(qn("w:color"),"536367");parent.append(el)
def add_table(doc,raw):
    data=[[v.strip() for v in line.strip("|").split("|")] for line in raw.splitlines()]
    rows=[data[0],*data[2:]]; n=len(rows[0])
    tab=doc.add_table(rows=0,cols=n);tab.alignment=WD_TABLE_ALIGNMENT.CENTER;tab.autofit=False
    natural=[min(28,max(len(str(row[j])) for row in rows))**.67 for j in range(n)]
    if rows[0][0]=="Term": natural=[1.04,1.33,1.33,1.33]
    if rows[0][0]=="Aridity" and n==8: natural=[1.0,.65,1,1,1,1,1,1]
    widths=[Mm(159.2*w/sum(natural)) for w in natural]
    for col,w in zip(tab.columns,widths):col.width=w
    edges=OxmlElement("w:tblBorders");rule(edges,"top",8);rule(edges,"bottom",8);tab._tbl.tblPr.append(edges)
    for i,row in enumerate(rows):
        tr=tab.add_row();pr=tr._tr.get_or_add_trPr();pr.append(OxmlElement("w:cantSplit"))
        if i==0:pr.append(OxmlElement("w:tblHeader"))
        for j,(cell,v) in enumerate(zip(tr.cells,row)):
            cell.width=widths[j]
            header=i==0 or row[0]=="Annual model"
            p=cell.paragraphs[0];p.paragraph_format.space_before=Pt(1.4);p.paragraph_format.space_after=Pt(1.4)
            p.paragraph_format.line_spacing=1.02;p.paragraph_format.keep_with_next=header
            if j and re.match(r"^[+−≥<\d]",v):p.alignment=WD_ALIGN_PARAGRAPH.RIGHT
            run=p.add_run(v);run.font.name="Arial";run.font.size=Pt(8);run.bold=header
            if header:
                ed=OxmlElement("w:tcBorders");rule(ed,"bottom",5);cell._tc.get_or_add_tcPr().append(ed)
def word_document(name,markdown,label):
    doc=Document()
    prop=doc.core_properties;prop.title=title if name==main_name else label;prop.author="Chenchen Wang";prop.last_modified_by="Chenchen Wang";prop.comments=""
    sec=doc.sections[0];sec.page_width=Mm(210);sec.page_height=Mm(297)
    sec.left_margin=sec.right_margin=sec.top_margin=sec.bottom_margin=Mm(25.4)
    sec.header_distance=sec.footer_distance=Mm(12.7)
    normal=doc.styles["Normal"];set_font(normal,10.5);normal.paragraph_format.space_after=Pt(6);normal.paragraph_format.line_spacing=1.14
    for sty,size in [("Title",24),("Heading 1",16),("Heading 2",12),("Caption",9)]:
        s=doc.styles[sty];set_font(s,size,True,"194C48" if sty!="Caption" else "26383C")
        s.font.italic=False;s.paragraph_format.keep_with_next=True;s.paragraph_format.space_before=Pt(10);s.paragraph_format.space_after=Pt(5)
    header=sec.header.paragraphs[0];run=header.add_run("Water yield and reservoir storage   /   "+label);run.font.size=Pt(8);run.font.color.rgb=RGBColor.from_string("52656A")
    foot=sec.footer.paragraphs[0];foot.alignment=WD_ALIGN_PARAGRAPH.RIGHT;field(foot,"PAGE")
    lookup={"> "+equation_text(tree):tree for tree in eqs.values()}
    in_refs=False
    chunks=markdown.strip().split("\n\n")
    for i,block in enumerate(chunks):
        if block.startswith("# "):
            p=doc.add_paragraph(block[2:],style="Title")
            if i and name==cover_name:p.paragraph_format.page_break_before=True
        elif re.match(r"^#{2,3} ",block):
            level=1 if block.startswith("## ") else 2;s=block.lstrip("# ");p=doc.add_heading(s,level)
            in_refs=s=="References"
            if s=="Introduction" or (name==si_name and s.startswith("Supplementary Note") and "S1." not in s):
                p.paragraph_format.page_break_before=True
        elif block in lookup:
            p=doc.add_paragraph();para=OxmlElement("m:oMathPara");math=OxmlElement("m:oMath");word_math(math,lookup[block]);para.append(math);p._p.append(para)
        elif block.startswith("|"):add_table(doc,block)
        elif block.startswith("**"):
            s=block.strip("*");p=doc.add_paragraph(style="Caption")
            if s.startswith("Figure "):
                lead,sep,end=s.partition(". ");p.add_run(lead+sep).bold=True;p.add_run(end).bold=False
                index=int(s.split()[1].strip("."))-1
                image_p=doc.add_paragraph();image_p.alignment=WD_ALIGN_PARAGRAPH.CENTER
                image_p.paragraph_format.line_spacing=1;image_p.add_run().add_picture(str(figures[index]),width=Mm(159.2))
            else:p.add_run(s)
        else:
            p=doc.add_paragraph()
            if name==main_name and i==1 and block==author:
                r1=p.add_run("Chenchen Wang ");r2=p.add_run("1,2,3,*");r2.font.superscript=True
            else:
                write_runs(p,block.replace("  \n","\n"))
            if in_refs:
                p.paragraph_format.left_indent=Mm(6);p.paragraph_format.first_line_indent=Mm(-6)
                p.paragraph_format.space_after=Pt(2.6);p.paragraph_format.line_spacing=1.06
                for run in p.runs:run.font.size=Pt(8.8)
            if i+1<len(chunks) and chunks[i+1].startswith("|"):
                p.paragraph_format.keep_with_next=True
            if name==main_name and i in range(1,7):
                for run in p.runs:run.font.size=Pt(9 if i>1 else 12);run.bold=i==1
    doc.save(OUT/(name+".docx"))
def words(s):
    return re.findall(r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:%|×)?|[^\W\d_]+(?:[’'–-][^\W\d_]+)*",s,re.UNICODE)
def prose(markdown,start,end):
    part=markdown.split("## "+start+"\n",1)[1].split("\n## "+end+"\n",1)[0]
    return [x for x in part.strip().split("\n\n") if not x.startswith(("#","**","|",">","¹","Seasonal and catalogued","Coefficients express"))]
def expand_ids(labels):
    result=set()
    for lab in labels:
        for part in lab.split(","):
            endpoints=[int(x) for x in part.split("–")]
            result.update(range(endpoints[0],endpoints[-1]+1))
    return result
def doc_inspect(path):
    doc=Document(path)
    with ZipFile(path) as z:
        elements=[etree.fromstring(z.read(k)) for k in z.namelist() if k.endswith(".xml")]
        root=etree.fromstring(z.read("word/document.xml"))
        text="\n".join("".join(p.xpath(".//*[local-name()='t']/text()")) for tree in elements for p in tree.xpath("//*[local-name()='p']"))
        paragraphs=["".join(p.xpath(".//*[local-name()='t']/text()")) for p in root.xpath("//*[local-name()='body']/*[local-name()='p']")]
        citations=[c for c in root.xpath("//*[local-name()='r'][./*[local-name()='rPr']/*[local-name()='vertAlign'][@*[local-name()='val']='superscript']]/*[local-name()='t']/text()") if re.fullmatch(r"[\d,–]+",c)]
        omml=len(root.xpath("//*[local-name()='oMathPara']"))
        media=[z.read(k) for k in z.namelist() if k.startswith("word/media/")]
    return doc,text,citations,omml,media,paragraphs

def audit(main,supp,letter,bib):
    checks={}
    def test(name,condition,**info):
        checks[name]={"status":"PASS" if condition else "FAIL",**info}
    saved=[(OUT/(name+".md")).read_text(encoding="utf-8") for name in (main_name,si_name,cover_name)]
    test("markdown_roundtrip",saved==[main,supp,letter])
    inspected=[doc_inspect(OUT/(name+".docx")) for name in (main_name,si_name,cover_name)]
    doc,text,superscripts,_,media,wp=inspected[0]
    public="\n".join(saved+[v[1] for v in inspected])
    phrases=[chr(100)+v for v in ("elv",)]+["leverag","utiliz","underscor","multifaceted","pivotal","foster","harness","intricate","nuanced","showcas","noteworthy","paramount","catalyz"]
    hits=re.findall(r"\b(?:"+"|".join(phrases)+r")\w*",public,re.I)
    test("prose_vocabulary",not hits,hits=sorted(set(hits)))
    scaffold=r"\b(?:Stage\s*[- ]?(?:15|16)|Route\s*2|Spec\s+(?:A|B|C_B|D)|C_B|M0|B1|B2|Phase\s*1|v3|offload\w*)\b"
    hits=re.findall(scaffold,public,re.I)
    test("public_identifiers",not hits,hits=sorted(set(hits)))
    latex_hits=re.findall(r"\$|\\(?:frac|sum|alpha)\b","\n".join(v[1] for v in inspected))
    test("native_equations",not latex_hits and all(x[3]==n for x,n in zip(inspected,[methods.count("@eq "),si.count("@eq "),0])),
         equation_counts=[v[3] for v in inspected],raw_delimiter_hits=len(latex_hits))
    clean=lambda s:re.sub(r"<sup>[\d,–]+</sup>","",s)
    parts={k:[clean(x) for x in prose(main,k,n)] for k,n in [("Abstract","Introduction"),("Introduction","Results"),("Results","Discussion"),("Discussion","Methods"),("Methods","Data Availability")]}
    counts={k:sum(len(words(x)) for x in v) for k,v in parts.items()}
    sentences=[s for k in ("Abstract","Introduction","Results","Discussion") for p in parts[k] for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])",p.replace("Fig. ","Fig ")) if s]
    lengths=[len(words(s)) for s in sentences];mean=sum(lengths)/len(lengths);short=sum(n<=16 for n in lengths)/len(lengths)
    sig=letter.split("## Significance Statement\n\n")[1].strip()
    significance=len(words(sig));body=sum(counts[k] for k in ("Introduction","Results","Discussion"))
    letter_count=len(words(letter.split("Dear Chief Editor,")[1].split("Sincerely,")[0]))
    test("word_counts",170<=counts["Abstract"]<=195 and 95<=significance<=115 and 3500<=body<=4200 and 1600<=counts["Methods"]<=2000 and 550<=counts["Introduction"]<=650 and 2100<=counts["Results"]<=2500 and 800<=counts["Discussion"]<=950,
         sections=counts,body=body,significance=significance,cover_body=letter_count)
    test("narrative_cadence",13.5<=mean<=16.5 and short>=.62 and max(lengths)<=28,mean=round(mean,4),share_at_most_16=round(short,5),sentences=len(lengths),maximum=max(lengths),
         over_28=[s for s,n in zip(sentences,lengths) if n>28],opening_sentence_words=len(words(abstract.split(". ")[0])))
    works=main.split("## References\n\n")[1].strip().split("\n\n")
    ref_ids={int(w.split(". ",1)[0]) for w in works}
    text_ids=expand_ids(re.findall(r"<sup>([\d,–]+)</sup>",main.split("## Data Availability")[0]))
    word_ids=expand_ids(superscripts)
    bib_rows=re.findall(r"@\w+\{ref(\d+),\n(.*?)\n\}",bib,re.S)
    bib_ids={int(i) for i,fields in bib_rows}
    excluded={"10.1038/s41893-021-00718-2","10.1016/j.jhydrol.2022.128655"}
    expected={w["doi"] for w in catalog}-excluded
    bib_dois=set(re.findall(r"  doi = \{([^}]+)\}",bib));refs_dois={w.split("https://doi.org/")[-1] for w in works}
    metadata_ok=True
    for (i,fields),row in zip(bib_rows,works):
        w=catalog[order[int(i)-1]-1]
        source_fields={"title":w["title"],"author":" and ".join(w["authors"]),"journal":w["journal"],"pages":w["page"],"volume":w["volume"],"number":w["issue"],"version":w.get("version",""),"year":w["year"],"doi":w["doi"]}
        metadata_ok &= all((key+" = {"+bib_value(value)+"}") in fields for key,value in source_fields.items() if value)
        metadata_ok &= row.endswith("https://doi.org/"+w["doi"]) and row in wp
    test("citation_parity",text_ids==word_ids==ref_ids==bib_ids==set(range(1,43)) and len(works)==len(bib_rows)==42 and bib_dois==refs_dois==expected and metadata_ok and not any(k in public+bib for k in excluded),
         cited=len(text_ids),references=len(works),bib_entries=len(bib_rows),missing=sorted(text_ids-ref_ids),orphan=sorted(ref_ids-text_ids),excluded_dois_present=len(bib_dois & excluded))
    test("bibliography_http_records",all(catalog[i-1]["http_status"]==200 for i in order),records=len(order),verification_basis="HTTP observations in supplied bibliography inventory")
    dims=[im.width.mm for im in doc.inline_shapes];dpi=[]
    for path in figures:
        with Image.open(path) as im:dpi.append([round(v,2) for v in im.info["dpi"]])
    assets_match=[hashlib.sha256(v).digest() for v in media]==[hashlib.sha256(p.read_bytes()).digest() for p in figures]
    test("winner_figures",len(dims)==len(figures)==4 and all(abs(v-159.2)<=.2 for v in dims) and assets_match and all(abs(d-600)<1 for pair in dpi for d in pair),widths_mm=dims,dpi=dpi,identical_media=assets_match)
    test("page_layout",all(abs(sec.page_width.mm-210)<.05 and abs(sec.page_height.mm-297)<.05 and all(abs(m.mm-25.4)<.05 for m in (sec.top_margin,sec.bottom_margin,sec.left_margin,sec.right_margin)) for v in inspected for sec in v[0].sections)
         and len(doc.tables)==3 and all(c in main and c in wp for c in captions),main_tables=len(doc.tables),reopened_documents=3)
    for label, raw, parsed in zip(("main","supplement","letter"),saved,inspected):
        md_tables=[block for block in raw.split("\n\n") if block.startswith("|")]
        doc_tables=parsed[0].tables
        parity=len(md_tables)==len(doc_tables)
        for block,table in zip(md_tables,doc_tables):
            entries=[[c.strip() for c in row.strip("|").split("|")] for row in block.splitlines()]
            values=[[c.text for c in row.cells] for row in table.rows]
            parity &= [entries[0],*entries[2:]]==values
        test(label+"_table_text",parity,tables=len(doc_tables))
    statements=[author,*affiliations,funding,interests,contributions,assistance]
    test("author_and_declarations",all(s in wp and s in main for s in statements)
         and public.count(assistance)==2 and len(words(title))<=15)
    metrics=reconcile(main,supp)
    test("empirical_reconciliation",all(row["match"] for row in metrics),observations=metrics)
    test("supplement_grid",len(reg)==1980 and len(phase)==750 and len(grid)==20 and len(reg.groupby(["spec","scope","regime","outcome","alpha"],dropna=False))==270 and all(f"Supplementary Table S{i}." in supp for i in range(1,7)),
         regression_coefficient_rows=len(reg),fits=270,positive_storage_settings=sorted(reg.alpha.dropna().unique().tolist()),regimes=list(regime_order))
    ap=OUT/audit_name
    if not ap.exists():ap.write_text("{}\n",encoding="utf-8")
    script="""$items = Get-ChildItem -LiteralPath . -File -Recurse -Force
    $items | ForEach-Object { $a = Get-Acl -LiteralPath $_.FullName
    [pscustomobject]@{name=$_.Name; protected=$a.AreAccessRulesProtected; inherited=@($a.Access | Where-Object IsInherited).Count; explicit=@($a.Access | Where-Object { -not $_.IsInherited }).Count} } | ConvertTo-Json -Compress"""
    acl=json.loads(subprocess.check_output(["powershell.exe","-NoProfile","-NonInteractive","-Command",script],cwd=OUT,text=True))
    if isinstance(acl, dict): acl=[acl]
    acl=[row for row in acl if not row["name"].endswith("_RECEIPT.md")]
    test("windows_acl",all(not v["protected"] and v["inherited"]>0 and v["explicit"]==0 for v in acl),files=acl)
    good=all(k["status"]=="PASS" for k in checks.values())
    ap.write_text(json.dumps({"status":"PASS" if good else "FAIL","checks":checks},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in checks.items() if v["status"]!="PASS" or k in ("word_counts","narrative_cadence")},ensure_ascii=False,default=str))
    if not good:raise SystemExit(1)

def reconcile(main,supp):
    rows=[]
    def check(source,value,template,fmt,where=main,scale=1):
        shown=fmt(value*scale)
        sample=template.format(shown)
        rows.append({"quantity":source,"source_value":float(value),"display":shown,"match":sample in where})
    integer=lambda v:f"{v:,.0f}"
    one=lambda v:number(v,1)
    two=lambda v:number(v,2)
    three=lambda v:number(v,3)
    for k,phrase in [("admitted","{} catchments"),("total_complete_basin_years","{} basin-years")]:
        check("Caravan "+k,g["QC"][k],phrase,integer)
    glob=g["headline"]["GLOBAL"]["regime_medians"]
    for scenario,key,phrase in [
        ("flat_u50","F_annual","{}% annually"),("flat_u50","F_daily_0","{}% from same-day flows"),
        ("flat_u50","drought_blindness","shortages in {}% of years"),("flat_u50","GMS_a030","share from {}%"),
        ("seas_irr_u50","GMS_a030","to {}%."),("seas_urb_u50","GMS_a030","(GMS) to {}%"),
        ("flat_u50","F_monthly","rivers met {}%"),("flat_u50","Rel_daily_0","only {}% of days")]:
        check(scenario+" "+key,glob[scenario][key],phrase,one,scale=100)
    n3=len(phase[(phase.scope=="GLOBAL") & (phase.regime=="seas_irr_u50") & (phase.zone=="III")])
    check("Irrigation high-risk global cells",n3,"All {} aridity–storage cells",integer)
    for key,label in [("at_least_5","identified {} basins"),("at_least_20","threshold, {} basins")]:
        check("Catalog regulation "+key,g["observed_DOR"]["GLOBAL"]["catalog_percent"][key]["N"],label,integer)
    for key,label in [("dams","{} US dams"),("dam_years","{} dam-years")]:
        check("US primary "+key,o["primary"][key],label,integer)
    check("US median release excess",o["primary"]["GMS_obs"]["median"],"for {}% of releases",one,scale=100)
    check("Long-record dam count",o["exact_ge10"]["dams"],"retained {} dams",integer)
    check("Long-record observed GMS",o["exact_ge10"]["GMS_obs"]["median"],"median share of {}%",one,scale=100)
    cross=o["storage_crosscheck"]
    check("Inventory cross-check count",cross["dams_with_any_storage"],"Across {} dams",integer)
    check("Median observed drawdown",cross["GMS_stor_drawdown"]["median"],"drawdown gave {}%",one,scale=100)
    check("Release excess versus drawdown rank correlation",cross["GMS_obs_vs_drawdown"]["spearman"]["coefficient"],"ρ = {}",three)
    check("Drawdown above one",(dams.GMS_stor_drawdown>1).sum(),"At {} dams",integer)
    check("Mapped dams",grid.n_dams.sum(),"placed {} dams",integer)
    check("Mapped dams outside lowest zone",(grid.zone_II_count.sum()+grid.zone_III_count.sum())/grid.n_dams.sum(),"{}% fell outside Zone I",one,scale=100)
    check("Satellite range contributors",o["GRS"]["published_product"]["complete_year_contributors"],"{} satellite reservoirs",integer)
    for k,phrase in [("published_product","to {} km³/yr"),("noninterpolated_only","or {} km³/yr")]:
        check(k+" aggregate swing",o["GRS"][k]["sum_median_annual_swing_km3_per_year"],phrase,one)
    check("Strict complete-year satellite contributors",o["GRS"]["noninterpolated_only"]["complete_year_contributors"],"Only {} reservoirs",integer)
    check("Common-sample satellite swing",o["GRS"]["published_swing_sum_on_noninterpolated_contributors_km3_per_year"],"gave {} km³/yr",one)
    focus=reg[(reg.regime=="flat_u50") & (reg.alpha==.30)]
    sample=focus[focus.spec=="B"]
    check("Spatial inference blocks",sample.N_clusters.iloc[0],"Across {} spatial blocks",integer)
    for s,k,phrase in [("GLOBAL","for_pc_sse","and {} percentage points"),("GLOBAL","swc_pc_syr","({},"),("GLOBAL","frac_snow","{} and"),("South America","for_pc_sse","(+{})")]:
        frame=focus[(focus.scope==s) & (focus.term==k) & (focus.spec.isin(["B","C_B"]))]
        check(s+" "+terms[k],frame.estimate_pp.item(),phrase,two)
    placement=h["placement"]
    comp=next(v for v in g["comparators"]["Hangzhou_S01"]["placements"] if v["u"]==.5 and v["capacity_basis"]=="M0")
    local=next(v for v in placement["same_utilization_replay"] if v["u"]==.5 and v["capacity_basis"]=="M0")
    check("Operating capacity ratio",placement["alpha_M0"],"storage ratio of {},",three)
    check("Hangzhou common-demand GMS",local["GMS"],"share reached {}%",one,scale=100)
    for x,phrase in zip(comp["Caravan_global_brackets"],["shares of {}%","and {}%."]):
        check("Humid bracket "+str(x["alpha"]),x["GMS_median"],phrase,one,scale=100)
    for k,phrase in [("area_multiple","summed to {} times"),("yield_blend_mm_gross_multiple","reached {} times")]:
        check("Spatial "+k,h["spatial"][k],phrase,two)
    attr=h["attribution"]["2021-2025"]["out_of_Zhejiang"]
    for k,phrase in [("S01_PRIMARY","was {}% in the operating"),("SIX_DOMAIN_UNION","to {}%, a factor")]:
        check("Outside province "+k,attr[k],phrase,one,scale=100)
    check("Transboundary dilution",attr["primary_over_union"],"a factor of {}.",two)
    for v,phrase in zip(h["utility_VA_over_conditional_delta_range"],["was {}–","–{} times the conditional"]):
        check("Utility ratio",v,phrase,one)
    for k,phrase in [("times_utility_VA_low","product of {}–"),("times_utility_VA_high","–{}. The product")]:
        check("Hypothetical "+k,h["hypothetical_stacking"]["pure_timing"][k],phrase,integer)
    check("Opening reservoir inventory",h["temporal_full"]["M0_opening_reservoir_stock_m3"],"{} Gm³ opening stock",three,scale=1e-9)
    check("Unknown-history intake",stock["unknown_history_intake_m3"],"{} Gm³ is cumulative intake",three,scale=1e-9)
    return rows

def main():
    global OUT
    parser=argparse.ArgumentParser(description="Build manuscript, supplement, correspondence and audit.")
    parser.add_argument("--output-dir",type=Path,default=SCRIPT_DIR,help="Destination directory for generated files.")
    args=parser.parse_args()
    OUT=args.output_dir.resolve()
    OUT.mkdir(parents=True,exist_ok=True)
    order.clear()
    article_md=article(); supp_md=supporting(); letter=cover.strip()+"\n"
    for name,content,label in [(main_name,article_md,"Article"),(si_name,supp_md,"Supplementary information"),(cover_name,letter,"Editorial correspondence")]:
        (OUT/(name+".md")).write_text(content,encoding="utf-8")
        word_document(name,content,label)
    bib=bibliography();(OUT/bib_name).write_text(bib,encoding="utf-8")
    audit(article_md,supp_md,letter,bib)

if __name__=="__main__":
    main()
