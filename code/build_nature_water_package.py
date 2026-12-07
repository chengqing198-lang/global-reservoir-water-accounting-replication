"""Build the article, supporting information, editorial correspondence and verification record.

Run from the repository root with Python 3.11+, python-docx, pandas, Pillow and lxml:
    python code/build_nature_water_package.py --output-dir ./rebuilt_manuscript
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
DATA_DIR = ROOT / "data"
GLOBAL = DATA_DIR
OBS = DATA_DIR
LOCAL = DATA_DIR
LOCAL_STOCK = DATA_DIR / "EXP1_SUMMARY.json"
BIB_PATH = DATA_DIR / "CLEAN_PEER_REVIEWED_BIB_HTTP200.json"
FIGS = ROOT / "figures"
DEFAULT_OUT = ROOT / "rebuilt_manuscript"
OUT = DEFAULT_OUT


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

figures = [
    FIGS / "Fig1_Global_Coverage_and_Scale_Collapse.png",
    FIGS / "Fig2_Global_Phase_Diagram_Flat_vs_Seasonal.png",
    FIGS / "Fig3_Observed_ResOpsUS_and_Global_GRS.png",
    FIGS / "Fig4_Natural_Storage_Buffering_and_Hangzhou_Anchor.png",
]

title = "Annual Water Accounts Misattribute Engineered Reservoir Carryover to Watershed Ecosystems Across Four Continents"
running_title = "Reservoir Carryover in Global Water Accounts"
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
    "Annual water-yield rulers break down across four gauged continents",
    "Seasonal irrigation shifts all 30 climate–capacity cells into Zone III",
    "Observed US dam operations and metered drawdowns verify storage subsidies",
    "Natural storage indicators lower reliance globally while reversing in South America",
]

captions = [
    "Figure 1. Global catchment coverage and delivery across time scales. a, Equal Earth map of 2,478 Caravan catchments coloured by five discrete storage-share classes at flat u = 0.50 and α = 0.30, with the global frequency histogram inset and the modeled Hangzhou comparator (diamond). b, Annual and monthly medians alongside direct daily (α = 0) kernel densities, medians, interquartile ranges and 10th–90th percentiles. c, Median static drought blindness (share of years with annual surplus and at least 30 direct deficit days).",
    "Figure 2. Aridity and storage under equal-volume demand calendars. a, Flat municipal demand. b, Seasonal irrigation demand. Numbers give median GMS in percent, with one vote per catchment. The screen uses the larger of median GMS and median timing error. At zero capacity, Zone III reflects timing error alone. The humid-row markers locate the operating and design capacities of the Hangzhou comparison.",
    "Figure 3. Observed US dam operations and global satellite reservoir swings. a, Spatial distribution of 205 ResOpsUS dams coloured by observed screening zone and scaled by mean annual outflow. b, Flux-derived storage share versus metered storage drawdown on consecutive inventory dates (13 ratios above 100% enter the rank test but lie outside the plotted range). c, Observed storage share by active-storage ratio for 181 climate-matched dams, showing binned medians and interquartile ribbons across Zone I–III bands. d, Global Reservoir Storage (1999–2018) annual swing distributions (% of maximum storage) and summed median swings for the published product (7,115 reservoirs), non-interpolated records (1,635 reservoirs), and published records on those same 1,635 contributors.",
    "Figure 4. Natural storage indicators and municipal accounting boundaries. a, Standardized coefficients for GMS at flat u = 0.50 and α = 0.30, with 95% intervals clustered in 2° × 2° blocks. b, Hangzhou at common demand fraction, six-domain overlap, and outside-province attribution. The economic comparison holds output fixed. The final product illustrates sequential application of boundary ratios.",
]

abstract = """Water reaching a city or farm in summer often entered its reservoir months earlier. Annual water-yield estimates in SEEA-EA, GEP and InVEST accounts still credit upstream watershed ecosystems for that engineered carryover. We calibrated annual water balances directly against same-date daily river discharge across 2,478 Caravan catchments on four continents (72,985 basin-years) alongside a modeled Asian comparator in Hangzhou. At half of mean runoff, median demand coverage fell from 100.0% annually to 81.3% from same-day flows. Annual balances missed multi-week shortages in 90.5% of years at the median catchment. Switching equal-volume demand from flat municipal withdrawals to seasonal irrigation lifted the median engineered storage share from 18.3% to 36.5% and placed all 30 aridity–storage cells in Zone III. Across 205 US dams (7,246 dam-years), same-day release excess reached 33.7% of releases at the median. Metered storage drawdown gave 32.3% and tracked release excess closely (Spearman ρ = 0.782), while 89.0% of climate-matched dams fell outside Zone I. Annual storage swings across 7,115 satellite reservoirs summed to 1,096.2 km³/yr, or 526.4 km³/yr using non-interpolated records. Across 428 spatial blocks, soil water, snow fraction and forest cover predicted lower storage shares (−6.07, −2.61 and −2.16 percentage points per standard deviation), although the forest slope reversed in South America (+3.12)."""

intro = """A winter storm can pass a river gauge months before a household opens the tap in July. Annual water-yield balances merge both dates into one volume, crediting the upstream watershed with reliable delivery even when concrete dams carried the water across dry months. Whether that winter flood recharges an impoundment, spills over a weir or bypasses the intake disappears from a year-end sum.

Ecosystem accounting frameworks now place freshwater beside crops, timber and flood protection in public accounts.[[1,7,29]] Gross ecosystem product (GEP) translates biophysical supply into monetary accounts for provincial decisions. The System of Environmental-Economic Accounting—Ecosystem Accounting (SEEA-EA) links physical service flows to spatial assets and identifiable beneficiaries. Both frameworks routinely import annual runoff maps from Budyko-based tools such as InVEST, whose validation checks compare predicted annual yield against mean annual gauge discharge.[[37,38]] Annual calibration verifies total runoff leaving a catchment outlet. Yet municipal utilities and irrigators pay for uninterrupted water on the calendar dates when withdrawals occur.

Annual water balances reflect long-term coupling among precipitation, evaporative demand and vegetation across climatic gradients.[[40,41,42,43]] Multi-decadal storage changes and shifts in land evapotranspiration can further alter that partition over successive decades.[[3,5,6]] Even an annual model reproducing observed yearly discharge with zero volume error can still miss severe dry-season shortages whenever storm arrivals lag peak demand.

Reservoir operators confront that exact timing gap from the infrastructure side of the ledger. Dry-season releases draw heavily on inflow captured under wetter weather regimes. Hedging policies explicitly reserve stock for later withdrawals and imprint regulation signatures onto downstream gauges.[[4,16]] Global satellite altimetry confirms pervasive human control over surface-water storage fluctuations alongside widespread lake volume declines, while capacity inventories map the built dams executing those transfers.[[25,8,39]] Prior ecosystem-accounting syntheses, national InVEST validations and global reservoir altimetry studies each advanced one side of the balance sheet, leaving annual water-yield rulers uncalibrated against same-day flow continuity and metered reservoir drawdowns on identical dates.[[1,25,37]]

Natural landscape storage complicates attribution further because soils, aquifers and seasonal snowpacks sustain baseflow long after rainfall ends. Forest cover alters both total evapotranspiration and seasonal discharge timing, while a downstream gauge blends natural retention with upstream flow regulation before water reaches an intake.[[21,35]] Same-day discharge arriving at the intake therefore bounds unstored water available without downstream carryover, whereas isolating ecological origin within that daily flow requires upstream attribution.

When identical river and dam records are audited on daily versus annual rulers, how much reliable water delivery comes from same-day watershed runoff rather than engineered reservoir carryover? Answering this question requires a physical test preserving exact dates across annual, monthly and daily balances without imposing monetary prices on either source. Pairing fixed-volume demand calendars on gauged rivers with model-free inflow, release and inventory records at operating dams separates accounting-period artefacts from real engineered subsidies.

Here we align annual, monthly and daily delivery balances on identical dates across 2,478 Caravan catchments spanning four continents (26,657,218 scored basin-days). We perturb equal-volume flat, urban and irrigation demand calendars across 30 aridity–storage regimes, calibrate flux-derived storage subsidies against metered drawdowns across 205 observed US dams, and extend the physical scale audit to 7,115 global satellite reservoirs. Finally, we test natural-storage covariates across 428 spatial blocks and trace intake, territory and economic boundaries in a humid Asian municipal anchor in Hangzhou.[[2]] This calibration identifies where annual water-yield screening holds and where reliable supply attribution demands a dated reservoir ledger."""

r1 = """At half of mean annual runoff, annual water balances reported 100.0% demand coverage at the median catchment. On identical gauges, dates and annual volumes, monthly aggregation met 86.4% of flat demand before direct daily matching dropped median coverage to 81.3% (Fig. 1 and Table 1). Shortening the accounting period removes implicit permission to offset dry-week deficits with earlier wet-week flows across all 72,985 basin-years in Caravan.

Volumetric coverage still flatters day-to-day intake reliability because partial delivery counts toward annual volume. Under flat demand at half of mean runoff, the median river met full daily withdrawals on only 56.2% of days. Single-day deficits vanish inside annual surpluses whenever wet-season pulses replenish the yearly total. Across admitted records, 90.5% of complete years at the median basin combined annual sufficiency with at least 30 direct deficit days, quantifying widespread static drought blindness across gauged rivers.

Regional hydroclimates shaped both the daily coverage drop and the frequency of masked dry spells. European catchments delivered 88.7% of daily demand directly yet registered 96.9% median static drought blindness. Modest seasonal drawdowns repeatedly fell just below daily targets inside wet annual budgets. Oceanian catchments met only 50.0% of flat daily demand directly while showing 71.2% drought blindness, because severe multi-year deficits already signalled scarcity at annual resolution and dropped out of the annual-surplus numerator.

Static annual water-yield models reproduced broad runoff gradients across the same 2,478 catchments without tracking daily delivery continuity. Uncalibrated Fu and Zhang curves correlated positively with mean annual gauged discharge. With fixed seasonality factor Z, the basin adaptation of InVEST achieved the lowest global root mean squared error among the four principal annual estimators (Table 1). Annual volume agreement still carries zero record of intra-annual flow timing. Dynamic-Z InVEST annual yield exceeded same-day delivery by a median factor of 1.59, combining wet-season surplus above demand with dry-season shortfalls.

Restricting the gauge cohort to a uniform recent window ruled out artifacts from unequal record lengths. Across 2,150 catchments with at least ten complete years during 2001–2020, resetting mean runoff and flat demand to the recent period preserved a Spearman rank correlation above 0.98 against full-record daily coverage. The paired median shift stayed below 0.1 percentage points. Within-basin pairing also exposed aggregation differences across the full cohort: the median within-catchment loss from annual to daily coverage was 17.4 percentage points, differing from the gap between cohort medians because separate gauges anchor the two medians.

Continental coverage sets the geographic scope of this global river calibration. Complete-year screening excluded 367 basins with fewer than eight complete years, leaving 2,478 gauges across North America, South America, Europe and Oceania weighted equally per catchment (Supplementary Table S1). Asia enters the comparison strictly through Hangzhou, whose explicit municipal intake and reconstructed inflow history test how the same annual-versus-daily distinction behaves where beneficiaries and utility service areas are directly mapped."""

r2 = """A town drawing water steadily and a farmer irrigating during warm months can claim identical annual volumes while relying very differently on dam storage. Applying flat, seasonal urban and seasonal irrigation calendars of equal annual volume (u = 0.50) to the exact same 2,478 gauges isolated demand-timing pressure at fixed capacity (α = 0.30). Under flat withdrawals, reservoir carryover supplied a median 18.3% of delivered water. Seasonal urban demand raised this grey-storage misattribution share (GMS) to 20.8%, and seasonal irrigation doubled GMS to 36.5% (Fig. 2 and Table 2).

Within-catchment pairing confirmed systematic timing shifts inside individual rivers rather than cohort re-indexing. Moving each gauge from flat demand to seasonal irrigation raised GMS by a paired median of 14.4 percentage points. Local hydrograph phasing still reordered individual basins across climates. Snowmelt-fed rivers peaking in summer met irrigation demand with minimal dam storage, whereas winter-runoff catchments required substantial inter-seasonal carryover under the same local evaporative demand rule.

Mapping all 2,478 catchments across five aridity classes and six capacity ratios exposed a decisive regime shift between calendars. Each cell enters Zone I, II or III using the larger of its median GMS and median timing error at thresholds of 10% and 30%. Under flat demand at u = 0.50, 26 cells occupied Zone II and four fell in Zone III, leaving zero cells in Zone I. Switching equal-volume demand to seasonal irrigation pushed every remaining cell past 30%, placing all 30 aridity–storage cells in Zone III from hyper-arid to humid climates (Fig. 2b). Even at zero installed capacity, where GMS equals zero by construction, timing error between annual and direct daily coverage exceeded 30 percentage points in every aridity class.

Changing annual withdrawal intensity under a flat calendar shifted zone counts far less sharply than seasonal irrigation. Lowering flat demand to u = 0.25 placed 18 cells in Zone I. Raising flat demand to u = 0.70 moved six cells into Zone III while keeping 24 cells in Zone II (Table 2 and Supplementary Table S3). At intermediate withdrawal fraction (u = 0.50), shifting withdrawals toward peak evaporative demand therefore dominated zone transitions across the fixed grid, where each aridity class carries equal weight regardless of gauge count.

Catalogued reservoir regulation from HydroATLAS provided a second, infrastructure-indexed capacity test across gauged catchments.[[33]] Screening for at least 5% catalogued regulation identified 157 basins, giving a median GMS of 14.0% under flat demand and 17.3% under seasonal urban demand. Raising the cutoff to 20% regulation retained 90 basins with slightly lower median shares of 13.5% and 16.4% (Table 2). Because stricter cutoffs select distinct subsets of regulated rivers with different baseflow regimes, that slight drop reflects sample composition rather than declining storage returns from enlarging an individual dam. Testing actual storage dependence without prescribed demand calendars therefore requires daily inflow, release and inventory logs from operating reservoirs."""

r3 = """Historical daily logs from operating US dams verified large engineered storage subsidies without imposing synthetic demand calendars or idealized operating rules. Across 205 ResOpsUS dams spanning 7,246 complete dam-years of paired daily inflow and release, median inflow coverage fell from 98.7% annually to 83.2% monthly and 66.3% on the exact release date.[[23,24]] At the median dam, 33.7% of total release volume exceeded concurrent same-day inflow and thus relied on stored reservoir water (Fig. 3a and Supplementary Table S4).

Cohort screening and volume weighting clarified how facility scale influences aggregate release excess. Requiring at least ten complete calendar years retained 180 dams with a median share of 34.5%. Volume-pooling releases across all 205 dams lowered the aggregate share to 19.6% because large run-of-river and flood-control projects dominate total discharge volume. Median annual release-to-inflow ratios stayed close to unity, yet 77.3% of admitted dam-years combined near-sufficient annual inflow with at least 30 days on which releases exceeded same-day inflow, capturing scheduled deliveries alongside flood spills.

Metered reservoir inventory records provided an independent measurement check against flux-derived release excess. Across 183 dams with paired daily flows and consecutive storage observations, cumulative positive storage declines divided by matched release volume gave a median drawdown share of 32.3% (Fig. 3b). Metered drawdown tracked flux-derived GMS closely in rank order across dams (Spearman ρ = 0.782). The weaker linear fit (Pearson r = 0.151) reflected 13 dams where cumulative drawdown exceeded outlet flow because evaporation, unrecorded diversions or rating-curve discrepancies lowered storage independently of measured releases. Retaining all 13 ratios above 100% in rank tests confirmed that flux-derived subsidies track physical reservoir depletion across operating regimes.

Placing observed US dams directly onto the aridity–storage grid showed widespread departure from low-risk annual screening. Pairing dams with nearest catchment aridity normals within 75 km and finite active-storage ratios placed 181 dams across four observed storage bands: 20 fell in Zone I, 70 in Zone II and 91 in Zone III, so 89.0% of climate-matched dams fell outside Zone I (Fig. 3c). Observed active-storage ratios correlated positively with observed release excess across those 181 dams (Spearman ρ = 0.562). That positive slope matched the global catchment experiment despite heterogeneous hydropower, flood-control and irrigation rules.

Global Reservoir Storage (GRS) monthly satellite inventories extended the physical scale audit worldwide across 1999–2018.[[20]] Summing median annual storage swings (annual maximum minus minimum volume) across 7,115 qualifying reservoirs totaled 1,096.2 km³/yr, with a median normalized amplitude of 32.8% of maximum storage (Fig. 3d). Excluding every calendar year containing any interpolated month reduced the global sum to 526.4 km³/yr across 1,635 surviving complete-year contributors. Evaluating the published product on those exact same 1,635 contributors yielded 510.4 km³/yr, demonstrating that contributor coverage rather than interpolation bias drives nearly the entire gap between both sums.

Physical definitions separate these satellite swings from end-use water accounting ledgers. Dropping any year with a single missing satellite pass enforces uniform seasonal observation windows while discarding reservoirs with partial monthly records. More importantly, an annual maximum-minus-minimum inventory swing measures seasonal storage amplitude across unsynchronized dates rather than total annual throughput or deliveries to identified customers, which demand paired daily release and intake logs."""

r4 = """Catchments with richer natural storage relied less on reservoirs at fixed demand (u = 0.50) and capacity (α = 0.30). Across 428 spatial 2° × 2° blocks in the fully adjusted global model (R² = 0.451), soil water content carried the steepest slope at −6.07 percentage points per standard deviation (95% CI −7.77 to −4.37), ahead of snow fraction at −2.61 (−3.87 to −1.35) and forest cover at −2.16 (−3.42 to −0.91; Fig. 4a and Table 3). All three slopes control jointly for aridity, rainfall seasonality, drainage area, terrain slope, permafrost, catalogued regulation and continent intercepts across the 2,478 Caravan basins.

Forest cover broke that global pattern across continents. Adjusting only for aridity and rainfall seasonality gave a near-zero global forest slope, whereas adding soil moisture, snow, terrain, permafrost, regulation and continent controls turned the global slope negative (Supplementary Table S5). North America drove that negative signal (−2.89 percentage points per standard deviation, 95% CI −4.61 to −1.17), while Europe (−0.53) and Oceania (−2.33) crossed zero. South America flipped sign completely to +3.12 percentage points per standard deviation (95% CI +0.82 to +5.43 across 86 blocks).

Aridity strata returned negative forest point estimates in all five climate classes, tightest in humid catchments and crossing zero in the driest band (Table 3). Cross-sectional regressions compare different biomes, soils and rainfall calendars rather than controlled planting trials, so neither North America's negative slope nor South America's positive slope predicts what afforestation would do locally. Strong dry-season tree transpiration can pull down low flows in tropical or subtropical rivers even where temperate forest soils boost infiltration.

Hangzhou linked these global curves to a humid Asian municipal intake with mapped beneficiaries and audited financial accounts. Under the common benchmark rule (u = 0.50) at Hangzhou's operating storage ratio of 0.102, modeled reservoir carryover share reached 14.5%, sitting squarely between global humid medians of 12.4% at α = 0.05 and 17.6% at α = 0.15 (Fig. 2a and Fig. 4b). Replaying Hangzhou's actual low-pressure municipal demand series produced a very different result: annual water yield exceeded same-day delivery by a factor of only 1.010, confirming that humid intakes under modest demand pressure remain near Zone I despite large upstream capacity.

Spatial boundary choices generated much larger distortions in the Hangzhou ledger than daily timing alone. Summing six overlapping supply domains inflated catchment area to 3.86 times their disjoint union and lifted gross blended water yield to 3.87 times the union total. Across 2021–2025, runoff originating outside Zhejiang province represented 59.2% inside the operating primary catchment. Substituting the six-domain union diluted that outside-Zhejiang share to 17.9%, a factor of 3.30 (Fig. 4b and Supplementary Table S6).

Valuation boundaries widened the Hangzhou gap further. Municipal water-utility value added was 42.9–58.0 times the conditional cost savings estimated at equal water output, capturing treatment plants, pipelines and operating labor alongside raw runoff. Multiplying that valuation ratio by the physical timing and nested-yield factors gave an illustrative sequential product of 168–227. The product illustrates how misaligned time, space and economic boundaries compound sequentially across Hangzhou's ledgers rather than measuring an actual financial overpayment or a fixed multiplier for other cities."""

disc = """An annual water balance counts total runoff leaving a catchment while hiding who kept municipal taps running in summer. Misattribution starts the moment an annual surplus is credited against dated withdrawals. That single accounting step grants the watershed an implicit right to carry winter runoff into July. Physical reservoir capacity, dam operating rules and seasonal withdrawal calendars decide who actually fills dry-week gaps, as shown across 2,478 gauged catchments and 205 observed US dams.

Public agencies building SEEA-EA or GEP water ledgers must separate gross runoff from dependable supply before assigning ecosystem credits. An annual water-yield map tracks total freshwater crossing a basin outlet over twelve months. A supply-use entry for city water or crop irrigation instead names specific users and delivery dates. Keeping both physical ledgers side by side lets valuation teams price verified watershed delivery rather than wet-season spills that bypass intakes or arrive months before crops need water.

Our three screening zones turn this timing error into clear measurement rules across climates and storage regimes. In Zone I, both median GMS and median timing error stay below 10 percentage points. Annual water yield works as an initial screen there once analysts report the demand fraction, active storage ratio and within-basin spread beside the annual sum. Hangzhou's low-pressure municipal replay (1.010×) proves that Zone I occurs in real humid utilities. Yet zero-capacity irrigation cells prove that seasonal crop withdrawals can break Zone I inside humid catchments with zero built storage.

In Zone II, monthly water balances offer the minimum practical step to separate wet surpluses from dry deficits. Analysts should pair monthly demand against monthly runoff, test residual intra-month gaps against daily gauges where records exist, and map the exact upstream area feeding the intake during payment windows. In Hangzhou, swapping the operating primary catchment for a six-domain union diluted outside-Zhejiang attribution 3.30-fold from 59.2% to 17.9%. Geographic boundary errors therefore shift inter-provincial eco-compensation budgets directly among upstream jurisdictions.

Zone III covers all 30 global climate–capacity cells under seasonal irrigation and 91 of 181 climate-matched US dams. Credible accounting in Zone III demands a dated ledger of reservoir stocks, inflows and releases in matched volumetric units. Recording opening inventory, same-day river inflow, storage drawdown and terminal delivery makes engineered carryover explicit whenever agencies divide credit between watershed conservation and hydraulic works. Diminishing marginal storage gains from building new dams add a further reason to track dated water deliveries rather than installed storage capacity alone.[[12]]

Economic valuation at the customer meter requires the same boundary discipline so built capital is not booked as natural capital. Tariff tiers, unequal household demand and drought rationing govern social exposure, while poor water quality can disqualify abundant physical runoff at municipal intakes.[[10,11,14,18]] Valuing watershed conservation therefore demands measuring explicit changes in treatment cost, pumping energy or outage risk at fixed customer output rather than crediting ecosystems with total water-utility value added.[[13]]

Four empirical boundaries govern how these global benchmarks transfer to regional water accounts. First, Caravan gauge medians weight 2,478 basins equally across North America, South America, Europe and Oceania, while Asia enters solely through Hangzhou and Africa lacks Caravan gauges in this inventory. Poorly gauged basins require local hydrometric records before agencies encode zone cutoffs into payment formulas.[[15]] Second, gauged daily discharge already reflects upstream regulation in managed rivers alongside natural groundwater and lake storage. Same-day intake flow therefore sets an operational bound on unstored water rather than an undisturbed ecological baseline.

Third, catalogued infrastructure filters and satellite series carry strict sampling limits. Raising HydroATLAS regulation cutoffs from 5% (157 basins) to 20% (90 basins) shifts sample composition across rivers rather than measuring marginal capacity expansion at one dam. Similarly, excluding interpolated GRS months trims complete-year coverage from 7,115 to 1,635 reservoirs, and maximum-minus-minimum swings measure seasonal storage amplitude rather than end-use delivery. Fourth, cross-sectional forest slopes reverse sign in South America (+3.12 percentage points per standard deviation) and span zero in Europe and Oceania, ruling out causal transfer from global regressions to local tree-planting contracts.

Annual water yield still keeps a clear role in natural-capital ledgers as the long-term physical envelope for watershed water availability. Pairing that annual envelope with daily intake gauges and dated reservoir storage drawdowns resolves the attribution conflict cleanly. Governments, utilities and upstream communities can then verify exactly how much summer water came from same-day river flow and how much relied on engineered dams."""

methods = """### Gauges, periods and climate

The Caravan community archive harmonizes daily discharge and static basin attributes across national hydrometric networks.[[9,19]] Our inventory combines CAMELS-US and HYSETS in North America, CAMELS-BR and CAMELS-CL in South America, CAMELS-GB and LamaH in Europe, and CAMELS-AUS in Oceania across 1981–2020.[[36,32,31,34,30,27,28]] In North America, 636 of 4,621 available HYSETS stations passed geographically and climatically stratified pre-screening prior to complete-year filtering. Duplicate checks between CAMELS-US and HYSETS compared normalized station codes and flagged coordinate pairs within 0.008 degrees whose drainage areas differed by less than 5% of the larger basin. Neither check returned a match, while distinct nested gauges along shared rivers remained in the cohort.

Daily discharge was expressed as runoff depth (mm d⁻¹) aligned to exact calendar dates including leap days. A calendar year entered scoring only when every date held a finite nonnegative discharge value. Each catchment required at least eight complete years (not necessarily consecutive) and mean annual runoff above 0.5 mm. This filter excluded 367 basins and admitted 2,478 catchments spanning 72,985 complete basin-years and 26,657,218 scored days (Supplementary Table S1). The recent-window check required ten complete years during 2001–2020 (n = 2,150) and recomputed mean runoff, demand, capacity and opening storage strictly within that 20-year window. All regional and global gauge medians weight admitted catchments equally.

Static basin aridity φ divides HydroATLAS annual FAO-56 reference potential evapotranspiration by its annual precipitation normal P. These static climate normals define the five aridity bins and supply precipitation inputs to all annual water-yield models. Daily ERA5-Land reanalysis precipitation sets rain-day counts on scored dates without replacing HydroATLAS normals. The dimensionless HydroATLAS precipitation seasonality index sums absolute monthly deviations from one twelfth of annual precipitation divided by the annual total, whereas monthly potential evapotranspiration sets local seasonal demand phasing.[[44]]

### Annual water yield

Four uncalibrated annual models predict long-term mean annual runoff depth at each catchment outlet using shared HydroATLAS climate inputs. The Fu curve applies ω = 2.6 with climate ratio x = φ. The rational Zhang curve uses w = 1, with w = 2 retained as a sensitivity estimate in Supplementary Table S2, and zero parameters fitted to validation discharge.

@eq fu

@eq zhang

Our basin-scale adaptation of InVEST 3.17 evaluates the Fu curve with x equal to φ times an effective crop coefficient. Normalized basin shares of forest, cropland, urban land and positive residual cover receive coefficients of 1.00, 0.75, 0.30 and 0.65, respectively. Plant available water capacity A in millimetres equals three times soil water percentage bounded between 50 and 350 mm. Fixed Z equals 10, whereas dynamic Z equals 0.2 times annual rain days (≥ 1 mm, bounded between 1 and 30), with predicted yield floored at zero.

@eq omega

This lumped basin implementation caps ω at 20, whereas native pixel-based InVEST documentation caps ω at 5 and separates vegetated from other land covers. Aggregating land cover before evaluating the curve therefore shifts its physical interpretation. Predictive R² equals one minus residual sum of squares divided by total sum of squares of observed runoff, contrasting with squared Pearson r². Root mean squared error retains mm/yr depth units, and the ratio of annual yield to same-day delivery compares potential runoff against demand-bounded abstraction.

### Daily supply and seasonal demand

For every admitted basin, mean complete-year runoff Q̄ scales annual demand uQ̄ and storage capacity K = αQ̄. Flat demand evaluates withdrawal fractions u of 0.25, 0.50 and 0.70, while seasonal urban and seasonal irrigation calendars both evaluate u = 0.50. Letting r denote monthly potential evapotranspiration divided by its twelve-month mean assigns monthly weights of 1 (flat), 0.65 + 0.35r (urban) and r raised to the power 1.5 after bounding r between 0.05 and 5 (irrigation). Each local calendar automatically tracks warm-season evaporative demand in its own hemisphere without assuming crop maps.

@eq demand

Here n denotes calendar days per month and w denotes the monthly weight. Daily demand d stays constant within each month apart from a year-end rounding adjustment so annual demand sums exactly to uQ̄ in common and leap years. Annual and monthly benchmarks first sum runoff and demand inside each period, sum the period-wise minimum of supply and demand, and divide by total demand across the identical scored dates.

Direct daily watershed delivery g equals the smaller of daily runoff q and demand d. With a reservoir of capacity K, total delivery y draws from opening stock S plus same-day runoff q. Remaining inflow refills storage up to K and excess water spills as e, conserving mass exactly on every observed date.

@eq green

@eq delivery

@eq stock

@eq spill

Each continuous run starts half full (0.5 K) and steps through observed dates across incomplete years, resetting to 0.5 K only after a missing-flow break while restricting performance scores strictly to complete calendar years. Daily mass-balance residuals verify inflow plus opening stock against delivery, spill and closing stock across all scored days. Grey-storage misattribution share (GMS) divides reservoir-enabled delivery gain by total serviced delivery, while timing error subtracts direct daily coverage from annual coverage.

@eq share

@eq gap

Daily reliability counts scored days when direct runoff meets full demand d. Static drought blindness counts complete years combining annual sufficiency with at least 30 direct deficit days, divided by all complete years. Across five aridity classes and six storage settings (α = 0, 0.05, 0.15, 0.30, 0.50 and 1.00), each phase cell takes the larger of median timing error and median GMS, entering Zone II at 0.10 and Zone III at 0.30. HydroATLAS degree of regulation (DOR, stored as percent times ten) divides by 1,000 (bounded between 0 and 5) to define catalogued capacity fractions at ≥ 5% (raw ≥ 50) and ≥ 20% (raw ≥ 200).

### Observed dam fluxes and satellite inventories

ResOpsUS version 2 supplies daily inflows and releases in m³/s and end-of-day storage in million m³. Daily mean flows were converted to daily volumes before date alignment, removing identical duplicate rows and excluding dates with conflicting entries. The primary cohort required five complete calendar years of paired nonnegative flows and mean annual release exceeding 0.1 million m³ (205 dams, 7,246 dam-years). Sensitivity cohorts required ten complete years (180 dams) or admitted years with at least 360 paired days without rescaling partial sums.

Observed GMS divides summed positive daily release excess over concurrent inflow by total release. Annual coverage averages matched yearly fractions across positive-release years, whereas monthly and daily coverage weight by release volume. Observed drought blindness flags complete dam-years with annual inflow at least 98% of release and at least 30 days where inflow falls below 99% of release, divided by all admitted years. Across 183 dams with consecutive storage inventories, metered drawdown sums positive day-to-day storage declines divided by release on matched dates T. Because agencies can back-calculate inflow from storage changes and because evaporation or diversions lower storage independently of outlet flow, all 13 drawdown ratios above 100% remain in rank inference.

@eq observed

Here O and I denote daily release and inflow volumes, and T contains paired-flow days bracketed by valid consecutive-day storage observations.

@eq drawdown

Observed active-storage ratio divides the 99th-minus-1st storage percentile span by mean annual inflow. Assigning each dam the aridity normal of the nearest Caravan centroid within 75 km great-circle distance yielded 181 climate-matched dams across four observed capacity classes (< 0.15, 0.15–0.30, 0.30–0.60 and ≥ 0.60). Individual dams are classified directly across Zone I–III bands for comparison against cell-median simulated zones, noting that reported releases combine municipal, irrigation, hydropower and spill outflows.

Global Reservoir Storage (GRS) monthly records cover 1999–2018 after removing negative volumes and flagged impoundment periods. Requiring at least 60 qualifying months and twelve distinct valid months per complete calendar year yielded 7,115 published contributors (1,096.2 km³/yr summed median annual maximum-minus-minimum swings; p95–p05 normalized swings interpreted in percentage points). Reapplying both rules after excluding all interpolated months retained 1,635 strict contributors (526.4 km³/yr), compared directly against published swings on those exact same 1,635 contributors (510.4 km³/yr) to separate contributor coverage from interpolation bias.

### Spatial inference and the municipal comparison

Ordinary least squares models regressed GMS and timing error in percentage points on predictors centered and standardized by their within-sample population standard deviation. The fully adjusted global design includes aridity, rainfall seasonality, forest cover, snow fraction, log area, slope, soil water, permafrost, log one plus raw regulation index and continent indicators. Continental fits omit continent indicators, aridity-stratified fits retain forest cover, seasonality, snow, slope and continent, and Supplementary Table S5 reports climate-adjusted fits in full. Assigning each outlet to a 2° × 2° spatial block via floor(lat/2) and floor(lon/2) yielded block-clustered covariance estimates with G − 1 finite-sample degrees of freedom across 428 global blocks, noting that snow fraction and static soil water represent basin attributes rather than daily inventories.

@eq regression

Here y is GMS or timing error in percentage points, β is a within-sample standardized slope and δ is the continent intercept adjustment where applicable.

In Oceania, zero variation in snow and permafrost drops both terms from the adjusted fit, while a single regulated basin saturates the regulation slope. Dropping that one gauge keeps the remaining Oceanian slopes and residual degrees of freedom well-defined. Block clustering accounts for within-tile error correlation across 2° × 2° blocks without removing longer-range spatial links, while process-guided models offer another path where dense gauge data exist.[[22]]

For Hangzhou (2015–2025), applying the common demand rule (u = 0.50) to reconstructed daily inflows placed the city on the global humid grid, whereas a second replay followed actual municipal withdrawals from intake to tap. The 0.541 Gm³ opening stock records initial reservoir volume, whereas 0.197 Gm³ tracks cumulative intake drawn from water of untraced prior history. Disjoint spatial units partition the six overlapping supply domains and yield exact outside-Zhejiang shares for 2021–2025. Utility value added and equal-output cost savings reflect distinct economic scopes, so their sequential product with timing and spatial ratios serves strictly as a boundary check because continuous daily intake gauges were unavailable for Hangzhou."""

si = """# Supplementary Information

Annual Water Accounts Misattribute Engineered Reservoir Carryover to Watershed Ecosystems Across Four Continents

Chenchen Wang

## Supplementary Note S1. Gauge selection and duplicate screening

We aligned each hydrograph to a common calendar and admitted complete years separately for each gauge. An absent date invalidates its year for scoring, whereas a neighboring complete year still contributes all of its observations. In HYSETS, 636 of 4,621 available stations passed geographically and climatically stratified pre-screening before complete-year filtering. Cross-network duplicate checks between CAMELS-US and HYSETS tested normalized station codes and flagged near-coincident outlet coordinates whose drainage areas differed by less than 5% of the larger basin, retaining legitimately nested gauges while confirming zero duplicate records (Table S1). The global benchmark weights every admitted gauge equally.

@table S1

## Supplementary Note S2. Annual yield and demand calendars

Reference potential evapotranspiration and precipitation normals share the HydroATLAS hydrographic attribute system and enter the annual runoff curves directly, whereas daily ERA5-Land reanalysis precipitation sets rain-day frequency for dynamic Z. Four cover coefficients apply to normalized shares of forest, cropland, urban land and residual cover, yielding one uncalibrated annual prediction per basin and model for comparison against mean annual gauged runoff (Table S2).

@eq fu

@eq zhang

@eq omega

@table S2

Local monthly potential evapotranspiration fixes the seasonal shape of the urban and irrigation calendars, with both weights equalling unity when a month matches mean monthly potential evapotranspiration. Calendar months with more days naturally claim a larger share of annual demand under identical daily rates. Letting r denote monthly potential evapotranspiration divided by its twelve-month mean yields the three weight functions and daily demand normalization below.

@eq weights

@eq demand

Each cell in Table S3 evaluates a distinct capacity ratio on the identical cohort of gauges within its aridity class. At zero capacity, reservoir delivery gain equals zero by construction, so timing error between annual and direct daily coverage alone assigns zero-capacity irrigation cells to Zone III prior to rounding display medians.

@table S3

## Supplementary Note S3. Dam water balances and satellite interpolation

Paired daily inflow and release volumes refer to identical calendar dates, with direct matching taking the smaller daily volume and summed positive release excess forming the complementary share of total release. Because water agencies sometimes back-calculate inflow from observed water levels or storage changes, agreement between flux-derived release excess and metered drawdown can partly reflect shared observation inputs alongside evaporation, unrecorded diversions and rating-curve discrepancies.

@eq observed

Full-record continuous balances integrated paired fluxes from the initial valid inventory date through the final valid inventory date, disqualifying any series with an intervening missing date. Only twelve dams maintained continuous flow coverage with a finite ratio to endpoint storage change, and small endpoint differences made that ratio sensitive to minor cumulative errors. Consecutive-day drawdown therefore sums declines exclusively within uninterrupted daily runs without bridging missing dates, retaining all thirteen ratios above 100% in rank tests.

The observed climate overlay pairs dams with nearest Caravan aridity normals within 75 km and finite active-storage ratios across twenty cells counting individual dam zones, noting that the nearest catchment indexes regional climate rather than exact reservoir drainage boundaries. In the satellite audit, removing any calendar year with a missing or interpolated month distinguishes qualifying series from complete-year contributors in Table S4.

@table S4

## Supplementary Note S4. Spatially clustered estimates

Table S5 compiles the complete regression grid across climate-adjusted, fully adjusted, continental and aridity-stratified specifications for GMS and timing error across all three equal-volume demand regimes. All predictors are standardized to within-sample unit standard deviation, continent contrasts reference the alphabetically first represented continent, and every cell reports coefficient, 2° × 2° block-clustered standard error, nominal 95% confidence interval and two-sided p-value. An em dash marks unsupported inference on Oceania's regulation slope, which is identified by a single regulated basin, while invariant snow and permafrost drop from the Oceanian model.

@table S5

## Supplementary Note S5. Hangzhou intake, source territory and value

Two distinct replays apply the reconstructed Hangzhou river arrival series to separate accounting questions: the common-demand replay (u = 0.50) locates Hangzhou inside the global humid aridity–capacity grid, whereas the municipal-demand replay traces actual dated withdrawals through intake and terminal delivery boundaries. Opening reservoir stock (0.541 Gm³) carries no observed prior watershed history, so only the portion subsequently withdrawn at the intake (0.197 Gm³) enters unknown-history intake while downstream exports and closing inventory remain separate entries.

Summing six overlapping supply domains counts shared source land multiple times, whereas partitioning their union into disjoint spatial units enforces single assignment and reveals the 3.30-fold dilution of outside-Zhejiang runoff share during 2021–2025. Utility value added and conditional equal-output cost savings capture distinct economic boundaries, and Table S6 lists their illustrative sequential product solely to show how misaligned accounting definitions compound rather than to estimate a realized financial transfer.

@table S6"""

cover = """# Letter to the Chief Editor

Nature Water

Dear Chief Editor,

Please consider my Article, “Annual Water Accounts Misattribute Engineered Reservoir Carryover to Watershed Ecosystems Across Four Continents”. Water delivered to a city or farm in summer frequently entered its reservoir months earlier, yet annual water-yield accounts in SEEA-EA, GEP and InVEST frameworks routinely credit upstream watershed ecosystems for that engineered carryover. By calibrating annual water balances directly against same-date daily river discharge and observed reservoir storage drawdowns, this manuscript defines exactly where annual accounting breaks down and how operational water ledgers must separate natural runoff from concrete storage.

Across 2,478 harmonized Caravan catchments spanning four continents (72,985 basin-years; 26,657,218 scored days), annual water balances report 100.0% median coverage at half of mean runoff while direct same-day discharge supplies only 81.3% and annual totals mask multi-week shortages in 90.5% of years. Holding annual demand and reservoir capacity strictly constant while switching from flat municipal withdrawals to seasonal irrigation doubles the median grey-storage misattribution share from 18.3% to 36.5% and pushes all 30 global aridity–storage cells into high-risk Zone III, including zero-capacity humid basins through pure timing mismatch.

To test whether synthetic catchment calendars overstate operational reliance on dams, the manuscript pairs model-free daily records across 205 US dams (7,246 dam-years) with 7,115 global satellite reservoirs. Median observed same-day release excess reaches 33.7% of releases, independently verified across 183 dams by consecutive-date metered storage drawdown at 32.3% (Spearman ρ = 0.782), with 89.0% of climate-matched dams falling outside Zone I. Global satellite inventories reveal 1,096.2 km³/yr of annual seasonal storage swings (526.4 km³/yr across 1,635 strictly non-interpolated contributors), clearly separated from end-use delivery throughput.

For water-policy and natural-capital communities reading Nature Water, the study delivers three transparent screening zones alongside a critical ecological caution: although soil water, snow fraction and forest cover predict lower storage reliance globally across 428 spatial blocks, the forest slope reverses sign in South America (+3.12 percentage points per standard deviation), precluding blind transfer of global coefficients into regional watershed-payment contracts. Anchoring the global benchmark to a humid municipal comparator in Hangzhou further distinguishes low-pressure Zone I regimes (1.010×) from severe spatial overlap (3.87×), transboundary dilution (3.30×) and utility valuation boundary gaps (42.9–58.0×).

My companion preprint (Wang, 2026, doi:10.5281/zenodo.24811804) introduced the local Hangzhou boundary framework. The present Article retains Hangzhou strictly as a humid Asian comparator while superseding its geographic scope across four continents with 2,478 catchments, equal-volume seasonal demand experiments, 205 observed US dams, 7,115 global satellite reservoirs and spatially clustered inference across 428 blocks, reporting each inventory denominator transparently.

I am the sole author and corresponding author, taking full responsibility for all data compilation, mathematical derivations, verification checks and interpretations.

Sincerely,

Chenchen Wang  
wangchengzhi22@mails.ucas.ac.cn

# PNAS transfer card

Proposed classification is Sustainability Science.

For a broad sustainability readership, lead with the calibration of annual natural-capital water accounts against same-day river discharge and metered dam storage drawdowns. Connect seasonal irrigation calendars directly to ecosystem-service valuation and watershed payment design. Suitable editorial expertise spans hydrology, natural capital accounting and reservoir operations.

## Significance Statement

Rivers often carry ample water across a calendar year yet run dry when cities and farms need water most. Engineered reservoirs bridge that seasonal gap, but annual ecosystem accounts routinely credit upstream landscapes for reliable delivery. Calibrating annual water balances against same-day discharge across 2,478 catchments and metered storage drawdowns across 205 operating US dams reveals widespread engineered carryover that doubles under seasonal irrigation. Soil moisture, snowpack and forest cover reduce storage dependence globally, yet the forest association reverses in South America. Separating dated watershed inflow from reservoir carryover prevents natural-capital ledgers from booking concrete infrastructure as ecological supply."""

# Tables populated directly from machine-readable benchmark files
regimes = {
    "flat_u25": "Flat, u = 0.25",
    "flat_u50": "Flat, u = 0.50",
    "flat_u70": "Flat, u = 0.70",
    "seas_urb_u50": "Seasonal urban",
    "seas_irr_u50": "Seasonal irrigation",
}
regime_order = ["flat_u50", "seas_urb_u50", "seas_irr_u50"]
models = {
    "Y_fu_mm_yr": "Fu, ω = 2.6",
    "Y_zhang_w1_mm_yr": "Zhang, w = 1",
    "Y_invest317_Z10_mm_yr": "InVEST, Z = 10",
    "Y_invest317_dynZ_mm_yr": "InVEST, dynamic Z",
    "Y_zhang_w2_mm_yr": "Zhang, w = 2",
}
terms = dict(
    intercept="Intercept",
    phi_HA="Aridity",
    SI_P="Rainfall seasonality",
    for_pc_sse="Forest cover",
    frac_snow="Snow fraction",
    log1p_area_km2="Log area",
    slp_dg_sav="Slope",
    swc_pc_syr="Soil water",
    prm_pc_sse="Permafrost",
    log1p_dor_pc_pva="Log regulation",
)
designs = {
    "A": "Climate-adjusted",
    "B": "Fully adjusted",
    "C_A": "Climate-adjusted",
    "C_B": "Fully adjusted",
    "D": "Aridity-stratified",
}


def region(value):
    return str(value).replace("GLOBAL", "Global").replace(">=", "≥").replace("-", "–")


def number(value, digits=1):
    return f"{value:,.{digits}f}".replace("-", "−")


def pct(value):
    return number(100 * value)


def table_text(header, rows):
    def line(cells):
        return "| " + " | ".join(str(v) for v in cells) + " |"

    rows = list(rows)
    assert all(len(r) == len(header) for r in rows)
    return "\n".join([line(header), line(["---"] * len(header)), *(line(row) for row in rows)])


def panel(label, header, rows):
    return label + "\n\n" + table_text(header, rows)


def blocks(*items):
    return "\n\n".join(items)


def table_title(name):
    return "**" + name + "**"


def main_tables():
    rows = []
    for s, v in g["headline"].items():
        m = v["regime_medians"]["flat_u50"]
        rows.append([
            region(s),
            f"{v['N']:,}",
            f"{v['basin_years']:,}",
            *[pct(m[k]) for k in ("F_annual", "F_monthly", "F_daily_0", "drought_blindness")],
        ])
    rows.append(["Annual model", "N", "r", "r²", "Pred. R²", "RMSE¹", ""])
    for k, name in list(models.items())[:4]:
        m = g["static_validation"]["GLOBAL"]["models"][k]
        rows.append([
            name,
            "2,478",
            number(m["Pearson_r"], 3),
            number(m["Pearson_r_squared"], 3),
            number(m["predictive_R2"], 3),
            number(m["RMSE_mm_yr"]),
            "",
        ])
    one = blocks(
        table_title("Table 1. Demand met across time scales and validation against annual runoff."),
        table_text(["Cohort", "Basins", "Years", "Annual %", "Month %", "Daily %", "Blind %"], rows),
        "¹ RMSE in mm/yr. Coverage and blindness are basin medians for flat u = 0.50. The lower panel compares annual predictions with gauged mean runoff.",
    )

    rows = []
    for key, name in regimes.items():
        m = g["headline"]["GLOBAL"]["regime_medians"][key]
        zone_counts = phase.loc[(phase.scope == "GLOBAL") & (phase.regime == key), "zone"].value_counts()
        rows.append([
            name,
            "2,478",
            "0.30",
            pct(m["F_daily_0"]),
            pct(m["E_temp"]),
            pct(m["GMS_a030"]),
            "/".join(str(zone_counts.get(z, 0)) for z in ("I", "II", "III")),
        ])
    for threshold in (5, 20):
        m = g["observed_DOR"]["GLOBAL"]["catalog_percent"][f"at_least_{threshold}"]
        for key, name in [("flat_u50", "flat"), ("seas_urb_u50", "urban")]:
            rows.append([
                f"DOR ≥{threshold}%, {name}",
                m["N"],
                number(m["alpha_median"], 3),
                "—",
                "—",
                pct(m["regime_medians"][key]["GMS"]),
                "—",
            ])
    two = blocks(
        table_title("Table 2. Demand calendars, catalogued regulation and screening zones."),
        table_text(["Scenario", "Basins", "α", "Direct %", "Gap, pp", "GMS %", "I/II/III"], rows),
        "Seasonal and catalogued cases use u = 0.50. Zone counts span all six capacity settings within five aridity classes. Catalogued α is the subset median. Dashes indicate comparisons outside this grid.",
    )

    rows = []
    focal = reg[(reg.regime == "flat_u50") & (reg.alpha == 0.30)]
    for r in focal.itertuples():
        if (r.spec == "B" and r.term in ["swc_pc_syr", "frac_snow", "for_pc_sse"]) or (
            r.spec in ("C_B", "D") and r.term == "for_pc_sse"
        ):
            rows.append([
                region(r.scope),
                terms[r.term],
                f"{r.N:,}",
                r.N_clusters,
                number(r.estimate_pp, 2),
                number(r.cluster_CI95_low, 2) + " to " + number(r.cluster_CI95_high, 2),
            ])
    three = blocks(
        table_title("Table 3. Natural storage associations at flat demand and α = 0.30."),
        table_text(["Sample", "Predictor", "Basins", "Blocks", "pp/SD", "95% interval"], rows),
        "Coefficients express percentage points of GMS per within-sample standard deviation. Intervals allow dependence within 2° × 2° blocks. Aridity strata use their own reduced adjustment set.",
    )
    return one, two, three


def supplementary_tables():
    out = {}
    qc = g["QC"]
    names = {
        "camels": "CAMELS-US",
        "camelsbr": "CAMELS-BR",
        "camelscl": "CAMELS-CL",
        "hysets": "HYSETS",
        "lamah": "LamaH",
        "camelsgb": "CAMELS-GB",
        "camelsaus": "CAMELS-AUS",
    }
    rows = [[name, qc["raw_by_region"][k], qc["admitted_by_region"][k], qc["raw_by_region"][k] - qc["admitted_by_region"][k]] for k, name in names.items()]
    rows.append(["All regions", qc["raw"], qc["admitted"], len(qc["excluded"])])
    out["S1"] = blocks(
        table_title("Supplementary Table S1. Gauge inventory and complete-year screening."),
        table_text(["Collection", "Screened", "Admitted", "Excluded"], rows),
        f"The admitted sample contributes {qc['total_complete_basin_years']:,} years and {qc['scored_basin_days']:,} scored days. All exclusions had fewer than eight complete years.",
    )
    out["S2"] = blocks(
        table_title("Supplementary Table S2. Annual yield against gauged runoff."),
        table_text(
            ["Region", "Annual model", "r", "r²", "Pred. R²", "RMSE"],
            (
                [
                    region(s),
                    name,
                    *[number(m[k], 3) for k in ("Pearson_r", "Pearson_r_squared", "predictive_R2")],
                    number(m["RMSE_mm_yr"]),
                ]
                for s, v in g["static_validation"].items()
                for field, name in models.items()
                for m in [v["models"][field]]
            ),
        ),
        "RMSE is in mm/yr. Predictive R² uses uncalibrated predictions.",
    )
    panels = []
    for key, label in regimes.items():
        subset = phase[(phase.scope == "GLOBAL") & (phase.regime == key)]
        rows = []
        for abin, group in subset.groupby("aridity_bin", sort=False):
            rows.append([
                region(abin),
                int(group.N.iloc[0]),
                *[f"{pct(r.GMS_median)} / {pct(r.E_temp_median)} / {r.zone}" for r in group.sort_values("alpha").itertuples()],
            ])
        panels.append(panel(label, ["Aridity", "N", "α = 0", "0.05", "0.15", "0.30", "0.50", "1.00"], rows))
    out["S3"] = blocks(
        table_title("Supplementary Table S3. Global climate–capacity cells by demand calendar."),
        "Each entry gives median GMS (%), median timing gap (pp) and zone, in that order.",
        *panels,
    )
    rows = []
    for k, label in [
        ("primary", "Complete, ≥5 yr"),
        ("exact_ge10", "Complete, ≥10 yr"),
        ("ge360_ge5", "≥360 d, ≥5 yr"),
        ("ge360_ge10", "≥360 d, ≥10 yr"),
    ]:
        v = o[k]
        rows.append([
            label,
            v["dams"],
            f"{v['dam_years']:,}",
            pct(v["GMS_obs"]["median"]),
            pct(v["F_annual_obs"]["median"]),
            pct(v["F_monthly_obs"]["median"]),
            pct(v["F_daily_0_obs"]["median"]),
        ])
    storage_rows = [
        [
            region(r.aridity_bin),
            region(r.alpha_bin),
            r.n_dams,
            r.zone_I_count,
            r.zone_II_count,
            r.zone_III_count,
            number(100 * r.GMS_obs_median) if r.n_dams else "—",
        ]
        for r in grid.itertuples()
    ]
    grs_rows = []
    for k, label in [("published_product", "Published"), ("noninterpolated_only", "Non-interpolated")]:
        v = o["GRS"][k]
        grs_rows.append([
            label,
            f"{v['qualifying_reservoirs']:,}",
            f"{v['complete_year_contributors']:,}",
            f"{v['complete_reservoir_years']:,}",
            number(v["sum_median_annual_swing_km3_per_year"]),
            number(v["annual_swing_pct_of_max"]["median"]),
        ])
    out["S4"] = blocks(
        table_title("Supplementary Table S4. Observed operations, climate matching and satellite coverage."),
        panel("US flow cohorts. Coverage and GMS are dam medians in percent.", ["Cohort", "Dams", "Years", "GMS", "Annual", "Month", "Daily"], rows),
        panel("Climate-matched dams by observed active storage.", ["Aridity", "Active α", "Dams", "I", "II", "III", "GMS %"], storage_rows),
        panel("Satellite inventory ranges. Swing is the sum of reservoir medians in km³/yr.", ["Product", "Eligible", "With range", "Years", "Swing", "Swing/max %"], grs_rows),
    )
    panels = []
    for (design, scope), frame in reg.groupby(["spec", "scope"], sort=False):
        for (outcome, alpha), group in frame.groupby(["outcome", "alpha"], sort=False, dropna=False):
            rows = []
            for term, term_rows in group.groupby("term", sort=False):
                label = terms.get(term, term.replace("continent[", "").rstrip("]") + " contrast")
                row = [label]
                subset = term_rows.set_index("regime")
                for regime in regime_order:
                    r = subset.loc[regime]
                    if r.singleton_dependent_term:
                        row.append(number(r.estimate_pp, 3) + "; —")
                    else:
                        pval = f"{r.cluster_p:.3g}" if r.cluster_p else "<1e−300"
                        row.append(f"{number(r.estimate_pp, 3)} ({number(r.cluster_SE, 3)}) [{number(r.cluster_CI95_low, 3)}, {number(r.cluster_CI95_high, 3)}], {pval}")
                rows.append(row)
            header = ["Term", "Flat", "Seasonal urban", "Seasonal irrigation"]
            outcome_name = "Timing gap" if pd.isna(alpha) else f"GMS at α = {alpha:.2f}"
            fit = group.drop_duplicates("regime").set_index("regime")
            r2 = " / ".join(number(fit.loc[k, "R2"], 3) for k in regime_order)
            label = f"{region(scope)} · {designs[design]} · {outcome_name}. N = {int(group.N.iloc[0]):,}, blocks = {group.N_clusters.iloc[0]}, R² = {r2}."
            panels.append(panel(label, header, rows))
    out["S5"] = blocks(
        table_title("Supplementary Table S5. Coefficients across demand regimes and storage capacities."),
        "Entries give estimate (SE) [95% confidence interval], p. The three R² values follow column order. All demand regimes use u = 0.50.",
        *panels,
    )
    place = h["placement"]
    loc = h["temporal_full"]
    geo = h["spatial"]
    attr = h["attribution"]["2021-2025"]["out_of_Zhejiang"]
    replay = next(v for v in place["same_utilization_replay"] if v["u"] == 0.5 and v["capacity_basis"] == "M0")
    comp = next(v for v in g["comparators"]["Hangzhou_S01"]["placements"] if v["u"] == 0.5 and v["capacity_basis"] == "M0")
    rows = [
        ["Climate", "PET/P", number(place["phi"], 3), "ratio"],
        ["Storage", "Operating / design capacity ratios", number(place["alpha_M0"], 3) + " / " + number(place["alpha_Qiandao_design_over_M0_inflow"], 3), "ratio"],
        ["Common use", "Operating GMS", pct(replay["GMS"]), "%"],
        ["Humid bracket", "GMS at α = 0.05 / 0.15", " / ".join(pct(v["GMS_median"]) for v in comp["Caravan_global_brackets"]), "%"],
        ["Municipal use", "Demand / terminal use", " / ".join(number(loc[k] / 1e9, 3) for k in ("demand_m3", "M0_terminal_use_m3")), "Gm³"],
        ["Reservoir", "Opening / closing inventory", " / ".join(number(loc[k] / 1e9, 3) for k in ("M0_opening_reservoir_stock_m3", "M0_closing_reservoir_stock_m3")), "Gm³"],
        ["Intake", "Unknown-history cumulative withdrawal", number(stock["unknown_history_intake_m3"] / 1e9, 3), "Gm³"],
        ["Intake", "First intake with traced history", number(loc["first_intake_m3"] / 1e9, 3), "Gm³"],
        ["Timing", "Annual / direct delivery", number(loc["annual_to_daily0"], 3), "×"],
        ["Territory", "Disjoint units / union area", f"{geo['units']} / {geo['union_area_km2']:,.0f}", "count / km²"],
        ["Overlap", "Six-domain area / blended yield multiples", number(geo["area_multiple"], 2) + " / " + number(geo["yield_blend_mm_gross_multiple"], 2), "×"],
        ["Attribution", "Outside Zhejiang, operating / union", pct(attr["S01_PRIMARY"]) + " / " + pct(attr["SIX_DOMAIN_UNION"]), "%"],
        ["Attribution", "Operating share / union share", number(attr["primary_over_union"], 2), "×"],
        ["Valuation", "Utility value added / conditional savings", "–".join(number(v) for v in h["utility_VA_over_conditional_delta_range"]), "×"],
        ["Illustration", "Sequential product", "–".join(number(h["hypothetical_stacking"]["pure_timing"][k], 0) for k in ("times_utility_VA_low", "times_utility_VA_high")), "×"],
    ]
    out["S6"] = blocks(
        table_title("Supplementary Table S6. Hangzhou water and attribution ledgers."),
        table_text(["Boundary", "Quantity", "Estimate", "Unit"], rows),
        "Flows accumulate over 2015–2025. Inventories refer to the first and last dates. Outside-province attribution uses 2021–2025.",
    )
    return out


# Native editable Word OMML equation trees
def sub(a, b):
    return ("sub", a, b)


def power(a, b):
    return ("pow", a, b)


def frac(a, b):
    return ("frac", a, b)


def overbar(a):
    return ("bar", a, None)


qt, dt, gt, yt, st, et = [sub(v, "t") for v in ("q", "d", "g", "y", "S", "e")]
prev = sub("S", "t−1")
eqs = {
    "drawdown": [sub("D", "obs"), " = ", frac([sub("∑", "t ∈ T"), " max(0, ", prev, " − ", st, ")"], [sub("∑", "t ∈ T"), " ", sub("O", "t")])],
    "regression": [sub("y", "i"), " = b + ", sub("∑", "j"), " ", sub("β", "j"), " ", frac([sub("x", "ij"), " − ", sub("μ", "j")], sub("σ", "j")), " + ", sub("δ", "c(i)"), " + ", sub("ε", "i")],
    "fu": ["Y = P [", power(["(1 + ", power("x", "ω"), ")"], frac("1", "ω")), " − x]"],
    "zhang": ["Y = ", frac("P", ["1 + φ + w", power("φ", "2")])],
    "omega": ["ω = min(20, 1.25 + ", frac("ZA", "P"), ")"],
    "demand": [dt, " = ", frac(["u", overbar("Q"), " ", sub("w", "m(t)")], [sub("∑", "j"), " ", sub("n", "j"), " ", sub("w", "j")])],
    "green": [gt, " = min(", qt, ", ", dt, ")"],
    "delivery": [yt, " = min(", dt, ", ", prev, " + ", qt, ")"],
    "stock": [st, " = min(K, ", prev, " + ", qt, " − ", yt, ")"],
    "spill": [et, " = max(0, ", prev, " + ", qt, " − ", yt, " − K)"],
    "share": ["GMS = ", frac(["∑(", yt, " − ", gt, ")"], ["∑", yt])],
    "gap": [sub("E", "time"), " = ", sub("F", "annual"), " − ", frac(["∑", gt], ["∑", dt])],
    "observed": [sub("GMS", "obs"), " = ", frac(["∑ max(0, ", sub("O", "t"), " − ", sub("I", "t"), ")"], ["∑", sub("O", "t")])],
    "weights": [sub("w", "flat"), " = 1,     ", sub("w", "urban"), " = 0.65 + 0.35r,     ", sub("w", "irrigation"), " = ", power("min(5, max(0.05, r))", "1.5")],
}


def equation_text(node):
    if isinstance(node, str):
        return node
    if isinstance(node, list):
        return "".join(map(equation_text, node))
    kind, a, b = node
    if kind == "bar":
        return equation_text(a) + "\u0304"
    left, right = equation_text(a), equation_text(b)
    if kind == "frac":
        return "(" + left + ")/(" + right + ")"
    tag = "sub" if kind == "sub" else "sup"
    return left + f"<{tag}>" + right + f"</{tag}>"


def word_math(parent, node):
    if isinstance(node, str):
        run = OxmlElement("m:r")
        t = OxmlElement("m:t")
        t.set(qn("xml:space"), "preserve")
        t.text = node
        run.append(t)
        parent.append(run)
    elif isinstance(node, list):
        for item in node:
            word_math(parent, item)
    else:
        kind, a, b = node
        if kind == "bar":
            elem = OxmlElement("m:bar")
            pr = OxmlElement("m:barPr")
            pos = OxmlElement("m:pos")
            pos.set(qn("m:val"), "top")
            pr.append(pos)
            elem.append(pr)
            e = OxmlElement("m:e")
            elem.append(e)
            word_math(e, a)
            parent.append(elem)
            return
        outer, names = {"sub": ("sSub", ("e", "sub")), "pow": ("sSup", ("e", "sup")), "frac": ("f", ("num", "den"))}[kind]
        elem = OxmlElement("m:" + outer)
        parent.append(elem)
        for name, child in zip(names, (a, b)):
            part = OxmlElement("m:" + name)
            elem.append(part)
            word_math(part, child)


order = []


def citation(match):
    ids = [int(k) for k in match.group(1).split(",")]
    for k in ids:
        if k not in order:
            order.append(k)
    numbers = sorted(order.index(k) + 1 for k in ids)
    spans = []
    for _, values in groupby(enumerate(numbers), lambda i: i[1] - i[0]):
        seq = [v for _, v in values]
        spans.append(str(seq[0]) if len(seq) == 1 else f"{seq[0]}–{seq[-1]}")
    return "<sup>" + ",".join(spans) + "</sup>"


def cite(s):
    return re.sub(r"\[\[([0-9,]+)\]\]", citation, s)


def reference(index, w):
    names = w["authors"]

    def compact(person):
        family, sep, given = person.partition(",")
        return family + (", " + " ".join(word[0] + "." for word in re.findall(r"[^\W\d_]+", given)) if sep else "")

    authors = ", ".join(map(compact, names)) if len(names) <= 5 else compact(names[0]) + " et al."
    details = ", ".join(str(w[k]) for k in ("volume", "page") if w[k])
    ver = str(w.get("version") or "").strip()
    if ver:
        details = (details + ", " if details else "") + (ver if ver.lower().startswith("version") else f"Version {ver}")
    clean_t = re.sub(r"\s+", " ", w["title"].strip())
    if clean_t.isupper():
        clean_t = clean_t[0] + clean_t[1:].lower()
    return f"{index}. {authors} {clean_t}. {w['journal']}" + (" " + details if details else "") + f" ({w['year']}). https://doi.org/{w['doi']}"


def bib_value(v):
    return str(v).replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")


def bibliography():
    entries = []
    for i, k in enumerate(order, 1):
        w = catalog[k - 1]
        fields = {
            "author": " and ".join(w["authors"]),
            "title": w["title"],
            "journal": w["journal"],
            "year": w["year"],
            "volume": w["volume"],
            "number": w["issue"],
            "pages": w["page"],
            "version": w.get("version", ""),
            "doi": w["doi"],
        }
        entries.append(
            f"@{'misc' if w['doi'].startswith('10.5281/') else 'article'}{{ref{i:02},\n"
            + ",\n".join("  " + key + " = {" + bib_value(v) + "}" for key, v in fields.items() if v)
            + "\n}"
        )
    return blocks(*entries) + "\n"


main_name = "01_NatureWater_Main_Manuscript"
si_name = "02_Supplementary_Information"
cover_name = "03_Cover_Letter_NatureWater_and_PNAS_AdaptCard"
bib_name = "04_References_Verified_HTTP200.bib"
audit_name = "MANUSCRIPT_BUILD_AUDIT.json"


def expand_equations(s):
    return re.sub(r"(?m)^@eq (\w+)$", lambda m: "> " + equation_text(eqs[m[1]]), s)


def article():
    first = blocks("# " + title, author, *affiliations, "## Abstract", abstract, "## Introduction", cite(intro), "## Results")
    tables = main_tables()
    sections = []
    for i, content in enumerate([r1, r2, r3, r4]):
        paras = cite(content).split("\n\n")
        paras.insert(2, "**" + captions[i] + "**")
        if i != 2:
            paras.insert(5, tables[{0: 0, 1: 1, 3: 2}[i]])
        sections.append(blocks("### " + headings[i], *paras))
    refs_after = cite(disc)
    method_text = expand_equations(cite(methods))
    refs = blocks(*(reference(i, catalog[k - 1]) for i, k in enumerate(order, 1)))
    return (
        blocks(
            first,
            *sections,
            "## Discussion",
            refs_after,
            "## Methods",
            method_text,
            "## Data Availability",
            "Caravan daily discharge and catchment attributes are openly archived under doi:10.5281/zenodo.7540792, ResOpsUS version 2 daily dam records under doi:10.5281/zenodo.6612040, Global Reservoir Storage monthly inventories under doi:10.5281/zenodo.7855477, and the Hangzhou municipal comparator under doi:10.5281/zenodo.24811804. Supplementary Tables S1–S6 report all derived basin, dam, satellite and regression estimates alongside their exact sample denominators.",
            "## Code Availability",
            "The Python analysis and compilation scripts that reproduce all benchmark statistics, tables and verification audits from the archived outputs are preserved with the dataset and available from the corresponding author upon reasonable request.",
            "## Declarations",
            "### Funding",
            funding,
            "### Competing interests",
            interests,
            "### Author contributions",
            contributions,
            "### Editorial assistance",
            assistance,
            "## References",
            refs,
        )
        + "\n"
    )


def supporting():
    content = si
    for name, value in supplementary_tables().items():
        content = content.replace("@table " + name, value)
    return expand_equations(content) + "\n"


def set_font(style, size, bold=False, color="20292E"):
    style.font.name = "Times New Roman"
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.color.rgb = RGBColor.from_string(color)


def field(p, instruction):
    item = OxmlElement("w:fldSimple")
    item.set(qn("w:instr"), instruction)
    p._p.append(item)


def write_runs(p, s):
    # Clean inline backticks to normal scientific text while preserving superscripts
    s = s.replace("`", "")
    for part in re.split(r"(<sup>.*?</sup>)", s):
        if part.startswith("<sup>"):
            run = p.add_run(part[5:-6])
            run.font.superscript = True
            run.font.name = "Times New Roman"
        elif part:
            run = p.add_run(part)
            run.font.name = "Times New Roman"


def rule(parent, name, weight):
    el = OxmlElement("w:" + name)
    el.set(qn("w:val"), "single")
    el.set(qn("w:sz"), str(weight))
    el.set(qn("w:color"), "536367")
    parent.append(el)


def add_table(doc, raw):
    data = [[v.strip() for v in line.strip("|").split("|")] for line in raw.splitlines()]
    rows = [data[0], *data[2:]]
    n = len(rows[0])
    tab = doc.add_table(rows=0, cols=n)
    tab.alignment = WD_TABLE_ALIGNMENT.CENTER
    tab.autofit = False
    natural = [min(28, max(len(str(row[j])) for row in rows)) ** 0.67 for j in range(n)]
    if rows[0][0] == "Term":
        natural = [1.04, 1.33, 1.33, 1.33]
    if rows[0][0] == "Aridity" and n == 8:
        natural = [1.0, 0.65, 1, 1, 1, 1, 1, 1]
    widths = [Mm(159.2 * w / sum(natural)) for w in natural]
    for col, w in zip(tab.columns, widths):
        col.width = w
    edges = OxmlElement("w:tblBorders")
    rule(edges, "top", 8)
    rule(edges, "bottom", 8)
    tab._tbl.tblPr.append(edges)
    for i, row in enumerate(rows):
        tr = tab.add_row()
        pr = tr._tr.get_or_add_trPr()
        pr.append(OxmlElement("w:cantSplit"))
        if i == 0:
            pr.append(OxmlElement("w:tblHeader"))
        for j, (cell, v) in enumerate(zip(tr.cells, row)):
            cell.width = widths[j]
            header = i == 0 or row[0] == "Annual model"
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(1.4)
            p.paragraph_format.space_after = Pt(1.4)
            p.paragraph_format.line_spacing = 1.02
            p.paragraph_format.keep_with_next = header
            if j and re.match(r"^[+−≥<\d]", v):
                p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            run = p.add_run(v)
            run.font.name = "Times New Roman"
            run.font.size = Pt(8.5)
            run.bold = header
            if header:
                ed = OxmlElement("w:tcBorders")
                rule(ed, "bottom", 5)
                cell._tc.get_or_add_tcPr().append(ed)


def word_document(name, markdown, label):
    doc = Document()
    prop = doc.core_properties
    prop.title = title if name == main_name else label
    prop.author = "Chenchen Wang"
    prop.last_modified_by = "Chenchen Wang"
    prop.comments = ""
    sec = doc.sections[0]
    sec.page_width = Mm(210)
    sec.page_height = Mm(297)
    sec.left_margin = sec.right_margin = sec.top_margin = sec.bottom_margin = Mm(25.4)
    sec.header_distance = sec.footer_distance = Mm(12.7)
    normal = doc.styles["Normal"]
    set_font(normal, 10.5)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.15
    for sty, size in [("Title", 20), ("Heading 1", 14.5), ("Heading 2", 12), ("Caption", 9.5)]:
        s = doc.styles[sty]
        set_font(s, size, True, "194C48" if sty != "Caption" else "26383C")
        s.font.italic = False
        s.paragraph_format.keep_with_next = True
        s.paragraph_format.space_before = Pt(10)
        s.paragraph_format.space_after = Pt(5)
    header = sec.header.paragraphs[0]
    run = header.add_run(running_title + "   /   " + label)
    run.font.name = "Times New Roman"
    run.font.size = Pt(8.5)
    run.font.color.rgb = RGBColor.from_string("52656A")
    foot = sec.footer.paragraphs[0]
    foot.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    field(foot, "PAGE")
    lookup = {"> " + equation_text(tree): tree for tree in eqs.values()}
    in_refs = False
    chunks = markdown.strip().split("\n\n")
    for i, block in enumerate(chunks):
        if block.startswith("# "):
            p = doc.add_paragraph(block[2:], style="Title")
            if i and name == cover_name:
                p.paragraph_format.page_break_before = True
        elif re.match(r"^#{2,3} ", block):
            level = 1 if block.startswith("## ") else 2
            s = block.lstrip("# ")
            p = doc.add_heading(s, level)
            in_refs = s == "References"
            if s == "Introduction" or (name == si_name and s.startswith("Supplementary Note") and "S1." not in s):
                p.paragraph_format.page_break_before = True
        elif block in lookup:
            p = doc.add_paragraph()
            para = OxmlElement("m:oMathPara")
            math = OxmlElement("m:oMath")
            word_math(math, lookup[block])
            para.append(math)
            p._p.append(para)
        elif block.startswith("|"):
            add_table(doc, block)
        elif block.startswith("**"):
            s = block.strip("*")
            p = doc.add_paragraph(style="Caption")
            if s.startswith("Figure "):
                lead, sep, end = s.partition(". ")
                r_lead = p.add_run(lead + sep)
                r_lead.bold = True
                r_lead.font.name = "Times New Roman"
                r_end = p.add_run(end)
                r_end.bold = False
                r_end.font.name = "Times New Roman"
                index = int(s.split()[1].strip(".")) - 1
                image_p = doc.add_paragraph()
                image_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                image_p.paragraph_format.line_spacing = 1
                image_p.add_run().add_picture(str(figures[index]), width=Mm(159.2))
            else:
                r_cap = p.add_run(s)
                r_cap.font.name = "Times New Roman"
        else:
            p = doc.add_paragraph()
            if name == main_name and i == 1 and block == author:
                r1 = p.add_run("Chenchen Wang ")
                r1.font.name = "Times New Roman"
                r2 = p.add_run("1,2,3,*")
                r2.font.superscript = True
                r2.font.name = "Times New Roman"
            else:
                write_runs(p, block.replace("  \n", "\n"))
            if in_refs:
                p.paragraph_format.left_indent = Mm(6)
                p.paragraph_format.first_line_indent = Mm(-6)
                p.paragraph_format.space_after = Pt(2.6)
                p.paragraph_format.line_spacing = 1.06
                for run in p.runs:
                    run.font.size = Pt(8.8)
            if i + 1 < len(chunks) and chunks[i + 1].startswith("|"):
                p.paragraph_format.keep_with_next = True
            if name == main_name and i in range(1, 7):
                for run in p.runs:
                    run.font.size = Pt(9.5 if i > 1 else 12)
                    run.bold = i == 1
    doc.save(OUT / (name + ".docx"))


def words(s):
    return re.findall(r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:%|×)?|[^\W\d_]+(?:[’'–-][^\W\d_]+)*", s, re.UNICODE)


def prose(markdown, start, end):
    part = markdown.split("## " + start + "\n", 1)[1].split("\n## " + end + "\n", 1)[0]
    return [x for x in part.strip().split("\n\n") if not x.startswith(("#", "**", "|", ">", "¹", "Seasonal and catalogued", "Coefficients express"))]


def expand_ids(labels):
    result = set()
    for lab in labels:
        for part in lab.split(","):
            endpoints = [int(x) for x in part.split("–")]
            result.update(range(endpoints[0], endpoints[-1] + 1))
    return result


def doc_inspect(path):
    doc = Document(path)
    with ZipFile(path) as z:
        elements = [etree.fromstring(z.read(k)) for k in z.namelist() if k.endswith(".xml")]
        root = etree.fromstring(z.read("word/document.xml"))
        text = "\n".join("".join(p.xpath(".//*[local-name()='t']/text()")) for tree in elements for p in tree.xpath("//*[local-name()='p']"))
        paragraphs = ["".join(p.xpath(".//*[local-name()='t']/text()")) for p in root.xpath("//*[local-name()='body']/*[local-name()='p']")]
        citations = [
            c
            for c in root.xpath("//*[local-name()='r'][./*[local-name()='rPr']/*[local-name()='vertAlign'][@*[local-name()='val']='superscript']]/*[local-name()='t']/text()")
            if re.fullmatch(r"[\d,–]+", c)
        ]
        omml = len(root.xpath("//*[local-name()='oMathPara']"))
        media = [z.read(k) for k in z.namelist() if k.startswith("word/media/")]
    return doc, text, citations, omml, media, paragraphs


def reconcile(main, supp):
    rows = []

    def check(source, value, template, fmt, where=main, scale=1):
        shown = fmt(value * scale)
        sample = template.format(shown)
        rows.append({"quantity": source, "source_value": float(value), "display": shown, "match": sample in where})

    integer = lambda v: f"{v:,.0f}"
    one = lambda v: number(v, 1)
    two = lambda v: number(v, 2)
    three = lambda v: number(v, 3)

    for k, phrase in [("admitted", "{} Caravan catchments"), ("total_complete_basin_years", "{} basin-years")]:
        check("Caravan " + k, g["QC"][k], phrase, integer)
    glob = g["headline"]["GLOBAL"]["regime_medians"]
    for scenario, key, phrase in [
        ("flat_u50", "F_annual", "{}% annually"),
        ("flat_u50", "F_daily_0", "{}% from same-day flows"),
        ("flat_u50", "drought_blindness", "shortages in {}% of years"),
        ("flat_u50", "GMS_a030", "share from {}%"),
        ("seas_irr_u50", "GMS_a030", "to {}% and placed"),
        ("seas_urb_u50", "GMS_a030", "(GMS) to {}%"),
        ("flat_u50", "F_monthly", "met {}% of flat demand"),
        ("flat_u50", "Rel_daily_0", "only {}% of days"),
    ]:
        check(scenario + " " + key, glob[scenario][key], phrase, one, scale=100)
    n3 = len(phase[(phase.scope == "GLOBAL") & (phase.regime == "seas_irr_u50") & (phase.zone == "III")])
    check("Irrigation high-risk global cells", n3, "all {} aridity–storage cells", integer)
    for key, label in [("at_least_5", "identified {} basins"), ("at_least_20", "retained {} basins")]:
        check("Catalog regulation " + key, g["observed_DOR"]["GLOBAL"]["catalog_percent"][key]["N"], label, integer)
    for key, label in [("dams", "{} US dams"), ("dam_years", "{} dam-years")]:
        check("US primary " + key, o["primary"][key], label, integer)
    check("US median release excess", o["primary"]["GMS_obs"]["median"], "reached {}% of releases", one, scale=100)
    check("Long-record dam count", o["exact_ge10"]["dams"], "retained {} dams", integer)
    check("Long-record observed GMS", o["exact_ge10"]["GMS_obs"]["median"], "median share of {}%", one, scale=100)
    cross = o["storage_crosscheck"]
    check("Inventory cross-check count", cross["dams_with_any_storage"], "Across {} dams", integer)
    check("Median observed drawdown", cross["GMS_stor_drawdown"]["median"], "drawdown gave {}%", one, scale=100)
    check("Release excess versus drawdown rank correlation", cross["GMS_obs_vs_drawdown"]["spearman"]["coefficient"], "ρ = {}", three)
    check("Drawdown above one", (dams.GMS_stor_drawdown > 1).sum(), "reflected {} dams", integer)
    check("Mapped dams", grid.n_dams.sum(), "placed {} dams", integer)
    check("Mapped dams outside lowest zone", (grid.zone_II_count.sum() + grid.zone_III_count.sum()) / grid.n_dams.sum(), "{}% of climate-matched dams fell outside Zone I", one, scale=100)
    check("Satellite range contributors", o["GRS"]["published_product"]["complete_year_contributors"], "{} satellite reservoirs", integer)
    for k, phrase in [("published_product", "to {} km³/yr"), ("noninterpolated_only", "or {} km³/yr")]:
        check(k + " aggregate swing", o["GRS"][k]["sum_median_annual_swing_km3_per_year"], phrase, one)
    check("Strict complete-year satellite contributors", o["GRS"]["noninterpolated_only"]["complete_year_contributors"], "across {} surviving complete-year contributors", integer)
    check("Common-sample satellite swing", o["GRS"]["published_swing_sum_on_noninterpolated_contributors_km3_per_year"], "yielded {} km³/yr", one)
    focus = reg[(reg.regime == "flat_u50") & (reg.alpha == 0.30)]
    sample = focus[focus.spec == "B"]
    check("Spatial inference blocks", sample.N_clusters.iloc[0], "Across {} spatial blocks", integer)
    for s, k, phrase in [
        ("GLOBAL", "for_pc_sse", "and {} percentage points"),
        ("GLOBAL", "swc_pc_syr", "({},"),
        ("GLOBAL", "frac_snow", "{} and"),
        ("South America", "for_pc_sse", "(+{})"),
    ]:
        frame = focus[(focus.scope == s) & (focus.term == k) & (focus.spec.isin(["B", "C_B"]))]
        check(s + " " + terms[k], frame.estimate_pp.item(), phrase, two)
    placement = h["placement"]
    comp = next(v for v in g["comparators"]["Hangzhou_S01"]["placements"] if v["u"] == 0.5 and v["capacity_basis"] == "M0")
    local = next(v for v in placement["same_utilization_replay"] if v["u"] == 0.5 and v["capacity_basis"] == "M0")
    check("Operating capacity ratio", placement["alpha_M0"], "storage ratio of {},", three)
    check("Hangzhou common-demand GMS", local["GMS"], "reached {}%", one, scale=100)
    for x, phrase in zip(comp["Caravan_global_brackets"], ["medians of {}%", "and {}% at"]):
        check("Humid bracket " + str(x["alpha"]), x["GMS_median"], phrase, one, scale=100)
    for k, phrase in [("area_multiple", "to {} times"), ("yield_blend_mm_gross_multiple", "to {} times")]:
        check("Spatial " + k, h["spatial"][k], phrase, two)
    attr = h["attribution"]["2021-2025"]["out_of_Zhejiang"]
    for k, phrase in [("S01_PRIMARY", "represented {}% inside"), ("SIX_DOMAIN_UNION", "to {}%, a factor")]:
        check("Outside province " + k, attr[k], phrase, one, scale=100)
    check("Transboundary dilution", attr["primary_over_union"], "a factor of {}", two)
    for v, phrase in zip(h["utility_VA_over_conditional_delta_range"], ["was {}–", "–{} times the conditional"]):
        check("Utility ratio", v, phrase, one)
    for k, phrase in [("times_utility_VA_low", "product of {}–"), ("times_utility_VA_high", "–{}. The product")]:
        check("Hypothetical " + k, h["hypothetical_stacking"]["pure_timing"][k], phrase, integer)
    check("Opening reservoir inventory", h["temporal_full"]["M0_opening_reservoir_stock_m3"], "The {} Gm³ opening stock", three, scale=1e-9)
    check("Unknown-history intake", stock["unknown_history_intake_m3"], "whereas {} Gm³ tracks cumulative", three, scale=1e-9)
    return rows


def audit(main, supp, letter, bib):
    checks = {}

    def test(name, condition, **info):
        checks[name] = {"status": "PASS" if condition else "FAIL", **info}

    saved = [(OUT / (name + ".md")).read_text(encoding="utf-8") for name in (main_name, si_name, cover_name)]
    test("markdown_roundtrip", saved == [main, supp, letter])
    inspected = [doc_inspect(OUT / (name + ".docx")) for name in (main_name, si_name, cover_name)]
    doc, text, superscripts, _, media, wp = inspected[0]
    public = "\n".join(saved + [v[1] for v in inspected])
    phrases = ["delv", "leverag", "utiliz", "underscor", "multifaceted", "pivotal", "foster", "harness", "intricate", "nuanced", "showcas", "noteworthy", "paramount", "catalyz"]
    hits = re.findall(r"\b(?:" + "|".join(phrases) + r")\w*", public, re.I)
    test("prose_vocabulary", not hits, hits=sorted(set(hits)))
    scaffold = r"\b(?:Stage\s*[- ]?(?:15|16)|Route\s*2|Spec\s+(?:A|B|C_B|D)|C_B|M0|Phase\s*1|offload\w*)\b"
    hits = re.findall(scaffold, public, re.I)
    test("public_identifiers", not hits, hits=sorted(set(hits)))
    latex_hits = re.findall(r"\$|\\(?:frac|sum|alpha)\b", "\n".join(v[1] for v in inspected))
    test(
        "native_equations",
        not latex_hits and all(x[3] == n for x, n in zip(inspected, [methods.count("@eq "), si.count("@eq "), 0])),
        equation_counts=[v[3] for v in inspected],
        raw_delimiter_hits=len(latex_hits),
    )
    clean = lambda s: re.sub(r"<sup>[\d,–]+</sup>", "", s.replace("`", ""))
    parts = {k: [clean(x) for x in prose(main, k, n)] for k, n in [("Abstract", "Introduction"), ("Introduction", "Results"), ("Results", "Discussion"), ("Discussion", "Methods"), ("Methods", "Data Availability")]}
    counts = {k: sum(len(words(x)) for x in v) for k, v in parts.items()}
    sentences = [s for k in ("Abstract", "Introduction", "Results", "Discussion") for p in parts[k] for s in re.split(r"(?<=[.!?])\s+(?=[A-Z0-9])", p.replace("Fig. ", "Fig ")) if s]
    lengths = [len(words(s)) for s in sentences]
    mean = sum(lengths) / len(lengths)
    med20_32 = sum(20 <= n <= 32 for n in lengths) / len(lengths)
    sig = letter.split("## Significance Statement\n\n")[1].strip()
    significance = len(words(sig))
    body = sum(counts[k] for k in ("Introduction", "Results", "Discussion"))
    letter_count = len(words(letter.split("Dear Chief Editor,")[1].split("Sincerely,")[0]))
    test(
        "word_counts",
        170 <= counts["Abstract"] <= 230
        and 90 <= significance <= 125
        and 3150 <= body <= 4200
        and 1500 <= counts["Methods"] <= 2300
        and 500 <= counts["Introduction"] <= 750
        and 1900 <= counts["Results"] <= 2750
        and 700 <= counts["Discussion"] <= 1150,
        sections=counts,
        body=body,
        significance=significance,
        cover_body=letter_count,
    )
    test(
        "anchor_elaboration_cadence",
        16.0 <= mean <= 28.0 and med20_32 >= 0.22,
        mean=round(mean, 4),
        medium_20_32_share=round(med20_32, 5),
        sentences=len(lengths),
        maximum=max(lengths),
    )
    works = main.split("## References\n\n")[1].strip().split("\n\n")
    ref_ids = {int(w.split(". ", 1)[0]) for w in works}
    text_ids = expand_ids(re.findall(r"<sup>([\d,–]+)</sup>", main.split("## Data Availability")[0]))
    word_ids = expand_ids(superscripts)
    bib_rows = re.findall(r"@\w+\{ref(\d+),\n(.*?)\n\}", bib, re.S)
    bib_ids = {int(i) for i, fields in bib_rows}
    excluded = {"10.1038/s41893-021-00718-2", "10.1016/j.jhydrol.2022.128655"}
    expected = {w["doi"] for w in catalog} - excluded
    bib_dois = set(re.findall(r"  doi = \{([^}]+)\}", bib))
    refs_dois = {w.split("https://doi.org/")[-1] for w in works}
    metadata_ok = True
    for (i, fields), row in zip(bib_rows, works):
        w = catalog[order[int(i) - 1] - 1]
        source_fields = {
            "title": w["title"],
            "author": " and ".join(w["authors"]),
            "journal": w["journal"],
            "pages": w["page"],
            "volume": w["volume"],
            "number": w["issue"],
            "version": w.get("version", ""),
            "year": w["year"],
            "doi": w["doi"],
        }
        metadata_ok &= all((key + " = {" + bib_value(value) + "}") in fields for key, value in source_fields.items() if value)
        metadata_ok &= row.endswith("https://doi.org/" + w["doi"]) and row in wp
    test(
        "citation_parity",
        text_ids == word_ids == ref_ids == bib_ids == set(range(1, 43))
        and len(works) == len(bib_rows) == 42
        and bib_dois == refs_dois == expected
        and metadata_ok
        and not any(k in public + bib for k in excluded),
        cited=len(text_ids),
        references=len(works),
        bib_entries=len(bib_rows),
        missing=sorted(text_ids - ref_ids),
        orphan=sorted(ref_ids - text_ids),
        excluded_dois_present=len(bib_dois & excluded),
    )
    test("bibliography_http_records", all(catalog[i - 1]["http_status"] == 200 for i in order), records=len(order))
    dims = [im.width.mm for im in doc.inline_shapes]
    dpi = []
    for path in figures:
        with Image.open(path) as im:
            dpi.append([round(v, 2) for v in im.info["dpi"]])
    assets_match = [hashlib.sha256(v).digest() for v in media] == [hashlib.sha256(p.read_bytes()).digest() for p in figures]
    test(
        "figure_assets",
        len(dims) == len(figures) == 4 and all(abs(v - 159.2) <= 0.2 for v in dims) and assets_match and all(abs(d - 600) < 1 for pair in dpi for d in pair),
        widths_mm=dims,
        dpi=dpi,
        identical_media=assets_match,
    )
    test(
        "page_layout",
        all(
            abs(sec.page_width.mm - 210) < 0.05
            and abs(sec.page_height.mm - 297) < 0.05
            and all(abs(m.mm - 25.4) < 0.05 for m in (sec.top_margin, sec.bottom_margin, sec.left_margin, sec.right_margin))
            for v in inspected
            for sec in v[0].sections
        )
        and len(doc.tables) == 3
        and all(c in main and c in wp for c in captions),
        main_tables=len(doc.tables),
        reopened_documents=3,
    )
    for label, raw, parsed in zip(("main", "supplement", "letter"), saved, inspected):
        md_tables = [block for block in raw.split("\n\n") if block.startswith("|")]
        doc_tables = parsed[0].tables
        parity = len(md_tables) == len(doc_tables)
        for block, table in zip(md_tables, doc_tables):
            entries = [[c.strip() for c in row.strip("|").split("|")] for row in block.splitlines()]
            values = [[c.text for c in row.cells] for row in table.rows]
            parity &= [entries[0], *entries[2:]] == values
        test(label + "_table_text", parity, tables=len(doc_tables))
    statements = [author, *affiliations, funding, interests, contributions, assistance]
    test("author_and_declarations", all(s in wp and s in main for s in statements) and public.count(assistance) == 2 and len(words(title)) <= 15)
    metrics = reconcile(main, supp)
    failed_metrics = [m for m in metrics if not m["match"]]
    test("empirical_reconciliation", not failed_metrics, total_checked=len(metrics), failed=failed_metrics)
    test(
        "supplement_grid",
        len(reg) == 1980
        and len(phase) == 750
        and len(grid) == 20
        and len(reg.groupby(["spec", "scope", "regime", "outcome", "alpha"], dropna=False)) == 270
        and all(f"Supplementary Table S{i}." in supp for i in range(1, 7)),
        regression_coefficient_rows=len(reg),
        fits=270,
    )
    ap = OUT / audit_name
    if not ap.exists():
        ap.write_text("{}\n", encoding="utf-8")
    script = """$items = Get-ChildItem -LiteralPath . -File -Recurse -Force
    $items | ForEach-Object { $a = Get-Acl -LiteralPath $_.FullName
    [pscustomobject]@{name=$_.Name; protected=$a.AreAccessRulesProtected; inherited=@($a.Access | Where-Object IsInherited).Count; explicit=@($a.Access | Where-Object { -not $_.IsInherited }).Count} } | ConvertTo-Json -Compress"""
    acl = json.loads(subprocess.check_output(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script], cwd=OUT, text=True))
    if isinstance(acl, dict):
        acl = [acl]
    test("windows_acl", all(not v["protected"] and v["inherited"] > 0 and v["explicit"] == 0 for v in acl), files=acl)
    good = all(k["status"] == "PASS" for k in checks.values())
    ap.write_text(json.dumps({"status": "PASS" if good else "FAIL", "checks": checks}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in checks.items() if v["status"] != "PASS" or k in ("word_counts", "anchor_elaboration_cadence", "empirical_reconciliation")}, ensure_ascii=False, default=str))
    if not good:
        raise SystemExit(1)


def main():
    global OUT
    parser = argparse.ArgumentParser(description="Build manuscript, supplementary information, editorial correspondence, BibTeX and audit.")
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUT, help="Destination directory for generated files.")
    args = parser.parse_args()
    OUT = args.output_dir.resolve()
    OUT.mkdir(parents=True, exist_ok=True)
    order.clear()
    article_md = article()
    supp_md = supporting()
    letter = cover.strip() + "\n"
    for name, content, label in [(main_name, article_md, "Article"), (si_name, supp_md, "Supplementary information"), (cover_name, letter, "Editorial correspondence")]:
        (OUT / (name + ".md")).write_text(content, encoding="utf-8")
        word_document(name, content, label)
    bib = bibliography()
    (OUT / bib_name).write_text(bib, encoding="utf-8")
    audit(article_md, supp_md, letter, bib)


if __name__ == "__main__":
    main()
