# Methodology and Results

This document explains the analysis behind the code and data: what each part tests, how the scoring works, what the results show, and the limitations. It covers the first-round analyses (steps 1–3 in `code/analysis/`). The occupation funnel that replaced the screen's ranking (step 5) is written up in `reports/Ranking_Methodology_v2.qmd`, and the RTO and stream models (step 6) in `reports/RTO_Partner_Model_BSD.qmd`. Employer scoring (step 4) is summarised at the end of this document. `docs/DATA_MAP.md` lists the file behind every figure and table.

1. **DAMA opportunity analysis:** can regional migration agreements (DAMAs) carry occupations that are not on the main skilled visa list, especially heavy equipment?
2. **Apprentice and employer trust analysis:** could Indonesians enter as apprentices or trainees, and how much supervision do employers need to give a new arrival?
3. **Eligibility requirements:** what an Indonesian worker must meet, occupation by occupation (supplementary data).
4. **Occupation screening:** which of 379 blue-collar occupations best combine shortage, growth, migration access and trainability? (Run first; it shortlists the occupations sections 1–3 examine.)
5. **Employer mapping and partnership scoring:** which employers could take the first graduates, and in what order to approach them.

All data is as at 25–26 November 2026. Sources are listed in `docs/SOURCES.md`.

---

## 1. DAMA opportunity analysis

### Question
For occupations with high demand that are trainable but not on the main skilled visa list (CSOL), do DAMAs provide a pathway that is usable and can scale? The analysis was designed to **try to disprove** the idea of a Heavy Equipment Academy, not to support it.

### Method
1. **DAMA universe:** all 13 DAMAs on the Home Affairs list, with their administering body (DAR), list version, concessions, status and caps → `data/outputs/dama/dama_master.csv`.
2. **Penetration:** for each of 13 focus occupations, whether it appears on each DAMA's official occupation list (Y / N / ? where not verified) → `data/outputs/dama/occupation_dama_penetration.csv`.
3. **Evidence:** demand, visa grant and employer evidence → `data/outputs/dama/dama_vacancy_analysis.csv`.
4. **Gates and score** → `data/outputs/dama/high_potential_dama_occupations.csv`.

### Gates (pass/fail tests, applied before any scoring)
| Gate | Test | Pass means |
|---|---|---|
| G1 Pathway | Not on the CSOL, and on 3 or more DAMAs (or an industry labour agreement) | A real legal route exists |
| G2 Proof of use | Evidence of actual visa grants or DAMA endorsements | The route is actually used |
| G3 Employer pull | About 10 identifiable employers with agreements who are hiring for the role | Employers exist to place workers with |
| G4 Academy feasibility | English and experience concessions an Indonesian trainee can meet, and licences reachable in about 12 months | The Talent Hub can produce eligible graduates |

**Verdict rules** (implemented in `code/analysis/02_dama.py`):
- **PASS:** all four gates pass.
- **FAIL:** any gate fails.
- **CONDITIONAL:** at least 2 gates pass and none are unverified.
- **UNPROVEN:** everything else, usually where evidence is missing.

### Ranking score (0–100, indicative only)
`Score = 0.35 × Demand + 0.25 × DAMA penetration + 0.25 × Growth + 0.15 × Training feasibility`

- **Penetration** = (number of DAMAs listing the occupation ÷ 13) × 100.
- **Demand, growth and feasibility** are rated High/Medium/Low and converted to 90/60/30. Regional vacancy counts could not be downloaded, so demand is a qualitative proxy based on job-ad evidence and shortage commentary.
- **Worked example, Earthmoving Plant Operator:** 0.35×90 + 0.25×(9/13×100) + 0.25×60 + 0.15×90 = 31.5 + 17.3 + 15.0 + 13.5 = **77.3**.

The score ranks occupations **only within the same verdict group**. The gates decide viability; the score does not.

### Results
| Occupation | DAMAs (of 13) | Verdict | Score |
|---|---|---|---|
| Aged or Disabled Carer | 12 | Conditional | 86.1 |
| Earthmoving Plant Operator (General) | 9 | Conditional | 77.3 |
| Excavator Operator | 6 | Conditional | 71.5 |
| Truck Driver (General) | 12 | Conditional | 66.6 |
| Loader, Backhoe, Steel Fixer, Driller, Scaffolder | 3–6 | Unproven | 51–61 |
| Bulldozer, Grader, Road Traffic Controller, Bus Driver | 1–3 | Fail | 28–53 |

### What it means
- **The pathway exists but is rarely used.** Earthmoving is on 9 DAMAs. But only about 290 primary 482 visas were granted nationally in 2024–25 for the whole Machinery Operators & Drivers group, across all streams and nationalities.
- **Where the demand is, DAMAs often can't reach it.** The Pilbara DAMA bans fly-in fly-out roles, which are where most mining operator jobs are. The South West DAMA ends in December 2026 and the Goldfields DAMA is extended only to 31 December 2026.
- **Caps limit scale.** NT DAMA III allows up to 1,500 nominations a year across all occupations. The Great South Coast DAMA was capped at about 100 a year.
- **Conclusion:** heavy equipment is a **small pilot** (20–50 workers a year), not the Talent Hub's main source of placements.

### Limitations
- Demand and growth inputs are qualitative proxies, not regional vacancy counts.
- DAMA lists change. The Goulburn Valley and Great South Coast lists were only partly verified for plant-operator codes.
- Home Affairs does not publish DAMA visa grants by occupation, so G2 relies on proxies.

---

## 2. Apprentice and employer trust analysis

### Question
Do Australian employers need (A) fully qualified workers, or (B) more people entering apprenticeships and traineeships? And how much supervision does each occupation need for a new overseas arrival?

### Method
For each of 18 occupations (`data/outputs/ranking/apprentice_trust_analysis.csv`, built by `code/analysis/03_apprentice_trust.py`), the analysis records:
- **Employer trust rating:** Low = productive quickly; Medium = significant supervision; High = extensive supervision; Very High = years of proven experience required. Each rating has evidence.
- **Migration compatibility:** whether an apprentice or trainee can be sponsored, and what the visa requires.
- **Pipeline diagnosis:** A = too few qualified workers; B = too few apprentices entering.
- **Final category and suitability for the first cohort.**

### Key results
1. **Apprentice entry has no visa pathway.** All states limit apprenticeships to citizens and permanent residents. Jobs and Skills Australia found no existing visa suitable for international apprentices. The 482 needs pre-existing skills, and the 407 training visa is capped at 2 years and doesn't allow full-time work.
2. **So the model is:** apprenticeship-equivalent training in Indonesia → qualification → paid experience → visa → a supervised entry stage in Australia.
3. **Apprentice supply is not the main constraint.** About 24,000 Australians couldn't get an apprenticeship place in 2023. HIA puts much of the blame for falling construction apprentice numbers on employer capacity to host apprentices.
4. **Categories:**
   - **Job-ready:** Carer, Cook, Welder, Fabricator.
   - **Qualified, short induction:** Carpenter, Bricklayer.
   - **Supervised-licence entrant:** Electrician (at least 12 months under a provisional licence), Plumber.
   - **Competency-ready trainee:** plant operators.
   - **Trust-critical, not suitable for the first cohort:** Scaffolder, Dogman, Rigger, Crane Operator. Truck Driver is also excluded, because heavy-vehicle licences must be earned in Australia.

### Limitations
The trust ratings are judgements built from licensing rules and industry evidence, not a survey of employers. The driller progression timeline is not verified.

---

## 3. Eligibility requirements

Based on the tables in `data/australia/requirements/` (skills assessment and English) and `data/outputs/requirements/indonesia_skills_assessment_exemptions.csv`, which cite the assessing authorities and regulators directly.

Key results:
- Care occupations are the easiest to qualify for (Certificate III **or** 12 months' experience; AUD 545–595), but they can only be sponsored through the aged care labour agreement or DAMAs.
- Indonesian passport holders are **exempt** from the mandatory 482 skills assessment as carpenters, welders, electricians and cooks (IMMI 18/039). Philippine, Indian and Vietnamese applicants are not; Thai applicants are exempt only as electricians.
- Permanent-visa trade assessments need 3 years of **formally paid** work, with at least 2 verifiable pay sources per year.
- English: IELTS 5.0 in each band for the temporary visa; IELTS 6.0 in each band for permanent visas; IELTS 5.0 overall under the aged care labour agreement.
- The White Card, traffic-control tickets, high-risk work licences and electrical/plumbing licences must be finalised in Australia.

---

## 4. Occupation screening (379 blue-collar occupations)

> **Superseded.** This is the first (v1) screen. The final occupation list comes from the v2 ranking in `reports/Ranking_Methodology_v2.qmd`, which ranks on job counts and visa grants and then removes unrealistic occupations. **Electricians (v1 #1) and plumbers (v1 #8) are removed there by rule U1** (state licence plus a compulsory practical assessment in Australia). The v1 screen is kept because its scores feed step 1 of the v2 funnel (figure 03) and the v1/v2 comparison in §4.1 of that report. Since 9 December 2026, `academy_occupation_scores.csv` also holds the 28 skill level 2 occupations that the v2 funnel uses (407 rows). The v1 scores and rankings below are still computed on the original 379 occupations at skill levels 3–5, and `v1_pillar_rankings.csv` is unchanged.

### Question
Which Australian blue-collar occupations combine the four things the Talent Hub needs: a **labour shortage**, **growth**, a **migration pathway** an Indonesian worker can use, and **trainability** (an academy can produce a job-ready worker)? This screen narrows the field. Sections 1–3 test the shortlisted occupations in depth.

### Data
Every input is a CSV in `data/australia/` or `data/market/`, built by `code/extract.py` from official downloads (listed in `docs/SOURCES.md`). The model is `code/analysis/01_occupation_screen.py`; its output is `data/outputs/screen/academy_occupation_scores.csv`, and the v1 pillar rankings quoted in the ranking report are in `data/outputs/screen/v1_pillar_rankings.csv`. Ties in the academy score are ordered by demand score. The one figure from outside the data is the Core Skills Income Threshold of **AUD 79,423** for nominations lodged from 1 July 2026 (`docs/SOURCES.md`, reference 73).

| Input | Source | Used for |
|---|---|---|
| ANZSCO 2022 structure | ABS | the list of occupations to score, skill levels, sub-major groups |
| 2026 Occupation Shortage List (6- and 4-digit) | JSA | national shortage rating |
| 2025 Occupation Shortage List by state | JSA | how many states and territories were in shortage |
| Internet Vacancy Index, Oct 2026 (3-month average) | JSA | vacancy volume, vacancies per worker, 12-month trend, regional share |
| Employment projections, May 2025–2035 | JSA | projected growth 2025–2030 |
| Labour Force Detailed EQ07a (age by occupation) | ABS | share of workers aged 55+ |
| Occupation profile data, Feb 2026 | JSA (Your Career) | employment, earnings, education profile |
| Your Career occupation pages | JSA | salary where the profile data is missing; future-demand label |
| Skilled occupation lists | Home Affairs | which visa lists and subclasses each occupation can use |
| Temporary resident (skilled) report, 31 Dec 2025 | Home Affairs | 482 visas actually granted, Jul–Dec 2025 |
| Australian Apprenticeships Priority List, 1 Apr 2026 | DEWR | whether a defined national qualification pathway exists |

### Which occupations are scored
All ANZSCO 2022 occupations in major groups 3 (Technicians and Trades), 4 (Community and Personal Service), 7 (Machinery Operators and Drivers) and 8 (Labourers), at Australian skill levels 3–5. Office-based or professional-adjacent groups are excluded: science and ICT technicians (311, 313), hairdressers (391), health support (411), education aides (422), protective service (44), and sports and personal service (45). "nfd" catch-all codes are also excluded. That leaves **379 occupations**: 146 at skill level 3, 133 at level 4 and 100 at level 5.

The list is deliberately built from the ANZSCO structure, not the shortage list. The shortage list does not rate skill level 5, so building from it would silently drop labourers, kitchenhands, farm workers and meat process workers.

### Scoring model
Each occupation gets four sub-scores from 0 to 100. "Percentile" means the occupation's rank among the 379 scored occupations.

**Demand score**
- *Shortage* = the larger of:
  - 0.75 × 2026 national rating (Shortage = 100, Regional or Metro only = 65, No shortage = 0) + 0.25 × (states in shortage in 2025 ÷ 8 × 100)
  - a unit-group backstop (40 if the 4-digit group is in shortage, 25 if regional)
- *Scale* = percentile of log employment. A shortage in a large occupation absorbs more placements.
- *Vacancies* = 0.5 × percentile of log IVI vacancies + 0.3 × percentile of vacancies per worker + 0.2 × percentile of the 12-month change.
- Occupations rated by the shortage list: **0.5 × Shortage + 0.2 × Scale + 0.3 × Vacancies**.
- Not rated (skill level 5, or not on the list): **0.4 × Scale + 0.6 × Vacancies**. They are not treated as "no shortage".

**Growth score** = 0.5 × percentile of projected growth 2025–30 (%) + 0.3 × percentile of new jobs 2025–30 + 0.2 × percentile of the share aged 55+. The last term counts retirements as replacement demand. The vacancy index is a 3-month average and its 12-month trend is in the demand score, so neither growth nor demand rests on a one-month vacancy snapshot.

**Training score** = 0.55 × skill-level points (level 5 = 100, level 4 = 85, level 3 = 55) + 0.30 × % of current workers without a diploma or degree + **15** if the occupation is on the Apprenticeships Priority List. That list gives defined national qualifications an academy curriculum can be built around.

**Migration score** = base pathway + bonuses, capped at 100.
- Base pathway: Core Skills list (482 Core and 186) = 55. Regional list or 494 only = 30. Labour-agreement evidence (482 grants but on no list) = 30. Regional RSMS list only = 20. No list = 0.
- +10 if the 186 permanent visa is available directly; +5 if the 190 or 491 state-nominated visas are.
- Uptake: up to +20, on a log scale of 482 grants in Jul–Dec 2025, relative to the most-granted occupation (Motor Mechanic, 1,510).
- Wage: +10 if median full-time pay is at or above the threshold of AUD 79,423, +5 if pay is unknown, 0 if below.

**Academy score** = the **geometric mean** of the four sub-scores, each with a floor of 5. All four were rated "Very High" importance, so they carry equal weight. A geometric mean means a near-zero on any one, usually migration, pulls the occupation down instead of being averaged away.

**Worked example, Carpenter (331212):**
- Demand 82.6: Shortage in all 8 states, 104,900 employed, 1,010 vacancies (down 12.2% over 12 months).
- Growth 77.6: +6.4% to 2030, 9,589 new jobs, 12.7% aged 55+.
- Training 73.2: skill level 3, mostly Certificate III holders, on the Apprenticeships Priority List.
- Migration 91.6: 55 Core Skills list + 10 (186) + 5 (190/491) + 11.6 uptake (70 grants) + 10 wage (median AUD 91,520).
- Academy = (82.6 × 77.6 × 73.2 × 91.6)^¼ = **81.0**.

### Results
| Rank | Occupation | Demand | Growth | Training | Migration | Academy | Pathway |
|---|---|---|---|---|---|---|---|
| 1 | Electrician (General) | 93.0 | 79.8 | 72.6 | 80.0 | 81.0 | Core Skills list |
| 2 | Carpenter | 82.6 | 77.6 | 73.2 | 91.6 | 81.0 | Core Skills list |
| 3 | Motor Mechanic (General) | 91.3 | 61.1 | 72.4 | 100.0 | 79.7 | Core Skills list |
| 4 | Fitter (General) | 91.0 | 64.0 | 72.9 | 93.9 | 79.5 | Core Skills list |
| 5 | Cook | 91.7 | 72.9 | 66.8 | 87.9 | 79.2 | Core Skills list |
| 6 | Metal Fabricator | 91.9 | 62.1 | 73.8 | 93.1 | 79.1 | Core Skills list |
| 7 | Carpenter and Joiner | 84.9 | 77.6 | 73.2 | 80.0 | 78.8 | Core Skills list |
| 8 | Plumber (General) | 87.6 | 73.4 | 74.1 | 80.0 | 78.6 | Core Skills list |
| 9 | Welder (First Class) | 90.8 | 62.1 | 72.9 | 91.6 | 78.4 | Core Skills list |
| 10 | Diesel Motor Mechanic | 87.4 | 61.1 | 74.0 | 94.6 | 78.2 | Core Skills list |
| 16 | Aged or Disabled Carer | 91.3 | 87.8 | 81.6 | 53.7 | 77.0 | Labour agreement |

Best-ranked occupation in each priority sector in v1 (before the v2 realism rules): Construction (Electrician, #1, removed in v2), Manufacturing (Motor Mechanic, #3), Hospitality (Cook, #5), Aged Care (Aged or Disabled Carer, #16), Agriculture (Landscape Gardener, #17), Meat Processing (Meat Boner and Slicer, #312).

### What it means
- **The visa pathway decides the ranking more than demand does.** 19 of the top 20 are on the Core Skills list. The median academy score is 63.2 for Core Skills occupations, against 29.7 for occupations with no standard pathway (247 of the 379).
- **Trades are the main option.** Electrical, carpentry, plumbing, metal and automotive trades lead on every measure, but they need a Certificate III plus formally paid experience (see sections 2–3).
- **Aged care is the strongest shorter-training option.** Aged or Disabled Carer has the highest demand and growth of any occupation and the best training score in the top 20. It ranks 16th only because sponsorship runs through the aged care labour agreement rather than an occupation list.
- **Quick-to-train jobs mostly lack a visa.** Excavator Operator (#97), Truck Driver (#100), Earthmoving Plant Operator (#105), Builder's Labourer (#109), Kitchenhand (#159), Fruit Picker (#248) and the meat processing jobs (#312, #361) are in demand and trainable in months. But they score 0–10 on migration, so they can only be reached through DAMAs or labour agreements. Section 1 tests that route for heavy equipment.
- **Meat processing ranks last of the six sectors.** It has real vacancies, but projected growth is near zero and there is no standard visa.

### Limitations
- **Vacancies are by occupation group, not by job:** the vacancy index counts at the 4-digit level, so every occupation in a group shares one figure. 55 occupations had 2022 codes the index doesn't use (mostly farm and forestry); they get the average for their broader occupation group (`vacancy_level_used`). 52 occupations use broader-group projections (`growth_level_used`).
- **Labour agreements and DAMAs aren't in the data.** "No standard pathway" means no occupation-list route. Some of these occupations are reachable through DAMAs (section 1) or industry labour agreements.
- **Chef is outside the v1 screen and Cook is borderline on pay.** ANZSCO 2022 classes Chef as skill level 2, so it falls outside the v1 screen (levels 3–5) despite being the most-granted 482 occupation (3,280 grants in Jul–Dec 2025). The v2 funnel adds skill level 2, and Chef ranks first there. Cook's median full-time pay (about AUD 74,500) is below the AUD 79,423 threshold, so a sponsor must pay above the median.
- **The weights are judgements.** Equal weighting and the sub-score splits follow the importance ratings set for the project; they aren't estimated from data. Sector labels are assigned by code rules.
- **482 grants are a lower bound.** The Home Affairs report only lists each state's top 15 occupations.
- **Different time frames:** vacancies are a 3-month average to October 2026, employment is a 4-quarter average to February 2026, and state shortage ratings are from 2025.
- **Earnings are missing for 98 occupations** (suppressed in the source), so their wage check is "unknown".
- **Earlier runs had errors, now fixed.** One version built the list from the shortage list and so missed skill level 5. Another dropped 44 occupations, including Cook, because ANZSCO 2022 records some skill levels as "3 Aus,4 NZ". The script header records each version.

---

## 5. Employer mapping and partnership scoring

### Question
Which Australian employers could take Indonesian graduates first, and which should be approached first?

### Method
`code/analysis/04_employers.py` holds hand-coded evidence for hospitality and construction employers, researched 25–26 November 2026 (sources in `docs/SOURCES.md`, section 3).
- **Mapping:** each employer gets 1–5 for demand (active vacancies), migration readiness (labour agreements, DAMAs, sponsored ads) and Talent Hub fit, so totals run 3–15. Employers scoring 10 or more go on the shortlist (top 15): 13+ is Tier 1 (engage now), 11–12 Tier 2 (engage 2027), 10 Tier 3. Hungry Jack's is screened out because its workforce is mostly under 18 and the academy is 18+ only.
- **Partnership scoring:** a 0–100 score = demand 25% + sponsorship 25% + cohort capacity 20% + occupation alignment 20% + South-East Asia readiness 10%. The contact tier is partly judgement and is recorded with a reason.

### Outputs (`data/outputs/employers/`)
`combined_employer_database.csv` (16 employers), `high_potential_employer_shortlist.csv` (14), `screened_out_employers.csv`, `employer_absorption_analysis.csv`, `partnership_priority_rankings.csv` (top 10), `employer_occupation_demand.csv` and `academy_stream_crosswalk.csv`.

### Limitations
Labour-agreement details were first collected from a third-party copy of the Home Affairs register (oneuedu.com). On 8 December 2026 every employer was checked against the official list, current at 30 September 2026 (`data/australia/home-affairs/labour_agreements_current_2026-09-30.json`); the script now follows the official list. That check corrected four employers: Civmec holds a company-specific agreement and a Pilbara DAMA (both from September 2026; previously recorded as none, which lifts its partnership score from 87 to 92), ACCIONA also holds a GTS agreement, Voyages holds NT DAMAs under two entities, and ARRCS holds no SA Regional DAMA. Recheck before contacting an employer. Scores are judgements from public evidence, not from conversations with the employers.

---

## Data dictionary

Paths are relative to `data/`. Every other file is described in `docs/DATA_MAP.md`.

| File | One row per | Key columns |
|---|---|---|
| `outputs/dama/dama_master.csv` | DAMA × focus occupation listed | region, administering body (DAR), list version, concessions, status note, capacity note, source |
| `outputs/dama/occupation_dama_penetration.csv` | occupation | number of DAMAs confirmed, number unverified, penetration band, one Y/N/? column per DAMA |
| `outputs/dama/dama_vacancy_analysis.csv` | evidence item | occupation, region, demand evidence, employer/capacity evidence, sources |
| `outputs/dama/high_potential_dama_occupations.csv` | occupation | demand proxy, number of DAMAs, growth, feasibility, G1–G4, verdict, score, notes |
| `outputs/dama/dama_combined.csv` | occupation | all of the above merged into one sortable table |
| `outputs/ranking/apprentice_trust_analysis.csv` | occupation | visa route, trust rating and evidence, time to independent work, licensing sequence, apprentice/trainee route, pipeline diagnosis, academy output, sources |
| `australia/requirements/skills_assessment_requirements.csv` | occupation | assessor, pathway, qualification, experience, evidence, fee, processing time |
| `australia/requirements/skills_assessment_difficulty.csv` | occupation | difficulty rating for an Indonesian applicant, with reasoning |
| `australia/requirements/english_requirements.csv` | visa stream | English level, IELTS/PTE scores, equivalent tests, source |
