# BSD City RTO Feasibility: an Australia–Indonesia Talent Pipeline

Can Australian vocational qualifications be delivered in BSD City (Banten, Indonesia) through an Australian training provider (RTO), and lead Indonesian workers to sponsored jobs in Australia? This repository holds the analysis behind that question: Australian workforce demand and visa access, Indonesian worker supply, employer pathways and the RTO delivery model.

*University of Melbourne internship, 2026. Data is current as at November–December 2026.*

**Draft final report:** [report/Final_Report_DRAFT.md](report/Final_Report_DRAFT.md) brings the analysis together with an executive summary, risk register and recommendations. It is an unfinished draft: the risk ratings and recommendations are provisional and under review.

## Key results

- **Nine occupation groups pass every test** of job demand, a working visa route, published sponsorship evidence and a supply of experienced Indonesian workers, selected from 132 ANZSCO unit groups (drawn from 407 occupations at skill levels 2–5). In order: Chefs, Personal Care Workers, Motor Mechanics, Metal Fitters and Machinists, Aged and Disabled Carers, Cooks, Carpenters and Joiners, Welders and Fabricators, Painters. The top three places hold at every penetration weight we tested from 0% to 60%; places 4–8 are within 2.8 points of each other and should be read as a group ([methodology](docs/METHODOLOGY.md)).
- **High-demand jobs ruled out:**
  - Electricians and plumbers: state licensing and an onshore practical assessment.
  - Child carers: child safety.
  - Truck drivers and plant operators: the trust employers need before unsupervised work.
  - Ten trades with a visa route but no published sponsorship evidence.
  - Agriculture and meat processing: no employer-sponsored route for Indonesians, or shrinking jobs already supplied by the PALM scheme.
- **Delivery in BSD City is feasible through an existing RTO partner**, in about 6–12 months to a first cohort ([methodology](docs/METHODOLOGY.md)).
  - Inside BSD City's special economic zone (D-HUB), an Australian RTO can own its campus outright.
  - The recommended shortlist is CQUniversity, Holmesglen, UNE, Melbourne Polytechnic, CDU TAFE and TAFE Queensland.
- **A certificate alone is not enough for the trades.** The 482 visa also needs a year of paid work. Aged care is the exception: a Certificate III can lead directly to a visa under the aged care labour agreement.

## Repository layout

| Folder | Contents |
|---|---|
| `report/` | The draft final report (`Final_Report_DRAFT.md`, unfinished): built from `sections/` by `build.sh`; `FIGURES.md` maps every figure to its source data for the Kimi/Gamma handoff |
| `figures/` | Every chart, map and diagram, in one folder per report section: `1_opportunity/`, `2_occupation_access/`, `3_delivery_model/`, `4_worker_supply/`, `5_risks/` |
| `web-apps/` | Interactive map of Australian RTOs' offshore delivery sites |
| `data/` | `australia/`, `indonesia/`, `international/` (government statistics); `market/` (job listings, RTO evidence); `outputs/` (analysis results); `reference/` (extracted but unused) |
| `code/` | `pipeline/` (raw downloads → data → CSVs: `extract.py`, `analysis/`, `indonesia_workbook/`), `report/` (CSVs → figures and diagrams: `figures.py`, `pathways.py`, `src/`), `acquisition/`, `legacy/` |
| `docs/` | `DATA_MAP.md` (the data and code behind every figure and table), `METHODOLOGY.md` (scoring models, results, limitations), `SOURCES.md` (every raw download and reference) |

## Reproducing the results

Requires Python 3 with `pandas`, `numpy`, `scipy`, `matplotlib` and `openpyxl`; the unemployment map also needs `geopandas`. The tested versions are pinned in `requirements.txt` (`pip install -r requirements.txt`).

```bash
for s in code/pipeline/analysis/0*.py; do python3 "$s"; done   # rebuilds data/outputs/
python3 code/report/figures.py                                # rebuilds the charts and maps in figures/
python3 code/report/pathways.py                               # rebuilds the pathway diagrams
```

Raw downloads are not published. Their sources are listed in `docs/SOURCES.md`, and `code/pipeline/extract.py` rebuilds the Australian datasets from them (see `docs/DATA_MAP.md`, "Rebuilding").

## Before using the data

- **Every figure traces to a source.** Each data file names its source; tables entered by hand cite the publication in each row; the course-duration and skills-assessment tables have per-row sources in their `_sourced` companions. The Japan SSW, PALM, BP0019 and Indonesian files 04 and 13 were checked against the originals on 8 December 2026 (see `docs/DATA_MAP.md`).
- **Labour agreements** were checked against the official Home Affairs list (current at 30 September 2026) on 8 December 2026; the list is saved in `data/australia/home-affairs/`. Agreements change, so recheck before contacting an employer.
- **Different time frames:** vacancies are 3-month averages to October 2026, Australian employment is a 4-quarter average to February 2026, state shortage ratings are from 2025, and Indonesian labour data runs to February 2026.
- **Indonesian occupation detail is coarse.** Public BPS tables have 1-digit occupation groups only, so trade-level worker counts would need Sakernas microdata.
- More caveats for each data folder are in `docs/DATA_MAP.md`.

This is research material, not migration or legal advice.
