# DAMA Opportunity & Placement Demand Analyzer — v2 (falsification design)

## Purpose
Test, and try to kill, the thesis that an Indonesia-based Construction & Heavy Equipment Academy can run a scalable placement pipeline into Australia via Designated Area Migration Agreements (DAMAs) for occupations with weak mainstream (CSOL) access.

## Final question
Which non-CSOL occupations pass all four gates, and what annual placement volume could they realistically support?
If the answer is "none" or "a few hundred across all DAMAs", the Academy concept is not viable on a DAMA-only basis.

## Changes from v1
| v1 | v2 | Why |
|---|---|---|
| DAMA penetration = demand | Penetration is context; grant evidence is the gate | DAMA lists are negotiated wish-lists, not approved placements |
| SEEK counts by region | JSA Internet Vacancy Index (regional) baseline, SEEK as a cross-check | SEEK double-counts agency ads; FIFO roles are listed in capitals |
| Weighted 0–100 score | Pass/fail gates first, then a ranking among survivors | A composite score lets a zero-pathway occupation still score well |
| Employer demand implied | Count endorsed/sponsoring employers | Every DAMA employer needs endorsement plus its own labour agreement |
| CSOL status assumed | Verified from the current CSOL | The lists changed in 2024–25 |

## Stages
1. **DAMA universe** — the current list of DAMAs from Home Affairs; for each one, its region, Designated Area Representative (DAR), concessions (English, salary/TSMIT, age, work experience) and PR pathway. → `dama_master.csv`
2. **Penetration** — for each focus occupation, check whether it appears on each DAMA list. → `occupation_dama_penetration.csv`
3. **Vacancy and employer evidence** — JSA IVI regional vacancies for the ANZSCO group, plus named employers in DAMA regions that are hiring and have sponsorship or labour agreement evidence. → `dama_vacancy_analysis.csv`
4. **Gates and verdict** → `high_potential_dama_occupations.csv` + verdict memo

## Gates (all four must pass)
- **G1 Pathway:** off CSOL (otherwise it is a Category A occupation and out of scope) AND on 3 or more DAMAs, or on an industry labour agreement.
- **G2 Proof of use:** evidence of actual Labour Agreement / DAMA visa grants or endorsements for the occupation (Home Affairs grant data, DAR reporting, or documented employer cases).
- **G3 Employer pull:** 10 or more identifiable employers in DAMA regions that are hiring for the role AND have sponsorship or labour agreement history (or are in an industry with a standard labour agreement).
- **G4 Academy feasibility:** the DAMA's English and work-experience concessions can be met by an Indonesian trainee, and the Australian competency or licence (RII units, VOC, HRWL, heavy-vehicle licence) can be earned or recognised from Indonesia in under about 12 months.

Each gate is rated Pass / Partial / Fail, with a source behind each rating. Occupations that pass or partially pass are then ranked on: regional vacancy level (0.35), DAMA penetration (0.25), employment growth to 2034 (0.25) and training feasibility (0.15).

## Kill conditions for the Academy thesis
- No heavy-equipment occupation passes G1–G3, OR
- The combined realistic annual placement volume for the occupations that pass is below about 200, OR
- G4 fails because the DAMAs require 2–3+ years of paid work experience that the Academy cannot supply.

## Focus occupations
Heavy equipment: Earthmoving Plant Operator (General), Excavator, Bulldozer, Loader, Grader and Backhoe Operators, Driller.
Civil: Scaffolder, Steel Fixer, Traffic Controller.
Care: Aged or Disabled Carer. Transport: Bus Driver, Truck Driver.

## Limits
- DAMA lists change; rerun Stage 1 every quarter.
- Grant data seldom separates DAMA from other labour agreements; mark this as a gap.
- Vacancy figures are snapshots taken in November 2026.
