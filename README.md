# Annual Water Accounts Misattribute Engineered Reservoir Carryover to Watershed Ecosystems Across Four Continents

[![Zenodo preprint DOI](https://img.shields.io/badge/Zenodo%20Preprint-10.5281%2Fzenodo.24886111-1682D4)](https://doi.org/10.5281/zenodo.24886111)
[![Zenodo software DOI](https://img.shields.io/badge/Zenodo%20Software-10.5281%2Fzenodo.24886554-194C48)](https://doi.org/10.5281/zenodo.24886554)
[![License](https://img.shields.io/badge/license-MIT%20%7C%20CC%20BY%204.0-386951)](LICENSE)

**Author:** Chenchen Wang (ORCID: [0009-0005-4884-3861](https://orcid.org/0009-0005-4884-3861))  
**Release:** Version 1.1.0 · 7 December 2026  
**Affiliations:**
1. Center for Integrative Conservation & Yunnan Key Laboratory for Conservation of Tropical Rainforests and Asian Elephants, Xishuangbanna Tropical Botanical Garden, Chinese Academy of Sciences, Xishuangbanna 666303, China
2. Yunnan International Joint Laboratory of Southeast Asia Biodiversity Conservation, Menglun 666303, China
3. University of Chinese Academy of Sciences, Beijing 100049, China

**Contact:** wangchengzhi22@mails.ucas.ac.cn

## Overview
This release archive accompanies the preprint *"Annual Water Accounts Misattribute Engineered Reservoir Carryover to Watershed Ecosystems Across Four Continents"* (v1.1.0). It provides the complete combined preprint PDF (Main Manuscript and Supplementary Information), publication-grade pure-vector Times New Roman figures (`159.20 mm` ISO A4 width, including the upgraded Equal Earth Figure 1 and pure-vector US topographic/hydrographic Figure 3), machine-readable multi-continent benchmark outputs, verified HTTP-200 BibTeX bibliography (42 references), and reproducible Python analysis and manuscript-build scripts.

## Repository Contents
- `PREPRINT_COMPLETE_WITH_SI.pdf` — Complete combined preprint PDF (16-page Main Manuscript + 35-page Supplementary Information).
- `manuscript/` — Standalone Markdown, Word (`.docx`), and ISO A4 PDF editions of the Main Manuscript and Supplementary Information, plus `04_References_Verified_HTTP200.bib` (42 references).
- `figures/` — Pure-vector TrueType Times New Roman PDFs (`pdf.fonttype = 42`, zero embedded bitmaps, `159.20 mm` width) and 600 DPI PNGs for Figures 1–4.
- `data/` — Machine-readable summary tables, bibliography metadata, vector audit receipt, and Hangzhou comparator summaries (`CARAVAN_GLOBAL_PHASE_DIAGRAM.csv`, `CARAVAN_FOREST_BUFFERING_REGRESSIONS.csv`, `CARAVAN_GLOBAL_SUMMARY.json`, `RESOPSUS_OBSERVED_DAM_METRICS.csv`, `RESOPSUS_PHASE_VALIDATION_GRID.csv`, `OBSERVED_RESERVOIRS_SUMMARY.json`, `MULTISCALE_BENCHMARK_SUMMARY.json`, `EXP1_SUMMARY.json`, `CLEAN_PEER_REVIEWED_BIB_HTTP200.json`, `VECTOR_AUDIT_REPORT.json`).
- `code/` — Reproducible scripts for observed reservoir analysis (`01_analyze_observed_reservoirs.py`), global catchment benchmarking (`01_run_global_caravan_benchmark.py`), vector figure generation (`01_generate_global_4fig_3variants.py`), and self-contained manuscript rebuilding (`build_nature_water_package.py`).
- `CITATION.cff`, `.zenodo.json`, `LICENSE`, `MANIFEST_SHA256.json` — Archival metadata, licensing, and cryptographic integrity manifest.

## Reproducing the Manuscript from This Archive
From the root of this release archive, rebuild all Markdown, Word (`.docx`), BibTeX, and empirical reconciliation audit checks directly from `data/` and `figures/`:

```bash
python code/build_nature_water_package.py --output-dir ./rebuilt_manuscript
```

A successful run verifies all 49 empirical cross-checks against the JSON/CSV benchmark tables, 42/42 citation and DOI parity, native editable Word OMML equations, and exact embedded figure byte integrity.

## Upstream Open Data Sources
Raw daily time series are not redistributed to keep the archive compact; they can be obtained directly from their canonical public deposits:
- Kratzert, Frederik, Nearing, Grey, Addor, Nans, Erickson, Tyler, Gauch, Martin, Gilon, Oren, Gudmundsson, Lukas, Hassidim, Avinatan, Klotz, Daniel, Nevo, Sella, Shalev, Guy, & Matias, Yossi (2022). *Caravan - A global community dataset for large-sample hydrology* (Version 1.0). Zenodo. https://doi.org/10.5281/zenodo.7540792 (2,478 admitted catchments across North America, South America, Europe, and Oceania).
- Steyaert, Jennie, Condon, Laura, Turner, Sean, & Voisin, Nathalie (2021). *ResOpsUS* (Version 2). Zenodo. https://doi.org/10.5281/zenodo.6612040 (205 admitted US dams, 7,246 complete dam-years).
- Li, Yao (2023). *Global Reservoir Storage (GRS) dataset*. Zenodo. https://doi.org/10.5281/zenodo.7855477 (7,115 qualifying global reservoirs, 1999–2018).
- Wang, Chenchen (2026). *Hydraulic Control Sections Govern Delivery Identifiability and Sensor Value in Regulated Watersheds* (Version 3.2). Zenodo Preprint. https://doi.org/10.5281/zenodo.24811803 (humid municipal accounting comparator).

## Funding Statement
This research received no specific grant from any funding agency in the public, commercial, or not-for-profit sectors.

## Licensing
- **Code (`code/`)**: MIT License.
- **Manuscript, figures, and derived data (`manuscript/`, `figures/`, `data/`, `PREPRINT_COMPLETE_WITH_SI.pdf`)**: Creative Commons Attribution 4.0 International (CC-BY-4.0).
