# Data map: figures and reports → data → code

*Updated 15 December 2026. Paths are relative to the repository root.*

Every chart, map and results table in this repository can be traced to a CSV in `data/` and the script that made it. This page lists them, then describes each data folder.

## Layout

```
code/
  pipeline/
    extract.py            raw downloads -> data/australia, data/market, data/reference
    analysis/01-07_*.py   the analysis pipeline, run in number order -> data/outputs
    indonesia_workbook/   rebuilds the Indonesian labour data workbook
  report/
    figures.py            legacy chart and map runner -> figures/
    pathways.py           pathway diagrams 10-15, 21 -> figures/3_delivery_model/
    src/gen_ws1_charts.py WS1 report figures -> figures/ws1/
    src/gen_charts.py     WS2 report & deck figures -> figures/ws2/report/
scripts/
  fig_new_*.py            v4 executive figures -> figures/fig_new_*.png
  acquisition/            raw-download helpers (BPS API checks, BP0014 and external-source extracts)
  legacy/                 superseded scripts
data/
  australia/              Australian government statistics, by agency (abs, dewr, home-affairs, jsa, requirements)
  indonesia/              Indonesian labour-market files 00-13 and the province boundary file
  international/          Japan SSW and PALM tables
  market/                 job-ad listings, employers seen in listings, RTO evidence, course durations
  outputs/                analysis results, by module (screen, dama, ranking, employers, rto, requirements, risk)
  reference/              extracted but not used by any script, figure or report (kept for reuse)
  _manifest.csv           every extracted file: rows, source, raw file, notes
  _coverage.csv           every raw download: the files made from it, or why none were
figures/                  one folder per report section; file names start with the figure number
report/                   Final_Report_DRAFT.md (draft final report, unfinished; built from sections/ by build.sh)
web-apps/                 interactive RTO footprint map
```

## Figures

Charts are built by `code/report/figures.py`, pathway diagrams 10–15 and 21 by `code/report/pathways.py`; 08–09 are exports of the web app. Every figure is embedded in the report or `docs/METHODOLOGY.md`.

| Figure | File | Data | Built by the analysis step |
|---|---|---|---|
| 00a Temporary visa grants to Indonesians by category, 2021–22 to 2024–25 | `figures/1_opportunity/00a_visa_grants.png` | `data/australia/home-affairs/country_profile_indonesia.csv` (table 2) | – |
| 00b Top 10 occupations, temporary skilled visas to Indonesians, 2024–25 | `figures/1_opportunity/00b_top_occupations.png` | `data/australia/home-affairs/country_profile_indonesia.csv` (table 3) | – |
| 00c Temporary skilled (primary) grants to Indonesians by state, 2024–25 | `figures/1_opportunity/00c_state_shares.png` | `data/australia/home-affairs/country_profile_indonesia.csv` (table 4) | – |
| 01 Indonesian temporary visa holders by visa | `figures/1_opportunity/01_temp_visas.png` | `data/australia/home-affairs/bp0019_indonesia_and_peers.csv` (30 Sep 2026) | – |
| 02 Indonesian penetration index, vs the Philippines | `figures/1_opportunity/02_penetration_index.png` | `data/outputs/ranking/indonesian_penetration_index_9occ.csv` | 05 |
| 03 From 407 occupations to the final nine | `figures/2_occupation_access/03_funnel.png` | `data/outputs/screen/academy_occupation_scores.csv`; `data/outputs/ranking/step1_…`, `step3_5_…` | 01, 05 |
| 04 Effect of the penetration re-rank | `figures/2_occupation_access/04_rerank.png` | `data/outputs/ranking/occupation_rerank_penetration.csv` | 05 |
| A1 Occupations removed by each rule | `figures/2_occupation_access/A1_unrealistic_rules.png` | `data/outputs/ranking/step3_5_visa_x_demand_categorised.csv` | 05 |
| 05 Route B suitability | `figures/3_delivery_model/05_streamB.png` | `data/outputs/rto/stream_b_suitability.csv` | 06 |
| 06 Route C time to visa-ready | `figures/3_delivery_model/06_streamC.png` | `data/outputs/rto/stream_c_time_to_visa.csv` | 06 |
| 07 RTO partner ranking | `figures/3_delivery_model/07_rto_ranking.png` | `data/outputs/rto/rto_partner_ranking.csv` | 06 |
| 08 Offshore footprint of Australian RTOs | `figures/3_delivery_model/08_rto_map.png` | `data/market/rto_offshore_sites.csv` | exported from `web-apps/RTO_offshore_footprint.html` |
| 09 RTO sites near BSD City | `figures/3_delivery_model/09_rto_jakarta.png` | `data/market/rto_offshore_sites.csv` | exported from the web app |
| 10–15, 21 Pathway diagrams (care, metal trades, construction, hospitality, motor mechanics; ARRCS and Programmed case studies) | `figures/3_delivery_model/10_…` to `15_…`, `21_pathway_motor_mechanics` (PNG and SVG) | Visa, assessment and English rules and employer evidence cited in `docs/SOURCES.md` | `code/report/pathways.py` |
| 16 Unemployment by province, Feb 2026 | `figures/4_worker_supply/16_unemployment_map.png` / `.svg` | `data/indonesia/04_activity_by_province_2008-2026.csv`; `data/indonesia/indonesia-prov.geojson` | – (needs geopandas) |
| 18 Indonesian SSW workers in Japan by field | `figures/4_worker_supply/18_ssw_supply.png` | `data/international/japan_ssw_indonesians_jun2025.csv` | – |
| 19 Migrant worker placements by occupation, 2024 | `figures/4_worker_supply/19_pmi_occupations.png` | `data/indonesia/placements_by_occupation_2024.csv` | – |
| 20 Migrant worker placements by destination, 2024 | `figures/4_worker_supply/20_pmi_destinations.png` | `data/indonesia/13_migrant_worker_placements_2024.csv` | – |
| 22 Risk matrix (draft ratings) | `figures/5_risks/22_risk_matrix.png` | `data/outputs/risk/risk_register.csv` | 07 |

Chart 17 (senior-secondary graduate unemployment by province) is withheld until the original BPS table is available.

## Reports

| Report section | Data | Code |
|---|---|---|
| **METHODOLOGY.md Part 1**, occupation ranking (steps 1–5) | `data/outputs/ranking/step1_demand_all_unit_groups.csv`, `step2_visa_pathway_unit_groups.csv`, `step3_5_visa_x_demand_categorised.csv` | `code/pipeline/analysis/05_jobs_visa_funnel.py` |
| step 6, Indonesian supply check | `data/international/japan_ssw_indonesians_jun2025.csv`; `data/indonesia/` files 01, 08, 12 | – |
| Rule U6 (employer trust) | `data/outputs/ranking/apprentice_trust_analysis.csv` | `code/pipeline/analysis/03_apprentice_trust.py` |
| §3.4, agriculture and meat (PALM) | `data/international/palm_workers_by_sector_mar2026.csv` | – |
| §3.5, temporary visa holders | `data/australia/home-affairs/bp0019_indonesia_and_peers.csv` | `code/pipeline/extract.py --bp0019` (checked 8 Dec 2026: all 17,792 rows match the 31 October 2026 release on data.gov.au) |
| §3.5, penetration index | `data/outputs/ranking/indonesian_penetration_index_9occ.csv`, from `data/australia/abs/census2021_occupation_by_birthplace.csv` | `code/pipeline/analysis/05_jobs_visa_funnel.py` (step 6b: country-born share of the occupation ÷ country-born share of all employed) |
| §3.6, final re-rank (step 7) | `data/outputs/ranking/occupation_rerank_penetration.csv`, from `data/australia/home-affairs/bp0014_482_grants_by_unit_group.csv` (Indonesian share of FY2025–26 primary 482 grants) | `code/pipeline/analysis/05_jobs_visa_funnel.py` (step 7: index against the 1.79% national Indonesian share, percentiled over the 118 unit groups with ≥100 FY grants; 0.8/0.2 z-standardised blend) |
| §4.1, v1 ranks | `data/outputs/screen/v1_pillar_rankings.csv` (`rank_combined`) | `code/pipeline/analysis/01_occupation_screen.py` |
| Rule U2 (DAMA-only routes) and the DAMA pathway gate | `data/outputs/dama/high_potential_dama_occupations.csv`, `occupation_dama_penetration.csv` | `code/pipeline/analysis/02_dama.py` |
| **METHODOLOGY.md Part 2**, RTO ranking (§4, Appendix A) | `data/market/rto_provider_evidence.csv` → `data/outputs/rto/rto_partner_ranking.csv` | `code/pipeline/analysis/06_rto_and_streams.py` (asserts every published score) |
| Route B and C (skilled stream) | `data/outputs/rto/stream_b_suitability.csv`, `stream_c_time_to_visa.csv`, from `data/market/stream_c_course_duration.csv` | `code/pipeline/analysis/06_rto_and_streams.py` |
| **Final_Report_DRAFT** §1.5 and Appendix E.1–E.2, employers by school stream (unskilled: care; skilled: chefs, cooks and trades) | `data/outputs/employers/employers_by_school_stream.csv`, `school_stream_coverage.csv` | `code/pipeline/analysis/04_employers.py` (Part 3) |
| Offshore footprint map | `data/market/rto_offshore_sites.csv` | the HTML file itself |
| **docs/METHODOLOGY.md** Parts 1–3 (occupation ranking, RTO model, overseas worker pool) | figure and table data traced in the Figures table above; Part 3 data in `data/indonesia/` and `data/international/` | `code/pipeline/analysis/01`–`07`, `code/report/figures.py` |

Figures quoted from publications rather than computed (visa rules and fees, course rules, wages, employer evidence) are cited in each report's reference list or in `docs/SOURCES.md`. They are not stored as data.

## Data folders

### `data/australia/` and `data/market/`
Built from the raw downloads by `code/pipeline/extract.py`, except `bp0019_…` (optional `--bp0019` step), `census2021_…` (ABS TableBuilder export), `australia/requirements/` (compiled by hand from visa and assessing-authority pages; `english_requirements.csv` cites a source in each row, while the skills-assessment tables do not yet and are being traced) and the three RTO and course tables in `market/` (transcribed from the sources named in each row). `_manifest.csv` lists every extracted file with its raw source and notes.

`market/job_listings.csv` stacks 1,488 Workforce Australia and 819 SEEK listings (the `source` column says which). Ad text was dropped because it held recruiters' names, emails, phone numbers and addresses; each SEEK row keeps the link to its ad.

**Before joining these tables:**
- **ANZSCO versions:** the vacancy index, projections and shortage lists use ANZSCO 2022 codes. ABS EQ08 and the JSA occupation profile data use ANZSCO 2013.
- **Time frames:** vacancies are 3-month averages to October 2026, employment is a 4-quarter average to February 2026, and state shortage ratings are from 2025.
- **Keyword data is rough:** the sponsorship and agency flags in the listings come from keyword matching. Use the vacancy index (`australia/jsa/ivi_occupation_state_latest.csv`) for vacancy counts.
- **Labour agreements** were first collected from a third-party copy of the Home Affairs register (oneuedu.com). On 8 December 2026 every employer was checked against the official Home Affairs list, current at 30 September 2026 (saved as `australia/home-affairs/labour_agreements_current_2026-09-30.json`). All are on it, but some agreement types and dates differ from the copy: Fulton Hogan, ACCIONA, and Accor and Hungry Jack's, which each hold several DAMAs. The official list prevails.
- **Census 2021 counts** under about 100 are indicative, because the ABS randomly adjusts small cells.

### `data/indonesia/`
Files 00–13 are cleaned from BPS, Kemnaker, Kementerian PU and BP2MI downloads pulled 2 December 2026 (sources in `docs/SOURCES.md`). The cleaning was done in a workbook, not by a script. Every file is long (tidy) format: one row per value.

| File | Contents |
|---|---|
| 00_province_lookup | BPS province code, standard name, island group |
| 01_activity_by_age_group_2008-2025 | Population 15+ by age group × activity, Feb/Aug |
| 02_unemployed_by_age_group_work_history_2021-2025 | Unemployed by age group: never worked vs previously worked |
| 03_activity_by_education_2008-2025 | Population 15+ by education × activity |
| 04_activity_by_province_2008-2026 | Population 15+ by province × activity |
| 05_rates_by_age_group | Unemployment rate 2018–2025; underemployment and informality 2025 |
| 06_rates_by_education | Unemployment, underemployment, informality 2025; youth NEET by education 2020–2025 |
| 07_rates_by_province | Unemployment rate Feb/Aug 2018–2026; youth NEET 2018–2025; formal employment share 2025 |
| 08_employed_by_occupation_x_education_2026-02 | Employed by occupation group (1-digit) × education |
| 09_employed_by_sector_x_education_2025 | Employed by 17 sectors × education |
| 10_employed_by_status_x_education_2025 | Employed by employment status × education |
| 11_certified_workers_by_province_2026 | BNSP-certified workers by province and sex, Q1–Q3 2026 (provisional) |
| 12_construction_workforce_by_province_2025 | Registered construction workers (TKK) and competency certificates (SKK) |
| 13_migrant_worker_placements_2024 | Migrant worker placements by scheme, destination and origin province; formal/informal × sex |

**Cleaning applied to 00–13:**
- Numbers were converted from Indonesian format (`1.234.567`, `23,34`).
- Periods are `YYYY-02` (February round), `YYYY-08` (August round), `YYYY` (annual) and `YYYY-Q1` (quarter).
- Labels were translated, and age groups and education levels standardised across sources.
- Province names were harmonised, and every row carries the BPS code from file 00.
- Totals were checked: employed + unemployed = labour force, and provinces and age groups sum to the national figure.

**Points to watch:**
- **Corrected BPS figures:** BPS's February 2026 unemployed counts for Kalimantan Utara (153,492) and Papua Selatan (116,682) are about 10× too high. File 04 uses labour force minus employed (15,349 and 11,668) and keeps the published value in its `note` column.
- **File 13 counts each destination three times** (formal, informal and total rows). `code/report/figures.py` halves the sum.
- **Coarse occupation detail:** no public table crosses age × education × activity or age × occupation, and file 08 has 1-digit occupation groups only. Trade-level counts need Sakernas microdata.
- **Breaks in the series:** BPS backcast 2011–2013 and 2018–2020 with revised weights, so long trends can show level shifts. The new Papua provinces appear only from 2023–2024.
- **Proxies:** files 11–12 count certified or registered workers, not total employment.
- **Checked against the raw downloads (8 Dec 2026):** the February 2026 unemployment rates computed from file 04 equal BPS's published rates for every province, and every destination count in file 13 equals the Kemnaker file.

### `data/international/`
Japan Specified Skilled Workers from Indonesia by field (June 2025) and PALM workers by sector (March 2026), transcribed from the sources named in each row. Both were checked against the source documents on 8 December 2026 and match: the Japan table against table 1 of the Immigration Services Agency release, PALM against page 4 of the March 2026 quarterly report.

### Sourced tables (accessed 8 December 2026)
Each row names its original source in its `source_title`, `publisher`, `url` and `table_or_page` columns. The `_sourced` tables add per-row sources to the hand-entered tables of the same name. The two errors they found have been corrected in the tables used by the analysis: Community Work Australia's processing time and the Route C course durations (see below).

| File | What it is | Source |
|---|---|---|
| `indonesia/placements_by_occupation_2024.csv` | Indonesian migrant worker placements by occupation, 2024 (26 published rows; total 297,434). Australia has no separate row in the destination table | Pusdatin KemenP2MI/BP2MI, *Laporan Publikasi Data PMI Januari s.d. Desember 2024* |
| `australia/requirements/skills_assessment_requirements_sourced.csv` | Assessing authority, program, minimum qualification and experience, fees and processing times for the skills-assessment occupations | TRA MSA and OSAP applicant guidelines (July 2026); Community Work Australia fees and processing times; ANMAC; ACECQA |
| `market/stream_c_course_duration_sourced.csv` | Course length and work placement for each Route C qualification, with the range across providers | TAFE SA international course pages, CRICOS provider listings, training.gov.au, IA-CEPA Katalis |
| `australia/abs/abs_census2021_income_work_data_summary.xlsx` | ABS published table of employed persons by 4-digit occupation and sex (Table 11). It confirms the occupation totals in `census2021_occupation_by_birthplace.csv` (official data, CC BY 4.0) | ABS, *Census of Population and Housing: Income and work data summary, 2021* (released 12 Oct 2022) |
| `australia/home-affairs/labour_agreements_current_2026-09-30.json` | The full dataset behind the official list of current labour agreements, saved unchanged (official data, CC BY 4.0) | Department of Home Affairs, *List of current labour agreements*, current at 30 Sep 2026 |

**Corrections made on 8 December 2026:**
- `skills_assessment_requirements.csv`: Community Work Australia processes the aged care labour agreement (ACILA) stream in about 4–6 weeks. The table previously gave 10–12 weeks, which is the general skilled stream.
- `stream_c_course_duration.csv`: Welders and Fabricators now use MEM31925, which superseded MEM31922 on 4 Sep 2025. MEM31922 listings give 94 weeks, not 92. Painters stay at 92 weeks, but that is two named providers' figure, not the median of listings (listings run 52–104 weeks). Figure 06 and `stream_c_time_to_visa.csv` were rebuilt; the years to visa-ready are unchanged.

### `data/outputs/`
Everything here is rebuilt by `code/pipeline/analysis/`, except `requirements/indonesia_skills_assessment_exemptions.csv`, which was compiled by hand from the Migration (IMMI 18/039) instrument (sources in each row).

| Folder | Files | Step |
|---|---|---|
| `screen/` | `academy_occupation_scores.csv` (407 occupations: 379 at skill levels 3–5 scored for v1, plus 28 at skill level 2 for the v2 funnel), `v1_pillar_rankings.csv` (v1, 379) | 01 |
| `dama/` | `dama_master.csv`, `occupation_dama_penetration.csv`, `dama_vacancy_analysis.csv`, `high_potential_dama_occupations.csv`, `dama_combined.csv` | 02 |
| `ranking/` | `apprentice_trust_analysis.csv` (step 03); `step1_…`, `step2_…`, `step3_5_…`, `indonesian_penetration_index_9occ.csv`, `occupation_rerank_penetration.csv` (step 05) | 03, 05 |
| `employers/` | `combined_employer_database.csv`, `high_potential_employer_shortlist.csv`, `screened_out_employers.csv`, `employer_absorption_analysis.csv`, `partnership_priority_rankings.csv`, `employer_occupation_demand.csv`, `academy_stream_crosswalk.csv`, `employers_by_school_stream.csv`, `school_stream_coverage.csv` | 04 |
| `rto/` | `rto_partner_ranking.csv`, `stream_b_suitability.csv`, `stream_c_time_to_visa.csv` | 06 |
| `risk/` | `risk_register.csv`: the draft risk register (hand-coded with its evidence; likelihood and impact are draft ratings) | 07 |

### `data/reference/`
Extracted alongside the data above but not used by any script, figure or report: other vacancy-index cuts and the monthly time series (`ivi_occupation_state_timeseries.csv` is 16 MB), industry and state projections, ABS employment by state and industry, the ANZSCO title index, the 2025 unit-group shortage ratings, the DEWR qualification list, 482 grants by citizenship, the OSL/OSD report tables and the keyword vacancy totals. `code/pipeline/extract.py` rebuilds them.

## Rebuilding

Needs Python 3 with `pandas`, `numpy`, `matplotlib` and `openpyxl`; the map also needs `geopandas`. Every script finds `data/` from its own location, so it can be run from any folder.

```bash
# analysis: run in order (each step reads the outputs of the earlier ones)
for s in code/pipeline/analysis/0*.py; do python3 "$s"; done
# figures and diagrams
python3 code/report/figures.py
python3 code/report/pathways.py
# datasets: needs the raw downloads in raw-data/ at the repository root, any layout (see docs/SOURCES.md)
python3 code/pipeline/extract.py --out /tmp/rebuild   # or no --out to overwrite data/ in place
```

`code/pipeline/extract.py` reproduces every file it builds without a PDF byte for byte from the raw downloads. Two sources are PDFs and need `pdftotext -layout` (poppler-utils); without it they are skipped. They are the 482 grant tables (`australia/home-affairs/visa_482_grants_by_occupation.csv`, `reference/visa_482_grants_by_citizenship.csv`) and the DEWR apprenticeship lists. The analysis pipeline reproduces the saved outputs exactly; `06_rto_and_streams.py` also checks every score published in the RTO report. The figure scripts reproduce every PNG and SVG byte for byte (SVGs are written without a timestamp and with fixed clip-path ids) with the versions in `requirements.txt`. Scripts create their output folders. The `data/outputs/employers/` CSVs are written with a UTF-8 byte-order mark so that Excel opens them correctly. All other CSVs are plain UTF-8.
