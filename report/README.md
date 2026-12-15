# Draft final report — working index

This folder holds the draft final report as **one generated file** plus the **section files it is built from**.

- **Read the report:** [Final_Report_DRAFT.md](Final_Report_DRAFT.md) — the single rendered document on GitHub.
- **Edit the report:** edit the section files in [`sections/`](sections/), then run [`build.sh`](build.sh).

## Section map

`Final_Report_DRAFT.md` is the concatenation of these files in this order:

| Order | File | Contents |
|---|---|---|
| 00 | [`sections/00-header.md`](sections/00-header.md) | Title, edition notice, Contents, Key visualisations, Key abbreviations |
| 01 | [`sections/01-executive-summary.md`](sections/01-executive-summary.md) | Executive summary |
| 03 | [`sections/03-workstream-1.md`](sections/03-workstream-1.md) | §1 Australian labour market and workforce demand |
| 04 | [`sections/04-workstream-2.md`](sections/04-workstream-2.md) | §2.1 The opportunity: the Indonesian corridor and competition |
| 05 | [`sections/05-2-2-access.md`](sections/05-2-2-access.md) | §2.2 Access: which occupations Indonesians can reach |
| 06 | [`sections/06-2-3-delivery-model.md`](sections/06-2-3-delivery-model.md) | §2.3 The delivery model: producing eligible, placeable workers |
| 07 | [`sections/07-2-4-worker-supply.md`](sections/07-2-4-worker-supply.md) | §2.4 Indonesian worker supply |
| 08 | [`sections/08-2-5-employer-mapping.md`](sections/08-2-5-employer-mapping.md) | §2.5 Employer mapping, database and shortlist |
| 09 | [`sections/09-risks.md`](sections/09-risks.md) | §3 Risks |
| 10 | [`sections/10-recommendations.md`](sections/10-recommendations.md) | §4 Go-to-market: recommendations, pilot, roadmap, economics and D-HUB fit |
| 11 | [`sections/11-appendices.md`](sections/11-appendices.md) | Appendices A–I |
| 11 | [`sections/11-glossary.md`](sections/11-glossary.md) | List of figures, Glossary |
| 12 | [`sections/12-references.md`](sections/12-references.md) | References |

## Conventions for editing

- Each section file holds exactly one top-level `##` section. `00-header.md` holds the `#` title and the Contents.
- Cross-section links and citations use the existing `#anchor` form (e.g. `(#ref-73)`). They resolve in the built `Final_Report_DRAFT.md`; a section file viewed standalone may not resolve them — check against the built file.
- Rename, add or remove a section? Update the Contents in `sections/00-header.md` and the table above.
- Figures carry no hand-edited numbers. Every figure's data lives in `data/` and is traced in [`../docs/DATA_MAP.md`](../docs/DATA_MAP.md). Rebuild figures via `code/report/figures.py` and `code/report/pathways.py`.
- After editing any section, run `./build.sh` and commit the section changes together with the regenerated `Final_Report_DRAFT.md`.

## Build

```bash
./build.sh   # concatenates sections/ in filename order -> Final_Report_DRAFT.md
```
