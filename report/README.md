# Draft final report — working index

This folder holds the draft final report as **one generated file** plus the **section files it is built from**.

- **Read the report:** [Final_Report_DRAFT.md](Final_Report_DRAFT.md) — the single rendered document on GitHub, and the file to upload to Kimi/Gamma.
- **Edit the report:** edit the section files in [`sections/`](sections/), then run [`build.sh`](build.sh).
- **Figures for the Kimi/Gamma handoff:** see [FIGURES.md](FIGURES.md) — every figure, its source CSV, and the native chart type to rebuild it with.

## Section map

`Final_Report_DRAFT.md` is the concatenation of these files in this order:

| Order | File | Contents |
|---|---|---|
| 00 | [`sections/00-header.md`](sections/00-header.md) | Title, draft notice, Contents |
| 01 | [`sections/01-executive-summary.md`](sections/01-executive-summary.md) | Executive summary |
| 02 | [`sections/02-glossary.md`](sections/02-glossary.md) | Glossary |
| 03 | [`sections/03-mapping-1-1-corridor-and-competition.md`](sections/03-mapping-1-1-corridor-and-competition.md) | §1.1 The opportunity: the Indonesian corridor and competition |
| 04 | [`sections/04-mapping-1-2-access-occupations.md`](sections/04-mapping-1-2-access-occupations.md) | §1.2 Access: which occupations Indonesians can reach |
| 05 | [`sections/05-mapping-1-3-delivery-model.md`](sections/05-mapping-1-3-delivery-model.md) | §1.3 The delivery model: producing eligible, placeable workers |
| 06 | [`sections/06-mapping-1-4-worker-supply.md`](sections/06-mapping-1-4-worker-supply.md) | §1.4 Indonesian worker supply |
| 07 | [`sections/07-mapping-1-5-employer-mapping.md`](sections/07-mapping-1-5-employer-mapping.md) | §1.5 Employer mapping, database and shortlist |
| 08 | [`sections/08-mapping-1-6-go-to-market.md`](sections/08-mapping-1-6-go-to-market.md) | §1.6 Go-to-market: lead stream, engagement and 2027 pilot |
| 09 | [`sections/09-risks.md`](sections/09-risks.md) | §2 Risks |
| 10 | [`sections/10-recommendations.md`](sections/10-recommendations.md) | §3 Recommendations |
| 11 | [`sections/11-appendices.md`](sections/11-appendices.md) | Appendices A–H |
| 12 | [`sections/12-references.md`](sections/12-references.md) | References |

## Conventions for editing

- Each section file holds exactly one top-level `##` section. `00-header.md` holds the `#` title and the Contents.
- Cross-section links and citations use the existing `#anchor` form (e.g. `(#ref-73)`). They resolve in the built `Final_Report_DRAFT.md`; a section file viewed standalone may not resolve them — check against the built file.
- Rename, add or remove a section? Update the Contents in `sections/00-header.md` and the table above.
- Figures carry no hand-edited numbers. Every figure's data lives in `data/` and is traced in [`../docs/DATA_MAP.md`](../docs/DATA_MAP.md) and [FIGURES.md](FIGURES.md). Rebuild figures via `code/report/figures.py` and `code/report/pathways.py`.
- After editing any section, run `./build.sh` and commit the section changes together with the regenerated `Final_Report_DRAFT.md`.

## Build

```bash
./build.sh   # concatenates sections/ in filename order -> Final_Report_DRAFT.md
```

## Kimi/Gamma handoff

```bash
../make_handoff.sh                     # lean zip: built doc + FIGURES.md + the CSVs they cite + DATA_MAP/SOURCES
../make_handoff.sh --with-figs         #   ...plus the 25 PNGs as style reference
../make_handoff.sh --with-code --with-sections --full-data   # everything, if you ever want it
```
