# BSD City Talent Hub Feasibility: an Australia–Indonesia Talent Pipeline

Can Australian vocational qualifications be delivered in BSD City (Banten, Indonesia) through an Australian training provider (RTO), and lead Indonesian workers to sponsored jobs in Australia? This repository holds the feasibility study, supporting analysis, clean datasets, and reproducible code behind that question: Australian workforce demand and visa access, Indonesian worker supply, employer pathways, the RTO delivery model, risks, and go-to-market economics.

*Data is current as at November–December 2026.*

- **Main report:** [Feasibility_Study.md](Feasibility_Study.md) — Executive Summary, Australian labour demand (§1), Indonesian corridor, occupation access, delivery model, worker supply and employer mapping (§2), risks (§3), go-to-market recommendations (§4), Glossary, and References.
- **Supporting analysis:** [Supporting_Analysis.md](Supporting_Analysis.md) — Appendices A–I plus the consolidated Data Pack tables and charts (employer database, Australian demand tables, Indonesian supply comparators, employer unit economics, and source register).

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

## How to use this repository

### Reading the study
1. Start with [Feasibility_Study.md](Feasibility_Study.md) for the executive summary, findings, and recommendations.
2. Open [Supporting_Analysis.md](Supporting_Analysis.md) for technical Appendices A–I and the full Data Pack tables and graphs.
3. Open [docs/RTO_offshore_footprint.html](docs/RTO_offshore_footprint.html) in a browser to explore the interactive map of Australian RTOs' offshore delivery sites.

### Reproducing the analysis
Requires Python 3 with `pandas`, `numpy`, `scipy`, `matplotlib`, and `openpyxl` (plus `geopandas` for the unemployment map). Tested versions are pinned in [requirements.txt](requirements.txt) (`pip install -r requirements.txt`).

```bash
# Stage 1 (optional): Re-assemble raw downloads and extract clean CSVs
# Raw downloads are not published in this repo; sources are listed in docs/SOURCES.md.
# Scripts in code/data_pipeline/acquisition/ fetch raw sources into raw-data/, and
# code/data_pipeline/extract.py rebuilds clean CSVs into data/.

# Stage 2: Rebuild analysis outputs and run invariant checks
for s in code/data_pipeline/analysis/0*.py; do python3 "$s"; done
python3 code/data_pipeline/tests/test_invariants.py

# Stage 3: Rebuild all charts, maps, and executive visuals in figures/
python3 code/figures/figures.py                                # maps in figures/maps/
python3 code/figures/src/gen_demand_charts.py                  # labour-demand charts in figures/demand/
python3 code/figures/src/gen_charts.py --variant report        # corridor charts in figures/corridor/
for s in code/figures/executive/fig_*.py; do python3 "$s"; done # executive figures in figures/executive/
```

## File and data map

```text
.
├── README.md                  # Overview, how-to-use guide, and file/data map
├── Feasibility_Study.md       # Main report (Exec Summary, §1–§4, Glossary, References)
├── Supporting_Analysis.md     # Appendices A–I + consolidated Data Pack tables & graphs
├── LICENSE                    # Repository license
├── .gitignore                 # Excludes raw-data/, .venv/, .env, and local artifacts
├── requirements.txt           # Pinned Python dependencies
├── code/
│   ├── data_pipeline/         # Raw acquisition, extraction, analysis scripts, and tests
│   └── figures/               # Chart, map, flowchart, and web-app generators
├── data/                      # Clean datasets and analysis outputs (no raw downloads)
├── figures/                   # 37 generated PNGs embedded in the study
└── docs/                      # Data map, methodology, sources, and interactive RTO map
```

| Location | Contents | Detailed guide |
|---|---|---|
| [Feasibility_Study.md](Feasibility_Study.md) | Main feasibility report | — |
| [Supporting_Analysis.md](Supporting_Analysis.md) | Appendices A–I and consolidated Data Pack tables & charts | — |
| `data/australia/` | Clean ABS, JSA, DEWR, Home Affairs, and occupation-requirement tables | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `data/indonesia/` | Clean BPS Sakernas, BP2MI, and provincial labour datasets + GeoJSON | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `data/international/` | Comparator corridor datasets (e.g. Japan SSW, Philippines) | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `data/market/` | Job listings, RTO offshore sites, Jakarta inset geometry, and DAMA/employer inputs | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `data/outputs/` | Pipeline outputs (`screen/`, `ranking/`, `dama/`, `employers/`, `rto/`, `risk/`) | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `code/data_pipeline/` | `acquisition/` (fetch raw sources), `extract.py` (raw → clean CSVs), `analysis/` (`01_`–`07_`), `indonesia_workbook/`, `tests/` | [docs/METHODOLOGY.md](docs/METHODOLOGY.md) |
| `code/figures/` | `executive/` (`fig_*.py`), `src/` (`chart_style.py`, `gen_demand_charts.py`, `gen_charts.py`, `gen_rto_*.py`, `gen_flowcharts.py`, `build_rto_webapp.py`), `figures.py`, `pathways.py` | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `figures/` | Generated PNGs: `executive/`, `demand/`, `corridor/`, `pathways/`, `maps/` | [docs/DATA_MAP.md](docs/DATA_MAP.md) |
| `docs/` | [DATA_MAP.md](docs/DATA_MAP.md), [METHODOLOGY.md](docs/METHODOLOGY.md), [SOURCES.md](docs/SOURCES.md), and [docs/RTO_offshore_footprint.html](docs/RTO_offshore_footprint.html) | [docs/SOURCES.md](docs/SOURCES.md) |

## Before using the data

- **Every figure traces to a source.** Each data file names its source; tables entered by hand cite the publication in each row; the course-duration and skills-assessment tables have per-row sources in their `_sourced` companions.
- **Labour agreements** were checked against the official Home Affairs list (current at 30 September 2026) on 8 December 2026; the list is saved in `data/australia/home-affairs/`. Agreements change, so recheck before contacting an employer.
- **Different time frames:** vacancies are 3-month averages to October 2026, Australian employment is a 4-quarter average to February 2026, state shortage ratings are from 2025, and Indonesian labour data runs to February 2026 (with Jawa Barat SMA/SMK unemployment updated to August 2026).
- **Indonesian occupation detail is coarse.** Public BPS tables have 1-digit occupation groups only, so trade-level worker counts are not available from public tables.
- More caveats for each data folder are in [docs/DATA_MAP.md](docs/DATA_MAP.md).

This is research material, not migration or legal advice.
