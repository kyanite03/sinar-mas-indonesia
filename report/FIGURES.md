# Figure manifest — Kimi/Gamma handoff kit

One row per figure embedded in `Final_Report_DRAFT.md`, in report order. **Purpose:** when the report is ported to Kimi Slides or Gamma, every figure is rebuilt as a **native chart or diagram from its source data** — the PNGs are visual reference only, never embedded in the final deliverable.

Paths below are relative to the repository root. The authoritative figure→data→code tracing is [`docs/DATA_MAP.md`](../docs/DATA_MAP.md).

## Standard handoff prompt (paste this into Kimi/Gamma with the report and CSVs)

> Rebuild every figure as a native, editable chart or diagram using only the data files listed in `report/FIGURES.md`. Do not embed the PNGs. Do not estimate, round, summarise or re-state any number that is not in the provided data. Use consistent units, colour scheme and chart styling across the whole document. After generation, check every chart against its source CSV.

## Figures

| # | Edit file | Caption | PNG (reference) | Source data | Rebuild as |
|---|---|---|---|---|---|
| 1.1 | `report/sections/03-mapping-1-1-corridor-and-competition.md` | Temporary visa grants to Indonesians by category, 2021–22 to 2024–25 | `figures/1_opportunity/00a_visa_grants.png` | `data/australia/home-affairs/country_profile_indonesia.csv` (table 2) | Grouped bar or multi-line chart |
| 1.2 | 03 | Top 10 occupations, temporary skilled visas to Indonesians, 2024–25 | `figures/1_opportunity/00b_top_occupations.png` | `data/australia/home-affairs/country_profile_indonesia.csv` (table 3) | Horizontal bar; highlight the final nine |
| 1.3 | 03 | Temporary skilled (primary) grants by state, 2024–25 | `figures/1_opportunity/00c_state_shares.png` | `data/australia/home-affairs/country_profile_indonesia.csv` (table 4) | Horizontal bar (or donut) |
| 1.4 | 03 | Indonesian temporary visa holders by visa, 30 Sep 2026 | `figures/1_opportunity/01_temp_visas.png` | `data/australia/home-affairs/bp0019_indonesia_and_peers.csv` | Bar |
| 1.5 | 03 | Penetration index by occupation, vs the Philippines | `figures/1_opportunity/02_penetration_index.png` | `data/outputs/ranking/indonesian_penetration_index_9occ.csv` | Grouped/dumbbell bar; Kimi: scatter |
| 1.6 | `report/sections/04-mapping-1-2-access-occupations.md` | From 407 occupations to the 18 realistic and 9 priority groups | `figures/2_occupation_access/03_funnel.png` | `data/outputs/screen/academy_occupation_scores.csv`; `data/outputs/ranking/step1_…`, `step3_5_…` | Funnel (Kimi); Gamma: bar of stage counts |
| 1.7 | 04 | Effect of the Indonesian penetration re-rank | `figures/2_occupation_access/04_rerank.png` | `data/outputs/ranking/occupation_rerank_penetration.csv` | Slope/scatter (Kimi); Gamma: paired bar |
| 1.8 | `report/sections/05-mapping-1-3-delivery-model.md` | Route B (experienced workers) suitability by occupation | `figures/3_delivery_model/05_streamB.png` | `data/outputs/rto/stream_b_suitability.csv` | Horizontal bar |
| 1.9 | 05 | Route C (trainees) time to visa-ready | `figures/3_delivery_model/06_streamC.png` | `data/outputs/rto/stream_c_time_to_visa.csv` | Horizontal bar (weeks) |
| 1.10 | 05 | RTO partner ranking | `figures/3_delivery_model/07_rto_ranking.png` | `data/outputs/rto/rto_partner_ranking.csv` | Horizontal bar |
| 1.11 | 05 | Offshore footprint of Australian RTOs | `figures/3_delivery_model/08_rto_map.png` | `data/market/rto_offshore_sites.csv` | **Map fallback:** styled diagram or table; keep image only if a map is required |
| 1.12 | 05 | RTO sites near BSD City | `figures/3_delivery_model/09_rto_jakarta.png` | `data/market/rto_offshore_sites.csv` | **Map fallback:** styled diagram or table |
| 1.13 | 05 | Care pathway | `figures/3_delivery_model/10_pathway_care.png` | Pathway rules and employer evidence in `docs/SOURCES.md` (built by `code/report/pathways.py`) | Native diagram / SmartArt |
| 1.14 | 05 | Metal trades pathway | `figures/3_delivery_model/11_pathway_metal_trades.png` | as 1.13 | Native diagram / SmartArt |
| 1.15 | 05 | Construction trades pathway | `figures/3_delivery_model/12_pathway_construction.png` | as 1.13 | Native diagram / SmartArt |
| 1.16 | 05 | Hospitality pathway | `figures/3_delivery_model/13_pathway_chef.png` | as 1.13 | Native diagram / SmartArt |
| 1.17 | 05 | Motor mechanics pathway | `figures/3_delivery_model/21_pathway_motor_mechanics.png` | as 1.13 | Native diagram / SmartArt |
| 1.18 | 05 | Case study: ARRCS | `figures/3_delivery_model/14_pathway_case_arrcs.png` | as 1.13 | Native diagram / SmartArt |
| 1.19 | 05 | Case study: Programmed | `figures/3_delivery_model/15_pathway_case_programmed.png` | as 1.13 | Native diagram / SmartArt |
| 1.20 | `report/sections/06-mapping-1-4-worker-supply.md` | Unemployment by province, Feb 2026 | `figures/4_worker_supply/16_unemployment_map.png` | `data/indonesia/04_activity_by_province_2008-2026.csv` (+ `data/indonesia/indonesia-prov.geojson`) | **Map fallback:** province ranking bar chart; keep the choropleth only if a map is required |
| 1.21 | 06 | Indonesian SSW workers in Japan by field, Jun 2026 | `figures/4_worker_supply/18_ssw_supply.png` | `data/international/japan_ssw_indonesians_jun2025.csv` | Horizontal bar |
| 1.22 | 06 | Migrant worker placements by occupation, 2024 | `figures/4_worker_supply/19_pmi_occupations.png` | `data/indonesia/placements_by_occupation_2024.csv` | Horizontal bar; highlight care occupations |
| 1.23 | 06 | Migrant worker placements by destination, 2024 | `figures/4_worker_supply/20_pmi_destinations.png` | `data/indonesia/13_migrant_worker_placements_2024.csv` | Bar. **Watch:** file 13 counts each destination three times (formal/informal/total); `code/report/figures.py` halves the sum — replicate that |
| 2.1 | `report/sections/09-risks.md` | Risk matrix: likelihood × impact of the 20 key WS2 risks | `figures/5_risks/22_risk_matrix.png` | `data/outputs/risk/risk_register.csv` | Scatter/bubble (Kimi); Gamma: styled table fallback |
| A.1 | `report/sections/11-appendices.md` | Occupations removed by each rule | `figures/2_occupation_access/A1_unrealistic_rules.png` | `data/outputs/ranking/step3_5_visa_x_demand_categorised.csv` | Horizontal bar by rule |

## QA checklist (per figure, after generation)

- [ ] Every number in the chart exists in the source CSV (no invented or re-stated values).
- [ ] Chart type matches this manifest; units, labels and sorting match the CSV.
- [ ] Highlights survive: the final nine (1.2), care occupations (1.22), critical risks (2.1).
- [ ] The two map fallbacks (1.11, 1.12, 1.20) use a native chart/diagram unless a map is explicitly required — then the PNG is the only allowed image.
- [ ] Figure 17 (senior-secondary graduate unemployment) is intentionally withheld — do not generate it.

## Notes

- The risk register (`data/outputs/risk/risk_register.csv`) is a **draft**: likelihood and impact ratings are provisional and under review. Flag this in the deck if ratings change between now and the handoff.
- Pathway figures 1.13–1.19 are diagrams of rules and evidence, not data charts. Feed Kimi/Gamma the step text from the corresponding `report/sections/05-…` paragraphs plus the citations in `docs/SOURCES.md`, and have it draw the steps as editable shapes.
