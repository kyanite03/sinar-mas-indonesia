# BSD City Talent Hub Feasibility: an Australia–Indonesia Talent Pipeline

Can Australian vocational qualifications be delivered in BSD City (Banten, Indonesia) through an Australian training provider (RTO), and lead Indonesian workers to sponsored jobs in Australia? This repository holds the analysis behind that question: Australian workforce demand and visa access, Indonesian worker supply, employer pathways, the RTO delivery model, risks and go-to-market economics.

*Data is current as at November–December 2026.*

**Feasibility report:** [report/Final_Report_DRAFT.md](report/Final_Report_DRAFT.md) brings the analysis together across Workstream 1 (Australian labour demand), Workstream 2 (Indonesian corridor, access, delivery, supply and employer mapping), risks and go-to-market recommendations. Every figure is rebuilt from this repository's code and data (see [docs/DATA_MAP.md](docs/DATA_MAP.md)).

## Key results

- **Ten priority occupations across Care, Kitchen and Trades:** Nine occupation groups pass every threshold of job demand, a working visa route, published sponsorship evidence and Indonesian worker supply (selected from 132 ANZSCO unit groups drawn from 407 occupations at skill levels 2–5), with **Bakers and Pastrycooks** added as #10 from 2028 on regional DAMA evidence:
  - *Care:* Personal Care Workers, Aged and Disabled Carers
  - *Kitchen:* Chefs, Cooks, Bakers and Pastrycooks (#10)
  - *Trades:* Motor Mechanics, Metal Fitters and Machinists, Welders and Fabricators, Carpenters and Joiners, Painters
- **Employer pipeline:** **54 mapped sponsors** across Care, Kitchen and Trades, narrowed to **15 shortlisted high-potential employers** (5 per stream) for staged Wave 1–3 outreach.
- **Employer economics & payback:** All-in landed cost runs **A\$19.8k–49.2k per worker** (before any hub fee). Base-case employer payback is **~13–15 months gross** (before refusals) and **~16–19 months per retained worker**, within the 48-month Subclass 482 / 24-month Subclass 186 TRT window. Zero recruitment cost recovery from workers.
- **Indicative 2029 scale:** From a Care-led 2027 pilot cohort of **~50 trainees**, indicative 2029 annual placements reach **80 (Low) / 155 (Base) / 304 (Upside)**, subject to three staged checks (employer commitment, delivery partners, pilot funding confirmation).
- **Delivery in BSD City is feasible through an existing RTO partner** inside BSD City's D-HUB Special Economic Zone, where an Australian RTO can lease and fit out its own campus (following the Fuji Academy precedent).
- **A certificate alone is not enough for Kitchen and Trades.** The Subclass 482 visa also requires at least 12 months of formal paid work experience; Care is the exception under the Aged Care Industry Labour Agreement (ACILA).

## Repository layout

| Folder | Contents |
|---|---|
| `report/` | The feasibility report (`Final_Report_DRAFT.md`): built from `sections/` by `build.sh` |
| `figures/` | Every chart, map and diagram: `ws1/`, `ws2/report/`, `fig_new_*.png` (executive v4 charts), `3_delivery_model/`, `4_worker_supply/` |
| `scripts/` | Executive v4 figure generators (`fig_new_access_scorecard.py`, `fig_new_competitor_quadrant.py`, `fig_new_corridor_waterfall.py`, `fig_new_cost_payback.py`, `fig_new_overseas_corridors.py`, `fig_new_roadmap_gantt.py`) |
| `web-apps/` | Interactive map of Australian RTOs' offshore delivery sites |
| `data/` | `australia/`, `indonesia/`, `international/` (government statistics); `market/` (job listings, RTO evidence); `outputs/` (analysis results); `reference/` (extracted but unused) |
| `code/` | `pipeline/` (raw downloads → data → CSVs: `extract.py`, `analysis/`, `indonesia_workbook/`), `report/` (CSVs → figures and diagrams: `figures.py`, `pathways.py`, `src/`), `acquisition/`, `legacy/` |
| `docs/` | `DATA_MAP.md` (the data and code behind every figure and table), `METHODOLOGY.md` (scoring models, results, limitations), `SOURCES.md` (every raw download and reference) |

## Reproducing the results

Requires Python 3 with `pandas`, `numpy`, `scipy`, `matplotlib` and `openpyxl`; the unemployment map also needs `geopandas`. The tested versions are pinned in `requirements.txt` (`pip install -r requirements.txt`).

```bash
for s in code/pipeline/analysis/0*.py; do python3 "$s"; done   # rebuilds data/outputs/
python3 code/report/figures.py                                # rebuilds charts and maps in figures/
python3 code/report/pathways.py                               # rebuilds pathway diagrams
python3 code/report/src/gen_ws1_charts.py                     # rebuilds WS1 charts in figures/ws1/
python3 code/report/src/gen_charts.py                         # rebuilds WS2 report/deck charts
for s in scripts/fig_new_*.py; do python3 "$s"; done          # rebuilds v4 executive figures in figures/
cd report && bash build.sh                                    # rebuilds report/Final_Report_DRAFT.md
```

Raw downloads are not published. Their sources are listed in `docs/SOURCES.md`, and `code/pipeline/extract.py` rebuilds the Australian datasets from them (see `docs/DATA_MAP.md`, "Rebuilding").

## Before using the data

- **Every figure traces to a source.** Each data file names its source; tables entered by hand cite the publication in each row; the course-duration and skills-assessment tables have per-row sources in their `_sourced` companions.
- **Labour agreements** were checked against the official Home Affairs list (current at 30 September 2026) on 8 December 2026; the list is saved in `data/australia/home-affairs/`. Agreements change, so recheck before contacting an employer.
- **Different time frames:** vacancies are 3-month averages to October 2026, Australian employment is a 4-quarter average to February 2026, state shortage ratings are from 2025, and Indonesian labour data runs to February 2026 (with Jawa Barat SMA/SMK unemployment updated to August 2026).
- **Indonesian occupation detail is coarse.** Public BPS tables have 1-digit occupation groups only, so trade-level worker counts are not available from public tables.
- More caveats for each data folder are in `docs/DATA_MAP.md`.

This is research material, not migration or legal advice.
