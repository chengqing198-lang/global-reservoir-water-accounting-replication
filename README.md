# Annual Water Balances Mask Daily Supply Deficits and Reservoir Storage Dependence Across Four Continents

Chenchen Wang · v1.2.0 · 18 December 2026

[Preprint record](https://doi.org/10.5281/zenodo.24886111) · [Replication software](https://doi.org/10.5281/zenodo.24886554) · [GitHub](https://github.com/chengqing198-lang/global-reservoir-water-accounting-replication)

The analysis compares dates of runoff with dates of demand. It estimates the delivery gain from an idealized reservoir separately from release excess in operational records. The Hangzhou example is a modeled municipal scenario. No statutory account entries were sampled.

## Reproduce from archived tables

From the repository root, install the Python packages in environment/dependency-lock.txt or create the environment in environment/environment.yml. Times New Roman regular and bold must be installed for plotting. The following commands run offline.

~~~sh
python -B code/04_verify_manuscript_and_data.py
python -B code/04_verify_manuscript_and_data.py --self-test-mutations
python -B code/03_generate_final_figures.py --data data --out reproduced_figures
~~~

The verifier checks both Markdown documents against their numerical records, per-table digests and release text digests in data/reported_values.json, then compares editable Word tables and paragraphs with the Markdown. Text integrity checks detect changes including transcription errors. Separate calculations use the basin parquet to rebuild all 750 phase rows and refit 270 regressions (1,980 coefficient rows). The script also checks confidence intervals, p-values, dam-year aggregation, closure, matched dates, satellite sums, comparator shares and the cost frontier. The optional mutation tests operate in memory. Alternate Markdown files can be supplied with --main and --si.

Each gauge receives one vote in the primary comparisons. At u = 0.50 and α = 0.30 with flat demand, median modeled GMS is 18.3%. Under seasonal irrigation the timing criterion flags 30/30 cells and the storage criterion flags 20/30. The observed release statistic uses reported total outflow as its denominator. Inflow may derive from storage. In the dam table, GMS_obs_storage_matched uses only consecutive storage transitions. RESOPSUS_ANNUAL_MCM.csv reports annual volumes in million m³ and short counts days. RESOPSUS_PHASE_VALIDATION_GRID.csv compares the earlier PHASE_DIAGRAM_ARIDITY_X_STORAGE.csv grid. The current four-continent grid is CARAVAN_GLOBAL_PHASE_DIAGRAM.csv.

The four summary JSON files preserve historical numerical fields and source hashes. Relative input identifiers describe provenance. Legacy diagnostics in those summaries, including hypothetical ratios, are retained for traceability. The manuscript reports timing, spatial overlap and conditional valuation separately. The plotting script reads archived geometry derived from Natural Earth public-domain layers. Standalone PDF figures are vector originals, with 600 dpi PNG companions for the Word documents.

## Rebuild upstream products

For the original Caravan ZIP, run `python -B code/00_prepare_caravan.py Caravan.zip` after setting HYDRO_INPUTS. Skip this step if the four-column series already exist. Use a separate output directory. Set HYDRO_INPUTS to a directory containing the four folders below and HYDRO_OUTPUT to the desired destination (default recomputed). The runs use the same archived subset membership, centroid table and comparator summaries. They require external source records and do not download them.

- [Caravan](https://doi.org/10.5281/zenodo.7540792) supplies caravan_attributes/REGION/attributes_FAMILY_REGION.csv (families caravan, hydroatlas, other) and caravan_csv_4col/REGION/GAUGE_ID.csv.gz. Use the daily columns date, streamflow, total_precipitation_sum and potential_evaporation_sum. Retain original gauge IDs and dates. The seven regions are camels, hysets, camelsbr, camelscl, camelsgb, lamah and camelsaus. HYSETS_SELECTION_FRAME.csv records the 636 selected stations out of 4,621. Historical selection probabilities are unavailable.
- [ResOpsUS v2](https://doi.org/10.5281/zenodo.6612040) supplies resopsus_v2/ResOpsUS/attributes and time_series_all beneath the same ResOpsUS folder.
- [Global Reservoir Storage](https://doi.org/10.5281/zenodo.7855477) supplies grs/Global_Reservoir_Storage_dataset with 7,245 individual CSV files.

~~~sh
python -B code/01_run_global_caravan_benchmark.py --workers 3
python -B code/02_analyze_observed_reservoirs.py
~~~

The basin water-yield curves use a lumped adaptation. Source definitions are given in the [InVEST 3.17 guide](https://storage.googleapis.com/releases.naturalcapitalproject.org/invest/3.17.0/userguide/en/annual_water_yield.html) and [HydroATLAS catalogue](https://data.hydrosheds.org/file/technical-documentation/BasinATLAS_Catalog_v10.pdf). The dam and catchment samples are distinct. Neither covers all water users. No independent inflow measurement subcohort can be identified from agency codes alone.

## Hangzhou comparator

Wang, C. Finite-Set Delivery Identifiability and Synthetic Sensor Value in a Regulated Municipal Watershed. Preprint at Zenodo, v3.3, https://doi.org/10.5281/zenodo.24811803 (2026)

COMPARATOR_SHA256.json records the five input files. The three Table_423 files correspond to the companion switching, breakeven and priority tables. The PRIMARY60 comparison keeps output fixed. Signed savings cross zero. Formal statutory CC remains NOT_ESTIMABLE pending the 2027-01-31 review. Rebuilding the municipal replay from reanalysis and intake scenarios requires the companion inputs.

## Citation and rights

CITATION.cff describes the MIT-licensed software and gives the preferred paper citation. The preprint deposit uses .zenodo.json. The paper, figures and original derived tables are CC BY 4.0 subject to source rights. See LICENSE. The final manifest covers every repository file except itself.
