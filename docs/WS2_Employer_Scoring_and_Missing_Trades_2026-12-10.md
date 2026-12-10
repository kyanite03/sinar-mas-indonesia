# WS2 Employer Scoring, Unmapped Trades Search & Open Confirmations (10 Dec 2026)

_Prepared against `data/australia/home-affairs/labour_agreements_current_2026-09-30.json` (6,382 active records, current at 30 Sep 2026), Appendix E.4 scoring methodology, and targeted web verification on 10 December 2026. Ready to merge into `code/pipeline/analysis/04_employers.py`, §2.5 / §1.5, and Appendix E._

---

## 1. Aged Care Employer Scoring (Appendix E.1 & `04_employers.py`)

### Rubric Calibration (Exact Appendix E.4 Formula)
From Appendix E.4, each employer is rated **1–5** on five weighted criteria:
$$\text{Score} = (0.25\,D + 0.25\,S + 0.20\,C + 0.20\,O + 0.10\,\text{SEA}) \times 20 = 5D + 5S + 4C + 4O + 2\text{SEA}$$

Verified against existing scored benchmarks in Appendix E.1–E.2:
- **Programmed (96, Tier 1):** `5 / 5 / 4 / 5 / 5` → `25 + 25 + 16 + 20 + 10 = 96`
- **Accor ANZ (94, Tier 1):** `5 / 5 / 4 / 5 / 4` → `25 + 25 + 16 + 20 + 8 = 94`
- **Civmec (92, Tier 1; rose from 87 when Home Affairs LAs confirmed):** `5 / 5 / 4 / 5 / 3` → `25 + 25 + 16 + 20 + 6 = 92`
- **ARRCS (91, Tier 1):** `4 / 5 / 4 / 5 / 5` → `20 + 25 + 16 + 20 + 10 = 91`
- **Curtin Heritage Living (71, Tier 3 override):** `3 / 4 / 3 / 5 / 2` → `15 + 20 + 12 + 20 + 4 = 71`

Tier cutoffs: **Tier 1** ≥ 90; **Tier 2** 70–89; **Tier 3** < 70 (or judgement override, as for Curtin Heritage Living).

### All 13 Aged Care Employers — Verified Register Holdings & 100-Point Scores

| Rank | Employer | Verified Home Affairs Register Holding(s) (as at 30 Sep 2026) | D (25%) | S (25%) | C (20%) | O (20%) | SEA (10%) | Score | Tier | Notes / Evidence |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | **BaptistCare (NSW/ACT, WA)** | `BAPTISTCARE NSW & ACT`: Industry – Aged Care (11 Jan 2024–10 Jan 2029); `BAPTISTCARE WA LIMITED`: Industry – Aged Care (14 Jul 2025–13 Jul 2030) | 5 | 5 | 4 | 5 | 4 | **94** | **1** | Post-merger national provider (12,000+ staff across NSW/ACT, WA, VIC, SA, TAS); names Filipino & Indonesian staff in Modern Slavery Statement [132] + Indonesian carer story [133]. SEA=4 (vs ARRCS=5) because offshore Indonesian pipeline not yet confirmed. |
| 2 | **Estia Health** (`ESTIA INVESTMENTS PTY. LTD.`) | **4 active agreements:** Industry – Aged Care (31 Jan 2024–30 Jan 2029); SA Regional DAMA (04 Nov 2022–03 Nov 2027); Company Specific (31 May 2024–30 May 2029); Skilled Refugee Pilot (30 Sep 2024–29 Sep 2029) | 5 | 5 | 4 | 5 | 4 | **94** | **1** | **Major upgrade from long-list.** ~100 homes across VIC/NSW/QLD/SA; dedicated overseas applications portal [201]; 20 Indonesia-linked staff on LinkedIn. Strongest multi-route sponsor footprint in care. |
| 3 | **Opal HealthCare** (`DPG SERVICES PTY LTD`) | Industry – Aged Care (14 Feb 2024–13 Feb 2029); South West DAMA (25 Jul 2024–24 Jul 2029; SW DAMA not renewed past Dec 2026) | 5 | 5 | 5 | 4 | 3 | **92** | **1** | Australia's largest private residential operator (~150 homes post-BlueCross); 220 sponsorships in 2025 [135] (C=5). O=4 because published sponsorships emphasise overseas nurses [136]; confirm offshore Cert III carer use. 9 Indonesia-linked staff on LinkedIn. |
| 4 | **Calvary** (`LITTLE COMPANY OF MARY HEALTH CARE LIMITED`) | Industry – Aged Care (18 Jul 2024–17 Jul 2029); Skilled Refugee Pilot (30 Apr 2026–29 Apr 2031) | 5 | 5 | 4 | 5 | 3 | **92** | **1** | ~57+ aged care homes nationally plus hospitals; dedicated international recruitment program [137]; 14 Indonesia-linked staff on LinkedIn. |
| 5 | **ARRCS** (`AUSTRALIAN REGIONAL AND REMOTE COMMUNITY SERVICES LIMITED`) | Industry – Aged Care (06 Feb 2026–05 Feb 2031); NT DAMA (29 Nov 2022–28 Nov 2027) | 4 | 5 | 4 | 5 | 5 | **91** | **1** | *Existing scored benchmark.* Proven Indonesian nurse-to-carer offshore pipeline (16 + ~22 via Talent Connect [14]). |
| 6 | **Bupa Aged Care** (`Bupa Aged Care Australia Pty Ltd`) | **4 active agreements:** Industry – Aged Care (25 Jun 2024–24 Jun 2029); FNQ DAMA (10 Aug 2023–09 Aug 2028); Great South Coast DAMA (08 Feb 2024–07 Feb 2029); SA Regional DAMA (25 Oct 2024–24 Oct 2029) | 5 | 5 | 4 | 5 | 2 | **90** | **1** | **Major upgrade from long-list.** ~60 homes nationally; four active sponsorship agreements across national ACILA + three regional DAMAs; no published SEA/Indonesian carer cohort yet (SEA=2). |
| 7 | **Lutheran Aged Care Albury** | **2 active agreements:** Industry – Aged Care (10 Nov 2023–09 Nov 2028); Orana DAMA (25 Mar 2026–24 Mar 2031) | 3 | 5 | 3 | 5 | 5 | **82** | **2** | Resolves "route to confirm" in §2.5: holds **both** ACILA and a 2026 Orana DAMA. Proven offshore SEA cohort (26 Filipino recruits via Groworx [139][140]); smaller regional scale caps D=3, C=3. |
| 8 | **Catholic Healthcare** (`CATHOLIC HEALTHCARE LIMITED`) | **2 active agreements:** Orana DAMA (30 Aug 2024–29 Aug 2029); Industry – Aged Care (28 Aug 2026–27 Aug 2031) | 4 | 5 | 3 | 5 | 2 | **81** | **2** | ~40+ homes in NSW & SE QLD. Brand-new ACILA signed Aug 2026 signals immediate 2026–27 sponsorship intent. |
| 9 | **Uniting NSW/ACT** (`UNITING (NSW.ACT)`) | Industry – Aged Care (13 Jun 2023–12 Jun 2028) | 4 | 4 | 4 | 5 | 2 | **80** | **2** | ~70 aged care homes in NSW/ACT; active ACILA; no published offshore carer campaign yet (S=4). |
| 10 | **Southern Cross Care (SA, NT & VIC)** (`SOUTHERN CROSS CARE (SA, NT & VIC) INCORPORATED`) | NT DAMA (13 Jan 2023–12 Jan 2028); SA Regional DAMA (22 Jan 2026–21 Jan 2031) *(note: sibling entities SCC NSW&ACT and SCC QLD hold ACILA)* | 4 | 4 | 3 | 5 | 4 | **80** | **2** | Published Filipino sponsorship case study [203]; renewed SA Regional DAMA in Jan 2026. S=4 (DAMAs only for SA/NT/VIC entity, no separate ACILA). |
| 11 | **IRT** (`ILLAWARRA RETIREMENT TRUST`) | Industry – Aged Care (05 Jan 2024–04 Jan 2029) | 4 | 4 | 3 | 5 | 2 | **76** | **2** | Community NFP across NSW/ACT/QLD; active ACILA; Annual Report 2025 cites 7 overseas-qualified nurses supported [199]. |
| 12 | **Curtin Heritage Living** (`CURTIN HERITAGE LIVING INC.`) | Industry – Aged Care (03 May 2023–02 May 2028) | 3 | 4 | 3 | 5 | 2 | **71** | **3** | *Existing scored benchmark (Tier 3 override: onshore hires only, small Perth footprint).* |
| 13 | **Indochinese Aged Care** (`INDOCHINESE AGED CARE LIMITED`) | Industry – Aged Care (24 Dec 2024–23 Dec 2029) | 2 | 4 | 2 | 5 | 4 | **66** | **3** | Small culturally specific SE Asian provider (Bonnyrigg, NSW); active ACILA; low cohort capacity (2–5/yr). |

**Key strategic takeaway for §2.5 & Recommendation 4:** Scoring all 13 aged care providers against the verified Home Affairs register lifts **Estia Health (94)** and **Bupa Aged Care (90)** into **Tier 1** alongside **BaptistCare (94)**, **Opal HealthCare (92)**, **Calvary (92)**, and **ARRCS (91)** — giving the Talent Hub six Tier 1 care targets to eliminate single-partner risk (R10), and upgrades **Lutheran Aged Care Albury (82)** from "route to confirm" to a dual-agreement (ACILA + Orana DAMA) Tier 2 target.

---

## 2. Dedicated Employer Searches for Unmapped / Thin Trades

All labour agreements and DAMAs below are directly verified in `data/australia/home-affairs/labour_agreements_current_2026-09-30.json`.

### 2.1 Metal Fitters & Machinists (ANZSCO 3232 — previously 0 mapped)

*Note: **Civmec** (92, Tier 1) and **Programmed Skilled Workforce** (96, Tier 1) already mapped for welders also hire mechanical fitters/pipe fitters; the dedicated search adds specialist WA/SA/NSW mining, heavy-engineering, and OEM maintenance sponsors with verified labour agreements.*

| Employer | Verified Home Affairs Holding(s) (30 Sep 2026) | Entry Route | Profile & Occupation Evidence | D | S | C | O | SEA | Score | Tier |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **WesTrac Pty Ltd** (Cat OEM dealer, WA & NSW/ACT) | Goldfields DAMA (27 Jan 2023–26 Jan 2028); **WA DAMA** (23 Jun 2025–22 Jun 2030) | B only | Caterpillar OEM dealer for WA & NSW/ACT; continuously recruits workshop Fitter Machinists, First Class Machinists, and Heavy Diesel Fitters (Guildford, Perth & Kalgoorlie). Dual WA/Goldfields DAMA shows sustained sponsorship use. | 5 | 5 | 4 | 5 | 2 | **90** | **1** |
| **Monadelphous Group Limited** | **Goldfields DAMA** (08 Aug 2025–07 Aug 2030) | B only | Tier-1 WA/QLD mining & industrial maintenance contractor; continuous Mechanical Fitter and shutdown maintenance hiring across WA/QLD; fresh 5-year Goldfields DAMA confirms active sponsorship channel. | 5 | 5 | 4 | 5 | 2 | **90** | **1** |
| **Altrad Services Pty Ltd** | **WA DAMA** (16 May 2025–15 May 2030); **NT DAMA** (12 Nov 2025–11 Nov 2030) | B only | Major industrial maintenance, fabrication & mechanical services contractor across WA (Kwinana/Pilbara) and NT; actively hires Mechanical Fitters & Boilermakers; two fresh 2025 DAMAs. | 4 | 5 | 4 | 5 | 2 | **85** | **2** |
| **Mineral Resources Limited** | **Company Specific** (07 Mar 2024–06 Mar 2029) | B only | Major WA mining & mining-services group; continuous heavy mobile plant & fixed-plant Mechanical Fitter recruitment; holds a rare Company-Specific labour agreement. | 5 | 5 | 4 | 4 | 2 | **86** | **2** |
| **Hofmann Engineering Pty Ltd** | **WA DAMA** (17 Apr 2026–16 Apr 2031) | B only | Leading WA precision machining & heavy gear engineering manufacturer (Bassendean, Perth); continuously advertises CNC Machinists, Floor Borer Operators & Fitter-Machinists; fresh April 2026 WA DAMA. | 4 | 5 | 3 | 5 | 2 | **81** | **2** |
| **Weir Minerals Australia Ltd** | **Goldfields DAMA** (31 Mar 2026–30 Mar 2031) | B only | Global mining pump/crusher OEM with WA/Goldfields service workshops; hires Mechanical Fitters & Machinists for equipment rebuilds; fresh March 2026 Goldfields DAMA. | 4 | 5 | 3 | 5 | 2 | **81** | **2** |
| **Liebherr-Australia Pty. Ltd.** | Adelaide City Tech & Innovation DAMA (21 Nov 2023–20 Nov 2028); SA Regional DAMA (01 Dec 2023–30 Nov 2028) | B only | Major mining excavator/haul-truck OEM; hires workshop fitters, machinists, and heavy diesel technicians across Adelaide & regional hubs. | 4 | 5 | 3 | 5 | 2 | **81** | **2** |
| **Sandvik Mining and Construction Australia Pty Ltd** | Orana DAMA (09 Sep 2024–08 Sep 2029) | B only | Global mining equipment OEM; hires Mechanical Fitters & underground service technicians in regional NSW/WA. | 4 | 4 | 3 | 5 | 2 | **76** | **2** |

*Note on Downer, Ventia, UGL:* None of Downer, Ventia, or UGL appear on the Home Affairs labour agreements register as at 30 Sep 2026 (Downer was previously screened out in Appendix E.3 for lacking an offshore trades program). Also note: `WORKPAC PTY LTD` now holds an active **Industry – On-Hire** labour agreement (28 Feb 2025–27 Feb 2030) in the register, though its public candidate page still restricts offshore applications without existing work rights [211] — flag for monitoring rather than immediate outreach.

---

### 2.2 Painters (ANZSCO 3322 — previously 0 mapped)

| Employer | Verified Home Affairs Holding(s) (30 Sep 2026) | Entry Route | Profile & Occupation Evidence | D | S | C | O | SEA | Score | Tier |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Higgins Coatings Pty Ltd** | **Townsville DAMA** (16 Sep 2024–15 Sep 2029) | B or C | Australia's largest family-owned commercial painting contractor (25+ branches nationwide, 1,200+ employees & subcontractors, operates in-house Higgins Trade Academy). Active Townsville DAMA provides verified sponsorship channel; recruits trade-qualified commercial painters (Cert III Painting & Decorating). | 5 | 5 | 4 | 5 | 1 | **88** | **2** |
| **Benchmark Painting Pty Ltd** | **WA DAMA** (02 Dec 2025–01 Dec 2030) | B only | WA commercial painting contractor holding a fresh Dec 2025 WA DAMA. Direct fit for Painter (ANZSCO 332211) cohorts in WA. | 3 | 5 | 2 | 5 | 1 | **70** | **2** |
| **Registered Painters Pty Ltd** | **WA DAMA** (09 Jul 2026–08 Jul 2031) | B only | WA painting contractor holding a fresh July 2026 WA DAMA. Regional/state DAMA sponsorship evidence. | 3 | 5 | 2 | 5 | 1 | **70** | **2** |
| **Snyders Painting Services Pty Ltd** | **SA Regional DAMA** (17 Sep 2026–16 Sep 2031) | B only | SA painting contractor with brand-new Sep 2026 SA Regional DAMA. | 3 | 5 | 2 | 5 | 1 | **70** | **2** |
| **Programmed Property Services / Skilled Workforce** | Industry – On-Hire (20 Jun 2025–19 Jun 2030) | B or C | *Cross-sector expansion note:* Programmed (already Tier 1 for welders, score 96) is also one of Australia's largest commercial painting & property maintenance employers (Programmed Property Services). Worth testing in outreach whether its On-Hire LA / standard 482 sponsorship can extend from welders to commercial painters. | — | — | — | — | — | *(cross-sell on 96)* | **1 (cross-sell)** |

*(Additional niche/monitored holders in register: `BBC Painting NSW Pty Ltd`, `Voice Painting Pty Ltd`, `Unique Decorating and Painting Pty Ltd` hold Skilled Refugee Pilot agreements only — not standard offshore Indonesia channels.)*

---

### 2.3 Carpenters & Joiners (ANZSCO 3312 — previously only BMD Group)

*Structural finding from search:* Australia's largest volume residential builders (**Metricon, BGC Housing Group, ABN Group**) engage residential carpenters predominantly as independent **ABN subcontractors**, who **cannot legally be nominated under Subclass 482** (which requires direct full-time PAYG employment meeting CSIT/market rates). HIA and Master Builders are peak member associations, not direct sponsors. Genuine direct-hire carpentry/joinery sponsors are concentrated in **(a) commercial/remote regional builders**, **(b) prefabricated timber frame/truss & modular manufacturers**, and **(c) regional DAMA joinery/carpentry contractors**:

| Employer | Verified Home Affairs Holding(s) (30 Sep 2026) | Entry Route | Profile & Occupation Evidence | D | S | C | O | SEA | Score | Tier |
|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|
| **Drouin West Timber & Truss Pty Ltd** (FutureFit) | **Company Specific** (11 Apr 2024–10 Apr 2029) | B only | Major Victorian offsite panelised building, timber wall-frame, floor-cassette & roof-truss manufacturer (Drouin & Pakenham). Rare **Company-Specific** labour agreement directly addresses framing/carpentry shortages in factory-controlled settings (which also reduces Risk R16 timber-framing mismatch!). | 4 | 5 | 3 | 5 | 1 | **79** | **2** |
| **Dahlsens Building Centres Pty. Ltd.** | **Far North Queensland DAMA** (05 Feb 2025–04 Feb 2030) | B only | Major national Australian timber, building supplies, and prefabricated frame & truss manufacturer; active FNQ DAMA for regional manufacturing/trade roles. | 4 | 5 | 3 | 4 | 1 | **75** | **2** |
| **WTD Constructions Pty Ltd** | **Northern Territory DAMA** (17 Jul 2025–16 Jul 2030) | B only | Darwin/NT residential, commercial & remote-community housing builder (Tiwi Islands, Arnhem Land, Daly); directly employs carpenters for framing, roofing, refurbishments & fit-outs; fresh July 2025 NT DAMA. | 4 | 5 | 3 | 5 | 1 | **79** | **2** |
| **Allaro Homes Cairns Pty Ltd** | **Far North Queensland DAMA** (28 Jun 2023–27 Jun 2028) | B only | Established Cairns residential builder (custom tropical homes); active FNQ DAMA sponsor. | 3 | 5 | 2 | 5 | 1 | **70** | **2** |
| **Alpha Joinery Pty Ltd** | **2× Northern Territory DAMA** (12 Jul 2023–11 Jul 2028; renewed 19 Aug 2025–18 Aug 2030) | B only | Darwin commercial joinery & carpentry contractor; consecutive NT DAMA renewals signal active repeat nominations. | 3 | 5 | 2 | 5 | 1 | **70** | **2** |
| **BMD Group** (`BMD Urban`) | Northern Territory DAMA (16 May 2024–15 May 2029) | B only | *Already mapped (score 70, Tier 2).* Civil & infrastructure contractor. | 4 | 4 | 3 | 4 | 1 | **70** | **2** |
| **D E Carpenters Pty Ltd** | **East Kimberley DAMA** (02 Mar 2026–01 Mar 2031) | B only | Dedicated regional WA carpentry contractor holding a fresh March 2026 East Kimberley DAMA. | 3 | 5 | 2 | 5 | 1 | **70** | **2** |

*Monitored / Standard-SBS commercial & modular builders (no active DAMA/LA in 30 Sep 2026 register, but direct-hire factory/commercial carpentry models worth testing on standard 482):* **Hutchinson Builders**, **Ausco Modular**, **Fleetwood Australia**, plus `Rockcon Constructions Pty Ltd` (Industry – On-Hire LA 2024–29) and `Top End Joinery Pty Ltd` (NT DAMA 2024–29).

---

## 3. Confirmation of 3 Open Employer Details

### 3.1 Minor Hotels / Oaks Australia — Entry Route (`Route B only` confirmed)
- **Verdict:** Change Minor Hotels from `B or C (not verified)` to **`B only`** in §2.5 and Appendix E.2.
- **Evidence:**
  - `MINOR HOTELS AUSTRALASIA LIMITED` holds an East Kimberley DAMA (18 Mar 2026–17 Mar 2031) and `Oaks Hotels & Resorts Limited` holds an NT DAMA (08 May 2024–07 May 2029).
  - Public Oaks/Minor Australia job ads (10 Dec check + SmartRecruiters/Indeed verification) show **no structured national apprentice/culinary academy sponsorship program** (unlike Accor or Voyages' NITA). Entry-level Commis Chef and local apprentice roles require existing Australian/NZ work rights, while visa sponsorship (482/DAMA) is reserved for qualified, experienced Chefs de Partie, Chefs, and Cooks (Cert III Commercial Cookery + prior commercial kitchen experience).

### 3.2 Motor Mechanics — Individual Dealer Sponsorship & Hino / Scania Visa Subclasses
- **Do individual Hino dealers sponsor directly on 482?** **Yes — confirmed.** While Hino Australia coordinates the national international recruitment initiative, **individual authorized dealerships act as the legal Standard Business Sponsors** (including **Prestige Hino** [Melbourne], **Sci-Fleet Hino** [Brisbane], **CMI Hino** [Adelaide/Melbourne], **WA Hino** [Perth], **Adtrans Hino / Metro Hino** [Sydney], and **Wagga Trucks**), partnering with specialist automotive migration recruiters (*Techs On The Move*, *Alpha Blue*).
- **Bonus Home Affairs register discovery:** CMI Hino's parent group (**CMV Group**) holds **two active DAMA labour agreements** on the official 30 Sep 2026 register:
  - `CMI TRUCK CENTRE ADELAIDE PTY LTD` — **South Australia Regional DAMA** (07 Jan 2026–06 Jan 2031)
  - `CMV Truck & Bus Pty Ltd` — **Goulburn Valley DAMA** (17 Dec 2025–16 Dec 2030)
  *(Neither Hino Australia corporate, Scania Australia, nor Komatsu Australia appears on the labour agreements register — confirming they use **Standard Business Sponsorship** under Subclass 482 rather than DAMAs/LAs, except regional dealer entities like CMI/CMV above.)*
- **Visa subclasses used by Hino dealers & Scania Australia:** Historically **Subclass 457** (abolished 2018) and now **Subclass 482 (Temporary Skill Shortage / Skills in Demand — Core Skills stream)**, with transition to permanent residence via **Subclass 186 (Employer Nomination Scheme — Temporary Residence Transition stream)**. Subclass 407 is not the primary channel for qualified line technicians.

### 3.3 Bakers & Bricklayers (Optional Light Check under BP0014)
Checked against `labour_agreements_current_2026-09-30.json` (in case BP0014 re-basing adds Bakers [323 grants] and Bricklayers [137 grants]):
- **Bakers (ANZSCO 3511) — Strong bulk sponsor signal:** Two major Victorian commercial bakery chains/wholesalers hold **Company-Specific labour agreements**:
  1. `FERGUSON PLARRE BAKEHOUSES PTY. LTD.` — **Company Specific** (15 Jan 2025–14 Jan 2030) (85+ franchise bakehouse stores supplied from a central Keilor Park manufacturing bakery).
  2. `DAVIES BAKERY PTY LTD` — **Company Specific** (03 May 2024–02 May 2029) (large-scale commercial wholesale bakery in Broadmeadows supplying major supermarkets).
  - Plus **10 regional DAMA bakeries** (`Vasse Bakery`, `Karratha Bakery`, `Hedland Bakery`, `Boffins Bakery`, `Paul's Bread`, `L & F Bakery`, `NT Bakery`, `Breadtime Baldivis`, `Huda Bakery`, `Jean-Pierre Patisserie`).
  - *Implication:* If the team adopts BP0014, **Bakers** have genuine bulk employer absorption potential.
- **Bricklayers (ANZSCO 3311) — Very weak corporate sponsor signal:** Only **2 niche holders** appear in the entire 6,382-record register (`Modern Bricklaying Development Pty Ltd` under Skilled Refugee Pilot 2024–29; `Waide Bricklaying Services (WA) PTY LTD` under WA DAMA 2026–31). Like residential carpenters, Australian bricklayers work mostly in small ABN subcontracting gangs, making bulk corporate sponsorship impractical without a labour-hire/group-training intermediary.
