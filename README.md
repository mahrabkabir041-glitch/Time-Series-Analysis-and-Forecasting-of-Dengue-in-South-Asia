# Time-series analysis and forecasting of dengue in South Asia (Bangladesh, India, Nepal, Sri Lanka)

Code, data and outputs for:

> Kabir M, Akter T. Univariate time-series models forecast the timing but not the size of dengue epidemics: a four-country comparison in South Asia with a prospective check in Bangladesh. [Manuscript submitted to PLOS Neglected Tropical Diseases.]

Authors: Mahrab Kabir (ORCID 0009-0000-6518-6967) and Tahmina Akter, Institute of Applied Statistics and Data Science, University of Dhaka, Bangladesh. Contact: mkabir29@isrt.ac.bd

GitHub mirror: https://github.com/mahrabkabir041-glitch/Time-Series-Analysis-and-Forecasting-of-Dengue-in-South-Asia

## Contents

| Path | What it is |
|---|---|
| `dengue_south_asia_final_analysis.ipynb` | Executed Jupyter notebook. It reproduces every number, table and figure from the raw files below. |
| `filtered_data_SEARO_*.csv` (4 files) | OpenDengue national dengue case counts for the WHO South-East Asia Region, downloaded on 17 October 2026. |
| `API_SP.POP.TOTL_DS2_en_csv_v2_5254.csv` | World Bank World Development Indicators, total population (SP.POP.TOTL); file last updated 8 October 2026. |
| `official_data_2025_2026/` | Official monthly Bangladesh dengue data for March 2025 – October 2026 (DGHS press releases and WHO SEARO bulletins), used for the prospective check and the updated forecast. Every value has its source, URL, access date and reliability status; see the README in the folder. |
| `climate_data/` | Monthly rainfall, temperature and humidity at 17 sites, 2010 – October 2026, from NASA POWER (MERRA-2), with the raw daily API responses; see the README in the folder. |
| `outputs/tables/` | Result tables T01–T44 (CSV) written by the notebook. |
| `outputs/figures/` | Figures (PNG) written by the notebook. |
| `outputs/key_results.json` | Key numbers used in the manuscript. |
| `manuscript_build_scripts/` | Scripts that generate the manuscripts from the output tables (Python + Node.js `docx`). They are included for transparency; their file paths must be adapted before use. |
| `dengue_notebook_readable.html` | The executed notebook as a web page with the code hidden: text, tables and figures only. |
| `requirements.txt` | Python package versions used (Python 3.13). |

## How to reproduce

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute dengue_south_asia_final_analysis.ipynb --output rerun.ipynb
```

Run the command (or open the notebook in Jupyter) from this folder, and keep the folder layout as it is: the notebook, the four `filtered_data_SEARO_*.csv` files and the World Bank file side by side, with the `official_data_2025_2026/` and `climate_data/` folders next to them. The notebook also looks in `./data`, the parent folder and a `dengue-south-asia-timeseries/` subfolder; if a file is still missing it stops with a message naming the file and the folders it searched. It writes `outputs/`. It takes about 4 minutes, and all random seeds are fixed (42), so the tables are reproduced exactly with the package versions listed.

## Notes on the data

- **Months not yet from official documents.** Bangladesh cases for April–June and November 2025 are, for now, DGHS figures quoted by national news media, because the DGHS archive server was offline when the data were compiled (10 December 2026). They are flagged `secondary_news_citing_DGHS` and are left out of the model fit.
- **Climate source.** ERA5 was not reachable on the download date, so NASA POWER was used. The notebook accepts any file with the same layout.
- **Sources and licences of third-party data.** OpenDengue and World Bank WDI data are redistributed with attribution:
  - Clarke J, et al. OpenDengue (figshare), doi:10.6084/m9.figshare.24259573.
  - World Bank, https://data.worldbank.org/indicator/SP.POP.TOTL.
  - The NASA POWER data are courtesy of the NASA Langley Research Center POWER Project.
  - Copies of the DGHS and WHO source PDFs are not included; their URLs are in `official_data_2025_2026/README.md`.

## Use of AI tools

AI tools (Claude, Anthropic) assisted with writing the analysis code and drafting the documentation. The authors checked the code and all outputs.

## Version 2 (10 December 2026)
Second revision after the supervisor's review: model selection using the training data only (Section 8.5), probabilistic and peak-timing scores (Section 10.9), sensitivity to the news-sourced months (Section 10.10), comparison of OpenDengue with published DGHS totals (Section 3.3), more readable notebook and figures. Tables T01–T40 of version 1 are unchanged; T01b–c, T24d–f and T41–T43 are new.

## Version 3 (10 December 2026)
Third revision after a peer review of version 2: model selection repeated with each country weighted equally, one resolution per country, without Nepal and with other residual thresholds (Section 8.6, T24g); Diebold–Mariano p-values adjusted for multiple testing by Holm and Benjamini–Hochberg (Section 8.7, T20b); month-by-month source reconciliation of the prospective data and the 2025 total from three sources (Section 10.11, T44, T44b). Peak-timing claims, interval wording and the conclusions were narrowed. All tables of version 2 are unchanged.
