# Methodology

*The final analyses behind the draft final report. The earlier first-round explorations (the v1 occupation screen, DAMA opportunity scan and apprentice-trust ratings) are superseded by Part 1 and are not reproduced here.*

- **Part 1 · Occupation ranking (v2 funnel)** — demand, visa access, Visa × Demand, certifiability, the realism rules, and the penetration re-rank that produced the final nine occupations.
- **Part 2 · RTO feasibility and partner model** — the delivery model, the regulatory rules, and the 15-provider partner ranking.
- **Part 3 · Indonesian overseas worker pool** — where Indonesians work abroad and what that means for the Talent Hub (supporting the report §1.4).

*Each part ends with its own sources list; reference numbers (R1, R2, …) are scoped to their part. Every figure and table traces to a CSV and script in [DATA_MAP.md](DATA_MAP.md).*

---

# Part 1 · Occupation ranking (v2 funnel)

*3 Dec 2026, updated 10 Dec 2026 (re-based on complete Home Affairs BP0014 grant data; streams renamed Care / Trades & hospitality) · reproducible from `code/pipeline/analysis/05_jobs_visa_funnel.py` · replaces the v1 geometric-mean score*

## Summary

- **The goal sets the method.** The Talent Hub does **not** produce apprentices. It recruits Indonesians who can **work unsupervised after a short adaptation period in Australia**. So we rank on real job counts and real visa use, measure how many years it takes to become a professional, and remove jobs that are unrealistic for this model.
- **Seven steps**, each producing its own list: (1) demand in jobs; (2) visa grants and pathway, where jobs with no pathway leave the funnel; (3) Visa × Demand; (4) certifiability, which sorts groups into a skilled or unskilled category but does not change the order; (5) an unrealistic list with explicit rules; (6) an Indonesian supply check, which asks whether experienced Indonesian workers exist for each occupation; (7) a final re-rank that factors in existing Indonesian penetration in Australia.
- **Final list: 9 occupation groups.** Only these have demand, a visa route, published evidence that employers sponsor overseas workers, and a supply of experienced Indonesians. The brief asks for a top 10, but only 9 groups pass every test, and we report that honestly rather than pad the list:

| # | Occupation group | Years of experience to professional | Indonesian penetration index | Change from Visa × Demand order |
|---|---|---|---|---|
| 1 | Chefs (3513) | 3 | 4.5 | – |
| 2 | Personal Care Workers (4233) | 1 | 1.3 | – |
| 3 | Cooks (3514) | 3 | 4.4 | ▲ from 7 |
| 4 | Aged and Disabled Carers (4231) | 1 | 0.9 | – |
| 5 | Motor Mechanics (3212) | 3 | 0.3 | ▼ from 3 |
| 6 | Metal Fitters and Machinists (3232) | 3 | 0.2 | – |
| 7 | Welders and Fabricators (3223) | 3 | 0.2 | ▲ from 8 |
| 8 | Carpenters and Joiners (3312) | 3 | 0.1 | ▼ from 5 |
| 9 | Painters (3322) | 3 | 0.3 | – |

The order includes a 20% weight for how many Indonesians already work in each occupation in Australia (§3.6). Visa × Demand still carries 80%, so penetration adjusts the order rather than setting it. The top five places hold under other reasonable weights and scalings; places 6–9 (four trades within 3 points of each other) do not, so treat them as a group (§3.6).

- **High-demand jobs that are ruled out:** electricians and plumbers (licensing), child carers (child safety), truck drivers and plant operators (employer trust), and 15 groups with a visa route but no published sponsorship evidence: bricklayers, bakers, butchers, gardeners, building technicians and others (U8). U8 reflects a gap in the published data, not proof that no employer sponsors these jobs (§5).
- **Agriculture and meat processing are not recommended.** Farm work has no employer-sponsored visa for Indonesians, and meat processing jobs are shrinking and already supplied by the PALM scheme (§3.4).

---

## 1. Why unit groups (4-digit ANZSCO)

- Job ads, employment projections and employment counts are all published at unit-group level [R2][R3][R4].
- In the 6-digit screen, several occupations reuse their unit group's figures. For example, "Carpenter and Joiner" and "Fire Protection Plumber" both carry the full unit-group employment. Adding up 6-digit rows would therefore double count.
- **Universe:** the 132 unit groups that contain our 407 occupations. These are ANZSCO major groups 3, 4, 7 and 8 at skill levels 2–5 [R1]. Skill level 1 (degree level) is out of scope. The same non-blue-collar minor groups are excluded at every skill level (311, 313, 391, 411, 422, 441, 451, 452); at skill level 2 this removes 49 of 77 occupations, including **Enrolled Nurse (411411)**, ambulance officers and ICT support technicians. Enrolled nursing needs AHPRA registration and a Diploma of Nursing, so it would need a separate assessment. JSA still publishes agricultural groups on ANZSCO 2013 codes, so the new 2022 codes are mapped back: Gardeners, Arborists and Landscape Gardeners are mapped to 3622, Shearers to 3612, and the 2022 farm worker groups to the 2013 minor group 841.
- **Why skill level 2 is included.** The first version used levels 3–5 only, which left out Chef (skill level 2), the largest 482 visa occupation (3,280 grants in Jul–Dec 2025). It had to be added by hand as a "named exception". Chef now goes through every step like every other group. Of the 10 skill level 2 groups, only Chef survives.

---

## 2. The seven steps

![Figure 03. From 407 occupations to the final nine](../figures/2_occupation_access/03_funnel.png){fig-alt="Figure 03. From 407 occupations to the final nine" width="100%"}

### Step 1: Demand, measured in jobs

**Job openings = current job ads + projected new jobs, May 2025 to May 2030**

- Current job ads: JSA Internet Vacancy Index, October 2026, 3-month average [R2].
- Projected new jobs: JSA Employment Projections [R3].

All 132 unit groups are ranked, highest number of job openings first.

| Rank | Unit group | Employed | Job ads (Oct 2026) | New jobs 2025–30 | **Job openings** | Visa pathway |
|---|---|---|---|---|---|---|
| 1 | Aged and Disabled Carers (4231) | 376,300 | 3,649 | 39,773 | 43,422 | Labour agreement |
| 2 | Nursing Support and Personal Care Workers (4233) | 110,400 | 1,482 | 15,876 | 17,358 | Labour agreement |
| 3 | Electricians (3411) | 197,300 | 3,107 | 13,017 | 16,124 | CSOL |
| 4 | Storepersons (7411) | 166,600 | 2,455 | 12,682 | 15,137 | None → removed at Step 2 |
| 5 | Delivery Drivers (7321) | 85,500 | 1,012 | 11,957 | 12,969 | None → removed at Step 2 |
| 6 | Chefs (3513) | 133,400 | 3,659 | 7,199 | 10,858 | CSOL |
| 7 | Carpenters and Joiners (3312) | 149,600 | 1,010 | 9,589 | 10,599 | CSOL |
| 8 | Architectural, Building and Surveying Technicians (3121) | 79,200 | 2,069 | 6,952 | 9,021 | CSOL |
| 9 | Waiters (4315) | 129,300 | 1,961 | 6,614 | 8,575 | None → removed at Step 2 |
| 10 | Bar Attendants and Baristas (4311) | 118,800 | 1,382 | 6,293 | 7,675 | None → removed at Step 2 |
| 11 | Plumbers (3341) | 107,600 | 1,392 | 5,385 | 6,777 | CSOL |
| 12 | Metal Fitters and Machinists (3232) | 119,900 | 3,007 | 3,643 | 6,650 | CSOL |
| 13 | Motor Mechanics (3212) | 112,600 | 3,427 | 2,965 | 6,392 | CSOL |
| 14 | Kitchenhands (8513) | 149,500 | 1,084 | 5,008 | 6,092 | None → removed at Step 2 |
| 15 | Child Carers (4211) | 184,600 | 3,123 | 1,705 | 4,828 | CSOL |
| 16 | Other Miscellaneous Labourers (8999) | 73,300 | 4,112 | 564 | 4,676 | None → removed at Step 2 |
| 17 | Gardeners, Arborists and Landscape Gardeners (3622) | 87,000 | 987 | 3,627 | 4,614 | CSOL |
| 18 | Dental Assistants (4232) | 27,300 | 757 | 3,787 | 4,544 | None → removed at Step 2 |
| 19 | Truck Drivers (7331) | 195,800 | 3,154 | 1,150 | 4,304 | DAMA (12) |
| 20 | Structural Steel and Welding Trades Workers (3223) | 79,100 | 1,669 | 2,265 | 3,934 | CSOL |
| 21 | Cooks (3514) | 30,700 | 1,302 | 2,357 | 3,659 | CSOL |

*Full list: `step1_demand_all_unit_groups.csv`.*

### Step 2: Visa access, measured in grants, with a pathway gate

**Pathway gate.** A unit group stays in the funnel if at least one of its occupations has one of these routes:

| Route | Source |
|---|---|
| On the Core Skills Occupation List (482 / 186) | [R5] |
| On a 494 regional list | [R5] |
| A labour agreement: the aged care industry labour agreement, or the Meat Industry Labour Agreement (831211, 831212) | [R6] |
| Listed on **at least 3 of the 13 DAMAs** (same threshold as gate G1 in `DAMA_framework_v2`) | [R7] |

**67 of the 132 unit groups pass. The other 65 leave the funnel here.**

**Visa grants** = primary 482 visas granted in Jul–Dec 2025 (H1 2025–26), extracted from Home Affairs' complete **BP0014** pivot dataset (`data/australia/home-affairs/bp0014_482_grants_by_unit_group.csv`, replacing the truncated BR0008 top-15 tables) [R19]. All groups that pass the gate are then ranked by grants.

| Rank | Unit group | **482 grants, Jul–Dec 2025 (BP0014)** | Pathway | Main visa occupation | Job openings |
|---|---|---|---|---|---|
| 1 | Chefs (3513) | 3,277 | CSOL | Chef | 10,858 |
| 2 | Motor Mechanics (3212) | 1,953 | CSOL | Motor Mechanic (General) | 6,392 |
| 3 | Nursing Support and Personal Care Workers (4233) | 851 | Labour agreement | Personal Care Assistant | 17,358 |
| 4 | Cooks (3514) | 712 | CSOL | Cook | 3,659 |
| 5 | Structural Steel and Welding Trades Workers (3223) | 708 | CSOL | Metal Fabricator / Welder | 3,934 |
| 6 | Child Carers (4211) | 512 | CSOL | Child Care Worker | 4,828 |
| 7 | Mechanical Engineering Draftspersons, Technicians (3125) | 530 | CSOL | Mechanical Engineering Draftsperson | 607 |
| 8 | Metal Fitters and Machinists (3232) | 377 | CSOL | Fitter (General) | 6,650 |
| 9 | Carpenters and Joiners (3312) | 358 | CSOL | Carpenter and Joiner | 10,599 |
| 10 | Painting Trades Workers (3322) | 355 | CSOL | Painter | 2,545 |
| 11 | Bakers and Pastrycooks (3511) | 323 | CSOL | Baker / Pastrycook | 1,462 |
| 12 | Aged and Disabled Carers (4231) | 310 | Labour agreement | Aged or Disabled Carer | 43,422 |

**52 of the 67 groups show 0 grants.** This means they don't appear in Home Affairs' published tables, not that nobody was sponsored. The national table lists only the top 15 occupations (the smallest has 380 grants), and each state table lists only its own top occupations; everything else is grouped as "Other". These groups' grants are small, but not necessarily zero. Electricians and plumbers are in this group despite being on the CSOL: sponsoring them is legal, but uncommon.

*Full list: `step2_visa_pathway_unit_groups.csv`.*

### Step 3: Visa × Demand

**Visa × Demand = √( pct(job openings) × pct(482 grants) )**

- pct is the percentile rank within the 67 groups that passed the gate, on a 0–100 scale. Percentiles stop Aged Carers (43,000 openings) and Chefs (3,280 grants) from swamping everything else.
- The square root of the product is a geometric mean, so a group must score on **both** measures. Strong demand cannot make up for nobody being sponsored.
- Groups with no published grants share the same low visa percentile (39.6). Percentiles are relative: adding or removing groups from the comparison set shifts every score slightly, although the order of the survivors did not change when skill level 2 was added.

**Worked example, Carpenters and Joiners:** demand percentile 94.0, visa percentile 85.1 → √(94.0 × 85.1) = **89.4**.

| Rank | Unit group | Job openings | Demand pct | 482 grants | Visa pct | **Visa × Demand** | Outcome |
|---|---|---|---|---|---|---|---|
| 1 | Chefs (3513) | 10,858 | 95.5 | 3,280 | 100.0 | 97.7 | Skilled |
| 2 | Nursing Support and Personal Care Workers (4233) | 17,358 | 98.5 | 710 | 96.3 | 97.4 | Unskilled |
| 3 | Motor Mechanics (3212) | 6,392 | 88.1 | 1,720 | 98.5 | 93.2 | Skilled |
| 4 | Aged and Disabled Carers (4231) | 43,422 | 100.0 | 150 | 86.6 | 93.1 | Unskilled |
| 5 | Child Carers (4211) | 4,828 | 86.6 | 510 | 92.5 | 89.5 | Unrealistic (U5) |
| 6 | Carpenters and Joiners (3312) | 10,599 | 94.0 | 70 | 85.1 | 89.4 | Skilled |
| 7 | Metal Fitters and Machinists (3232) | 6,650 | 89.6 | 160 | 88.1 | 88.8 | Skilled |
| 8 | Cooks (3514) | 3,659 | 80.6 | 710 | 96.3 | 88.1 | Skilled |
| 9 | Structural Steel and Welding Trades Workers (3223) | 3,934 | 82.1 | 190 | 91.0 | 86.4 | Skilled |
| 10 | Painting Trades Workers (3322) | 2,545 | 74.6 | 170 | 89.6 | 81.8 | Skilled |
| 11 | Electrical Engineering Draftspersons, Technicians (3123) | 771 | 55.2 | 10 | 81.3 | 67.0 | Unrealistic (U7) |
| 12 | Mechanical Engineering Draftspersons, Technicians (3125) | 607 | 46.3 | 530 | 94.0 | 66.0 | Unrealistic (U7) |
| 13 | Electricians (3411) | 16,124 | 97.0 | 0 | 39.6 | 62.0 | Unrealistic (U1, U8) |
| 14 | Architectural, Building and Surveying Technicians (3121) | 9,021 | 92.5 | 0 | 39.6 | 60.5 | Unrealistic (U8) |
| 15 | Plumbers (3341) | 6,777 | 91.0 | 0 | 39.6 | 60.0 | Unrealistic (U1, U8) |
| 16 | Gardeners, Arborists and Landscape Gardeners (3622) | 4,614 | 85.1 | 0 | 39.6 | 58.1 | Unrealistic (U8) |
| 17 | Truck Drivers (7331) | 4,304 | 83.6 | 0 | 39.6 | 57.5 | Unrealistic (U6, U8) |
| 18 | Drillers, Miners and Shot Firers (7122) | 3,418 | 79.1 | 0 | 39.6 | 56.0 | Unrealistic (U2, U6, U8) |
| 19 | Other Building and Engineering Technicians (3129) | 3,129 | 77.6 | 0 | 39.6 | 55.4 | Unrealistic (U8) |
| 20 | Other Miscellaneous Technicians and Trades Workers (3999) | 2,911 | 76.1 | 0 | 39.6 | 54.9 | Unrealistic (U7, U8) |
| 21 | Bus and Coach Drivers (7312) | 1,998 | 73.1 | 0 | 39.6 | 53.8 | Unrealistic (U2, U8) |
| 22 | Earthmoving Plant Operators (7212) | 1,965 | 71.6 | 0 | 39.6 | 53.2 | Unrealistic (U6, U8) |
| 23 | Bricklayers and Stonemasons (3311) | 1,476 | 70.1 | 0 | 39.6 | 52.7 | Unrealistic (U8) |
| 24 | Bakers and Pastrycooks (3511) | 1,462 | 68.7 | 0 | 39.6 | 52.2 | Unrealistic (U8) |

### Step 4: Certifiability (years before someone is a professional)

This replaces v1's "Trainability" score. That score measured how short and non-academic a qualification is, which favoured labouring and factory jobs that have no visa route.

**Certifiability = years of relevant experience that ANZSCO accepts in place of the formal qualification** [R1]:

| ANZSCO skill level | Formal qualification | Experience accepted instead | Our category |
|---|---|---|---|
| 2 | Diploma; Chef is assessed against Certificate IV in Commercial Cookery | **At least 3 years** | **Skilled** |
| 3 | Certificate IV, or Certificate III plus at least 2 years of on-the-job training | **At least 3 years** | **Skilled** |
| 4 | Certificate II or III | **At least 1 year** | **Unskilled** |
| 5 | Certificate I or school | None | Unskilled (none pass Step 5) |

**Why experience years are the measure.** The Talent Hub recruits Indonesians who already have these years and closes the gap to Australian standards. It does not train people from scratch. For comparison, we also show the **years from scratch**: the nominal term of the Australian apprenticeship or traineeship. Most trades are 48 months, Commercial Cookery 36 months (48 months for the Certificate IV that Chef is assessed against), and Individual Support (aged care) 24 months [R9].

**What this measure can and can't do.** It is a category, not a ranking factor. It sorts occupations into two tiers but does not change their order. Order comes from Visa × Demand, then the Step 7 adjustment.

### Step 5: The unrealistic list

An occupation group is moved to **Unrealistic** if it fails any of these rules, even when it has demand and a visa pathway:

| Rule | Test | Evidence |
|---|---|---|
| **U1** | A state licence plus a compulsory practical assessment in Australia, so the worker can't be job-ready on arrival | Electricians and plumbers: OSAP and state licensing [R10] |
| **U2** | The only route is a DAMA, and the DAMA gate test verdict was FAIL or UNPROVEN | `DAMA_framework_v2` [R7] |
| **U3** | Fewer than 5,000 employed nationally, too small to absorb repeat cohorts | JSA occupation profiles [R4] |
| **U4** | Fewer than 500 job openings (too few jobs, or employment shrinking) | Step 1 |
| **U5** | Child-safety and reputational risk | A WWCC is needed before starting work, and a National Early Childhood Worker Register has applied since 27 Feb 2026 [R12] |
| **U6** | High employer trust needed before unsupervised work: trust rated High, or DAMA-only with Medium trust | Trust ratings in `Apprentice_Trust_v3` |
| **U7** | Needs a university or diploma-level qualification in Indonesia, or no Indonesian training route exists | Judgement: Veterinary Nurses (3613), Optical Dispensers and other technicians (3999), Animal Attendants and Trainers (3611), Performing Arts Technicians (3995), and all ANZSCO 312x skill-level-2 building/engineering technicians and draftspersons (3121, 3122, 3123, 3125, 3126, 3129 — AQF Diploma in Australia / D3 polytechnic diploma in Indonesia) |
| **U8** | **Fewer than 50 primary 482 grants in six months (Jul–Dec 2025, BP0014).** Replaces the earlier BR0008 top-15 presence test now that complete grant data is used. **Exception:** keep the occupation if a large employer recruits it in bulk under an existing labour agreement | Home Affairs BP0014 [R19]; `combined_employer_database.csv` |


Each removed group is counted under the first rule it fails: U1 2, U2 3, U3 11, U4 18, U5 1, U6 2, U7 10, U8 2 (49 in total). Eighteen realistic groups survive (2 Care + 16 Trades & hospitality); the top 9 priority groups (Visa × Demand ≥ 80) advance to Step 7 penetration re-ranking, with Bakers and Pastrycooks (#10, 323 grants) and Bricklayers (#11, 137 grants) as the leading secondary candidates.

![Figure A1. Occupation groups removed by each unrealistic rule](../figures/2_occupation_access/A1_unrealistic_rules.png){fig-alt="Figure A1. Occupation groups removed by each unrealistic rule" width="100%"}

### Step 6: Indonesian supply check (do experienced workers exist in Indonesia?)

Every realistic occupation needs 1–3 years of experience (Step 4), so we have to show that a pool of **experienced Indonesian workers, ideally under 30**, already exists.

**What the data allows.** BPS's public Sakernas tables [R16] give occupation only at the broadest level (10 groups), and **never cross occupation with age**. An exact count of under-30 workers by trade is therefore not available from public data.

**What we can show now:**
- **Broad groups (BPS, 2025–26):** 43.2 million Indonesians work in production, transport and labouring jobs, and 8.7 million in services. 24.2% of all employed Indonesians are aged 15–29. If the trades have the same age profile, that gives **about 10.5 million under-30 production workers and 2.1 million under-30 service workers**. This is an assumption, not a measured figure. Data: `data/indonesia/` files 01 and 08.
- **Construction (Kementerian PU, 2025):** 538,841 registered construction workers hold 708,735 competency certificates (SKK). Not broken down by trade in our data. Data: `data/indonesia/` file 12.
- **Japan's Specified Skilled Worker (SSW) program, June 2025 [R15].** This is the best occupation-level proof. SSW workers have passed a skills test and a Japanese-language test in their field, and most are in their 20s. Indonesians are 69,384 of 333,123 SSW workers (21%):

| Australian occupation group | Indonesian equivalent evidence | Japan SSW Indonesians (share of field) | Supply verdict |
|---|---|---|---|
| Aged Carers, Personal Care Workers | Caregiving (kaigo) | **16,249 (30%)** | **Verified** |
| Metal Fitters, Welders and Fabricators | Industrial manufacturing + shipbuilding | **9,388 (18%) + 2,240 (21%)** | **Verified** |
| Bricklayers, Painters, Plasterers, Tilers, Carpenters | Construction; 538,841 certified construction workers at home | 4,915 (11%) | **Verified** (carpentry methods differ) |
| Chefs, Cooks | Food service | 2,555 (7%) | Partial; strongest presence in Australia (penetration index about 4.5, §3.5) |
| Bakers, Butchers | Food and beverage manufacturing (factory work, not trade) | 15,403 (18%) | Partial |
| Motor Mechanics | Automobile maintenance | 479 (13%) | Partial: a small SSW field, but a large domestic auto sector |
| Gardeners and Landscape Gardeners | Agriculture (farm work, not landscaping) | 12,565 (36%) | Unverified |
| Air-conditioning Mechanics, Cabinetmakers, Automotive Electricians, Electronics Trades | No specific evidence | – | Unverified: needs microdata |

*Data: `data/international/japan_ssw_indonesians_jun2025.csv`.*

![Figure 18. Indonesian Specified Skilled Workers in Japan by field, June 2025](../figures/4_worker_supply/18_ssw_supply.png){fig-alt="Figure 18. Indonesian Specified Skilled Workers in Japan by field, June 2025" width="100%"}

![Figure 19. Indonesian migrant worker placements by occupation, 2024 (BP2MI)](../figures/4_worker_supply/19_pmi_occupations.png){fig-alt="Figure 19. Indonesian migrant worker placements by occupation, 2024 (BP2MI)" width="100%"}

![Figure 20. Indonesian migrant worker placements by destination, 2024 (BP2MI via Kemnaker Satudata)](../figures/4_worker_supply/20_pmi_destinations.png){fig-alt="Figure 20. Indonesian migrant worker placements by destination, 2024 (BP2MI via Kemnaker Satudata)" width="100%"}

![Figure 16. Unemployment rate by province, February 2026 (BPS Sakernas)](../figures/4_worker_supply/16_unemployment_map.png){fig-alt="Figure 16. Unemployment rate by province, February 2026 (BPS Sakernas)" width="100%"}

**How to read it.** "Verified" means there is occupation-specific evidence of tested, working Indonesians. It is not a count of the under-30 pool in Indonesia, which only the microdata can give.

---

## 3. Results

### 3.1 Realistic: Unskilled (1 year of experience to professional)

| Unit group | Years of experience | Years from scratch | Australian qualification | Visa × Demand (rank) | Job openings | 482 grants |
|---|---|---|---|---|---|---|
| Nursing Support and Personal Care Workers (4233) | 1 | 2 | CHC33021 | 97.4 (2) | 17,358 | 710 |
| Aged and Disabled Carers (4231) | 1 | 2 | CHC33021 | 93.1 (4) | 43,422 | 150 |

### 3.2 Realistic: Skilled (3 years of experience to professional)

| Unit group | Years of experience | Years from scratch | Australian qualification | Visa × Demand (rank) | Job openings | 482 grants |
|---|---|---|---|---|---|---|
| Chefs (3513) | 3 | 4 | SIT40521 | 97.7 (1) | 10,858 | 3,280 |
| Motor Mechanics (3212) | 3 | 4 | AUR30620 | 93.2 (3) | 6,392 | 1,720 |
| Carpenters and Joiners (3312) | 3 | 4 | CPC30326 (supersedes CPC30220) | 89.4 (6) | 10,599 | 70 |
| Metal Fitters and Machinists (3232) | 3 | 4 | MEM30219 | 88.8 (7) | 6,650 | 160 |
| Cooks (3514) | 3 | 3 | SIT30821 | 88.1 (8) | 3,659 | 710 |
| Structural Steel and Welding Trades Workers (3223) | 3 | 4 | MEM31925 | 86.4 (9) | 3,934 | 190 |
| Painting Trades Workers (3322) | 3 | 4 | CPC30620 | 81.8 (10) | 2,545 | 170 |

**Removed by U8 alone (no published sponsorship evidence):** Architectural, Building and Surveying Technicians (#14), Gardeners and Landscape Gardeners (#16), Other Building and Engineering Technicians (#19), Bricklayers (#23), Bakers (#24), Air-conditioning Mechanics (#27), Cabinetmakers (#28), Civil Engineering Draftspersons (#29), Plasterers (#30), Hotel Service Managers (#31), Butchers (#32), Wall and Floor Tilers (#34), Automotive Electricians (#35), Electronics Trades (#36), Safety Inspectors (#38). Each has a legal visa route, but none appears in any published grant table, so there is no evidence of the employer demand needed for repeat cohorts. None has a bulk recruiter with a labour agreement in our employer database, so the exception doesn't apply. If one is found (for example, a large meat or bakery group with a company labour agreement), that occupation comes back in. **Check against complete grant counts.** Home Affairs also publishes a full grants dataset (BP0014 pivot table, data.gov.au, to 30 September 2026) with every nominated occupation, including labour agreement and DAMA grants [R19]. It confirms the published-table figures where both exist (Chefs 3,277; Cooks 712; Child Carers 512) but shows the published tables undercount the others: Welders 708 primary grants in Jul–Dec 2025 (190 in our data), Carpenters 358 (70), Painters 355 (170), Metal Fitters 377 (160). Most U8 groups do have sponsorship: Bakers 323, Architectural, Building and Surveying Technicians 178, Electronics Trades 139, Bricklayers 137, Wall and Floor Tilers 125. Re-scoring Step 3 on the complete counts keeps the same nine at the top, with one exception: Architectural, Building and Surveying Technicians (skill level 2) would rank between Cooks and Painters, unless U7 is applied to it as to the other skill level 2 technician groups. Bakers and Bricklayers would be the next candidates (10th and 11th). **Re-basing the funnel on BP0014 is under review; until then, U8 and the counts in this report rest on the published tables.**

**Flag for review:** Carpenters may need a longer adaptation period, because Australian housing uses timber framing while Indonesian housing is mainly masonry (team judgement). Still to be confirmed with industry.

### 3.3 Unrealistic (main cases; full list of 58 in the CSV)

| Visa × Demand rank | Unit group | Job openings | 482 grants | Rule(s) failed |
|---|---|---|---|---|
| 5 | Child Carers (4211) | 4,828 | 510 | U5 |
| 11–12 | Electrical (3123) and Mechanical (3125) Engineering Draftspersons and Technicians | 771 / 607 | 10 / 530 | U7 (diploma level) |
| 13 | Electricians (3411) | 16,124 | 0 | U1 |
| 15 | Plumbers (3341) | 6,777 | 0 | U1 |
| 17 | Truck Drivers (7331) | 4,304 | 0 | U6 (trust High) |
| 18 | Drillers, Miners and Shot Firers (7122) | 3,418 | 0 | U2 (UNPROVEN), U6 |
| 20 | Other Misc. Technicians and Trades Workers (3999) | 2,911 | 0 | U7 |
| 21 | Bus and Coach Drivers (7312) | 1,998 | 0 | U2 (FAIL) |
| 22 | Earthmoving Plant Operators (7212) | 1,965 | 0 | U6 (Medium trust + DAMA-only) |
| 25–26 | Animal Attendants (3611), Veterinary Nurses (3613) | 1,461 / 1,195 | 0 | U7 |
| 33 | Structural Steel Construction Workers (8217) | 747 | 0 | U2, U6 |
| 37 | Sheetmetal Trades Workers (3222) | 682 | 0 | U3 |
| 40+ | Glaziers, Floor Finishers, Signwriters, Panelbeaters, Vehicle Painters, Meat Boners and Slaughterers and others | under 500 | 0–12 | U4 |

**Optional employer-led pilot.** Plant operators could still be piloted if a specific DAMA employer commits upfront to experienced operators from the developer's Indonesian sites, where the employer can verify their work. An example is Corps Earthmoving under the Pilbara DAMA.

*Full list: `step3_5_visa_x_demand_categorised.csv`.*

### 3.4 Why we do not recommend agriculture or meat processing

Both are priority sectors in the brief, so the report needs to say plainly why the funnel drops them.

**Agriculture and horticulture**

| Group | Funnel outcome | Reason |
|---|---|---|
| Farm, forestry and garden workers: crop, livestock and fruit and vegetable pickers (841) | Removed at **Step 2** | About 106,100 employed but only about 750 job openings, with employment projected flat (−0.1% to 2030). There is **no employer-sponsored visa** for these jobs |
| Senior farm workers and farm supervisors (3631, 3632) | Removed at Step 2 | No visa pathway |
| Agricultural and forestry plant operators (7211) | Removed at Step 2 | No pathway; about 37 job openings; shrinking |
| Nurserypersons (3624), Florists (3621), Greenkeepers (3623) | Unrealistic (U3/U4) or removed at Step 2 | Too few jobs |
| Gardeners, Arborists and Landscape Gardeners (3622) | Unrealistic (**U8**) | On the CSOL with 4,614 job openings, but not in any published grant table. This is landscaping, not farming |

**Why farm work has no route for Indonesians.** Australia fills farm labour through two channels, and neither suits the Talent Hub:
- **The PALM scheme**, which is open only to 9 Pacific island countries and Timor-Leste. Indonesia is not one of them. It supplied 18,295 agricultural workers in March 2026 [R13] (data: `palm_workers_by_sector_mar2026.csv`).
- **The Work and Holiday visa (462)**, the only farm-work visa open to Indonesians. It is not an employer-sponsored placement route:
  - It is for tertiary-educated people aged 18–30, for up to 12 months of travel and casual work, with at most 6 months with any one employer [R14].
  - Indonesia's cap is 5,000 first visas a year, now allocated by ballot [R14].

**Meat processing**

| Group | Funnel outcome | Reason |
|---|---|---|
| Meat Boners and Slicers, and Slaughterers (8312) | Unrealistic (**U4**) | A route exists through the Meat Industry Labour Agreement, but job openings are **negative (−272)**: employment is projected at −5.6% to 2030 and job ads (39) are falling. The agreement needs 2 years of plant experience and a video-recorded MINTRAC skills assessment. It caps overseas workers at one-third of a plant's workforce and bans labour hire (`Section2X_Meat_and_Assessments`) |
| Meat, Poultry and Seafood Process Workers (8313) | Removed at **Step 2** | No visa route except a couple of DAMAs on Skilled Meat Worker terms; projected −4.5% to 2030 |
| Butchers and Smallgoods Makers (3512) | Unrealistic (**U8**) | On the CSOL, but only 787 job openings and not in any published grant table |

**Competition.** The PALM scheme already supplies 11,675 meat processing workers (March 2026) [R13] (data: `palm_workers_by_sector_mar2026.csv`). Industry reports a long-term shortfall, but it comes from people leaving the workforce, not from growth, and the PALM scheme already fills it.

**Conclusion.** Agriculture fails on **visa access**: there is no sponsored route for farm workers from Indonesia. Meat processing fails on **demand**: jobs are shrinking and already covered by Pacific workers. The two that have a visa route, landscape gardening and butchering, are removed because there is no published evidence that employers sponsor overseas workers for them (U8).

### 3.5 Indonesians already in Australia (temporary visa holders)

**At 30 September 2026, 63,620 Indonesian citizens held a temporary visa in Australia** (primary and secondary applicants) [R17]:

| Visa | Indonesians | Share of all holders of that visa |
|---|---|---|
| Student (all, incl. 500) | 21,488 | 3.9% |
| Bridging | 12,920 | 2.9% |
| Work and Holiday (462) | 11,914 | 5.5% |
| Visitor (600) | 6,325 | 1.8% |
| Temporary Graduate (485) | 5,327 | 1.9% |
| **Skills in Demand (482)** | **4,334** (2,696 primary) | **1.6%** |
| Other employment and other temporary | 1,313 | – |
| **Total** | **63,620** | **2.2%** |

**Indonesia ranks 14th for 482 visa holders.** The Philippines has 42,785 (25,428 primary), almost 10 times Indonesia's number. Indonesians are over-represented on the visas without an employer sponsor (Work and Holiday, students) and under-represented on the employer-sponsored one. That is the gap the Talent Hub would fill.

*Data: `data/australia/home-affairs/bp0019_indonesia_and_peers.csv` (snapshot 30 September 2026); chart: `code/report/figures.py` (figure 01).*

![Figure 01. Indonesian temporary visa holders in Australia by visa, 30 September 2026](../figures/1_opportunity/01_temp_visas.png){fig-alt="Figure 01. Indonesian temporary visa holders in Australia by visa, 30 September 2026" width="100%"}

**Indonesian penetration index (Census 2021) [R18].** Penetration index = (Indonesia-born share of the occupation) ÷ (Indonesia-born share of all employed people). Indonesia-born people are 0.44% of all employed (52,459 of 11.8 million), so an index of 1.0 means average; above 1 means over-represented.

| Occupation | Indonesia-born workers | All workers | Indonesian share | **Penetration index: Indonesia** | Philippines | Vietnam | India |
|---|---|---|---|---|---|---|---|
| Chefs | 1,798 | 90,453 | 1.99% | **4.5** | 2.2 | 2.4 | 2.5 |
| Cooks | 716 | 36,937 | 1.94% | **4.4** | 2.3 | 2.3 | 1.7 |
| Nursing Support and Personal Care Workers | 626 | 105,403 | 0.59% | **1.3** | 5.1 | 0.6 | 2.0 |
| Aged and Disabled Carers | 911 | 227,535 | 0.40% | **0.9** | 2.2 | 0.7 | 1.3 |
| Painting Trades Workers | 60 | 41,191 | 0.15% | **0.3** | 0.4 | 0.5 | 1.0 |
| Motor Mechanics | 125 | 90,793 | 0.14% | **0.3** | 1.6 | 0.5 | 0.9 |
| Structural Steel and Welding Trades Workers | 65 | 62,776 | 0.10% | **0.2** | 2.9 | 1.0 | 0.4 |
| Metal Fitters and Machinists | 82 | 86,520 | 0.09% | **0.2** | 1.2 | 0.2 | 0.5 |
| Carpenters and Joiners | 62 | 113,362 | 0.05% | **0.1** | 0.2 | 0.3 | 0.2 |

**What it shows:**
- **Hospitality is the established Indonesian niche.** Indonesia-born people are about 4.5 times over-represented among chefs and cooks, more than the Philippines, Vietnam or India.
- **Care is about average.** Indonesian presence is around parity (index 0.9–1.3), while the Philippines is at 2–5.
- **The trades are almost empty of Indonesians.** Indices are 0.1–0.3, against 1.2–2.9 for the Philippines in welding, fitting and mechanics. This is the gap the Talent Hub would fill, but it also means Australian employers have no track record with Indonesian tradespeople.

Measure: Indonesia-born (includes people who are now citizens or permanent residents), place of usual residence, persons 15+ employed, 2021. ABS randomly adjusts small cells, so counts under about 100 are indicative. Data: `data/outputs/ranking/indonesian_penetration_index_9occ.csv` (built from `data/australia/abs/census2021_occupation_by_birthplace.csv`).

---


![Figure 02. Indonesian penetration index by occupation, compared with the Philippines (Census 2021)](../figures/1_opportunity/02_penetration_index.png){fig-alt="Figure 02. Indonesian penetration index by occupation, compared with the Philippines (Census 2021)" width="100%"}

### 3.6 Final order: factoring in demonstrated Indonesian sponsorship (Step 7)

**Why.** Occupations where Indonesian workers are *already being sponsored* have proven employer demand, a working recruitment channel, and sponsors who have already cleared labour-market testing and skills assessment. That makes a first cohort easier to place. Low sponsorship is a market gap, but it is also an untested one. We therefore factor it in, without letting it override demand and visa access.

**What we measure, and a change from the previous version.** This step previously used the Census 2021 penetration index of §3.5. It now uses **Home Affairs BP0014 primary 482 grants by unit group (FY 2025–26)**, for two reasons. First, the census counts everyone born in Indonesia who is *employed* in the occupation — students, permanent residents and family-stream arrivals — which is not the same as being sponsored, and it was counted on 10 August 2021, while the border was closed to most temporary visa holders. Second, the grant data measures the thing the pipeline actually depends on. The census index is still reported in §3.5 and figure 02, because where Indonesians already work is useful context; it just no longer drives the ranking. The two measures agree where it matters most (both put kitchens first and carpentry last) but they disagree sharply on care: the census puts Aged and Disabled Carers near parity (index 0.90), while only **2 of 531** of that group's 482 grants went to Indonesians.

**Formula.**
- **Indonesian index** = the unit group's Indonesian share of its FY 2025–26 primary 482 grants ÷ the national Indonesian share (**1.79%**). An index of 1.0 means Indonesians are sponsored in that occupation at the national average rate.
- **Penetration score** = the percentile of that index among the **118 unit groups with at least 100 grants in the year**. Percentiling against a fixed reference population, rather than scaling across the nine survivors, means a group's score does not change when a different set of occupations reaches this step.
- **Adjusted score = 0.8 × Visa × Demand + 0.2 × Penetration score**, with both terms z-standardised across the nine before weighting and the result re-expressed on the Visa × Demand scale. Standardising is what makes 0.8/0.2 mean 80/20: Visa × Demand spans only 17 points across these nine, so weighting a 0–100 penetration score against it raw let the 0.2 term carry **68%** of the variance of the result. After standardising, the two terms' standard deviations are in exactly 4:1 ratio and the split is 87%/13%.

| New rank | Occupation | Visa × Demand (old rank) | Indonesian 482 grants | Indonesian share | Index | Penetration score | **Adjusted score** |
|---|---|---|---|---|---|---|---|
| 1 | Chefs | 97.7 (1) | 263 | 4.54% | 2.53 | 91.9 | **97.6** |
| 2 | Personal Care Workers | 97.7 (1) | 27 | 2.08% | 1.16 | 71.6 | **96.9** |
| 3 | Motor Mechanics | 93.2 (3) | 35 | 0.98% | 0.55 | 55.5 | **92.7** |
| 4 | Metal Fitters and Machinists | 89.6 (6) | 24 | 2.42% | 1.35 | 80.1 | **90.7** |
| 5 | Aged and Disabled Carers | 91.4 (4) | 2 | 0.38% | 0.21 | 29.2 | **90.3** |
| 6 | Cooks | 87.7 (9) | 83 | 5.01% | 2.79 | 92.8 | **89.6** |
| 7 | Carpenters and Joiners | 91.0 (5) | 0 | 0.00% | 0.00 | 12.3 | **89.3** |
| 8 | Welders and Fabricators | 87.8 (8) | 12 | 0.73% | 0.41 | 42.8 | **87.9** |
| 9 | Painters | 80.4 (12) | 3 | 0.42% | 0.23 | 30.9 | **81.5** |

Visa × Demand (old rank) is the order among the nine survivors before this step. Grant counts are FY 2025–26 primary 482 grants; the Visa × Demand score itself uses the Jul–Dec 2025 half-year, which is the period BP0014 publishes at occupation level.

**What moved.** Against the Visa × Demand order, Cooks rise from 9th to 6th and Painters from 12th to 9th — both have above-average Indonesian sponsorship for their size (Cooks the highest index of the nine, at 2.79). Metal Fitters rise from 6th to 4th. Carpenters fall from 5th to 7th: **no** Indonesian 482 grants in the year, out of 887 grants to all nationalities. Against the previously published order, Cooks drop from 3rd to 6th and Motor Mechanics rise from 5th to 3rd; that reversal is mostly the weighting correction, which had been letting the penetration term dominate.

**How sensitive the order is.**

- **Weight.** Chefs first, Personal Care Workers second and Motor Mechanics third at every weight from 0% to 60%. The top five as a set is stable only between 15% and 20%; outside that, places 4 and 5 swap (Aged and Disabled Carers, Metal Fitters, Cooks). Places 6–9 reorder across most weights. Read the top three as a result and places 4–9 as a group.
- **Reference set.** The order is unchanged for every minimum-grant threshold we tested for the reference population (50, 100, 200, 500 and 1,000 grants, i.e. 146 down to 14 unit groups). The percentile is not sensitive to that choice.
- **Comparison set.** Because the percentile is taken against a fixed population of 118 groups rather than min–max scaled across the nine, removing a group no longer rescales the rest: dropping Chefs changes the other eight adjusted scores by at most **0.04** points, against about 1.4 points under the previous min–max scaling.
- **Demand measure.** Job openings add current job ads (a snapshot) to projected new jobs over five years (a flow); Step 1 shows the two parts separately. Re-running with new jobs only, or ads plus half the five-year new jobs, leaves the order unchanged, and Chefs first under every variant including ads only. With **ads only** the top five changes — Motor Mechanics 2nd, Personal Care Workers 3rd, Cooks 5th, Aged and Disabled Carers 7th — because the five-year projection is what puts the care occupations near the top. This is the least settled choice in the model: the two components are a point-in-time stock and a five-year net flow, and no single time base is obviously correct, so the two are added as published rather than converted to a common period. A consequence worth stating plainly is that seven unit groups end up with **negative** job openings, where projected net employment decline outweighs live vacancies; they are removed by rule U4 but still sit in the percentile denominator that every other group is scored against.
- **Separation.** The gaps between adjacent scores are 0.7, 4.2, 2.0, 0.4, 0.7, 0.3, 1.4 and 6.4 points. Places 4 to 8 sit within **2.8 points** of each other and the smallest gap is 0.3; those five are not meaningfully ordered. Only the top three and the gap down to Painters are clear.

**How to read the order:** Chefs, then Personal Care Workers, then Motor Mechanics; then five occupations of effectively equal standing (Metal Fitters, Aged and Disabled Carers, Cooks, Carpenters, Welders); then Painters. The ranking measures demand, visa access and demonstrated Indonesian sponsorship. The choice of which stream to pilot first also weighs things outside it, such as visa processing priority and the labour agreement route for care. Script: `code/pipeline/analysis/05_jobs_visa_funnel.py` (step 7); data: `occupation_rerank_penetration.csv`.

---


![Figure 04. Effect of the Indonesian penetration re-rank on the final order](../figures/2_occupation_access/04_rerank.png){fig-alt="Figure 04. Effect of the Indonesian penetration re-rank on the final order" width="100%"}

## 4. How v2 differs from v1

### 4.1 What changed from our previous ranking (v1), and why

**In one sentence:** v1 scored every occupation on four 0–100 sub-scores and multiplied them. v2 is a funnel: count the jobs, keep only those with a real visa route, rank by jobs × visas, then sort by years to professional and remove what's unrealistic for a program that places job-ready workers.

| | v1: Talent Hub score | v2: funnel | Why we changed |
|---|---|---|---|
| **Question** | Which occupation scores best overall? | Which jobs can a job-ready Indonesian actually be placed into? | The Talent Hub places workers who can work unsupervised, not apprentices |
| **Level** | 379 occupations (6-digit), skill levels 3–5 | 132 unit groups (4-digit), skill levels 2–5 | Job and employment data are published at 4-digit level; 6-digit rows double counted |
| **Demand** | Percentile score: shortage rating, size, job ads, growth, age | **Job counts**: current ads + new jobs to 2030 | Counts are easier to explain ("how many jobs") and not distorted by small occupations |
| **Visa** | 0–100 score: list points + uptake + wage | **Pass/fail pathway gate**, then **real 482 grant counts** | v1 gave points for being on a list even when nobody is sponsored. v2 asks whether a route exists, then whether employers actually use it |
| **Trainability** | Training score (skill level, no-degree share, apprenticeship flag) | **Certifiability**: years of experience to professional (1 or 3), used as a category, not a score | v1 rewarded quick-to-train labouring and factory jobs (footwear workers ranked #3 on trainability). Not relevant if we recruit experienced workers |
| **Combining** | Geometric mean of four scores (demand ½, trainability ¼, visa ¼) | Gate → Visa × Demand → certifiability tier | v1's result was hard to trace; each v2 step is a separate list |
| **Realism** | Judgement applied after scoring | **Eight explicit rules (U1–U8)** | Makes exclusions transparent and arguable |

**Top list, v1 vs v2:**

| # | v1 (379 occupations, geometric mean) | v2 (132 unit groups, final order after Step 7) |
|---|---|---|
| 1 | Electrician | Chefs |
| 2 | Carpenter | Personal Care Workers |
| 3 | Motor Mechanic | Cooks |
| 4 | Fitter (General) | Aged and Disabled Carers |
| 5 | Cook | Motor Mechanics |
| 6 | Metal Fabricator | Metal Fitters and Machinists |
| 7 | Carpenter and Joiner | Welders and Fabricators |
| 8 | Plumber | Carpenters and Joiners |
| 9 | Welder (First Class) | Painters |
| 10 | Diesel Motor Mechanic | – |

**What moved, and why:**
- **Chef enters at the top.** v1 covered skill levels 3–5 only, so Chef (skill level 2, the largest 482 occupation) was not scored. v2 includes skill level 2, and Chef ranks first.
- **Care moves into the top 4** (v1: Aged Carer #16). v1's visa score gave no points for labour agreements, which made care look weak. v2 counts the labour agreement as a pathway and measures real grants (Personal Care Assistants: 710).
- **Electricians and plumbers drop out** (v1: #1 and #8). Demand is high, but they need state licensing and a compulsory practical assessment in Australia, and recorded no 482 grants (U1).
- **Duplicate trades collapse.** v1 listed Carpenter, Carpenter and Joiner, Motor Mechanic, Diesel Motor Mechanic, Fitter, Metal Fabricator and Welder separately. In v2 each is part of one unit group, which frees space for Painters.
- **Unchanged core:** mechanics, fitters, carpenters, cooks and welders/fabricators are in both top 10s, so the main trade streams hold up under either method.

---

## 5. Limitations

- **482 grants cover all nationalities**, not just Indonesians. Home Affairs only publishes each table's top occupations (national top 15; state top lists), so "0" means "below the published lists", not literally zero. Suppressed state cells ("<5") are counted as 2, the midpoint of 1–4, so those totals are estimates. DAMA and company labour agreement grants are not published by occupation, so DAMA-only groups show 0 grants.
- **DAMA coverage is only verified for 13 focus occupations.** Other groups with no list route may in fact be on DAMAs.
- **Job openings add a snapshot (current ads) to a 5-year flow (new jobs).** They are a proxy for demand, not a count of vacancies over one period. Step 1 reports the two parts separately, and §3.6 shows the top five do not change when either part is used alone. They don't include replacement demand from retirements, so ageing workforces such as care workers are understated.
- **U8 is an evidence limit, and the complete data show it is too strict.** 52 of the 67 groups with a pathway show 0 published grants, and 15 are removed by U8 alone. Home Affairs' full BP0014 dataset shows most of them have sponsorship (Bakers 323 primary grants in Jul–Dec 2025; Bricklayers 137), and that the published tables undercount the trades in the final list. On complete counts the nine stay at the top, and Bakers and Bricklayers become the next candidates (§3.2). The funnel has not yet been re-based on BP0014.
- **Rules U5–U7 involve judgement**, and the doc states them openly. U6 relies on our own trust ratings. U7 was extended by hand to the two skill level 2 engineering-technician groups (3123, 3125).
- **The final order depends on judgement and on the comparison set.** The 20% penetration weight and the scaling are choices; percentiles and min–max scores shift when groups are added or removed. The top five places are robust to reasonable alternatives; places 6–9 are not (§3.6).
- **The Indonesian supply check is indicative.** Japan SSW counts and broad BPS groups show that tested Indonesian workers exist in these fields. They are not a count of job-ready workers under 30, which needs Sakernas microdata.
- **Certifiability only separates two tiers.** It is a category, not a ranking factor; order comes from Visa × Demand and the Step 7 adjustment.

## References

- R1. ABS, ANZSCO skill level definitions (Appendix 2) and ANZSCO 2022. https://www.abs.gov.au/Ausstats/abs@.nsf/0/C4BECE1704987586CA257089001A9181
- R2. Jobs and Skills Australia, Internet Vacancy Index, Oct 2026. https://www.jobsandskills.gov.au/data/internet-vacancy-index
- R3. Jobs and Skills Australia, Employment Projections May 2025–May 2035. https://www.jobsandskills.gov.au/data/employment-projections
- R4. Jobs and Skills Australia, Occupation and industry profiles, Feb 2026. https://www.jobsandskills.gov.au/data/occupation-and-industry-profiles
- R5. Department of Home Affairs, Skilled occupation list (captured 25 Nov 2026). https://immi.homeaffairs.gov.au/visas/working-in-australia/skill-occupation-list
- R6. Department of Home Affairs, Labour agreements (aged care industry LA; Meat Industry LA). https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/labour-agreements/list-of-current-labour-agreements
- R7. Department of Home Affairs, Designated area migration agreements. https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/sponsoring-workers/nominating-a-position/labour-agreements/designated-area-migration-agreements
- R8. Department of Home Affairs, Temporary resident (skilled) report, 31 Dec 2025. https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-31-dec-2025.pdf
- R9. Tasmania Department of State Growth, apprenticeship and traineeship nominal terms. https://laureldw.stategrowth.tas.gov.au
- R10. Trades Recognition Australia, OSAP. https://www.tradesrecognitionaustralia.gov.au
- R11. ABS, Occupation Standard Classification for Australia (OSCA) (ANZSCO 2022 retained here for cross-dataset alignment with Home Affairs and IVI). https://www.abs.gov.au/statistics/classifications/osca-occupation-standard-classification-australia
- R12. ACECQA, National Early Childhood Worker Register (27 Feb 2026); Department of Education, national child safety reforms. https://www.acecqa.gov.au/latest-news/national-early-childhood-worker-register-launched-27-february-2026
- R13. PALM scheme, participating countries and quarterly data report (Mar 2026). https://palmscheme.gov.au/countries
- R14. Australian Embassy Indonesia, Work and Holiday visa (subclass 462). https://indonesia.embassy.gov.au/jakt/Checklist_WHol.html
- R15. Immigration Services Agency of Japan, Specified Skilled Worker (i) holders by nationality and field, end of June 2025 (preliminary), via MAFF council papers. https://www.jfa.maff.go.jp/j/kikaku/attach/pdf/tokuteikyogikai-42.pdf
- R16. BPS Sakernas tables and Kementerian PU construction workforce data, compiled in `data/indonesia/` (files 01, 08, 12).
- R17. Department of Home Affairs, BP0019 Number of temporary visa holders in Australia, at 30 September 2026 (data.gov.au). https://www.data.gov.au/data/dataset/temporary-entrants-visa-holders
- R18. ABS, Census of Population and Housing 2021, TableBuilder (counting persons 15 years and over; OCCP 4-digit × BPLP), extracted 3 Dec 2026.
- R19. Department of Home Affairs, BP0014 Temporary Resident (Skilled) visas granted, pivot table to 30 September 2026 (data.gov.au, dataset "Temporary Work (skilled) visa program"; primary 482 grants, 2025–26 Q1–Q2, read 9 Dec 2026). https://data.gov.au/data/dataset/visa-temporary-work-skilled

**Files:** `code/pipeline/analysis/05_jobs_visa_funnel.py`; `data/outputs/ranking/step1_demand_all_unit_groups.csv`, `step2_visa_pathway_unit_groups.csv`, `step3_5_visa_x_demand_categorised.csv`. Step 6: `data/international/japan_ssw_indonesians_jun2025.csv`; `data/indonesia/` files 01, 08, 12. Step 7: `code/pipeline/analysis/05_jobs_visa_funnel.py (step 7)` → `data/outputs/ranking/occupation_rerank_penetration.csv`, from `data/outputs/ranking/indonesian_penetration_index_9occ.csv`. §3.4: `data/international/palm_workers_by_sector_mar2026.csv`. §3.5: `data/australia/home-affairs/bp0019_indonesia_and_peers.csv`. Charts: `code/report/figures.py`.

---

# Part 2 · RTO feasibility and partner model

*Feasibility assessment · 3 Dec 2026*

**Question:** Is it feasible for Australian industry qualifications to be delivered in BSD City, and what would the model and partner landscape look like? This is a feasibility finding, not an engagement plan.

## Summary

- **Potential game changer (subject to Indonesian legal confirmation): 100% foreign ownership inside D-HUB.** BSD City's special economic zone (KEK ETKI Banten / D-HUB) lists 100% foreign ownership among its non-fiscal facilities. If Indonesian counsel confirms this applies to VET providers (government guidance ties 100% SEZ education ownership to QS Top-100 universities), an Australian RTO could own its Indonesian campus outright instead of working through a third-party agreement or a 67% IA-CEPA joint venture. That gives the RTO full control of quality, trainers and assessment, which is what ASQA holds it responsible for anyway, and gives the township developer a direct tenant model.
- **Feasible, through a partner rather than a self-registered RTO.** Registering a new RTO with ASQA (the national training regulator) would take a year or more and require an Australian entity. An existing ASQA-regulated RTO that already has the qualification on its scope can deliver in Indonesia without separate ASQA approval. It just notifies ASQA of the overseas delivery site [R1].
- **Model:** the BSD vocational school provides English, facilities and students. The Australian RTO delivers and certifies the Australian qualification under a third-party agreement. Brand service centres and workplaces provide the paid experience. Australian employers sponsor the visas.
- **Difficulty: moderate**, about 6–12 months to the first cohort. Most of that time goes on due diligence, the agreement, trainer credentials, equipment and site notification.
- **Partner landscape:** 15 Australian providers are ranked in Appendix A — 11 with an Indonesian or offshore delivery record, plus Kangan (knowledge-partner roles only) and the three WA regional TAFEs at the bottom. Ranked first by presence in Indonesia, then by offshore experience (preferably Pacific/Southeast Asia), then by coverage of our priority occupations, the recommended shortlist is **CQUniversity, Holmesglen, UNE, Melbourne Polytechnic, CDU TAFE and TAFE Queensland** (§4).
- **A certificate plus English is not enough on its own** for trades and cooks: the 482 also needs at least 1 year of paid work in the occupation. Aged care is the exception, where a Cert III can lead directly to a visa under the labour agreement (§2.1).

---

## 1. Rules that shape the model

| Rule | What it means for the project | Source |
|---|---|---|
| The RTO Standards (2025) apply in full offshore | Trainers in Indonesia need Australian trainer credentials (Cert IV in Training and Assessment) and industry experience. The Indonesian partner works under a written third-party agreement and **cannot issue certificates**; the RTO stays responsible for quality | [R36]; [R37] |
| No separate ASQA approval if the RTO is ASQA-regulated and already has the qualification on scope | Choose an ASQA-regulated RTO that already delivers the qualifications we need. For providers registered with the Victorian or WA regulators, offshore-only delivery may not require a move to ASQA (South Metro TAFE delivers offshore under WA registration), but this needs confirming case by case. | [R1]; [R38]; [R39] |
| Split delivery is recognised | Qualifications delivered partly in Indonesia and partly in Australia count; the offshore part must be face-to-face | [R40]; [R41] |
| IA-CEPA ownership | **Australian providers can own up to 67% of a vocational training business in Indonesia**, anywhere in the country, and Australian trainer requirements are accepted [R2] | [R2] |
| **D-HUB Special Economic Zone (BSD City)** | BSD City's 60 ha special economic zone (KEK ETKI Banten, known as D-HUB; Government Regulation 38/2024) lists education among its permitted activities and lists 100% foreign ownership among its non-fiscal facilities. **Whether 100% foreign ownership applies to a VET provider (versus QS Top-100 foreign universities referenced in government guidance) must be confirmed with Indonesian counsel** before structuring the campus; the fallback is a 67% IA-CEPA joint venture | BSD City developer / project sponsor; [R35] |
| Indonesian licensing | A business licence through OSS plus a training licence from the Ministry of Manpower (Kemnaker). A foreign-owned provider may need a cooperation agreement with an accredited Indonesian training centre (LPK) | [R42]; [R43] |

---

## 2. How the model works

| Role | Partner | Responsibilities |
|---|---|---|
| **Students, campus, English** | BSD vocational school (SMK or polytechnic), with the township developer / project sponsor | Recruits and selects students aged 18+; runs English to IELTS 5.0 in every band (testing through IDP or British Council test centres); provides classrooms and workshops; handles the Indonesian training licence or LPK cooperation |
| **Australian qualification** | Partner RTO, under a third-party agreement | Owns the curriculum and assessment; supplies or credentials the trainers; runs recognition of prior learning (RPL) for experienced workers; **issues the Australian Certificate III** and units such as AURETH101 (EV safety) |
| **Paid work experience** | Workplace partners: brand service centres, township developer's sites, hotels, aged care facilities | Provides the 1–3 years of documented paid experience that visas and skills assessments require |
| **Skills assessment** | TRA, through the RTO | Arranges a TRA assessment (MSA, or OSAP Pathway 1) where a worker needs it for permanent residency or a state licence |
| **Jobs and visas** | Australian employers (Tier 1 shortlist; automotive dealer groups) | Selects candidates (for example during selection weeks in BSD), sponsors 482 visas, and pays the recruitment and visa costs (Indonesian law bars charging the worker) |
| **Funding and convening** | Project sponsor, with IA-CEPA Katalis 2.0 (launched July 2026) [R3] | Seed funding, government relationships, introductions through Austrade Jakarta |

**Two intake streams through the same campus:**
- **Experienced workers (main stream):** RPL into the Australian Certificate III, plus gap training, English and EV or other short units. About 6–12 months.
- **Trainees (secondary stream):** the full Certificate III delivered in BSD, followed by at least 1 year of paid work (3 for permanent residency) at partner workplaces before the visa.

### 2.1 Is a certificate plus English enough to go to Australia?

**No, except in aged care.** For most occupations the visa also needs paid work experience, and the Australian certificate does not replace it.

| Requirement | Trades and cooks (482 Core Skills stream) | Care (482 under the Aged Care Industry Labour Agreement) |
|---|---|---|
| Qualification | Relevant qualification at the occupation's skill level | AQF Certificate III or equivalent, **or** 12 months' full-time experience |
| Paid work experience | **At least 1 year full-time (or part-time equivalent) in the occupation within the last 5 years.** Must be met when the visa is lodged; unpaid work does not count [R27][R28] | **No post-qualification experience needed** for the 482 [R29] |
| English | IELTS 5.0 overall and in each band (standard 482) | Set by the labour agreement; to confirm |
| Skills assessment | Not mandatory for Indonesian passport holders on the 482 | Not needed if the qualification was obtained in Australia; needed if it was completed overseas (ACWA for Aged or Disabled Carer, ANMAC for Personal Care Assistant) [R29][R33]. The rule is about where the person studied, so **a Cert III completed in BSD should be treated as completed overseas and needs an assessment** (our reading). The Australian Cert III is the benchmark the assessor uses, so this adds cost and time rather than a risk of failing |
| Permanent residency later (TRA skills assessment) | TRA's offshore program needs **3 years' full-time paid work**, with 12 months in the last 3 years, even with an Australian VET qualification [R30] | 186 visa under the labour agreement needs 2 years' full-time work in Australia [R29] |

**Case study: ARRCS and Talent Connect show the care model already works [R34].** Talent Connect (Living Well Seniors Communities) recruits nursing graduates from Binawan University in Jakarta. UNE delivers a 6-month Cert III in Individual Support online, plus 120 hours of placement in Living Well's Indonesian facilities. ARRCS, a Darwin aged care provider that holds the Aged Care Industry Labour Agreement, hired 16 graduates from the first cohort as Personal Care Workers and returned for the second. The public sources don't say which visa or skills assessment the cohort used. Because the recruits were nurses, they may have met the assessment through their nursing degree. So the case proves the model works in practice, but it doesn't settle the skills-assessment question for trainees without a degree.

**What this means for the model:**
- **Trainees (no experience) cannot go straight to Australia** in the trades or cookery. They need at least a year of paid work first, which is why the workplace partners (brand service centres, developer's sites, hotels) are essential, not optional. Whether paid work during the training period counts is not stated in the rules; we assume it counts only if it is at the occupation's skill level.
- **Experienced workers are the faster stream.** Someone with 3+ years as a mechanic in Jakarta can do RPL into the Cert III and already meets the 1-year rule.
- **Aged care is the exception.** A Cert III plus English can lead directly to a 482 under the labour agreement. This makes care the quickest stream to a first cohort; budget for the ACWA or ANMAC skills assessment.

---


**Pathways by occupation.** The diagrams below set out the qualification, experience, assessment, English and visa steps for each stream, with employers that hold the matching sponsorship route, followed by two employer case studies.

![Figure 10. Care pathway](../figures/3_delivery_model/10_pathway_care.png){fig-alt="Figure 10. Care pathway" width="100%"}

![Figure 11. Metal trades pathway](../figures/3_delivery_model/11_pathway_metal_trades.png){fig-alt="Figure 11. Metal trades pathway" width="100%"}

![Figure 12. Construction trades pathway](../figures/3_delivery_model/12_pathway_construction.png){fig-alt="Figure 12. Construction trades pathway" width="100%"}

![Figure 13. Hospitality pathway](../figures/3_delivery_model/13_pathway_chef.png){fig-alt="Figure 13. Hospitality pathway" width="100%"}

![Figure 14. Case study: ARRCS (Indonesian care workers)](../figures/3_delivery_model/14_pathway_case_arrcs.png){fig-alt="Figure 14. Case study: ARRCS (Indonesian care workers)" width="100%"}

![Figure 15. Case study: Programmed (Filipino welders)](../figures/3_delivery_model/15_pathway_case_programmed.png){fig-alt="Figure 15. Case study: Programmed (Filipino welders)" width="100%"}

## 3. How hard is it?

| Option | Difficulty | Time to first cohort | Verdict |
|---|---|---|---|
| **A. Partner RTO delivers in BSD** through the vocational school (third-party agreement) | Moderate | 6–12 months | **Recommended** |
| **B. RTO-owned campus in D-HUB**: a vocational training company 100% owned by the Australian RTO (outside D-HUB, capped at 67% under IA-CEPA) | Moderate: the RTO invests capital and sets up an Indonesian company; no local co-owner or third-party agreement needed | 12–18 months | **Target model.** Strongest control and quality assurance for the RTO; direct tenant model for the township developer. Option A can serve as the fast start while B is set up |
| C. The project registers its own Australian RTO | Hard: initial ASQA registration, an Australian entity, financial viability tests, qualified staff | 18+ months | Not recommended |

**Main friction points in Option A:**
- Australian-credentialed trainers in Indonesia, either flown in or locals who gain the Cert IV in Training and Assessment.
- Workshop equipment to the Australian unit specifications, including EV high-voltage tooling.
- Placement sites that genuinely allow trainees to gain the required skills.
- Price: Australian qualifications at a price the model can bear.

---

## 4. Partner landscape: recommended RTOs (ranked)

We ranked 15 Australian providers (Appendix A). Eleven have delivered training offshore or in Indonesia; Kangan has knowledge-partner roles only, and no offshore delivery was found for the three WA regional TAFEs. The order is strict:

1. **Presence in Indonesia.** Tier 1: an ongoing delivery site or program in Indonesia. Tier 2: has delivered training in Indonesia, but only as projects or short courses.
2. **Other offshore experience**, preferably in the Pacific or Southeast Asia. Tier 3: offshore delivery in the Pacific or Southeast Asia, but none in Indonesia. Tier 4: offshore experience elsewhere only. Tier 5: no offshore delivery found — ranked last for completeness, not ruled out.
3. **Within each tier: occupation coverage**, weighted by our occupation ranking (Ranking Methodology v2, §3.6). All 10 priority occupations are weighted by rank, weight = 10 − rank: 9 (Chefs, rank 1) down to 1 (Painters, rank 9) and 0 (Bakers and Pastrycooks, rank 10), so all 10 on scope = 45. A provider scores the full weight for each occupation with evidence (✔) and half for each that is likely but unverified (○); verified in-person offshore delivery scores 1.5× (maximum 67.5). Bakers' weight of 0 leaves every score and the order unchanged. Bakery scope (FBP30521 / SIT31021) is held in the `baker_status` / `baker_offshore` columns of `data/market/rto_provider_evidence.csv`, which are blank until it is confirmed on training.gov.au. Large multi-sector TAFEs score higher here because they cover more occupations.

| Rank | Provider | Tier | Indonesia | Other offshore (Pacific/SE Asia in bold) | Coverage score (of 45) |
|---|---|---|---|---|---|
| 1 | **CQUniversity** | 1 | Training Thiess's Indonesian workforce for 32 years, to a CQU Cert III [R8] | – | 19.0 |
| 2 | **Holmesglen Institute** | 1 | English training centre with Muhammadiyah 2014–2020; TSDC (PT ODG) electrotechnology facility, East Jakarta, ongoing [R11][R46] | – | 14.5 |
| 3 | **UNE** | 1 | Cert III Individual Support delivered in Jakarta with Binawan University [R15] | – | 13.0 |
| 4 | **Melbourne Polytechnic** | 1 | Commercial cookery campus in Bali with IHMS [R12] | – | 10.5 |
| 5 | **CDU TAFE** | 2 | Two Katalis short courses, reported in a 2025 conference abstract; no public program listing found [R16] | **Cert III Individual Support in Timor-Leste** [R17] | 27.5 |
| 6 | **TAFE Queensland** | 2 | Projects in Indonesia (digital literacy with Katalis and Traveloka; marketing skill set for Papuan students) [R5][R31] | **APTC (Pacific), Nauru, East Timor**; China, Korea, Taiwan, Middle East [R4][R6] | 26.0 |
| 7 | The Gordon | 2 | One short-course project (food safety, meat, cookery) [R14] | – | 2.0 |
| 8 | Box Hill Institute | 3 | None found | **Singapore**; partner campuses in China and elsewhere [R32] | 17.0 |
| 9 | William Angliss Institute | 3 | None found | **Vietnam**; China, Sri Lanka [R13] | 13.0 |
| 10 | South Metropolitan TAFE | 4 | None found | Mauritius (Charles Telfair Campus, since 2005); Abu Dhabi (since 2007); China, India, Kazakhstan. Its Malaysian client (Expro Marine) trained at the Munster campus in Perth [R22][R45][R47] | 22.5 |
| 11 | North Metropolitan TAFE | 4 | None found | Mauritius: Charles Telfair Campus, Graphic Design and Interior Design under offshore delivery agreement [R24] | 22.5 |
| 12 | Kangan Institute | 4 | None found | Knowledge partner, not accredited delivery: ACE Cambodia, Phnom Penh (automotive) and iACE, Gujarat, India; teaching agreements in China [R44][R48][R49] | 13.5 |
| 13 | South Regional TAFE | 5 | None found | None found | 17.0 |
| 14 | Central Regional TAFE | 5 | None found | None found | 0.0 |
| 15 | North Regional TAFE | 5 | None found | None found | 0.0 |

*Data: `data/market/rto_provider_evidence.csv` (tier and ✔/○ status per occupation); scores computed by `code/pipeline/analysis/06_rto_and_streams.py` → `data/outputs/rto/rto_partner_ranking.csv`. Offshore sites (map): `data/market/rto_offshore_sites.csv`.*


![Figure 07. RTO partner ranking: tier, then coverage of the final occupations](../figures/3_delivery_model/07_rto_ranking.png){fig-alt="Figure 07. RTO partner ranking: tier, then coverage of the final occupations" width="100%"}

![Figure 08. Offshore footprint of the ranked RTOs (interactive version: web-apps/RTO_offshore_footprint.html)](../figures/3_delivery_model/08_rto_map.png){fig-alt="Figure 08. Offshore footprint of the ranked RTOs (interactive version: web-apps/RTO_offshore_footprint.html)" width="100%"}

![Figure 09. RTO sites near BSD City](../figures/3_delivery_model/09_rto_jakarta.png){fig-alt="Figure 09. RTO sites near BSD City" width="100%"}

**Recommended shortlist: ranks 1–6.** Together they cover all 9 occupations:
- **Care:** UNE ✔, CDU TAFE ✔.
- **Cooks:** Melbourne Polytechnic ✔, CDU TAFE ✔.
- **Motor Mechanics:** CQU ✔ (heavy/diesel), TAFE Queensland ✔ (light vehicles, EV).
- **Metal trades (fitters, welders):** Holmesglen ○, CQU ○. No provider has direct offshore evidence.
- **Carpenters:** CDU TAFE ✔.
- **Painters:** TAFE Queensland ○, Holmesglen ○. This is the weakest coverage.
- **Chefs** (rank 1 in the occupation ranking): TAFE Queensland ○, Melbourne Polytechnic ○. William Angliss (rank 9) is the only provider with ✔, so the top occupation has no shortlisted provider with direct evidence.

**Caveats on the order:**
- **The strict order puts presence ahead of breadth.** CDU TAFE and TAFE Queensland have the widest coverage and Pacific delivery, but rank 5–6 because their Indonesian work has been project-based. If a criterion is relaxed, they are the first to move up.
- **UNE's program runs with Talent Connect** (Living Well Seniors Communities). This is not a conflict for the BSD City developer. As BSD's landlord and developer, its interest is in occupying land and buildings, so existing operators such as Talent Connect are potential tenants or anchor occupants of a BSD training campus, not competitors.
- **WA-only scenario:** South Metropolitan TAFE (rank 10, the highest-ranked WA provider) becomes the trades partner, subject to the WA conditions in Appendix A.
- **Ties:** South and North Metropolitan TAFE both score 22.5 in tier 4; the tie keeps the order of the evidence table, so either could be listed first.
- **The tiers rest on public evidence.** Whether CQU's Thiess program and Holmesglen's work are still running, and whether TAFE Queensland has an ongoing program in Indonesia, needs confirming.
- **CDU's Indonesian evidence needs checking.** Its tier-2 placement rests on a conference abstract for two Katalis short courses [R16]; no Katalis, IA-Skills Exchange or CDU listing of the courses was found. It is kept at tier 2 pending confirmation from CDU; on its Timor-Leste delivery alone it would be tier 3 (rank 8), below The Gordon.

**Darwin and Perth providers.** Proximity is a real advantage:
- Darwin and Perth are the closest Australian cities to Indonesia, and Perth is only one hour ahead of Jakarta. That makes flying trainers in and running joint assessments cheaper.
- Their home states hold several Tier 1 employers: ARRCS and Voyages in the NT; Civmec and the Pilbara contractors in WA.
- **CDU TAFE** is the only one with a track record inside Indonesia, so it is the strongest proximity candidate.
- The **Perth TAFEs** have strong offshore delivery experience, but none in Indonesia, and their state regulator adds a check.

**Coverage by occupation (best evidence first):**

| Occupation | Candidates with evidence (✔) | Likely, to verify (○) | Gap? |
|---|---|---|---|
| Personal Care Workers, Aged Carers | UNE, CDU TAFE | TAFE Queensland, CQU, Kangan, Box Hill, Holmesglen, Perth TAFEs | Well covered |
| Motor Mechanics (incl. EV, diesel) | TAFE Queensland, CQU (diesel), Kangan, Box Hill | CDU TAFE | Well covered |
| Metal Fitters and Machinists | – | Holmesglen, TAFE Queensland, CQU, CDU TAFE, South Metro TAFE | Plausible, but no offshore evidence yet |
| Welders and Fabricators | – | Holmesglen, TAFE Queensland, CQU, CDU TAFE, South Metro TAFE | Plausible; Programmed's existing welder pipeline may matter more than the RTO |
| Carpenters and Joiners | CDU TAFE | TAFE Queensland, CQU, Holmesglen, Box Hill, Melbourne Polytechnic | Covered onshore; no offshore evidence |
| Painters | – | TAFE Queensland, Holmesglen, Melbourne Polytechnic | **Weakest:** no evidence found |
| Cooks | Melbourne Polytechnic (Bali), William Angliss, CDU TAFE | TAFE Queensland, Box Hill, The Gordon | Well covered, with an existing Indonesian campus |
| Chefs | William Angliss | TAFE Queensland, Melbourne Polytechnic | Covered |


**Delivery streams.** The school has two streams: **Care stream** (no prior paid work required) and **Trades & hospitality stream** (chefs, cooks and trades). The Trades & hospitality stream has two entry routes to the same visa and employers. Route B takes experienced workers and recognises their skills through RPL; its suitability score is 0.50 × final occupation score + 0.25 × Indonesian supply score + 0.25 × shortlisted-RTO evidence, with the three criteria z-standardised across the six scored occupations before weighting so that the coefficients describe their actual influence, and the result re-expressed on the occupation-score scale. Route C trains new entrants, who then need the paid work experience the visa requires; figure 06 shows course length plus that experience. Care is shown as a benchmark: its Certificate III can lead straight to a visa (§2.1). Both are computed by `code/pipeline/analysis/06_rto_and_streams.py`.

![Figure 05. Route B (experienced workers): suitability by occupation](../figures/3_delivery_model/05_streamB.png){fig-alt="Figure 05. Route B (experienced workers): suitability by occupation" width="100%"}

![Figure 06. Route C (trainees): years to visa-ready by occupation](../figures/3_delivery_model/06_streamC.png){fig-alt="Figure 06. Route C (trainees): years to visa-ready by occupation" width="100%"}

**Feasibility enabler: Monash University Indonesia** is in the same BSD building as the project office and hosted the 2026 IA-CEPA workforce skills forum [R18]. It can't issue vocational qualifications, but it could convene partners, give the project access to Victorian TAFE networks (four of the candidates are Victorian), and evaluate a pilot. That makes partnering easier for the project than for a typical new entrant.

**Due diligence the project would need on each candidate:**
- whether it is ASQA-regulated (or willing to move);
- whether the exact qualifications are on its scope (AUR30620, MEM31925, SIT30821, CHC33021, the AURETH units);
- the cost per student offshore;
- trainer availability;
- whether it will run RPL for experienced workers.

---

## 5. Feasibility verdict and open questions

**Verdict: feasible (moderate difficulty).** Option A (partner delivery) is the fastest start. **Option B (an RTO-owned campus inside D-HUB) is the stronger target model**, because 100% ownership lets the RTO control delivery directly and gives the township developer RTOs as tenants. The regulation allows it, partners with Indonesian experience exist, and the project has local enablers: Monash in the same building, brand service centres, and the developer's workplaces.

**Conditions that would decide it (for the project sponsor to confirm, not yet tested by us):**
1. A BSD vocational school willing to host and run English.
2. Workshop space and equipment, for example at a brand service centre.
3. At least one RTO per stream with the right scope, ASQA regulation, and a workable offshore price per student.
4. Sponsoring employers committed before training starts. This is the binding constraint across the whole Talent Hub.
5. Funding for the first cohort, possibly with IA-CEPA Katalis 2.0 co-funding.

## Appendix A. Full partner list with evidence

Key to the last column, "Our 9 occupations": **✔** = evidence found that the provider delivers this qualification (cited); **○** = likely on its scope but not verified; scope must be checked on training.gov.au. Qualifications: Care = CHC33021 Individual Support (Personal Care Workers and Aged Carers); Motor Mechanic = AUR30620 (heavy/diesel: AUR31120); Fitter = Cert III Engineering – Mechanical Trade; Welder/Fabricator = Cert III Engineering – Fabrication Trade; Carpenter = CPC30326 (supersedes CPC30220); Painter = CPC30620; Cook = SIT30821; Chef = SIT40521.

| # | Provider | Streams | Evidence of fit | Possible role | Our 9 occupations |
|---|---|---|---|---|---|
| 1 | **TAFE Queensland** | Automotive and EV, trades, hospitality | Has delivered offshore training (TNE) in Indonesia, East Timor, South Korea, Taiwan and the Middle East [R4]. Worked with IA-CEPA Katalis and Traveloka [R5]. Manages the APTC program, which delivers Australian Cert III–Diploma qualifications in the Pacific [R6]. Received Tesla EV training equipment in 2026 [R7] | Automotive/EV and trades; the APTC model is the closest precedent | ✔ Motor Mechanic [R7][R19] · ○ Fitter, Welder/Fabricator, Carpenter, Painter, Cook, Chef, Care (a large multi-sector TAFE) |
| 2 | **CQUniversity (TAFE division)** | Heavy vehicle and mobile plant mechanics | Has trained Thiess's Indonesian workforce for 32 years; graduates receive a CQU Certificate III that one graduate says he can use to work in Australia [R8] | Automotive and diesel stream; proof the model already works in Indonesia | ✔ Motor Mechanic, heavy/diesel side (Cert III Mobile Technology, delivered in Indonesia) [R8] · ○ Fitter, Welder/Fabricator, Carpenter, Care |
| 3 | **Kangan Institute** (Automotive Centre of Excellence) | EV, automotive | Dedicated EV lab and EV-specific skill sets [R9]. Knowledge partner for the Automotive Centre of Excellence – Cambodia (Phnom Penh, with Cambodia's labour ministry and RMA Cambodia) and for iACE in Gujarat, India (non-accredited automotive courses and teacher training); teaching agreements in China [R44][R48][R49] | EV specialisation units; tier 4 because its offshore roles are design and teacher training rather than accredited delivery, though ACE Cambodia is automotive and in Southeast Asia; check regulator (Victoria) | ✔ Motor Mechanic, including EV units [R9] · ○ Care |
| 4 | **Box Hill Institute** | Automotive and EV | Developing EV skill sets for automotive apprenticeships; delivers in 4 countries [R10] | Alternative EV and automotive partner | ✔ Motor Mechanic, including EV units [R10] · ○ Cook, Carpenter, Care |
| 5 | **Holmesglen Institute** | Electrical, engineering, metal trades | Ran an English training centre with Muhammadiyah 2014–2020 and now delivers electrotechnology with PT ODG at the TSDC facility, East Jakarta [R11][R46] | Welding, fabrication and fitting stream | ○ Fitter, Welder/Fabricator (engineering training in Indonesia [R11]) · ○ Carpenter, Painter, Cook, Care |
| 6 | **Melbourne Polytechnic** | Commercial cookery | Has launched a culinary campus in Bali with IHMS, delivering its commercial cookery curriculum with dual certification [R12] | Cook stream; the closest existing Indonesian model | ✔ Cook (delivered in Bali) [R12] · ○ Chef, Carpenter, Painter |
| 7 | **William Angliss Institute** | Cookery, hospitality | Australia's largest specialist hospitality trainer, with offshore partnerships in China, Sri Lanka and Vietnam [R13] (none in Indonesia yet) | Alternative cook/chef partner looking to enter Indonesia | ✔ Cook (SIT30821), ✔ Chef (SIT40521) [R20] |
| 8 | **The Gordon Institute of TAFE** | Cookery, meat | Completed its first TNE project in Indonesia: food safety and foundational meat preparation and cookery [R14] | Smaller hospitality partner | ○ Cook (its Indonesian project was short courses, not the full Cert III [R14]) |
| 9 | **University of New England (UNE)** | Care (Cert III Individual Support) | Delivers Australian aged care training in Jakarta with Binawan University and Living Well Seniors Communities (Talent Connect) [R15] | Care stream; Talent Connect is a potential BSD tenant or anchor occupant | ✔ Care (Cert III Individual Support, delivered for Indonesian cohorts) [R15] |
| 10 | **CDU TAFE (Darwin)** | Care, trades | Delivers the Cert III in Individual Support offshore in Timor-Leste [R17]. A 2025 conference abstract reports that it co-designed two short courses for Indonesia through Katalis [R16]; no public program listing was found. Closest provider to Indonesia; its NT links match Tier 1 employers ARRCS and Voyages | Care and trades, plus NT employer links | ✔ Care (offshore in Timor-Leste) [R17] · ✔ Carpenter, ✔ Cook [R21] · ○ Motor Mechanic, Fitter, Welder/Fabricator |
| 11 | **South Metropolitan TAFE (Perth)** | Trades, automotive, hospitality, resources | Offshore third-party delivery since 2005 (Mauritius) and 2007 (Abu Dhabi); offshore experience in China, India and Kazakhstan [R22]. Its Malaysian client Expro Marine sent staff to train at the Munster campus in Perth, not offshore [R47]. No Indonesian project found. Registered with WA's regulator (TAC), not ASQA [R23][R25]. Offshore delivery appears to stay within TAC registration because offshore students are neither interstate nor student-visa holders, the two triggers for ASQA; this is our reading and needs confirming with TAC. WA TAFEs need the WA Minister's approval before signing an overseas contract [R26] | Trades partner for WA employers (Civmec, Pilbara contractors) | ○ Motor Mechanic, Fitter, Welder/Fabricator, Carpenter, Painter, Cook, Chef, Care (large multi-sector TAFE) |
| 12 | **North Metropolitan TAFE (Perth)** | Trades, construction, hospitality | Holds an offshore delivery agreement at Charles Telfair Campus, Mauritius (Graphic Design and Interior Design) [R24]; no Indonesian project found | Back-up WA partner | ○ as for South Metropolitan TAFE |
| 13 | **South Regional TAFE (Bunbury)** | Care, cookery | International students taught in Australia only (TAFE International WA); its international course list includes Individual Support and Cookery | Listed for completeness; no offshore delivery found | ✔ Care, ✔ Cook (Australian scope, onshore only) |
| 14 | **Central Regional TAFE (Geraldton)** | Multi-sector | No offshore delivery found (TAFE International WA) | Listed for completeness | – |
| 15 | **North Regional TAFE (Karratha)** | Multi-sector | No offshore delivery found (TAFE International WA) | Listed for completeness | – |

---

## Sources

- R1. ASQA, Keep delivery locations updated; Add or remove training products. https://www.asqa.gov.au/node/189
- R2. DFAT, IA-CEPA outcomes: skills development. https://www.dfat.gov.au/trade/agreements/in-force/iacepa/outcomes-documents/outcomes-skills-development
- R3. Australian Embassy Indonesia, Katalis 2.0 launch, 13 Jul 2026. https://indonesia.embassy.gov.au/jakt/MR26_044.html
- R4. TAFE Queensland, Transnational education. https://tafeqld.edu.au/international/transnational-education
- R5. The PIE News, TAFE Queensland explores new horizons. https://thepienews.com/transnational-education-tafe-queensland-explores-new-horizons/
- R6. TAFE Queensland, Work with us (APTC). https://tafeqld.edu.au/information-for/international-agents-and-partners/global-engagement/Work-with-us.html
- R7. TAFE Queensland, Practical EV training at Toowoomba, 2026. https://tafeqld.edu.au/news-and-events/news/2026/practical-ev-training-gets-a-boost-at-tafe-queensland-s-toowoomb
- R8. CQUniversity, Training boosts Thiess' Indonesian workforce 32 years on. https://www.cqu.edu.au/news/1179403/cqus-training-continues-to-boost-thiess-indonesian-workforce-32-years-on
- R9. Kangan Institute, Upskilling in EVs. https://www.kangan.edu.au/study-with-us/our-blog/Why-Upskilling-in-Electric-Vehicles-is-Critical-for-Australian-Mechanics
- R10. Victorian Government, Box Hill Institute clean economy prospectus. https://www.vic.gov.au/training-clean-economy-tafe/box-hill-institute
- R11. Holmesglen, International projects: Indonesia. https://www.holmesglen.edu.au/about-us/our-institute/partners-and-projects/international-projects/indonesia
- R12. Study Melbourne, Growing education partnerships with Indonesia. https://studymelbourne.vic.gov.au/news/growing-education-partnerships-with-indonesia
- R13. William Angliss Institute, About. https://angliss.edu.au/about
- R14. Study Melbourne, The Gordon's first TNE project in Indonesia. https://studymelbourne.vic.gov.au/news/delivery-of-the-gordons-first-ever-transnational-education-tne-project-in-indonesia
- R15. Australian Embassy Indonesia, Prosperity Exhibition, 6 Aug 2025. https://indonesia.embassy.gov.au/jakt/MR25_070.html
- R16. TAFE Directors Australia Convention 2026 abstract, CDU TAFE Katalis. https://tda-convention-2025.p.asnevents.com.au/tracks/6138/abstract/132469
- R17. CDU, TAFE launches transnational training in Timor-Leste. https://www.cdu.edu.au/news/charles-darwin-university-tafe-launches-transnational-training-timor-leste
- R18. Monash University, Australia Update 2026 at BSD City. https://www.monash.edu/news/articles/monash-university,-indonesia-hosts-australia-update-2026-to-advance-workforce-skills-under-ia-cepa
- R19. TAFE Queensland, Frizelle Sunshine Automotive case study (AUR Cert IIIs delivered). https://tafeqld.edu.au/employers/case-studies/frizelle-sunshine-automotive
- R20. William Angliss Institute, International course guide 2026 (SIT30821, SIT40521). https://www.angliss.edu.au/siteassets/pdf-files/publications/international_course_guide_2026.pdf
- R21. CDU TAFE, course catalogue (CPC30220 Carpentry, SIT30821 Commercial Cookery, CHC33021 Individual Support). https://www.cdu.edu.au/study/redirect/cdu-tafe-course-catalogue
- R22. South Metropolitan TAFE, International partnerships and projects; partner profiles. https://www.southmetrotafe.wa.edu.au/international-partnerships-and-projects
- R23. WA Government, Training Accreditation Council's jurisdiction. https://www.wa.gov.au/service/education-and-training/vocational-education/training-accreditation-councils-jurisdiction
- R24. North Metropolitan TAFE, Industry. https://northmetrotafe.wa.edu.au/employers-and-industry/industry
- R25. training.gov.au, RTO 52787 South Metropolitan TAFE (registration manager: WA TAC). https://training.gov.au/Organisation/AjaxDetailsLoadSummary/94d82c7a-874c-4b40-8ab5-60449f4eee1b?tabIndex=0
- R26. WA DTWD, Ministerial guidelines for international commercial activities of TAFE colleges, 2026. https://www.wa.gov.au/system/files/2026-10/dtwd-ministerial-guidelines-for-international-commercial-activities-of-tafe-colleges-2026.pdf
- R27. Migration Amendment (2024 Measures No. 1) Regulations 2024, Explanatory Statement (Skills in Demand visa; work experience reduced to 1 year within 5 years). https://legislation.gov.au/F2024L01585/asmade/2024-12-06/es/original/pdf
- R28. One Planet Migration Law, Key requirements for 482 SID applicants (experience met at lodgement; unpaid work excluded). https://oneplanetmigrationlaw.com.au/?p=2482
- R29. Department of Health, Aged Care Industry Labour Agreement webinar slides (2023); Mondaq, Aged Care Labour Agreement (no post-qualification experience for 482). https://www.health.gov.au/sites/default/files/2023-08/aged-care-industry-labour-agreement-webinar-slides.pdf ; https://mondaq.co.uk/australia/work-visas/1332612/
- R30. Trades Recognition Australia, Offshore Skills Assessment Program Applicant Guidelines (Pathways 1 and 2, employment requirements). https://www.tradesrecognitionaustralia.gov.au/download/170/offshore-skills-assessment-program-guidelines/872/offshore-skills-assessment-applicant-guidelines/docx
- R31. TAFE Queensland, Indonesian students study marketing virtually, 2022. https://tafeqld.edu.au/news-and-events/news/2022/indonesian-students-study-marketing
- R32. Box Hill Institute, Global partners. https://www.boxhill.edu.au/study-with-us/global-partners/ ; Health Times, Box Hill Institute profile (Singapore and other licensed partners). https://healthtimes.com.au/institute-profile-details/box-hill-institute-cc/299
- R33. RAILS, PR through the Aged Care Industry (skills assessment only where the qualification was completed overseas), Nov 2023 and Jul 2025. https://www.rails.org.au/sites/default/files/2025-07/25.07.01%20PR%20through%20Aged%20Care%20Industry.pdf
- R34. Benchmark case study: ARRCS and Talent Connect, from The Weekly SOURCE and the Australian Embassy Indonesia.
- R35. Government Regulation (PP) 38/2024 on KEK Edukasi, Teknologi dan Kesehatan Internasional Banten (59.68 ha; activities include education), https://peraturan.go.id/files/pp-no-38-tahun-2024.pdf ; The Jakarta Post, D-HUB SEZ BSD City (60 ha, declared 7 Oct 2024), https://www.thejakartapost.com/adv/2025/09/10/d-hub-sez-bsd-city-drives-indonesias-4-strategic-sectors
- R36. Federal Register of Legislation, Outcome Standards for NVR Registered Training Organisations Instrument 2025. https://www.legislation.gov.au/F2025L00354
- R37. Federal Register of Legislation, Compliance Standards for NVR Registered Training Organisations and Fit and Proper Person Requirements Instrument 2025. https://www.legislation.gov.au/F2025L00355
- R38. ASQA, Add or remove training products (change of scope). https://www.asqa.gov.au/for-providers/manage-registration/change-scope-registration/change-rto-scope/add-or-remove-training-products
- R39. VRQA, Memorandum of Understanding for VET Regulators, Feb 2025. https://www2.vrqa.vic.gov.au/sites/default/files/2025-02/MoU-for-VET-Regulators-signed-TAC-Feb-2025-ASQA-CEO-signed.pdf
- R40. DEWR, International education and managed growth arrangements for 2027: transnational VET education. https://www.dewr.gov.au/international-skills-engagement/resources/international-education-and-managed-growth-arrangements-2027-transnational-vet-education
- R41. Department of Education, Fact sheet: changes to offshore education delivery. https://www.education.gov.au/download/19887/fact-sheet-changes-offshore-education-delivery/43859/document/pdf
- R42. JDIH Kemnaker, Peraturan Menteri Ketenagakerjaan Nomor 14 Tahun 2025. https://jdih.kemnaker.go.id/peraturan/detail/2790/peraturan-menteri-ketenagakerjaan-nomor-14-tahun-2025
- R43. KBLI.co.id, KBLI 85571: Private technical vocational training. https://kbli.co.id/85571
- R44. Kangan Institute, Named one of the best 50 vocational colleges in Asia Pacific (offshore delivery in China and India). https://www.kangan.edu.au/news-and-resources/news/kangan-institute-named-one-of-the-best-50-vocational-colleges-in-asia-pacific
- R45. South Metropolitan TAFE, Charles Telfair Campus, Mauritius. https://www.southmetrotafe.wa.edu.au/charles-telfair-campus
- R46. TSDC, Technical Skill Development Centre course (Holmesglen × PT ODG, East Jakarta). https://tsdc.co.id/course/
- R47. South Metropolitan TAFE, Oil and Gas Process Engineering capability statement (2020; Expro Marine staff trained at the Munster campus). https://www.southmetrotafe.wa.edu.au/sites/default/files/2020-09/SMT026-20%20ACEPT%20CS-update.pdf
- R48. Kangan Institute, Kangan Institute partners with Cambodia to launch the Automotive Centre of Excellence – Cambodia (2026). https://www.kangan.edu.au/news-and-resources/news/kangan-institute-partners-with-cambodia-to-launch-the-automotive
- R49. Kangan Institute, Indian Government delegation visits Kangan Institute (iACE partnership). https://www.kangan.edu.au/news-and-resources/news/indian-government-delegation-visits-kangan-institute

---

# Part 3 · Indonesian overseas worker pool

*(Supporting analysis for the report §1.4 — prepared 10 December 2026.)*

## Indonesian Nationals Working Overseas: Employment & Occupation Breakdown (Top Destinations)

*Prepared: 10 December 2026 | Supporting analysis for BSD City Talent Hub (WS2 §2.4.4)*  
*Scope: Global occupation breakdown of Indonesian Migrant Workers (PMI) plus country-by-country employment profiles for the top 5 overseas destinations outside Australia and Japan (**Taiwan, Hong Kong, Malaysia, Singapore, South Korea**), with **Saudi Arabia** included as #6/Middle East context.*

---

### Executive Summary

* **Most popular occupation overall:** **House Maid / Domestic Worker** is the single largest occupation for Indonesians working overseas, accounting for **100,096 placements (33.7%)** on its own and **119,213 placements (40.1%)** when combined with related household roles (`Domestic Worker`, `Housekeeper & Family Cook`, `Baby Sitter`) in BP2MI's 2024 official dataset (total: **297,434** placements).
* **Second most popular cluster:** **Caregiving / Aged Care** accounts for **59,825 placements (20.1%)** (`Caregiver`, `Elderly Caretaker`, `Care Worker`, `Nursing Home`, `Female Caregiver`).
* **Combined household & care dominance:** Together, domestic work and caregiving represent **~60.2% (~179,000/yr)** of all officially registered Indonesian overseas placements. Preliminary full-year **2025 KP2MI data (296,948 placements)** confirms the same profile: **63.1% female** and **~72.5% employed by individual households** rather than corporate employers, generating roughly **US\$17.2 billion (Rp 288 trillion)** in remittances.
* **Sharp bifurcation by destination:**
  * **Informal / Household-dominated markets:** **Hong Kong** (99.7% informal flows; >90% of Indonesian stock are Foreign Domestic Helpers) and **Singapore** (99.5% informal flows — structurally driven by Singapore MOM rules excluding Indonesia from non-domestic Work Permits).
  * **Mixed Care + Industrial markets:** **Taiwan** (~60–65% Social Welfare caregivers, ~35–40% Productive Industries manufacturing/fishing/agriculture) and **Malaysia** (broadest multi-sector spread: plantation, domestic work, construction, female-only manufacturing, and services).
  * **Formal Industrial / Trade markets:** **South Korea** (99.8% formal, 96.5% male via G-to-G EPS: manufacturing, fishing/vessel crew, and newly expanded shipbuilding) — mirroring **Japan** (99.96% formal) as a verifiable returnee pool for skilled trades.

---

### 1. Overall Occupation Breakdown (BP2MI 2024 Official Placements)

Source: BP2MI, *Laporan Publikasi Data PMI Januari s.d. Desember 2024* (p. 27, extracted 1 Jan 2025; workspace file: `data/indonesia/placements_by_occupation_2024.csv`).

| Occupation Cluster | BP2MI Job Titles Included | 2024 Placements | Share of Total |
| :--- | :--- | ---: | ---: |
| **1. Domestic / Household Work** | **House Maid (100,096)**, Domestic Worker (10,714), Housekeeper & Family Cook (4,728), Baby Sitter – Informal (3,675) | **119,213** | **40.1%** |
| **2. Caregiving / Aged Care** | **Caregiver (52,029)**, Elderly Caretaker – Informal (3,833), Care Worker (1,562), Nursing Home (1,467), Female Caregiver (934) | **59,825** | **20.1%** |
| **3. Manufacturing & General Factory** | Worker (22,527), Operator Production (8,443), Manufacturing Worker (6,700), Operator (1,232), General Labour (641), Fitter (587) | **40,130** | **13.5%** |
| **4. Plantation & Agriculture** | Plantation Worker (20,665), Harvester (1,952), Agriculture (1,203) | **23,820** | **8.0%** |
| **5. Construction** | Construction Worker | **8,699** | **2.9%** |
| **6. Maritime & Fishing** | Fisherman (4,135), Ships Engineers (1,557) | **5,692** | **1.9%** |
| **7. Hospitality & Personal Services** | Spa Therapist (1,918), Waiter (1,069), Bus Boy (456), Office & Facility Cleaner (195) | **3,638** | **1.2%** |
| **8. Other (`Lainnya`)** | Nurses, chefs, corporate technicians, drivers, misc. skilled/formal roles | **36,417** | **12.2%** |
| **TOTAL** | | **297,434** | **100.0%** |

---

### 2. Master Comparison Across Top Destinations (Flows vs. Host-Country Stock)

Sources: BP2MI/Kemnaker Satudata 2024 (`13_migrant_worker_placements_2024.csv`), KP2MI full-year 2025 placement release, and host-country immigration/labour ministries (detailed in Section 3).

| 2025 Rank | Destination | KP2MI 2024 Flows | KP2MI 2025 Flows | YoY Change | Formal % (2024) | Female % (2024) | Est. Host-Country Stock (2024–25) | #1 Most Popular Occupation |
| :---: | :--- | ---: | ---: | ---: | ---: | ---: | :--- | :--- |
| **1** | **Taiwan** | 84,581 | **89,960** | +6.4% | 58.8% | 66.8% | **~315,000–324,000** (MOL valid permits) | **Home & Institutional Caregiver** (~60–65% of stock) |
| **2** | **Hong Kong** | 99,773 | **76,157** | -23.7% | 0.3% | 99.7% | **155,577** (end-2024) → **163,718** (end-2025 FDHs) | **Foreign Domestic Helper / Maid** (>90% of stock; 99.7% of flows) |
| **3** | **Malaysia** | 51,723 | **54,434** | +5.2% | 76.3% | 39.4% | **~551,000–596,000** documented PLKS (+ large irregular stock) | **Plantation Worker** (formal) & **Domestic Helper** (informal) |
| *4* | *Japan (benchmark — already in report)* | *12,720* | *19,970* | *+57.0%* | *99.96%* | *38.7%* | *SSW + TITP (see report §2.1.5 & §2.4)* | *Aged care, manufacturing, food processing, construction* |
| **5** | **Singapore** | 10,819 | **15,621** | +44.4% | 0.5% | 99.9% | **~150,000–160,000** est. by KBRI (~50k–86k registered) | **Migrant Domestic Worker (MDW)** (99.5% of registered flows) |
| **6** | **South Korea** | 10,750 | **7,448** | -30.7% | 99.8% | 3.5% | **~63,000–77,000** total residents (mostly EPS E-9/E-10) | **Manufacturing / Factory Worker (E-9)**, then Fishing & Shipbuilding |
| **7** | **Saudi Arabia** *(bonus)* | 7,759 | *n/a* | *n/a* | 98.0%* | 35.5%* | *Hundreds of thousands (large irregular stock)* | **Hospitality, Nurses/Healthcare, Drivers** (formal); **Domestic** (irregular) |
| *—* | *Australia (benchmark — already in report)* | *2 (BP2MI)* | *—* | *—* | *100.0%* | *0.0%* | *2,696 primary Subclass 482 holders (report §2.4.4)* | *Hospitality/cooks, trades, care (direct hires bypass BP2MI)* |

*\*Note on Saudi Arabia: BP2MI's 98.0% formal share reflects Indonesia's 2015 moratorium on domestic-worker placements. DPR/KP2MI still recorded ~25,000 irregular departures in 2024.*

---

### 3. Country-by-Country Employment Breakdown

#### 3.1 Taiwan (#1 in 2025 Flows | #2 in Stock)
* **Volume & share:** Overtook Hong Kong as Indonesia's top annual destination in 2025 (**89,960 placements**, 30.3% of all Indonesian placements; up from 84,581 in 2024). According to **Taiwan's Ministry of Labor (MOL)**, Indonesia is Taiwan's **largest source country for migrant workers**, with valid permits reaching **~314,751 to ~324,000** across 2024–2025 (~37% of Taiwan's ~860,000 total foreign workforce).
* **BP2MI 2024 channel split:** 49,771 formal (58.8%) vs. 34,810 informal (41.2%); 56,515 female (66.8%) vs. 28,066 male (33.2%). *(BP2MI logs institutional caregivers, factory operators, and fishing crews as formal; home-based caregivers as informal.)*
* **Host-country sector breakdown (Taiwan MOL):**
  * **Social Welfare (Home & Institutional Caregivers / Domestic Helpers): ~60–65% (~185,000–200,000 workers).** Unlike Vietnam and the Philippines (which skew heavily toward factories), Indonesians form the backbone of Taiwan's eldercare system — representing **~75–83% of all foreign caregivers** in Taiwan.
  * **Productive Industries (Manufacturing, Fishing/Crew, Construction, Agriculture): ~35–40% (~110,000–125,000 workers).** Roughly **~90,000** Indonesian workers are employed in **manufacturing** (concentrated in metal products, food processing, machinery, and electronics components), with the remainder in fishing crews, agriculture, and construction.
* **Wage & retention context:** Manufacturing workers fall under Taiwan's Labor Standards Act (minimum monthly wage raised to NT\$28,590 in Jan 2025), whereas household caregivers operate under separate baseline guidelines (~NT\$20,000 base; ~NT\$23,800–24,200 average earnings with overtime/allowances). Crucially, Taiwan's **Long-Term Retention / Intermediate Skilled Manpower** program allows experienced 6+ year Indonesian caregivers and factory technicians to convert out of cumulative year caps — making Taiwan a direct competitor for experienced Indonesian aged-care and industrial workers.

---

#### 3.2 Hong Kong (#2 in 2025 Flows | #3 in Stock)
* **Volume & share:** Ranked **#1 in 2024 (99,773 placements)** and **#2 in 2025 (76,157)**. Official **Hong Kong Immigration Department** stock records **155,577** Indonesian Foreign Domestic Helpers (FDHs) at end-2024 (**42.28%** of all 367,971 FDHs, second only to the Philippines), growing to **163,718** by end-2025.
* **BP2MI 2024 channel split:** **99,468 informal (99.7%)** vs. **305 formal (0.3%)**; **99,479 female (99.7%)**.
* **Host-country sector breakdown (HK Immigration Dept & 2021 Census Thematic Report on Ethnic Minorities):**
  * **Foreign Domestic Helpers (live-in housekeeping, childcare, and elderly care under Standard Employment Contract ID 407): ~90–92% of all Indonesian nationals living in Hong Kong** (and virtually 100% of registered labour migration).
  * **Non-domestic / General Employment Policy (GEP) & other: <10%.** Hong Kong's labour importation regime restricts non-domestic low-skilled foreign labour, and Indonesian approvals under the professional GEP stream are statistically marginal (suppressed/grouped under "Others" in C&SD cross-tabulations; primarily tertiary students, family dependants, and small-scale retail/community/hospitality roles).

---

#### 3.3 Malaysia (#3 in Flows | #1 in Total Overseas Stock)
* **Volume & share:** Consistently **#3 in annual placements** (**51,723 in 2024**; **54,434 in 2025**), and **#1 globally by total stock of Indonesian workers**, with **~551,337–595,811 documented PLKS permit holders** (per Malaysian Immigration / MOHR and KBRI Kuala Lumpur — ~24% of Malaysia's ~2.13M active registered foreign workforce, second only to Bangladesh), plus a large undocumented population.
* **BP2MI 2024 channel split:** **39,441 formal (76.3%)** vs. **12,282 informal (23.7%)**; **31,342 male (60.6%)** vs. 20,381 female (39.4%).
* **Host-country eligibility & sector breakdown (MOHR / KDN / Immigration & World Bank / ILO):**
  * Unlike Singapore or Hong Kong, Malaysia legally allows Indonesians across **all 6 approved low-to-semi-skilled PLKS sectors**, with one notable gender rule: **Indonesian manufacturing PLKS permits are restricted to female workers**.
  * *Data limitation:* Malaysia's MOHR/KDN routinely publishes aggregate foreign worker totals by sector (~2.13M total: Manufacturing ~29%, Construction ~28%, Services ~18%, Plantation ~12%, Agriculture ~7%, Domestic Helpers ~5%) and by nationality separately, rather than a regular public Nationality × Sector matrix.
  * **Sectoral profile for Indonesian workers:**
    1. **Plantation & Agriculture (oil palm, rubber):** Historically the largest formal employer of Indonesian men (historically 177,000+ documented; core workforce in Peninsular and Sabah/Sarawak estates, driving the 20,665 `Plantation Worker` placements in BP2MI 2024).
    2. **Domestic Work (*Pembantu Rumah Asing*):** Indonesians have historically accounted for **~70–90%** of foreign maids in Malaysia (accounting for most of BP2MI's 12,282 informal placements in 2024).
    3. **Construction:** Major formal employer of Indonesian male general and trade labour (competing with Bangladeshi and Myanmar workers).
    4. **Manufacturing (light manufacturing, electronics, food processing):** Moderate-to-high share, staffed by **female** Indonesian workers.
    5. **Services (hospitality, cleaning, retail):** Moderate share.

---

#### 3.4 Singapore (#5 in Flows | #4 in Stock)
* **Volume & share:** Ranked **#5 in both 2024 (10,819)** and **2025 (15,621 — up +44.4% YoY)**. KBRI Singapura estimates **~150,000–160,000 Indonesian workers** reside in Singapore (though only ~50,000–86,000 are logged in embassy registries due to direct-hire and agency renewal tracking gaps).
* **BP2MI 2024 channel split:** **10,761 informal (99.5%)** vs. **58 formal (0.5%)**; **10,809 female (99.9%)**.
* **Host-country policy rule & breakdown (Singapore Ministry of Manpower — MOM):**
  * **Migrant Domestic Workers (MDWs): ~99.5% of registered placements and the vast majority of total stock.** Out of Singapore's **301,600 MDWs** at end-2024 (**316,900** at end-2025), Indonesians represent roughly half (~150,000).
  * **Why Indonesia has virtually zero non-domestic Work Permit workers in Singapore:** Under **MOM's Approved Source Country lists**, **Indonesia is ONLY approved for Migrant Domestic Worker (MDW) Work Permits**. Indonesia is **excluded** from Work Permits in **Construction, Marine Shipyard, Process, Manufacturing, and Services** (which draw from Malaysia, PRC, North Asian Sources [HK, Macau, South Korea, Taiwan], and Non-Traditional Sources [India, Sri Lanka, Thailand, Bangladesh, Myanmar, Philippines, Bhutan, Cambodia, Laos]).
  * **Skilled / professional non-domestic workers (S Pass & Employment Pass):** Open to all nationalities — Indonesian nurses/allied health staff, technicians, hospitality supervisors, engineers, and finance/tech professionals enter on **S Pass** or **Employment Pass** visas and **bypass BP2MI entirely** (mirroring Australia's Subclass 482 direct-hire pattern).

---

#### 3.5 South Korea (#6 in Flows | Formal Industrial Benchmark)
* **Volume & share:** Ranked **#6 in both 2024 (10,750)** and **2025 (7,448)** — the 2025 decline reflects South Korea trimming its overall national E-9 quota from **165,000 (2024)** to **130,000 (2025)**. Official MOJ/MOFA figures place total Indonesian residents in South Korea at **~63,000–77,000** entering 2025, predominantly **Employment Permit System (EPS)** workers.
* **BP2MI 2024 channel split:** **10,732 formal (99.8%)** vs. **18 informal (0.2%)**; **10,375 male (96.5%)** vs. 375 female (3.5%). Almost entirely managed **Government-to-Government (G-to-G)** by KP2MI/BP2MI and HRD Korea.
* **Host-country sector breakdown (Korea MOJ / MOEL / HRD Korea):**
  * South Korea does **not** import Indonesian domestic helpers. Indonesian workers are concentrated in three formal blue-collar/technical streams:
    1. **Manufacturing (E-9 visa):** **#1 occupation by a wide margin** (absorbs the majority of Indonesian EPS slots; nationally manufacturing accounted for 72,000 of 130,000 E-9 slots in 2025).
    2. **Fishing & Maritime Crew (E-9 land-based fishery & E-10 vessel crew):** **#2 occupation** (hundreds to 1,000+ placements/yr; requires Basic Safety Training / BST).
    3. **Shipbuilding (E-9 — expanded in 2024):** Newly integrated priority sector for Indonesian EPS-TOPIK applicants to address Korean shipyard shortages (welding, metal fabrication, fitting, painting).
    4. **Other EPS sectors:** Smaller/emerging allocations in agriculture/livestock, construction, and hospitality/services.

---

#### 3.6 Bonus: Saudi Arabia (#7 in 2024 Flows — Middle East Context)
* **Volume & channel:** Recorded **7,759 formal placements in 2024** (**7,602 formal [98.0%]** vs. 157 informal [2.0%]; 64.5% male).
* **Moratorium distortion:** Indonesia has maintained a **moratorium on domestic-worker placements to Saudi Arabia since 2015**. Consequently, official BP2MI channels skew almost exclusively toward formal **hospitality, healthcare/nurses, facility/cleaning services, and drivers**, while DPR/KP2MI still recorded roughly **~25,000 irregular departures in 2024** (predominantly domestic workers) on top of a large legacy irregular stock.
* **2025 policy shift:** Indonesia began negotiating a phased lift of the moratorium linked to Saudi labour reforms (*Musaned* digital contracts and *Kafala* reforms), with proposed bilateral quotas reportedly including **200,000–250,000 formal-sector slots** (highlighting **nurses and hospitality**) alongside domestic roles.

---

### 4. Strategic Implications for the BSD City Talent Hub

1. **Two structurally distinct overseas pools:**
   * **Informal Household Pool (Hong Kong, Singapore, Taiwan home-care, Malaysia domestic):** Massive scale (~60% of official PMI flows), overwhelmingly female, but household employment is poorly documented and rarely satisfies Australian skills-assessor evidence rules (ANMAC, Community Work Australia, TRA). Best treated as a **Cert III aged-care retraining / entry pool** (leveraging overseas resilience and English exposure in Hong Kong and Singapore), not direct experienced hires.
   * **Formal Industrial & Trade Pool (South Korea EPS, Japan SSW, Taiwan Manufacturing/Institutional Care, Malaysia Formal):** Smaller share of total placements, **but far higher transferability into Australia's Skilled Route B** — workers hold verifiable corporate contracts, formal payroll records, and hands-on industrial/metal/shipbuilding/institutional-care experience.
2. **South Korea EPS returnees parallel Japan SSW returnees:** Alongside Japan's SSW (i) 5-year cap (already profiled in report §2.4.5), South Korea's E-9 EPS produces a recurring cohort of formally documented Indonesian manufacturing, metalworking, and shipbuilding returnees in their late 20s and early 30s — directly relevant to the Talent Hub's metal-trades and construction pipelines.
3. **Taiwan is Australia's primary competitor for Indonesian aged-care supply:** With ~185k–200k Indonesian caregivers already in-country and an active *Intermediate Skilled Manpower* retention pathway removing stay limits, Taiwan absorbs the largest share of Indonesia's caregiving pipeline today.
4. **The "skilled-visa bypass" repeats across advanced destinations:** Just as direct Subclass 482 hires to Australia (2,696 primary holders) bypass BP2MI (which logged only 2 Australian placements in 2024), skilled Indonesian workers in **Singapore** (S Pass / Employment Pass) and **Hong Kong** (GEP) similarly bypass KP2MI's migrant-worker channel.

---

### 5. Data Sources & Notes

* **Indonesia (KP2MI / BP2MI):**
  * BP2MI, *Laporan Publikasi Data PMI Januari s.d. Desember 2024* (p. 27) — workspace file `data/indonesia/placements_by_occupation_2024.csv`.
  * Kemnaker Satudata / BP2MI 2024 destination, scheme, formal/informal, and sex dataset — workspace file `data/indonesia/13_migrant_worker_placements_2024.csv`.
  * KP2MI full-year 2025 placement release (296,948 total placements; country totals reported via GoodStats / Antara / RRI / KP2MI releases).
* **Taiwan:** Ministry of Labor (MOL) / Workforce Development Agency (WDA) foreign worker statistics (Productive Industries vs. Social Welfare tables) and Long-Term Retention / Intermediate Skilled Manpower program releases (2024–2025).
* **Hong Kong:** Immigration Department (ImmD) Foreign Domestic Helper statistics (end-2024 & end-2025) and Census and Statistics Department (C&SD) *2021 Population Census – Thematic Report: Ethnic Minorities*.
* **Malaysia:** Ministry of Human Resources (KESUMA/MOHR), Immigration Department of Malaysia (JIM) PLKS guidelines, KBRI Kuala Lumpur statements (2024–2025), World Bank, and ILO Malaysia migration reports.
* **Singapore:** Ministry of Manpower (MOM) Foreign Workforce Numbers (MDW stock 2024–2025) & Approved Source Country sector guidelines (`mom.gov.sg`); KBRI Singapura / KP2MI registration gap briefings.
* **South Korea:** Ministry of Justice (MOJ) / Ministry of Foreign Affairs (MOFA) foreign resident statistics, Ministry of Employment and Labor (MOEL) EPS E-9/E-10 annual quotas (2024–2025), and KP2MI/BP2MI G-to-G Korea placement releases.
* **Saudi Arabia:** DPR RI, Kemenko PMK, Setneg, and KP2MI statements on the 2015 moratorium, 2024 irregular flows, and 2025 bilateral quota negotiations.
