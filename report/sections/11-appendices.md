## Appendices

### Guide to the Appendices and Companion Data Pack

**Start here.**

- **Who to approach:** Appendix E profiles the 15 shortlisted employers and the next-tier sponsors; the full database is in Data Pack Tab 1.
- **What could go wrong:** Appendix H lists all 36 risks with the IDs used in Section 3.
- **How a worker gets there:** Appendix I sets out the pathways by occupation and the three master flowcharts.

Methods and limitations are in Appendices A and G, visa and assessment rules in C, delivery and legal detail in D, and benchmarks in F.

**Excel Data Pack.** The companion workbook the companion data pack holds the full tables behind this report. All tables keep their source notes and citations.

| Tab | Contents | Use it for |
| --- | --- | --- |
| `0_Cover_Guide` | Scope, data cut-off, tab directory, source-vintage register and key data caveats | Checking how current each source is (summary in Appendix G.0) |
| `1_Employer_Database` | Filterable database of 54 mapped Australian sponsors (Care 13, Kitchen 17 incl. 2 corporate and 10 regional DAMA bakeries, Trades 24) with score, tier, active labour agreement or DAMA, expiry flag and outreach wave | Employer outreach planning (profiles of the shortlist in Appendix E) |
| `2_AU_Demand_Tables` | Full Australian demand tables: job ads for focus occupations; healthcare workforce by state; construction projections, shortage drivers, qualification pathways and trade demand indicators; manufacturing employment by state; hospitality jobs, vacancies and vacancy intensity, kitchen ads by state and kitchen qualification costs; industry growth by state to 2035; present, five-year and combined top-25 demand rankings | State-level and occupation-level demand detail (summary in B.1–B.2) |
| `3_ID_Supply_Comparators` | Indonesian dataset inventory; labour-market indicators; Japan SSW evidence; BP2MI 2024 placements by occupation cluster; destination corridors and host-country profiles (Hong Kong, Taiwan, Malaysia, Japan, Singapore, South Korea, Australia); candidate pools by stream; full candidate funnel | Indonesian supply and comparator-market detail (summary in B.3) |
| `4_Employer_Economics_Volumes` | Public-data employer unit economics (all-in landed cost, no hub fee) and indicative 2029 volume scenarios, with live Excel formulas | Employer cost build, payback sensitivity and indicative 2029 volumes (§4.5; Appendix A.8) |
| `5_Sources_Register` | Supporting model-input sources and background references not cited directly in report prose, plus the Section 1–2 model data-source index | Full source audit trail behind the models and Data Pack |

### Appendix A: Data and methodology

This appendix sets out reference dates (A.0), the occupation funnel and Indonesian factor (A.1–A.2), RTO ranking (A.3), pathway scoring (A.4), a note on trade-level supply data (A.5), risk ratings (A.6), the Section 1 demand model (A.7) and the employer cost and payback model (A.8).

#### A.0 Reference dates and methodology overview

**Section 1 research questions.** (1) Which Australian industries have significant blue-collar shortages, and how will demand change to 2030 and 2035? (2) Which blue-collar occupations are in highest demand? (3) Which states and regional areas have the strongest demand? (4) What qualifications, skills and certifications do these occupations need, at what cost and over what time? Sections 1.2, 1.4, 1.3 and 1.5 answer them in turn.

**Reference dates.** Employment February 2026 (JSA trend) · online job ads October 2026 (three-month average) · ABS vacancies August 2026 · projections May 2025 to May 2030, with May 2035 as a secondary horizon.

- **Demand (Section 1):** JSA shortage ratings, employment projections and online job ads; ABS labour force, vacancy, national accounts and 2021 Census data; a weighted demand model across 90 ranked blue-collar unit groups (A.7; summary in Appendix B).
- **Access and pathways (Sections 2.1–2.2):** Home Affairs visa grant data (BP0014) and labour agreement registers, screened through an occupation funnel from 407 occupations to ten feasible occupations in three streams: Care, Kitchen and Trades (A.1–A.2; Appendix C).
- **Delivery and supply (Sections 2.3–2.4):** RTO scope on training.gov.au, Indonesian law and regulation, Statistics Indonesia (BPS) Sakernas data and benchmark programs (Appendices B, D and F).
- **Employers (Section 2.5):** a 20–100 scoring rubric applied to employers with evidence of overseas recruitment (Appendix E).
- **Benchmarking:** published press and operator disclosures for Fuji Academy, BSD City (opened November 2025).

#### A.1 Occupation funnel (407 occupations to ten feasible occupations)

The screen starts from 407 six-digit occupations at ANZSCO 2022 skill levels 2–5, grouped into 132 four-digit unit groups so that visa and job-ad data line up<sup>[[335]](#ref-335)</sup>. It is separate from an earlier initial screen of 379 blue-collar occupations used for scoping.<sup><a id="cite-336"></a>[[336]](#ref-336)</sup> Step 1 ranks all 132 groups by job openings (current job ads plus projected new jobs to May 2030). ANZSCO 2022 is retained, rather than the new Occupation Standard Classification for Australia (OSCA), so that the data align with Home Affairs visa lists and JSA's IVI<sup><a id="cite-99"></a>[[99]](#ref-99) [[20]](#ref-20) [[73]](#ref-73)</sup>. Skill level 2 is included so that Chef goes through the same tests as every other occupation. 67 unit groups have a visa pathway. Eight rules then remove unrealistic occupations; each occupation is counted against the first rule it fails:

| Rule | Removes | Occupations removed |
| --- | --- | --- |
| U1 | State licence plus a compulsory practical assessment in Australia | 2 (Electricians, Plumbers) |
| U2 | Only route is a DAMA, and the DAMA test failed or is unproven | 3 |
| U3 | Fewer than 5,000 employed: too small for repeat cohorts | 11 |
| U4 | Fewer than 500 job openings: too few jobs, or shrinking | 18 |
| U5 | Child-safety and reputational risk | 1 (Child Carers) |
| U6 | High employer trust needed before unsupervised work | 2 (Truck Drivers, Earthmoving Plant Operators) |
| U7 | Needs a degree or diploma in Indonesia, or no Indonesian training route | 10 (incl. all building/engineering technicians and draftspersons, ANZSCO 312x) |
| U8 | Fewer than 50 primary 482 grants in six months (Jul–Dec 2025, BP0014), unless a bulk recruiter with a labour agreement exists | 2 (Gardeners 22; Hotel Service Managers 47) |
| **Total** | | **49** |

*Source: Project team analysis of the occupation funnel (rules U1–U8).*

Eighteen realistic unit groups remain. Nine pass the scale threshold (Visa × Demand ≥ 80, with ≥ 300 grants in six months and ≥ 2,500 job openings) and go to the Indonesian factor re-rank (A.2). **Bakers and Pastrycooks** lead the nine secondary groups (323 grants, 1,462 openings, score 76.5) and are added as the **tenth feasible occupation, in the Kitchen stream**, because of a strong Indonesian factor (3.31×, behind only Chefs and Cooks) and corporate sponsor signals (Appendix E.3). Bricklayers (137 grants, score 70.8) and seven smaller trades (64–139 grants) are not pursued<sup>[[3]](#ref-3) [[72]](#ref-72) [[73]](#ref-73) [[335]](#ref-335)</sup>.

![Figure A.1: Occupations removed by each rule](../figures/ws2/report/fig_ws2_unrealistic_rules.png)

*Rules U5–U7 and the 20% Indonesian factor weight are team judgement.*

#### A.2 Indonesian factor re-rank

Indonesian factor = Indonesia-born share of the occupation ÷ Indonesia-born share of all employed workers (using ABS Census 2021 occupation totals; 0.44% baseline, §1.4). The factor score is the min–max scaled natural log of the factor across the nine scale-threshold occupations. Final score = 0.8 × Visa × Demand score + 0.2 × Indonesian factor score (computed from unrounded intermediate factor scores, which explains why Metal Fitters 74.8 and Welders 73.8 differ slightly from a hand calculation using rounded table factors). Using the complete BP0014 grant data, the re-rank gives: Chefs 98.2, Personal Care Workers 91.5, Cooks 90.0, Aged and Disabled Carers 84.3, Motor Mechanics 79.8, Metal Fitters 74.8, Welders 73.8, Carpenters 72.8, Painters 69.9. Chefs rank first at any weight from 0% to 60%; Cooks overtake Personal Care Workers from a weight of 23%<sup>[[335]](#ref-335)</sup>. Places 4–8 span 11.5 points and reorder under alternative weights, so they should be read as a mid-tier band. No re-rank score is computed for Bakers and Pastrycooks, which sit below the scale threshold.

**Indonesian factor across the 18 realistic occupations**

| Rank (Visa × Demand) | Occupation (ANZSCO 4-digit) | Stream / sector | Visa × Demand | Status | Indonesia-born (Census 2021) | Indonesia share | Indonesian factor | SE & South Asia ex-ID factor | ANZ factor |
|---:|---|---|---:|---|---:|---:|---:|---:|---:|
| 1 | Nursing Support and Personal Care Workers (4233) | Care | 97.7 | Feasible | 628 | 0.60% | 1.34× | 2.90× | 0.70× |
| 2 | Chefs (3513) | Kitchen | 97.7 | Feasible | 1,798 | 1.99% | 4.48× | 3.12× | 0.49× |
| 3 | Motor Mechanics (3212) | Trades | 93.2 | Feasible | 124 | 0.14% | 0.31× | 0.84× | 1.08× |
| 4 | Aged and Disabled Carers (4231) | Care | 91.4 | Feasible | 911 | 0.40% | 0.90× | 1.46× | 0.88× |
| 5 | Carpenters and Joiners (3312) | Trades | 91.0 | Feasible | 66 | 0.06% | 0.13× | 0.18× | 1.19× |
| 6 | Metal Fitters and Machinists (3232) | Trades | 89.6 | Feasible | 82 | 0.09% | 0.21× | 0.47× | 1.17× |
| 7 | Structural Steel and Welding Trades Workers (3223) | Trades | 87.8 | Feasible | 62 | 0.10% | 0.22× | 0.83× | 1.07× |
| 8 | Cooks (3514) | Kitchen | 87.7 | Feasible | 716 | 1.94% | 4.37× | 2.63× | 0.70× |
| 9 | Painting Trades Workers (3322) | Trades | 80.4 | Feasible | 60 | 0.15% | 0.33× | 0.63× | 0.87× |
| 10 | Bakers and Pastrycooks (3511) | Kitchen | 76.5 | Added (#10) on employer evidence | 383 | 1.47% | 3.31× | 2.16× | 0.79× |
| 11 | Bricklayers and Stonemasons (3311) | Construction | 70.8 | Not pursued | 29 | 0.13% | 0.30× | 0.52× | 1.01× |
| 12 | Airconditioning and Refrigeration Mechanics (3421) | Construction | 63.4 | Not pursued | 17 | 0.08% | 0.18× | 0.40× | 1.16× |
| 13 | Electronics Trades Workers (3423) | Construction | 60.6 | Not pursued | 50 | 0.24% | 0.54× | 0.82× | 1.02× |
| 14 | Wall and Floor Tilers (3334) | Construction | 59.9 | Not pursued | 11 | 0.06% | 0.14× | 0.55× | 0.74× |
| 15 | Plasterers (3332) | Construction | 59.3 | Not pursued | 10 | 0.04% | 0.10× | 0.27× | 0.93× |
| 16 | Automotive Electricians (3211) | Manufacturing / auto | 57.7 | Not pursued | 7 | 0.08% | 0.19× | 0.38× | 1.20× |
| 17 | Cabinetmakers (3941) | Manufacturing | 56.4 | Not pursued | 31 | 0.14% | 0.31× | 0.38× | 1.15× |
| 18 | Butchers and Smallgoods Makers (3512) | Hospitality / mfg | 55.9 | Not pursued | 19 | 0.14% | 0.31× | 0.96× | 1.07× |

*Note: Small counts (<100) are subject to ABS TableBuilder privacy perturbation (±1–4 persons).*

*Source: ABS Census 2021 TableBuilder (all-employed baselines: Indonesia 0.44%, SE & South Asia ex-Indonesia [17 nations] 10.73%, ANZ 70.01%)<sup>[[94]](#ref-94)</sup>; occupation ranking<sup>[[335]](#ref-335)</sup>.*

**By sector**, Indonesia-born workers are strongly over-represented in accommodation and food services (factor 3.38×; 3,289 blue-collar workers), at parity in health care and social assistance (1.04×; 3,135), below parity in manufacturing (0.75×; 949) and sharply under-represented in construction (0.23×; 665). (The 3,135 [1.04×] figure covers the full Health Care and Social Assistance ANZSIC division including childcare, whereas the healthcare blue-collar count in §1.2.1 and Appendix G.1—2,152 in the 2021 Census, 0.45%—excludes childcare, ANZSIC 871.) Kitchen roles can draw on existing diaspora networks; construction and metal trades need greenfield employer-sponsored entry<sup>[[94]](#ref-94)</sup>.

![Figure A.2: Effect of the Indonesian factor re-rank](../figures/ws2/report/fig_ws2_rerank.png)

#### A.3 RTO partner ranking

Nineteen providers with offshore experience are ranked by tier, then by coverage score. Tiers: 1 = ongoing presence in Indonesia; 2 = past Indonesian projects only; 3 = offshore experience in the Asia-Pacific outside Indonesia; 4 = offshore experience elsewhere; 5 = offshore advisory role only. Providers with no offshore activity are not listed. Coverage weights all 10 priority occupations by final rank (rank 1 = 9 … rank 10, Bakers and Pastrycooks = 0; all 10 on scope = 45). A qualification on current Australian scope (✔; training.gov.au, checked 14 December 2026) counts the occupation's full weight; verified in-person offshore delivery (◆) counts 1.5 times (maximum 67.5); online-only offshore delivery (◇) earns no bonus<sup>[[335]](#ref-335)</sup>. Bakers carries weight 0, so its scope (Appendix D.5) does not change any score or the order.

#### A.4 Experienced-worker and trainee pathway scoring

- **Experienced-worker pathway suitability** = 0.5 × final occupation score + 0.25 × Indonesian supply score + 0.25 × RTO evidence score (each criterion standardised across the six trade and kitchen occupations scored; RTO evidence contributes nothing after the 14 December 2026 scope check, because it is equal for all six).
- **Trainee pathway time to visa-ready** = nominal Cert III duration delivered with placement + 1 year of documented paid work. Occupations whose Cert III is apprenticeship-only (Metal Fitter) are excluded; Chef is treated as a Certificate IV supervisory tier (SIT40521)<sup>[[335]](#ref-335)</sup>.

#### A.5 Trade-level supply data

Public BPS tables give occupation at the 1-digit level only. Exact trade-level counts of experienced Indonesian workers would need a custom BPS Sakernas tabulation by four-digit occupation, age, employment status and province (private buyers need a tax number, a usage abstract and a data use agreement)<sup><a id="cite-197"></a>[[197]](#ref-197)</sup>. The study uses ILOSTAT 2-digit tables instead (Appendix G.3).

#### A.6 Risk ratings

Each risk is rated on likelihood and impact over the 2027 pilot and the 2028 scale-up, as the authors' judgement against the definitions below. The evidence behind each rating is cited in the register.

| Likelihood | Definition |
|---|---|
| High | Already happening, or required by a rule in force: it will affect the pilot unless mitigated |
| Medium | Plausible in 2027–28: partial evidence, or depends on a third party's decision (an employer, a regulator, a government) |
| Low | Needs a policy change or an unusual event; no current evidence |

| Impact | Definition |
|---|---|
| Critical (4) | Severe legal, regulatory or ethical breach (e.g. worker exploitation, criminal wage theft or sponsor sanctions) that could halt the program or cause major reputational harm |
| High (3) | Would stop a stream or the pilot, or materially block candidate placement |
| Medium (2) | Delays placements by months, materially raises cost per worker, or caps one stream's volume |
| Low (1) | Affects some candidates or one region where a workaround already exists |

A risk is scored as **Likelihood (1 = Low, 2 = Medium, 3 = High) × Impact (1 = Low, 2 = Medium, 3 = High, 4 = Critical)**, giving Low (1–2), Medium (3–4), High (6) and Critical (8–12) bands (Figure 3.1). All 36 risks are summarised in Section 3 and listed in full in Appendix H (P1–P9, M1–M15, O1–O9, E1–E3); data and methodological limitations are in Appendix G.

#### A.7 Section 1 sector analysis: definitions and metrics

- **Universe:** blue-collar occupations in ANZSCO 2022 major groups 3, 4, 7 and 8 at **skill levels 2 to 5**, nurses excluded (including Enrolled Nurses, 4114). Industries follow ANZSIC 2006: construction (Division E), manufacturing (C), accommodation and food services (H), and healthcare and aged care (subdivisions 84, 85 and 86, plus group 879; child care, 871, excluded).
- **Focus occupations:** the largest blue-collar occupations by employment and online job ads that are in national shortage on the 2026 OSL. In healthcare, 21 unit groups were mapped to ANZSCO 2022 using the OSCA 2024 titles and classed as direct care or indirect support.
- **Demand ranking (§1.4):** builds on the Section 1 demand model (Section 1.4), extended to blue-collar occupations at skill levels 2–5 and scored at unit-group level without a visa screen. It ranks occupations on **Australian labour-market demand only**; access is screened in §2.2. Occupations rated "no shortage, clear" are removed<sup>[[77]](#ref-77)</sup>, and ANZSCO grey-collar/paraprofessional sub-major groups 31 (Engineering, Information and Communications Technology and Science Technicians) and 41 (Health and Welfare Support Workers — which includes nurses 4114 and ambulance officers/paramedics 4111) are excluded as a structural rule so that Section 1 focuses on trade, care, hospitality, operator and labouring roles rather than diploma/degree paraprofessionals. No individual occupation is removed by hand: roles outside the training scope (for example tyre fitters, truck drivers and hairdressers) are scored here and removed by the visa and suitability funnel in §2.2. This leaves **283 occupations in 102 unit groups**. A unit group takes its highest member shortage rating (equivalent to the original model's best-occupation roll-up). Vacancy volume V is the larger of online ads and estimated total new vacancies, where the estimate is total new vacancies per employed (2-digit group) × 4-digit unit-group employment, rounded down. As in the original model, groups with V below 100 or a missing measure are not ranked, which leaves **90 ranked groups** (Graphic Pre-press Trades Workers and Canvas Goods Fabricators fall below 100; ten mainly farm, forestry and fishing groups lack a published measure). Seven measures enter as within-set percentile ranks: Excel PERCENTRANK.INC across all 102 groups, truncated to four decimal places, which caps the influence of extreme ratios. Vacancy volume enters as (ln V − ln 100) ÷ (ln of the largest total new vacancies estimate − ln 100). The scores are weighted once for present demand and once for five-year demand, and the combined score is the plain mean `0.5 × Present + 0.5 × Projected`, computed from unrounded scores and not rescaled. All scores are relative to this set of unit groups: adding or removing groups changes the percentile ranks. Top results are summarised in Appendix B.2; the full top-25 tables are in the Data Pack (Guide to the Appendices).

| Metric | What it measures | Present weight | 5-year weight |
|---|---|---|---|
| Shortage label | JSA 2026 rating and confidence (100 shortage, clear; 75 shortage, on balance; 60 regional, clear; 50 regional, on balance; 35 no shortage, on balance); a unit group takes its highest member rating | 20% | 15% |
| Projected growth | JSA projected employment growth, May 2025 to May 2030 | 20% | 25% |
| Quarterly IVI ads per 100 employed | Q1 2026 quarterly IVI sum (3 × February 2026 three-month average) ÷ February 2026 employed | 15% | 10% |
| Total new vacancies per employed | JSA total new vacancies ÷ employed, 2-digit group | 15% | 15% |
| 12-month ad momentum | Change in online ads, October 2025 to October 2026 | 10% | 5% |
| 10-year ad percentile | Current ads against the occupation's own 10-year history | 7.5% | 10% |
| Trend growth | Fitted employment trend, February 2022 to February 2026, compounded to five years | 7.5% | 15% |
| Vacancy volume | Log-scaled larger of online ads and estimated total new vacancies (base 100; groups below 100 are not ranked) | 5% | 5% |

*Source: JSA, 2026 OSL<sup>[[77]](#ref-77)</sup>; JSA, IVI<sup>[[73]](#ref-73) [[74]](#ref-74)</sup>; JSA, Total New Vacancies<sup><a id="cite-78"></a>[[78]](#ref-78)</sup>; JSA, Employment Projections, May 2025 to May 2030<sup>[[72]](#ref-72)</sup>.*

**Key formulas (X = employment in persons).**

| Metric | Formula and notes |
|---|---|
| Year-on-year change | (X this period ÷ X same period last year) − 1; same month only (Feb 2026 vs Feb 2025 for employment, Oct 2026 vs Oct 2025 for job ads) |
| Historical annual growth | exp(*b*) − 1, where *b* is the OLS slope of ln(X) on years (positive-value quarters, Feb 2016–Feb 2026 and Feb 2021–Feb 2026) |
| JSA projected growth | (Projected X May 2030 ÷ X May 2025) − 1; per year = fifth root of (1 + 5-year growth) − 1 |
| Ads per 100 employed | October 2026 IVI three-month average ÷ February 2026 employment × 100 (sector tables in §1.2). The demand model instead uses the Q1 2026 quarterly sum, which runs about 2.3–2.7× higher |
| Sector workforce 2026 (Method B, main) | Employment Feb 2026 × 2021 Census sector share, by state, summed (healthcare: 639,042). Method A cross-check grows the 2021 Census sector count by industry employment growth (healthcare: 597,082) |
| Indonesia-born workers 2026 | Sector workforce 2026 × 2021 Census Indonesia-born share (a floor) |
| Share of GDP | Industry gross value added ÷ GDP, current prices (ABS National Accounts 2025–26) |

**Data cleaning.** JSA tables in thousands were converted to persons; "not further defined" codes were excluded from sector shares; unpublished JSA cells were treated as missing; JSA cells under 1,000 are indicative (under 5,000, use with caution) and Census cells under 10 are unreliable; job ads are compared with the same month a year earlier only; Census counts use place of work; healthcare new jobs are converted to a May 2025 base before applying JSA growth; growth from a 2020–21 start point is flagged as COVID-affected. Costs are in Australian dollars at a reference rate of Rp 12,200 per A$1 (1–3 December 2026)<sup><a id="cite-125"></a>[[125]](#ref-125)</sup>.

#### A.8 Employer cost build and payback method

This section gives the cost build behind the Section 4.5 payback figures. All figures are per placed worker, from public data, with no hub fee.

**All-in landed cost per worker (public data, no hub fee).** Optimistic and Base use negotiated offshore RTO fees; Conservative applies full published fees. Indonesian delivery is anchored to Fuji Academy's Rp 45 million tuition (training, board and meals; ~A$3.7k at Rp 12,200/A$1) residential benchmark, adjusted for consumables, English prep from Indonesia's EF EPI 2026 baseline (469, Low<sup>[[247]](#ref-247)</sup>), and a 15–25% pre-selection attrition buffer:

| Cost layer (A$ per placed worker) | Care (Opt / Base / Cons) | Welding RPL (Opt / Base / Cons) | Cook (Opt / Base / Cons) | Basis & assumptions |
| --- | ---: | ---: | ---: | --- |
| **A. Australian statutory & RTO layers** | | | | |
| Australian RTO / RPL moderation fee | 3,200 / 4,500 / 6,300 | 7,500 / 10,500 / 14,800 | 9,500 / 13,500 / 21,232 | Opt/Base: negotiated offshore; Cons: published<sup>[[188]](#ref-188) <a id="cite-175"></a>[[175]](#ref-175) [[185]](#ref-185)</sup> |
| Skills assessment & initial IELTS | 845 / 895 / 945 | 300 / 350 / 350 | 300 / 350 / 350 | Care: ANMAC/CWA + ~A$300–350 IELTS; Trades/Kitchen: A$0 TRA (IMMI 18/039) + ~A$300–350 IELTS<sup>[[226]](#ref-226) [[228]](#ref-228) [[103]](#ref-103) <a id="cite-279"></a>[[279]](#ref-279)</sup> |
| 4-year Subclass 482 gov. charges | 9,145 / 11,545 / 11,545 | 9,145 / 11,545 / 11,545 | 9,145 / 11,545 / 11,545 | Opt: under-A$10m SAF (A$4,800); Base/Cons: ≥A$10m SAF (A$7,200) + nom/visa<sup>[[21]](#ref-21) [[248]](#ref-248) <a id="cite-254"></a>[[254]](#ref-254)</sup> |
| **Subtotal A** | **13,190 / 16,940 / 18,790** | **16,945 / 22,395 / 26,695** | **18,945 / 25,395 / 33,127** | Published-fee reference: A$16.3k–18.8k / A$24.2k–26.7k / A$30.7k–33.1k |
| **B. Indonesian delivery, admin & attrition** | | | | |
| BSD vocational delivery, consumables & board | 2,400 / 3,200 / 4,200 | 2,800 / 3,800 / 5,000 | 3,200 / 4,400 / 5,800 | Anchored to Fuji Academy Rp 45m (~A$3.7k) + consumables |
| Intensive English (469 → IELTS 5.0) + re-sit | 900 / 1,400 / 2,000 | 1,200 / 1,800 / 2,600 | 1,200 / 1,800 / 2,600 | Care: 5.0 overall (4.5 R/W); Trades/Kitchen: 5.0 each band<sup>[[247]](#ref-247) [[279]](#ref-279)</sup> |
| P3MI, medical, police clearance, BPJS, flight & migration agent | 2,800 / 4,000 / 5,600 | 2,800 / 4,000 / 5,600 | 2,800 / 4,000 / 5,600 | P3MI, medical exam, police clearance certificate, BPJS, airfare, cohort registered migration agent fee<sup>[[213]](#ref-213) [[217]](#ref-217)</sup> |
| Pre-selection attrition buffer (15% / 20% / 25%) | 495 / 920 / 1,550 | 600 / 1,120 / 1,900 | 660 / 1,240 / 2,100 | Applied to Indonesian training + English |
| **Subtotal B** | **6,595 / 9,520 / 13,350** | **7,400 / 10,720 / 15,100** | **7,860 / 11,440 / 16,100** | Excludes one-off A$420 Standard Business Sponsorship (SBS) levy & A$795 TRA MSA |
| **All-in landed cost** | **19,785 / 26,460 / 32,140** | **24,345 / 33,115 / 41,795** | **26,805 / 36,835 / 49,227** | **Overall range: A$19.8k–49.2k (no hub fee; the ceiling if the employer funds everything, including tuition)** |

*Note: Reference FX rate Rp 12,200/A$1 (RBA 2 Dec 2026: Rp 12,204/A$1; Section 1.5; Appendix G.0<sup>[[125]](#ref-125)</sup>). Any placement fee charged by the hub would add to the employer's outlay. Recruitment, placement, migration agent, SAF and 482 charges cannot be recovered from workers under Australian and Indonesian law (Appendix D.3–D.4).*

**Payback assumptions.** Against Australian backfill costs—A$3 million per day nationally in aged care agency spend<sup>[[314]](#ref-314)</sup> (20–45% markup on the ~A$71,800/yr Award<sup>[[138]](#ref-138) [[257]](#ref-257)</sup>, or A$1,197–2,693/mo; Base 30% ≈ A$1,795/mo), and a modelled 25–55% labour-hire premium on the A$79,423 CSIT (A$1,655–3,640/mo; Base 40% ≈ A$2,647/mo) for Trades and Kitchen—all-in landed outlays yield Base-case gross payback of **about 13–15 months** and **about 16–19 months per retained worker** (after 5%/10%/15% visa/no-show loss at 60% sunk and 8%/15%/25% pre-PR attrition). Stream results are in the payback table in Section 4.5.

*Note: Retained-worker payback is deliberately conservative: it spreads early leavers' costs across retained workers without crediting their ~12 months of backfill savings, whereas the 48-month net benefit credits those months.*

### Appendix B: Supporting labour market summary

This appendix gives a one-page summary of the Australian demand and Indonesian supply evidence. The full tables sit in the companion workbook the companion data pack (guide at the front of the appendices).

#### B.1 Australian demand by sector

| Sector | Workforce | Demand signal | Projected industry growth, May 2025–May 2035 | Indonesian factor (2021) | Talent Hub stream |
|---|---|---|---|---|---|
| Healthcare and aged care | 639,000 blue-collar workers (Feb 2026); 61,100 new jobs to May 2030 | 20,697 online ads (21 groups, Oct 2026); 3 of 4 carer roles in shortage | +23% | 1.04× | Care |
| Accommodation and food services | 1.30 million filled jobs (ABS Labour Account, Jun qtr 2026; 967,200 employed in JSA Labour Force Trending, Feb 2026) | 34,000 vacancies; kitchen ads rising (chefs +11.6%, cooks +12.3%, bakers +7.7%) | +10% | 3.38× | Kitchen |
| Manufacturing | 868,000 employed (Feb 2026; −1.6% over five years) | 5,420 focus-trade ads; 14,233 482 visa holders (Sep 2026) | +12% | 0.75× | Trades (metal) |
| Construction | 1.35 million employed (JSA Projections base, May 2025; 1.37 million in JSA Labour Force Trending, Feb 2026) | 20,000 vacancies (Aug 2026); licence-free trade ads falling | +12% | 0.23× | Trades (carpentry, painting) |

*Note: For Motor Mechanics, Light Vehicle (`AUR30620`) is the primary body track; Heavy Vehicle (`AUR31116`) is an optional later/heavy-fleet track (Appendix E.4).*

*Source: JSA, Labour Force Trending, February 2026; JSA, IVI, October 2026; JSA, Employment Projections, Tables 1–2; ABS, Labour Account, June quarter 2026; ABS, Job Vacancies, August 2026; ABS Census 2021; Home Affairs BP0014<sup>[[74]](#ref-74) [[73]](#ref-73) [[72]](#ref-72) <a id="cite-96"></a>[[96]](#ref-96) [[95]](#ref-95) [[94]](#ref-94) [[3]](#ref-3)</sup>.*

![Figure B.1: Blue-collar healthcare workforce by occupation, February 2026](../figures/ws1/fig_ws1_healthcare_workforce.png)

![Figure B.2: Australian construction employment, 2006 to 2035](../figures/ws1/fig_ws1_construction_employment.png)

![Figure B.3: Hospitality employment in Australia, 2006 to 2035](../figures/ws1/fig_ws1_hospitality_employment.png)

#### B.2 Where the ten feasible occupations sit on pure demand

**Combined present and five-year demand ranking: top 15 of 90 ranked unit groups**

| Combined rank | Occupation (ANZSCO) | Present rank | Five-year rank | Combined score | Talent Hub stream |
|---|---|---|---|---|---|
| 1 | **Chefs (3513)** | 1 | 1 | 79.1 | Kitchen |
| 2 | Electricians (3411) | 2 | 2 | 74.9 | – (licensing, Rule U1) |
| 3 | Drillers, Miners and Shot Firers (7122) | 4 | 3 | 69.8 | – |
| 4 | **Cooks (3514)** | 3 | 8 | 67.9 | Kitchen |
| 5 | **Aged and Disabled Carers (4231)** | 11 | 4 | 66.3 | Care |
| 6 | Other Miscellaneous Technicians and Trades Workers (3999) | 9 | 5 | 65.4 | – |
| 7 | **Structural Steel and Welding Trades Workers (3223)** | 5 | 10 | 64.6 | Trades |
| 8 | **Metal Fitters and Machinists (3232)** | 6 | 9 | 64.4 | Trades |
| 9 | Automotive Electricians (3211) | 10 | 7 | 64.2 | – |
| 10 | Sports Coaches, Instructors and Officials (4523) | 14 | 6 | 64.0 | – |
| 11 | Earthmoving Plant Operators (7212) | 7 | 12 | 63.6 | – |
| 12 | Sheetmetal Trades Workers (3222) | 8 | 14 | 63.3 | – |
| 13 | **Bakers and Pastrycooks (3511)** | 12 | 11 | 62.4 | Kitchen |
| 14 | **Motor Mechanics (3212)** | 13 | 17 | 61.0 | Trades |
| 15 | Jewellers (3994) | 15 | 16 | 60.7 | – |

*Note: The other feasible occupations rank lower: Nursing Support and Personal Care Workers 17th (57.8), Carpenters and Joiners 34th (50.3), Painting Trades Workers 57th (43.6). High demand does not by itself make an occupation feasible: the access screen in §2.2 removes groups that fail its eligibility, licensing and supply tests (for example electricians at 2nd and plumbers at 16th for mandatory licensing, and sports coaches at 10th and jewellers at 15th for lacking an employer-sponsored pathway). Grey-collar paraprofessional sub-major groups 31 (engineering/science technicians) and 41 (health and welfare support workers, including nurses and paramedics) are excluded from the blue-collar demand universe (Appendix A.7).*

*Sensitivity: 10th place depends on how shortage ratings are combined within a unit group; places 1–9 and all five priority groups in the top 8 are unchanged under mean vs highest member rating (Section 1.4).*

*Source: Section 1 demand model (Appendix A.7); JSA and ABS series as in A.7<sup>[[77]](#ref-77) [[73]](#ref-73) [[72]](#ref-72)</sup>.*

![Figure B.4: Primary 482 visas granted where the sponsor is a manufacturer, by citizenship, 2025–26](../figures/ws1/fig_ws1_mfg_482_grants.png)

#### B.3 Indonesian supply at a glance

| Indicator | Value | Date |
| --- | --- | --- |
| Total unemployed | 7.38 million | Aug 2026 |
| Unemployed aged 15–29 (share of all unemployed) | 5.03 million (67%) | Aug 2025 |
| Youth NEET, aged 15–29 | about 15.8 million | Aug 2025 |
| Unemployment rate, SMK graduates (Banten / Jawa Barat) | 8.6% nationally (10.13% / 12.81%) | Aug 2025 |
| Workers in production, transport and labouring jobs (of whom SMA/SMK) | 43.2 million (18.3 million) | Feb 2026 |
| Average net monthly pay, employees / casual non-farm workers | Rp 3.29 million / Rp 1.92 million | Feb 2026 |
| Migrant worker placements (care-related) | 297,434 (about 60,000) | 2024 |

*Source: BPS Sakernas releases; Kemnaker Satudata; BP2MI placement report 2024<sup>[[199]](#ref-199) [[198]](#ref-198) <a id="cite-200"></a>[[200]](#ref-200) [[201]](#ref-201) [[208]](#ref-208) [[214]](#ref-214)</sup>.*

**Evidence of experienced Indonesian workers abroad, by occupation (Japan SSW, June 2026)**

| Occupation | Evidence | Verdict |
| --- | --- | --- |
| Care | **26,433** SSW caregivers (33.1% of all SSW caregivers); ~60,000 care-related placements in 2024 | Verified |
| Metal fitters, welders | **12,592** industrial manufacturing and **2,661** shipbuilding SSW workers | Verified |
| Painters, carpenters | **8,962** construction SSW workers (not trade-specific); Australian timber framing differs from Indonesian masonry | Partial |
| Cooks, chefs | **4,335** food-service SSW workers; 4.4–4.5× Indonesian factor in Australia | Partial (strong in Australia) |
| Motor mechanics | **1,243** automotive repair SSW workers (23.7% of the field) | Partial |

*Source: Immigration Services Agency of Japan (June 2026); BP2MI 2024; Kementerian PU<sup>[[221]](#ref-221) [[214]](#ref-214) [[207]](#ref-207)</sup>.*

**Overseas corridors in detail (Section 2.4).**

- **Hong Kong and Singapore returnees** (163,718 Indonesian domestic workers in Hong Kong at end-2025<sup>[[220]](#ref-220)</sup>) rarely hold records that satisfy ANMAC, CWA or TRA. They are **Care Cert III retraining candidates**, not experienced hires.
- **Japan (99.96% formal), South Korea (99.8%) and Taiwan's productive industries** (108,696 workers, 89,012 in manufacturing, 8,577 in construction<sup>[[225]](#ref-225)</sup>) hold payroll records suited to the **Kitchen and Trades experienced-worker pathway**. Taiwan also employs 183,395 Indonesian caregivers (82.0% of its foreign caregivers<sup>[[225]](#ref-225)</sup>), so Australian care offers must compete on an employer-funded value proposition.
- **Registered channels undercount skilled migration:** BP2MI lists 2 placements to Australia in 2024<sup>[[208]](#ref-208)</sup> (BPS: 1,048 to Australia and Oceania<sup>[[202]](#ref-202)</sup>), against 1,180 Indonesian primary temporary skilled grants in 2024–25<sup>[[24]](#ref-24)</sup> and 2,696 Indonesian primary 482 holders at 30 September 2026 (a stock built up over several years)<sup>[[4]](#ref-4)</sup>.

![Figure B.5: Indonesian migrant worker placements by occupation, 2024](../figures/ws2/report/fig_ws2_pmi_occupations.png)

![Figure B.6: Indonesian migrant worker placements by destination, 2024](../figures/ws2/report/fig_ws2_pmi_destinations.png)

![Figure B.7: Senior high-school graduate unemployment by province (Banten August 2025; Jawa Barat August 2025 and August 2026; national SMK rate shown for reference)](../figures/ws2/report/fig_ws2_secondary_unemployment.png)

**Candidate pools by stream (Section 2.4).**

| Pool | Stream and pathway |
| --- | --- |
| Unemployed or NEET high-school and health graduates (18+) | Care: Cert III with no experience is enough |
| Indonesians with care experience abroad | Care: formal caregivers (Taiwan, Japan) may document it; informal household workers need the full Cert III |
| Working cooks and tradespeople under 30, via employers | Kitchen and Trades, experienced-worker pathway: brand service centres, hotels and affiliated industrial and hospitality businesses sites (if agreed) can document experience |
| Hotel pastry staff and commercial bakers with BPJS and payroll records | Kitchen (Bakers and Pastrycooks), experienced-worker pathway: RPL plus gap training into FBP30521 or SIT31021<sup>[[59]](#ref-59) [[63]](#ref-63)</sup> |
| SSW returnees from Japan | Kitchen and Trades, experienced-worker pathway: SSW (i) is capped at five years, so returnees are in their mid-to-late 20s. 23,782 Indonesians work in food and beverage manufacturing and 4,335 in food service (June 2026)<sup>[[221]](#ref-221)</sup>; baker candidates need technical screening, as this is industrial processing |
| EPS returnees from South Korea | Trades, experienced-worker pathway: 99.8% formal (10,750 in 2024; 96.5% male); verifiable payroll for metal trades and construction<sup>[[208]](#ref-208)</sup> |
| SMK graduates, including Tata Boga (culinary and pastry) | Kitchen and Trades, trainee pathway: full Cert III plus 1+ year documented work. 2.11 million SMK graduates work in accommodation and food services (Aug 2025)<sup>[[198]](#ref-198)</sup> |

**Indicative screening funnel by 2027 pilot stream** (stage pass rate; cumulative survival in brackets):

| Stage | Care (20 placed) | Welding RPL (15) | Cook (15) |
| --- | ---: | ---: | ---: |
| 1. Raw applicants | 100% | 100% | 100% |
| 2. Age 18+, credential and formal payroll | 30% (30%) | 25% (25%) | 30% (30%) |
| 3. Technical / clinical pre-screen | 40% (12.0%) | 50% (12.5%) | 55% (16.5%) |
| 4. English threshold to IELTS 5.0 (from EF EPI 469) | 35% (4.20%) | 28% (3.50%) | 32% (5.28%) |
| 5. Training, test, medical and skills assessment | 85% (3.57%) | 85% (2.98%) | 85% (4.49%) |
| 6. Employer selection week (ARRCS 80–88%)<sup>[[310]](#ref-310)</sup> | 80% (2.86%) | 80% (2.38%) | 80% (3.59%) |
| **Funnel multiple** | **35.0×** | **42.0×** | **27.9×** |
| **Base applicants needed** | **700** | **630** | **418** |
| Sensitivity (partner-sourced to open call) | 540–840 | 490–740 | 320–470 |

*Total: 1,748 base applicants (about 1,350–2,050) for 50 placements; ARRCS / Talent Connect's 2.3% seat yield implies a ~44× funnel (1,100 ÷ 25)<sup>[[308]](#ref-308)</sup>. The funnel is sized for 50 placements: because stage 6 selects 80%, about 63 trainees (25 Care, 19 Welding, 19 Cook) would need to enrol. The 2027 pilot enrols about 50 (§4.2), so it would place about 40 unless employers select before stage 5. Bakers and Pastrycooks join from 2028. Source: Project team planning model; EF EPI 2026<sup>[[247]](#ref-247)</sup>; BPS<sup>[[198]](#ref-198)</sup>.*

**Candidate funnel arithmetic (2027 pilot).** A six-stage funnel calibrated to ARRCS / Talent Connect (25 seats from 1,100 applicants; ~44×; 16 of 20 hired in cohort 1; note that ARRCS's proof is registered-nurse graduates, whereas Care's high-school/NEET pool pass rates are planning assumptions)<sup>[[308]](#ref-308) [[310]](#ref-310)</sup> and Indonesia's EF EPI score of 469<sup>[[247]](#ref-247)</sup> multiplies stage pass rates (credential and payroll filter, technical screen, English, training and assessment, employer selection): Care 0.30 × 0.40 × 0.35 × 0.85 × 0.80 = 2.86% (700 applicants for 20 placed); Trades, welding 0.25 × 0.50 × 0.28 × 0.85 × 0.80 = 2.38% (630 for 15); Kitchen, cooks 0.30 × 0.55 × 0.32 × 0.85 × 0.80 = 3.59% (418 for 15). That yields **about 35× overall (28×–42× by stream): about 1,750 applicants (1,350–2,050) for 50 placements**. With 80% employer selection, the ~50-trainee pilot places **about 40** unless employers select before training ends<sup>[[198]](#ref-198)</sup>.

### Appendix C: Visa and skills assessment reference

#### C.1 Visa requirements

| Pathway | Salary floor | English | Age | Experience / qualification | Notes |
| --- | --- | --- | --- | --- | --- |
| 482 Core Skills<sup>[[21]](#ref-21) [[18]](#ref-18)</sup> | A$79,423 or market rate | IELTS 5.0 each band<sup><a id="cite-102"></a>[[102]](#ref-102)</sup> | No limit | 1 year in last 5 + qualification | Indonesians exempt from mandatory assessment<sup>[[103]](#ref-103)</sup> |
| 482/494 Labour agreement & DAMA<sup>[[13]](#ref-13) [[7]](#ref-7)</sup> | Up to 10% off (A$71,481); A$51,222 floor in aged care (Award ~A$71,800) | About 5.0 overall; lower in some agreements | 482 none; 494 under 45 (up to 55 under some DAMAs) | Set by agreement | Unlocks non-CSOL roles; employer holds a 5-year agreement |
| 494 Regional (standard)<sup><a id="cite-19"></a>[[19]](#ref-19) [[23]](#ref-23) [[17]](#ref-17)</sup> | A$79,423 | 6.0 each band | Under 45 | 3 years + skills assessment | 191 PR after 3 years in a regional area |
| 407 Training<sup><a id="cite-26"></a>[[26]](#ref-26) <a id="cite-104"></a>[[104]](#ref-104)</sup> | Award or training wage | 4.5 average | 18+ | 12 months' study or experience | No PR; offshore lodgement and grant from 12 Nov 2026 |
| 462 Work & Holiday<sup><a id="cite-27"></a>[[27]](#ref-27)</sup> | Award minimum | 4.5 average | 18–30 | Degree or 2 years university | Up to 3 years with specified work; online ballot for Indonesian first-time applicants from 1 Dec 2026 (A$25)<sup><a id="cite-29"></a>[[29]](#ref-29)</sup>; government support letter no longer required<sup><a id="cite-12"></a>[[12]](#ref-12)</sup>; no direct PR path |
| IA-CEPA<sup>[[136]](#ref-136)</sup> | Follows the underlying visa | — | 18+ | Intra-corporate, contractual or trainee | No separate blue-collar visa |

*Source: Department of Home Affairs visa, labour agreement and DAMA pages; English test and IA-CEPA documents (row-level citations in table).*

#### C.2 Skills assessment authorities and fees

| Occupation | Authority | Fee (A$) | Notes |
| --- | --- | --- | --- |
| Welder (First Class) (322313) / Metal Fabricator (322311) | TRA | 795 (MSA); review 610<sup>[[82]](#ref-82)</sup> | Not needed for an Indonesian 482; needed for the 494 and Direct Entry PR. Documents only; about 120 days (July 2026)<sup>[[82]](#ref-82) [[83]](#ref-83)</sup> |
| Motor Mechanic (321211) / Diesel Motor Mechanic (321212) | TRA | 795 (MSA)<sup>[[82]](#ref-82)</sup> | As above<sup>[[103]](#ref-103)</sup> |
| Metal Fitter (323211) / Metal Machinist (323214) | TRA | 795 (MSA)<sup>[[82]](#ref-82)</sup> | As above |
| Carpenter (331212) / Painting Trades Worker (332211) | TRA | 795 (MSA)<sup>[[82]](#ref-82)</sup> | As above; White Card obtained in Australia<sup>[[148]](#ref-148) [[57]](#ref-57)</sup> |
| Cook (351411) / Chef (351311) | TRA | 795 (MSA)<sup>[[82]](#ref-82)</sup> | As above |
| Baker (351111) / Pastrycook (351112) | TRA | 795 (MSA); review 610<sup>[[82]](#ref-82)</sup> | As above; VETASSESS no longer takes new Pastrycook applications (C.4)<sup>[[103]](#ref-103) [[83]](#ref-83)</sup> |
| Aged or Disabled Carer | CWA | 595<sup>[[228]](#ref-228)</sup> | Police certificate or NDIS Worker Screening Check is a separate requirement<sup>[[132]](#ref-132)</sup> |
| Nursing Support Worker / Personal Care Assistant | ANMAC | 545<sup>[[226]](#ref-226)</sup> | — |

*Note: TRA paused new OSAP and TSS registrations from 14 March 2026 and resumed on 30 March 2026<sup><a id="cite-89"></a>[[89]](#ref-89) <a id="cite-90"></a>[[90]](#ref-90)</sup>. Indonesian passport holders are exempt from the mandatory 482 assessment for all 23 TRA-assessed trade and hospitality occupations (§2.2.2). William Angliss Institute is an example of a TRA-approved hospitality assessment RTO<sup><a id="cite-193"></a>[[193]](#ref-193)</sup>. 482 refusal rates are in Section 2.1.*

*Source: Assessing authority fee schedules and guidance (row-level citations in table).*

#### C.3 Fallback benchmark for non-AQF overseas trade qualifications (TRA OSAP Pathway 1)

Indonesian passport holders need no mandatory 482 skills assessment (§2.2.2); the TRA OSAP Pathway 1 figures below apply **only** where a candidate holds non-AQF overseas qualifications and no Australian Cert III<sup>[[85]](#ref-85) [[139]](#ref-139) [[187]](#ref-187) [[125]](#ref-125)</sup>.

| Occupation | TRA assessment (Pathway 1) | Occupation-specific certificate | Cost per worker (A$) | Cost per worker (Rp million) | Australian course fee (comparison) |
|---|---|---|---|---|---|
| Metal Fitters and Machinists | A$3,120; A$5,320 with practical | None | 3,120 to 5,320 | 38.0 to 64.9 | A$15,379 to A$16,020 (3 yrs, domestic) |
| Structural Steel and Welding | A$3,120; A$5,320 with practical | Weld test to AS/NZS ISO 9606 (on quote) | 3,120 to 5,320 plus weld test | 38.0 to 64.9 plus weld test | A$15,860 to A$16,822 (3 yrs, domestic) |
| Bakers and Pastrycooks | A$3,120; A$5,320 with practical | Food Safety Supervisor certificate (A$130 to A$200) | 3,250 to 5,520 | 39.7 to 67.3 | A$20,200 (1 yr) |
| Cabinetmakers | A$3,120; A$5,320 with practical | None | 3,120 to 5,320 | 38.0 to 64.9 | A$26,800 (2 yrs) |

*Note: Engineering trades are apprenticeship-only for international students, so the domestic full fee is shown. Visa, travel and English test costs are excluded.*

*Source: TRA fee schedule; TAFE Queensland and Charles Darwin University course pages, checked 3 December 2026; Food Safety Supervisor provider fees, read 10 December 2026; Bank Indonesia rate, 1 December 2026 (Rp 12,200 per A$1, the report's reference rate)<sup>[[85]](#ref-85) [[187]](#ref-187) <a id="cite-171"></a>[[171]](#ref-171) [[342]](#ref-342) [[125]](#ref-125)</sup>.*

#### C.4 Country lists, recognition routes and changes to monitor

The mandatory 482 skills assessment (IMMI 18/039) applies only to listed passports. **Indonesia is not listed for any of the 23 TRA-assessed occupations**<sup>[[103]](#ref-103) [[258]](#ref-258)</sup>.

| Occupation | Required for Indonesians? | Countries where mandatory |
| --- | --- | --- |
| Carpenter | No | Brazil, Fiji, Hong Kong, India, Macau, PNG, Philippines, South Africa, Thailand, Vietnam, Zimbabwe |
| Welder First Class / Metal Fabricator | No | Brazil, China, Fiji, Hong Kong, India, Macau, Philippines, South Africa, Thailand, Vietnam, Zimbabwe |
| Cook / Chef | No | Bangladesh, Brazil, China, Fiji, Hong Kong, India, Macau, Nepal, Pakistan, PNG, Philippines, South Africa, Thailand, Vietnam, Zimbabwe |
| Baker / Pastrycook | No | China, Fiji, Hong Kong, India, Macau, PNG, Philippines, South Africa, Thailand, Vietnam, Zimbabwe (plus Brazil for Pastrycook) |
| Motor mechanic (general and diesel) | No | Fiji, Hong Kong, India, Macau, Philippines, South Africa, Thailand, Vietnam, Zimbabwe |
| Fitter (General) / Fitter and Turner | No | Brazil, China, Fiji, Hong Kong, India, Macau, Philippines, South Africa, Thailand, Vietnam, Zimbabwe |

*Source: Migration (IMMI 18/039: Mandatory Skills Assessment—Subclass 482 Visa) Instrument 2018<sup>[[103]](#ref-103)</sup>.*

Indonesia is not listed for Painter either. Caveats: Home Affairs can still request an assessment; the 494 and Direct Entry PR need one; and the list can be amended (Risk P4)<sup>[[84]](#ref-84) [[82]](#ref-82) [[103]](#ref-103)</sup>. Indonesia's real disadvantages are evidence of paid work (C.9) and employer familiarity (580 Indonesian primary 482 grants in Jul–Dec 2025, against 6,220 for India and 4,710 for the Philippines)<sup>[[3]](#ref-3)</sup>.

**Recognition under TRA's Offshore Skills Assessment Program (OSAP).** Licence-free trades receive an Australian Cert III; licensed trades do not:

| Occupation | Recognition outcome (OSAP) | Experience required | Status on arrival |
|---|---|---|---|
| Carpenters and joiners; painting trades workers | Australian Cert III awarded | 3 yrs (5 without formal training) | Qualified tradesperson |
| Electricians; plumbers | Offshore Technical Skills Record | 4 yrs (6 without formal training) | Provisional licence; supervised work and gap training |

*Source: TRA, OSAP Guidelines, July 2026<sup>[[86]](#ref-86)</sup>. Electricians and plumbers are excluded from the 2027–28 pilot (Rule U1).*

**Changes to monitor.** From 1 December 2026, listed-passport applicants in six construction occupations (including carpenter and, for six passports, Welder First Class) must use OSAP; **Indonesia is not listed**<sup>[[79]](#ref-79)</sup>. VETASSESS stopped accepting new Fitter-Welder (323213) and Pastrycook (351112) applications from 30 March 2026<sup><a id="cite-231"></a>[[231]](#ref-231)</sup>; both remain on TRA's OSAP list, so TRA-approved RTOs (e.g. William Angliss Institute) are the route. Indonesian applicants are unaffected on the 482 and use the TRA MSA for the 494 or Direct Entry; they could still choose OSAP voluntarily<sup><a id="cite-87"></a>[[87]](#ref-87) [[85]](#ref-85)</sup> (Risk P6). The 2026–27 Federal Budget committed A$75.1 million over four years to faster trade skills assessments, within an A$85.2 million migrant skills recognition package<sup><a id="cite-121"></a>[[121]](#ref-121)</sup>.

#### C.5 Demand and access data for the ten feasible occupations

| # | Occupation | Stream | Pure-demand rank (combined, of 90) | 482 visas granted (Jul–Dec 2025) | Job ads (Oct 2026) | Indonesia-born workers (2021) | Employed (Feb 2026) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Chefs | Kitchen | 1 | 3,277 | 3,659 | 1,798 | 133,400 |
| 2 | Personal Care Workers | Care | 17 | 851 | 1,482 | 628 | 110,400 |
| 3 | Cooks | Kitchen | 4 | 712 | 1,302 | 716 | 30,700 |
| 4 | Aged and Disabled Carers | Care | 5 | 310 | 3,649 | 911 | 376,300 |
| 5 | Motor Mechanics | Trades | 14 | 1,953 | 3,427 | 124 | 112,600 |
| 6 | Metal Fitters and Machinists | Trades | 8 | 377 | 3,007 | 82 | 119,900 |
| 7 | Welders and Fabricators | Trades | 7 | 708 | 1,669 | 62 | 79,100 |
| 8 | Carpenters and Joiners | Trades | 34 | 358 | 1,010 | 66 | 149,600 |
| 9 | Painters | Trades | 57 | 355 | 581 | 60 | 50,000 |
| 10 | Bakers and Pastrycooks | Kitchen | 13 | 323 | 449 | 383 | 34,200 |

*Note: Primary 482 grants, all nationalities, from Home Affairs' complete BP0014 dataset. Totals for the ten: 9,224 grants, 20,235 job ads and 4,830 Indonesia-born workers. Carpenters had no Indonesian 482 grants in FY 2025–26 (of 887 to all nationalities). Electricians, plumbers, bricklayers, tilers, plant operators, meat workers and agricultural roles were assessed and are not recommended (§2.2.8): state licensing blocks electricians and plumbers<sup><a id="cite-159"></a>[[159]](#ref-159)</sup>; High Risk Work and heavy-vehicle licences can only be obtained in Australia<sup>[[147]](#ref-147) <a id="cite-157"></a>[[157]](#ref-157)</sup>; plant operators are DAMA-only<sup><a id="cite-232"></a>[[232]](#ref-232)</sup>; and meat work needs two years' abattoir experience<sup><a id="cite-242"></a>[[242]](#ref-242)</sup>.*

*Source: §1.4; Department of Home Affairs, BP0014; JSA, IVI; ABS Census 2021; JSA occupation profiles<sup>[[3]](#ref-3) [[73]](#ref-73) [[94]](#ref-94) [[75]](#ref-75)</sup>.*

**Overview by occupation**

| Occupation | Main visa route | English (temp / PR) | Qualification & experience | Assessment for Indonesians | Trainable in Indonesia? | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| Chef | Standard 482 → 186 | 5.0 each band / 6.0 each band | Cert IV Kitchen Management (SIT40521); 1 yr (temp), 3 yrs paid (PR) | None for 482 or 186 TRT; MSA A$795 for Direct Entry only | Fully, with a commercial kitchen | Strong; largest Indonesian occupation |
| Personal care worker | Aged care labour agreement (482 → 186); DAMAs (not on CSOL) | 5.0 overall (R/W 4.5) / 5.5 overall | Cert III Individual Support with 120 placement hours | ANMAC A$545 | Fully, with a care facility | Strong |
| Cook | Standard 482 (CSOL, with caveats); DAMAs for concessions | 5.0 each band / 6.0 each band | Cert III Commercial Cookery (SIT30821); 1 yr / 3 yrs | As for Chef | Fully | Good in regional areas |
| Aged or disabled carer | Aged care labour agreement (482 → 186); DAMAs (not on CSOL) | 5.0 overall (R/W 4.5) / 5.5 overall | Cert III Individual Support | CWA A$595 | Fully, with a care facility | Easiest to qualify; needs an agreement-holding employer |
| Motor mechanic | Standard 482 → 186 | 5.0 each band / 6.0 each band | Cert III Light Vehicle (AUR30620) equivalent; 1 yr / 3 yrs | None for 482; MSA for PR | Partly; RPL for experienced mechanics | Largest trade by 482 grants |
| Metal fitter & machinist | Standard 482 → 186 | 5.0 each band / 6.0 each band | Cert III Engineering – Mechanical (MEM30219) equivalent | None for 482; MSA for PR | Experienced fitters only (apprenticeship-only course) | Experienced workers only |
| Welder & fabricator | Standard 482 → 186; on-hire labour agreements | 5.0 each band / 6.0 each band | Cert III Engineering – Fabrication equivalent | None for 482 or 186 TRT; MSA for 494/Direct Entry | Experienced welders (recognition + weld test) | Strong; edge over the Philippines |
| Carpenter | Standard 482 / 494 | 5.0 each band / 6.0 each band | Cert III Carpentry (CPC30326, replacing CPC30220) | None for 482; MSA for PR | Mostly; White Card in Australia | Viable; timber-framing gap |
| Painter | Standard 482 / 494; DAMAs | 5.0 each band / 6.0 each band | Cert III Painting and Decorating (CPC30620) | None for 482; MSA for PR | Mostly; White Card in Australia | Viable |
| Baker / pastrycook | Standard 482 → 186 (CSOL, with caveats); Company Specific agreements and DAMAs | 5.0 each band / 6.0 each band | Cert III Baking (FBP30521)<sup>[[59]](#ref-59)</sup> or Patisserie (SIT31021)<sup>[[63]](#ref-63)</sup>; 1 yr / 3 yrs | None for 482 or 186 TRT; MSA A$795 for 494/Direct Entry | Fully, with a commercial bakery | Viable from 2028 (2027 if early employer letters of intent) |

*Source: Department of Home Affairs CSOL, Subclass 482, Subclass 186 and aged care labour agreement rules<sup>[[20]](#ref-20) [[21]](#ref-21) [[8]](#ref-8) [[256]](#ref-256)</sup>; IMMI 18/039<sup>[[103]](#ref-103)</sup>; TRA MSA Guidelines<sup>[[83]](#ref-83)</sup>; CWA and ANMAC fee schedules<sup>[[228]](#ref-228) [[226]](#ref-226)</sup>; training.gov.au<sup>[[37]](#ref-37) [[62]](#ref-62) [[64]](#ref-64) [[35]](#ref-35)</sup>.*

#### C.6 Occupation access notes by stream

For the core stream rules, visa pathways and priority processing settings, see §2.2.3–2.2.7. Reference details and caveats not in the main text:

- **Care (§2.2.3–2.2.4):** ACILA requires a tripartite MoU with the relevant union (ANMF, HSU/HWU, or UWU) before lodgement<sup>[[237]](#ref-237)</sup>. Only 583 of 2,649 ACILA visas had gone to offshore applicants to early 2025<sup>[[313]](#ref-313)</sup>, against a 5-year ceiling of up to 22,000<sup><a id="cite-31"></a>[[31]](#ref-31)</sup>; labour agreement grants for direct care rose to 1,740 in 2024–25<sup>[[67]](#ref-67)</sup>. Personal care workers rely on projected growth (+13.8% to 2030), care minutes and provider-reported vacancies<sup>[[69]](#ref-69) [[76]](#ref-76)</sup>, with HumanAbility confirming structural growth under the new Aged Care Act<sup><a id="cite-140"></a>[[140]](#ref-140)</sup>.
- **Kitchen (§2.2.5):** Cooks and chefs use regional DAMAs (Far North Queensland (FNQ), NT, SA, WA, regional VIC/NSW) for concessions; northern hospitality work counts as specified work for 462 holders. **Bakers and pastrycooks** (3511) are on the CSOL and STSOL, but the low-skilled tasks caveat excludes mass-production, franchise, factory and central-distribution roles on standard 482/186 Direct Entry; Company Specific agreements (Ferguson Plarre, Davies Bakery) and 10 regional DAMA bakeries (Appendix E.3)<sup>[[15]](#ref-15)</sup> remove that barrier, and median full-time earnings (A$73,684) sit below the CSIT (A$79,423)<sup>[[18]](#ref-18)</sup>. Bakers miss the scale cut-offs (1,462 openings vs 2,500; score 76.5 vs 80) and join from 2028 (or 2027 if early letters of intent are signed).
- **Trades (§2.2.6–2.2.7):** Motor mechanics (321211, 321212) can add electric vehicle (EV) units<sup>[[36]](#ref-36)</sup>. Metal fitters (MEM30219) and welders (MEM31925)<sup>[[171]](#ref-171) [[61]](#ref-61)</sup> have apprenticeship-length courses, so fitters use experienced-worker recognition and welders use recognition plus AS/NZS ISO 9606 testing with 12 months' payroll evidence<sup>[[82]](#ref-82) [[230]](#ref-230)</sup>. Carpenters and painters obtain their White Card in Australia and must have state licensing checked before recruitment<sup>[[148]](#ref-148) [[57]](#ref-57) [[81]](#ref-81)</sup>.

#### C.7 Indonesian visa grants, PR and competition

| Indonesian visa grants | 2021–22 | 2022–23 | 2023–24 | 2024–25 |
| --- | --- | --- | --- | --- |
| Temporary skilled employment (all applicants incl. family) | 779 | 1,129 | 1,228 | 1,939 |
| Working Holiday Maker (462, all grants) | 1,352 | 8,127 | 9,016 | 13,574 |
| Student | 7,789 | 14,765 | 10,251 | 11,103 |
| Permanent employer-sponsored | 218 | 306 | 297 | 330 |

*Source: Department of Home Affairs, Indonesia country profile<sup>[[11]](#ref-11)</sup>.*

Indonesians received 1.07% of Australian PR grants in 2024–25 (1,979) and 0.75% of employer-sponsored grants (330 of 44,000), against 3,834 for the Philippines and 12,762 for India<sup>[[16]](#ref-16)</sup>. The largest Indonesian primary temporary skilled occupations in 2024–25 were Chef (268), Café/Restaurant Manager (72), Cook (52), Metal Fitter (47) and Baker/Pastrycook (33)<sup>[[24]](#ref-24)</sup>. NSW (46%) and WA (20%) take the most Indonesian primary grants<sup>[[11]](#ref-11)</sup>. A Base case of 155 placements a year by 2029 would materially enlarge this corridor.

| Country | EF EPI 2026 (rank of 117) | Primary temporary skilled grants, 2024–25 | Grants per million working-age people (15–64) | All grants incl. family |
| --- | --- | --- | ---: | --- |
| Philippines | 565 (25th, high) | 10,140 | 144 | 17,995 |
| India | 479 (69th, low) | 12,360 | 13 | 26,875 |
| Nepal | 518 (47th, moderate) | 3,660 | 192 | 6,667 |
| Indonesia | 469 (73rd, low) | 1,180 | 6 | 1,939 |

*Source: EF EPI 2026<sup>[[247]](#ref-247)</sup>; Home Affairs temporary resident (skilled) report<sup>[[24]](#ref-24)</sup>; country profile and Migration Program reports<sup>[[11]](#ref-11) [[16]](#ref-16)</sup>; working-age population (15–64) per World Bank working-age population (15–64) series.*

Indonesia's gap is not about population size: per working-age person it sends a sixth as many skilled workers as India and about a thirtieth as many as Nepal.

**Primary 482 visas by occupation and citizenship, 2025–26**

| Occupation | Total grants | Philippines | Indonesia | Vietnam | Main source |
|---|---|---|---|---|---|
| Metal Fitters and Machinists (3232) | 990 | 331 (33.4%) | 24 (2.4%) | 0 | Philippines; UK; Zimbabwe |
| Structural Steel and Welding (3223) | 1,650 | 1,054 (63.9%) | 12 (0.7%) | 18 (1.1%) | Philippines |
| Bakers and Pastrycooks (3511) | 654 | 37 (5.7%) | 18 (2.8%) | 103 (15.7%) | Nepal; Vietnam |
| All manufacturing-sponsored grants | 5,491 | 29.6% | 75 (1.4%) | 2.5% | Philippines; China; India |

*Source: Department of Home Affairs, BP0014, locked 30 September 2026<sup>[[3]](#ref-3)</sup>. In healthcare-sponsored grants the Philippines received 11.1% (1,308 of 11,749) and Indonesia 0.47% (55).*

![Figure C.1: Top Indonesian occupations, primary temporary skilled grants, 2024–25 (orange = priority occupation)](../figures/ws2/report/fig_ws2_top_occupations.png)

![Figure C.2: Share of Indonesian primary grants by state, 2024–25](../figures/ws2/report/fig_ws2_state_shares.png)

![Figure C.3: Indonesian temporary visa holders by visa, 30 September 2026](../figures/ws2/report/fig_ws2_temp_visas.png)

#### C.8 482 government and assessment charges (from 1 July 2026)

| Charge | Payer | A$ |
| --- | --- | --- |
| SBS (once per business, 5 years) | Employer | 420<sup>[[248]](#ref-248) [[254]](#ref-254)</sup> |
| 482 nomination | Employer | 330<sup>[[248]](#ref-248) [[254]](#ref-254)</sup> |
| Skilling Australians Fund levy, 482 | Employer | 1,200/yr (turnover under A$10m) or 1,800/yr<sup>[[248]](#ref-248) [[254]](#ref-254)</sup> |
| 482 visa application charge (main applicant) | Employer (Talent Hub model) | 4,015<sup>[[21]](#ref-21) [[254]](#ref-254)</sup> |
| Skills assessment + IELTS (per worker) | Employer / Talent Hub | 895–945 care (ANMAC or CWA + ~350 IELTS); ~350 kitchen and trades on the 482 (IELTS only)<sup>[[226]](#ref-226) [[228]](#ref-228) [[82]](#ref-82)</sup> |
| 186 nomination / SAF levy / visa charge | Employer / employer / worker | 540 / 3,000–5,000 / 6,140<sup>[[8]](#ref-8) [[248]](#ref-248) [[254]](#ref-254)</sup> |

Government charges for a 4-year 482 come to **A$5,130–7,530 per worker for the employer, or A$9,145–11,545 including the visa charge**. Australian law lets the worker pay the visa charge, but KP2MI Regulation 17/2025 makes placement costs, including the work visa, an employer cost by default<sup>[[213]](#ref-213)</sup>. The Talent Hub model assumes the employer pays in every stream.

#### C.9 Evidence of paid work

| Evidence | Home Affairs 482 (Core Skills) | TRA (trades, kitchen) | CWA | ANMAC |
| --- | --- | --- | --- | --- |
| Payslips | Accepted to verify 1+ year full-time paid work in the last 5 years | 3, naming applicant and employer | Not specified | 2 and/or tax statements |
| Bank statements | Accepted as corroborating salary deposits | Salary deposits visible | Not specified | Not established |
| Tax or social-insurance records | Accepted (incl. BPJS) | Accepted | Not specified | Tax listed |
| Employer reference | Required (duties, hours, dates) | TRA employer template | Employer letter or service statement | Professional reference |
| Statutory declaration | Insufficient on its own | Not a substitute | Not specified | Not a substitute |
| Cash-paid work | High refusal risk without corroboration | Needs documentary verification | May be excluded | Cannot be assessed |

*Source: TRA evidence-of-pay rules and MSA guidelines; CWA and ANMAC checklists; Home Affairs 482 Core Skills requirements<sup>[[88]](#ref-88) [[83]](#ref-83) [[228]](#ref-228) [[227]](#ref-227) [[21]](#ref-21)</sup>.*

Most informally employed or cash-paid tradespeople could not prove their experience, which is why the trainee pathway builds in documented paid employment (Appendix I).

#### C.10 Occupations assessed and not recommended

Six groups were assessed and not recommended for the 2027 pilot (see Section 2.2.8 for the full summary of exclusions: electricians and plumbers; plant operators, High Risk Work Licence roles and truck drivers; concreters; meat processing; agriculture and horticulture; and other manufacturing). Detailed reference on the Meat Industry Labour Agreement (MILA) is below.

> **Meat processing and the MILA**
>
> - **Coverage:** Skilled Meat Worker (070499: slaughterer and boner/slicer tasks) through the 482 (up to 4 years), 494 and 186.<sup>[[242]](#ref-242)</sup> Meat Process Worker (831311) is reachable only through the Orana and Murray DAMAs, which apply the same MILA assessment and experience rules.<sup><a id="cite-164"></a>[[164]](#ref-164) <a id="cite-163"></a>[[163]](#ref-163)</sup>
> - **Entry:** IELTS 5.0 overall with no band minimum, but 2 years at an acceptable meat processing establishment (or 9 months at an Australian plant) for the 482, 3 years in Australia for the 186, and a video-recorded practical assessment against Cert III Meat Processing by a MINTRAC-registered assessor.<sup>[[242]](#ref-242) <a id="cite-259"></a>[[259]](#ref-259) <a id="cite-34"></a>[[34]](#ref-34) <a id="cite-33"></a>[[33]](#ref-33) <a id="cite-32"></a>[[32]](#ref-32)</sup>
> - **Pay and limits:** full CSIT (A$79,423), or 90% (A$71,481) at Category 3 regional plants; overseas workers capped at a third of a plant's workforce; no on-hire; labour market testing; no recovery of recruitment costs from workers.<sup>[[242]](#ref-242) [[248]](#ref-248)</sup>
> - **Market:** Pacific Australia Labour Mobility (PALM) workers already make up about a third of the red meat processing workforce, and processors warn that visa processing changes could slow skilled meat worker visas.<sup><a id="cite-318"></a>[[318]](#ref-318) <a id="cite-316"></a>[[316]](#ref-316) <a id="cite-317"></a>[[317]](#ref-317)</sup> Processing roles rank 130th–131st of 132 groups on job openings, as projected job losses outweigh current ads.<sup>[[335]](#ref-335) [[72]](#ref-72)</sup>
> - **Verdict:** at most a later, small employer-led pilot with halal export plants<sup><a id="cite-130"></a>[[130]](#ref-130)</sup>, once the MILA template confirms that Indonesian export abattoirs count as acceptable establishments. Butchers and smallgoods makers (351211) are on the CSOL and could follow the cook model if employers ask.<sup>[[107]](#ref-107) [[20]](#ref-20)</sup>

### Appendix D: Delivering training in Indonesia and legal detail

#### D.1 Offshore delivery rules (RTO Standards, ASQA, transnational model)

- **RTO Standards:** the 2025 Standards apply in full offshore. Trainers need Australian trainer credentials and industry experience; the Indonesian partner works under a written third-party agreement and cannot issue certificates; the Australian RTO stays fully responsible for quality<sup><a id="cite-110"></a>[[110]](#ref-110) [[101]](#ref-101) <a id="cite-58"></a>[[58]](#ref-58)</sup>.
- **ASQA:** no separate approval is needed, but the qualification must already be on scope and the RTO must notify ASQA of the overseas location<sup>[[118]](#ref-118) [[116]](#ref-116)</sup>, and of any third-party agreement within 30 calendar days of entering or ending it<sup>[[118]](#ref-118) [[101]](#ref-101)</sup>. RTOs registered with the Victorian or WA regulators remain regulated by them for offshore delivery, as we understand it; to be confirmed with the regulator<sup>[[158]](#ref-158)</sup>.
- **Transnational model:** Australian vocational education and training (VET) qualifications may be delivered partly in Indonesia and partly in Australia. The offshore part must be face-to-face and no more than 60% of the course may be completed in Australia. Meeting the 2027 managed-growth criteria of the Department of Employment and Workplace Relations (DEWR) exempts onshore students from the 2027 caps and gives priority student-visa processing. Components requiring Australian workplaces or licensing must be done in Australia<sup><a id="cite-113"></a>[[113]](#ref-113)</sup>.

**Qualifications outside the ten feasible occupations**

| Qualification | Where it can be delivered | Australia-only steps |
| --- | --- | --- |
| Bricklaying, concreting, steelfixing (CPC31120) | Mostly Indonesia, with a simulated Australian worksite<sup><a id="cite-54"></a>[[54]](#ref-54) <a id="cite-39"></a>[[39]](#ref-39) <a id="cite-46"></a>[[46]](#ref-46)</sup> | White Card; state contractor licensing |
| Scaffolding, rigging | Split<sup><a id="cite-44"></a>[[44]](#ref-44) <a id="cite-42"></a>[[42]](#ref-42)</sup> | White Card + High Risk Work Licence<sup>[[162]](#ref-162)</sup> |
| Plumbing family | Split<sup><a id="cite-50"></a>[[50]](#ref-50) <a id="cite-51"></a>[[51]](#ref-51) <a id="cite-52"></a>[[52]](#ref-52) <a id="cite-53"></a>[[53]](#ref-53) <a id="cite-56"></a>[[56]](#ref-56)</sup> | White Card, registration, licensing<sup><a id="cite-151"></a>[[151]](#ref-151)</sup> |
| UEE30820 Electrician | Mostly Australia<sup><a id="cite-66"></a>[[66]](#ref-66)</sup> | Gap course, supervised work, licence<sup><a id="cite-229"></a>[[229]](#ref-229)</sup> |
| CPC40120 Cert IV Building & Construction | Mostly Indonesia<sup><a id="cite-55"></a>[[55]](#ref-55)</sup> | White Card; builder licensing |

*Note: Team feasibility assessment from training.gov.au workplace and simulation rules, state licensing and TRA requirements (row-level citations in table).*

#### D.2 Ownership and licensing (IA-CEPA)

| Area | What is allowed |
| --- | --- |
| Ownership (IA-CEPA) | Up to 67% Australian ownership, usually as a joint venture<sup>[[135]](#ref-135)</sup> |
| Location | No geographic limits within Indonesia<sup>[[135]](#ref-135)</sup> |
| Qualifications | Indonesian levels 1–5; all ASQA-registered Australian qualifications; short courses<sup>[[135]](#ref-135) [[136]](#ref-136)</sup> |
| Trainers | Australian trainer requirements accepted<sup>[[135]](#ref-135)</sup> |
| Licensing | Business licence through OSS, plus a Ministry of Manpower (Kemnaker) training licence; Indonesian standard business classification (KBLI) code 85571 (technical training). Foreign-owned providers may need a cooperation agreement with an accredited Indonesian training centre (LPK)<sup>[[205]](#ref-205) [[283]](#ref-283)</sup> |
| Future changes | IA-CEPA General Review under way, with calls to raise the 67% cap<sup><a id="cite-134"></a>[[134]](#ref-134)</sup> |

*Source: DFAT IA-CEPA documents and TVET side letter; Indonesian licensing rules (row-level citations in table).*

Inside the D-HUB SEZ, Government Regulation 40/2021 and Government Regulation 38/2024 provide for 100% foreign ownership of qualifying education activities in special economic zones<sup>[[328]](#ref-328)</sup>, though vocational providers are untested; confirm with Indonesian counsel (Risk O4).

#### D.3 Indonesian placement law (Law 18/2017 on the Protection of Indonesian Migrant Workers)

- **Worker eligibility:** aged 18+, healthy, registered for `BPJS Ketenagakerjaan` social security and on the government Sistem Komputerisasi Pelindungan Pekerja Migran Indonesia (SISKOP2MI) system; workers who leave outside it get limited state protection<sup>[[217]](#ref-217) [[196]](#ref-196) [[210]](#ref-210)</sup>.
- **Who may place workers:** the government agency (KP2MI), a licensed placement company (P3MI), or a company placing workers for its own business (KP2MI Regulation 2/2026, in force 5 March 2026)<sup>[[217]](#ref-217) [[211]](#ref-211) <a id="cite-209"></a>[[209]](#ref-209)</sup>.
- **P3MI licence (SIP3MI):** at least Rp 5 billion paid-up capital, a Rp 1.5 billion guarantee deposit in a **state-owned bank** (Mandiri, BRI, BNI or BTN; a private bank such as Indonesian partner banks cannot hold this deposit), a three-year placement plan and adequate facilities (Article 54)<sup>[[217]](#ref-217)</sup>. Each recruitment drive needs a permit (SIP2MI)<sup>[[216]](#ref-216)</sup>, and a placement agreement must be signed before the employment contract and departure.
- **Placement costs:** KP2MI Regulation 17/2025 makes training, certification, agency services, work visa, flights, medical checks and social security the employer's cost by default, while allowing worker costs in some cases<sup>[[195]](#ref-195) [[213]](#ref-213)</sup>. Commentators argue this conflicts with Law 18/2017<sup><a id="cite-250"></a>[[250]](#ref-250)</sup>. The safer policy is **zero cost to workers in every stream**, confirmed by Indonesian counsel.
- **No cost recovery from workers:** Indonesian rules and Australian law (`Migration Act 1958 ss 245AR–245AS`; `Migration Regulations 1994 reg 2.87`) prohibit recovering recruitment, placement, nomination, levy or sponsorship costs from workers, even with consent<sup>[[108]](#ref-108)</sup>. Lawful pre-recruitment tuition and permitted finance (self-funded tuition, general OJK-licensed study loans, or scholarships and IA-CEPA Katalis co-funding, subject to Indonesian and Australian counsel) are legally distinct and need sign-off by Indonesian and Australian counsel before launch. Fuji Academy's student-paid Japan program (Rp 45 million) is not an employer-paid model.
- **The Hub operator is not a licensed P3MI.** It should partner with one at first, rather than tie up Rp 6.5 billion in its own licence (Risk O3)<sup>[[216]](#ref-216) [[217]](#ref-217)</sup>.

**P3MI partner shortlist (7 formal-sector candidates)**

Only PT Japan Care Support Indonesia has a verified licence number (SIP3MI 0295010150134), though its corporate ownership is unverified<sup>[[332]](#ref-332)</sup>; every other candidate must be checked on KP2MI's `SISKOP2MI`/`SIP3MI` register (licence active, no sanctions, recruitment permit capacity) before a request for proposal (RFP).

| Candidate P3MI | Base | Formal-sector track record | Stream fit |
| --- | --- | --- | --- |
| **PT Japan Care Support Indonesia** (Fuji Academy, BSD City) | BSD City, Banten | Licence SIP3MI 0295010150134 verified (ownership unverified); 600+ caregivers placed in Japan<sup>[[332]](#ref-332)</sup> | Care (local peer; test appetite for Australia) |
| **PT Binawan Inti Utama** (Binawan Group) | East Jakarta | Healthcare specialist; documented Australian personal care worker recruitment<sup>[[308]](#ref-308) [[310]](#ref-310) <a id="cite-296"></a>[[296]](#ref-296) [[210]](#ref-210)</sup> | Care (primary Wave 1 candidate) |
| **PT Prama Ultra Global Interprise** | Badung, Bali | Australian formal-sector job orders incl. cooks<sup>[[210]](#ref-210)</sup> | Kitchen |
| **PT Ratu Oceania Raya** | Jakarta / Tangerang / Bali | International hospitality and cruise crew, incl. cooks<sup><a id="cite-297"></a>[[297]](#ref-297) [[210]](#ref-210)</sup> | Kitchen |
| **PT Alzubara Manpower Indonesia** | Bekasi | Welding, fitting, cooks and caregiving placements across Asia, Europe and the Middle East<sup><a id="cite-293"></a>[[293]](#ref-293) [[210]](#ref-210)</sup> | Trades, Kitchen, Care |
| **PT Sukses Mandiri Utama** | Bekasi | Manufacturing, technical and caregiver placements (Taiwan, Malaysia, Brunei, Poland)<sup><a id="cite-298"></a>[[298]](#ref-298) [[210]](#ref-210)</sup> | Trades, Care |
| **PT Bahana Mega Prestasi** | Bekasi | Industrial and caregiver placements since 2007 (Taiwan, Japan)<sup><a id="cite-294"></a>[[294]](#ref-294) [[210]](#ref-210)</sup> | Trades, Care |

*Source: Project team P3MI screening against KP2MI `SISKOP2MI` disclosures and operator portals (row-level citations in table). PT Maharani Tri Utama Mandiri (South Tangerang) is a reserve. Human resources outsourcing firms without an overseas placement licence are excluded.*

**Six-point P3MI due-diligence checklist** (all six must pass before a master cooperation agreement or any pilot cohort; Section 2.3)

| # | Requirement | Legal and risk basis | Evidence required before contract |
| --- | --- | --- | --- |
| 1 | Active licence and per-cohort recruitment permit | Law 18/2017; PP 59/2021; KP2MI Reg 2/2026<sup>[[217]](#ref-217) [[216]](#ref-216) [[209]](#ref-209)</sup> | Live KP2MI register extract; permit matched to Australian job orders |
| 2 | No sanctions, suspensions or unresolved complaints (36 months) | Risks E1, P7 | KP2MI confirmation, dispute warranty, 2 employer references |
| 3 | Binding Employer Pays clause: no worker fees, deductions, bonds or guarantees | Migration Act ss 245AR–245AS; reg 2.87; Law 18/2017<sup>[[217]](#ref-217) [[1]](#ref-1) [[108]](#ref-108)</sup> | Executed indemnity and termination-for-cause clause |
| 4 | Open-book, audited fee schedule | KP2MI Reg 17/2025; Risk E1<sup>[[213]](#ref-213) [[1]](#ref-1)</sup> | Line-item schedule separating third-party costs from service margin; annual audit |
| 5 | Rp 1.5 billion state-bank deposit and BPJS registration | Law 18/2017 Arts 5 and 54; PP 59/2021<sup>[[217]](#ref-217) [[216]](#ref-216) [[196]](#ref-196)</sup> | State-bank confirmation; procedure linking every cohort to BPJS |
| 6 | Single official recruitment portal with anti-scam verification | Risks E1, E3<sup>[[322]](#ref-322) [[210]](#ref-210)</sup> | Written ban on field brokers (*calo*); one the Hub operator-branded intake portal |

#### D.4 Australian sponsor obligations

- **No cost recovery:** sponsors cannot ask visa holders to pay recruitment, sponsorship or nomination costs, migration agent fees or the SAF levy, even if the worker agrees<sup>[[21]](#ref-21)</sup>.
- **Salary thresholds:** Core Skills nominations must pay at least A$79,423 or market rate, the same figure as the Temporary Skilled Migration Income Threshold (TSMIT) for the 494; this rules out most entry-level roles without an agreement concession<sup>[[18]](#ref-18)</sup>.
- **Labour market testing:** advertise for at least 28 days on two national platforms within four months before lodging<sup>[[21]](#ref-21) [[19]](#ref-19)</sup>.
- **Ongoing duties:** equal terms with Australian workers, work only in the nominated occupation, no on-hire to unrelated businesses, record keeping and cooperation with inspectors<sup>[[21]](#ref-21)</sup>.

**Genuine work for the documented work year (Appendix D.4).**

**What counts as genuine work.** Home Affairs requires 12 months' full-time experience in the nominated occupation, at skilled level, within the past five years; unpaid placements, classroom hours and trainee stipends do not count<sup>[[21]](#ref-21) [[111]](#ref-111)</sup>. Every counted placement must therefore be:
1. **Full-time**, with a direct employment contract from the operating business (not the Talent Hub);
2. **Skilled**, performing the ANZSCO duties of the nominated occupation;
3. **Paid at market or award rates**, never a training stipend;
4. **An ongoing operational role** the business would fill anyway, not a contrived 12-month stint.

**Related-party verification.** Because the Talent Hub and the host businesses sit in the same group, Home Affairs and TRA will verify the work history, as they routinely do for related-party employment<sup>[[83]](#ref-83) [[88]](#ref-88)</sup>. Standard records cover this: independent operating-business payroll; monthly BPJS Ketenagakerjaan contributions (UU BPJS, Law No. 24 of 2011)<sup><a id="cite-218"></a>[[218]](#ref-218)</sup>; PPh 21 withholding slips (PP No. 58 of 2023)<sup><a id="cite-215"></a>[[215]](#ref-215)</sup>; and direct bank pay matching payslips and signed duty statements, giving at least two independent pay-evidence types per year claimed. External Migration Counsel runs a routine check of the first cohort's files before lodgement.

**Possible affiliated industrial and hospitality businesses host businesses and fit with Australian requirements**

| Possible host business | Occupations | Fit | Constraint to manage |
| --- | --- | --- | --- |
| **Local industrial mills and refineries** (mills, boilers, refineries) | Metal fitters (3232); welders and fabricators (3223) | **Strong.** Continuous plant maintenance, pressure piping and fabrication shops create ongoing fitter and welder roles | Metal fitters: experienced-worker pathway only (MEM30219 is apprenticeship/RPL-based); welders need AS/NZS ISO 9606 weld tests alongside employment |
| **Local hotel and conference kitchens** (BSD City and Greater Jakarta hotels and resorts) | Cooks (3514); chefs (3513); bakers and pastrycooks (3511) | **Strong.** Banquet, hotel and conference kitchens, including pastry sections, suit both experienced-worker checks and 12-month roles for trainee-pathway graduates | Chefs (SIT40521) need supervisory duties (experienced-worker pathway only); duties must appear on full-time kitchen rosters |
| **Local heavy-vehicle workshops** (mining and heavy-fleet) | Motor mechanics (3212, diesel/mobile plant) | **Partial.** Genuine heavy-plant diagnostics for Komatsu and mining sponsors | Few Group workshops service the truck brands Australian employers use; most mechanics come from external dealer networks |
| *Excluded:* Township property and construction | Carpenters (3312); painters (3322) | **Not used.** Site work is largely subcontracted on cash *borongan* (lump-sum) terms, which fails pay-evidence tests; carpenters also face a mismatch with Australian timber framing (Risk O5) | Source these trades from external employers through Wave 2/3 sponsors |

*Source: Project team mapping against affiliated industrial and hospitality business lines, TRA guidelines<sup>[[83]](#ref-83) [[88]](#ref-88)</sup> and Section 2.2–2.3.*

**Payroll rule.** A placement counts toward the work year only if it is a full-time, skilled, market-paid role the business would fill anyway, on the operating business's own payroll with at least two independent pay-evidence types; Home Affairs and TRA verify related-party work histories (Appendix D.4).<sup>[[21]](#ref-21) [[83]](#ref-83)</sup>

Before trainee-pathway places are offered to Wave 2 employers, each participating host business would confirm real headcount, a market payroll budget and supervisory capacity before places are offered.

#### D.5 RTO partner matrix

Providers are ranked by tier, then by weighted coverage of all 10 priority occupations (rank 1 = 9 … rank 10 = 0; all on scope = 45; method in A.3)<sup>[[335]](#ref-335)</sup>.

| Rank | RTO | Tier | Care | Cook | Chef | Motor mech. | Fitter | Welder | Carpenter | Painter | Bakers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | CQUniversity (Thiess, Balikpapan, since 1992)<sup>[[176]](#ref-176) <a id="cite-174"></a>[[174]](#ref-174)</sup> | 1 | ✔ | ✔ | ✔ | ◆ | ✔ | ◆ | ✔ | – | – |
| 2 | Melbourne Polytechnic (Bali campus)<sup>[[155]](#ref-155)</sup> | 1 | ✔ | ◆ | ✔ | – | ✔ | ✔ | ✔ | ✔ | not on scope / not listed |
| 3 | Holmesglen (Muhammadiyah Foundation; Universitas Muhammadiyah Tangerang English centre, 2014–2020, concluded, >10,000 graduates; ongoing PT ODG Technical Skill Development Centre electrical trades facility, East Jakarta, via Katalis)<sup>[[178]](#ref-178)</sup> | 1 | ✔ | ✔ | ✔ | – | – | ✔ | ✔ | ✔ | ✔ |
| 4 | UNE Partnerships (online delivery to Binawan University nurses, Jakarta)<sup>[[308]](#ref-308) [[311]](#ref-311)</sup> | 1 | ◇ | – | – | – | – | – | – | – | – |
| 5 | TAFE Queensland (past Indonesia projects; Australia Pacific Training Coalition (APTC) Pacific)<sup>[[167]](#ref-167) <a id="cite-189"></a>[[189]](#ref-189)</sup> | 2 | ◆ | ◆ | ✔ | ◆ EV | ◆ | ◆ | ◆ | ✔ | ✔ |
| 6 | CDU TAFE (Cert III Individual Support in Timor-Leste; past Katalis short-course co-design)<sup>[[170]](#ref-170) <a id="cite-169"></a>[[169]](#ref-169)</sup> | 2 | ◆ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | – | ✔ |
| 7 | The Gordon (Jakarta pilot, July–August 2026: skill sets only)<sup><a id="cite-154"></a>[[154]](#ref-154)</sup> | 2 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | not on scope / not listed |
| 8 | TAFE SA (2017 West Java agreement, no delivery; Sri Lanka cookery by RPL)<sup><a id="cite-190"></a>[[190]](#ref-190) <a id="cite-152"></a>[[152]](#ref-152)</sup> | 2 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | not on scope / not listed |
| 9 | RMIT University, vocational (2025 cyber-security training with Indonesia)<sup><a id="cite-182"></a>[[182]](#ref-182)</sup> | 2 | ✔ | – | – | – | – | – | ✔ | – | not on scope / not listed |
| 10 | TAFE NSW (Fiji since 1998; Nepal cookery RPL; Philippines aged care)<sup><a id="cite-186"></a>[[186]](#ref-186)</sup> | 3 | ✔ | ✔ | ✔ | ✔ EV | ✔ | ✔ | ✔ | ✔ | not on scope / not listed |
| 11 | Chisholm Institute (China; Sri Lanka)<sup><a id="cite-172"></a>[[172]](#ref-172)</sup> | 3 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | – | not on scope / not listed |
| 12 | South West TAFE (China, since 2006)<sup><a id="cite-324"></a>[[324]](#ref-324)</sup> | 3 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | – | not on scope / not listed |
| 13 | Box Hill Institute (Singapore)<sup><a id="cite-168"></a>[[168]](#ref-168)</sup> | 3 | ✔ | ✔ | ✔ | ✔ EV | – | – | ✔ | – | ✔ |
| 14 | William Angliss Institute (Sri Lanka cookery)<sup><a id="cite-194"></a>[[194]](#ref-194) <a id="cite-173"></a>[[173]](#ref-173)</sup> | 3 | – | ◆ | ◆ | – | – | – | – | – | ✔ |
| 15 | South Metropolitan TAFE (offshore workers trained in Perth)<sup>[[183]](#ref-183) <a id="cite-184"></a>[[184]](#ref-184)</sup> | 4 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ |
| 16 | North Metropolitan TAFE (Mauritius)<sup><a id="cite-181"></a>[[181]](#ref-181)</sup> | 4 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | not on scope / not listed |
| 17 | Kangan Institute (advisory only, India and Cambodia)<sup><a id="cite-179"></a>[[179]](#ref-179) <a id="cite-180"></a>[[180]](#ref-180)</sup> | 5 | ✔ | ✔ | ✔ | ✔ EV | ✔ | ✔ | ✔ | ✔ | not on scope / not listed |
| 18 | SuniTAFE (advisory, China)<sup><a id="cite-156"></a>[[156]](#ref-156)</sup> | 5 | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | ✔ | – | not on scope / not listed |
| 19 | Federation University TAFE (2026 Vietnam agreements)<sup><a id="cite-177"></a>[[177]](#ref-177)</sup> | 5 | ✔ | ✔ | – | ✔ | ✔ | ✔ | ✔ | – | not on scope / not listed |

*Note: ◆ = delivered offshore in person (verified) and on Australian scope; ◇ = delivered offshore online only; ✔ = on current Australian scope (training.gov.au, 14 December 2026) but not verified offshore; – = not on scope; not on scope / not listed = Bakers scope (FBP30521 or SIT31021) not on scope or not listed in the bakery check below (Melbourne Polytechnic holds Patisserie for domestic delivery only); EV = also holds the Cert III in Automotive Electric Vehicle Technology (no score effect). Carpentry is counted on CPC30326, welding on MEM31925 and motor mechanics on AUR30620 (CQU's ◆ is for heavy diesel, Certificate III in Mobile Plant Technology (AUR31216)) and Bakers on FBP30521 or SIT31021 (weight 0, no score effect). Australian scope does not establish that a provider will deliver in BSD City.*

*Source: training.gov.au scope records (14 December 2026) and provider offshore-delivery evidence (row-level citations in table).*

**Bakery qualifications.** Cert III in Baking (FBP30521)<sup>[[59]](#ref-59)</sup> and Cert III in Patisserie (SIT31021)<sup>[[63]](#ref-63)</sup> are on scope at Holmesglen, TAFE Queensland, CDU TAFE, William Angliss, South Metropolitan TAFE and Box Hill (Patisserie also at Melbourne Polytechnic, domestic only); CQUniversity and UNE hold neither. Published international fees run about A$17,400–23,000 for one year: TAFE Queensland offers both qualifications (1 year, A$20,200), CDU TAFE offers FBP30521 (A$17,420) and William Angliss Institute (rank 14) offers both (A$21,840–23,000)<sup>[[192]](#ref-192)</sup>. Offshore delivery is unverified for all.

![Figure D.1: Offshore footprint of Australian RTOs in Indonesia and the Pacific](../figures/3_delivery_model/08_rto_map.png)

**A WA or Darwin partner for the trades.** Perth is 1 hour ahead of Jakarta and Darwin 2.5, against 3–4 for the east coast. WA holds 22–31% of welder, fitter, painter and mechanic ads, about twice its share of all ads (Section 1.3), took 20% of Indonesian primary skilled visa grants in 2024–25<sup>[[11]](#ref-11)</sup> and has regional DAMAs<sup><a id="cite-251"></a>[[251]](#ref-251)</sup>; its TAC-registered TAFEs issue national qualifications<sup><a id="cite-160"></a>[[160]](#ref-160)</sup>. A split model is practical: an Indonesia-experienced RTO for care and cookery, and South Metropolitan TAFE (WA; rank 15)<sup>[[183]](#ref-183) [[184]](#ref-184)</sup> or CDU TAFE (Darwin; rank 6) for the metal trades. The employer shortlist leans to northern Australia: WA-hiring employers (Civmec, Komatsu, Programmed, WesTrac, Monadelphous) suit a WA partner, while the NT group (ARRCS, Voyages, BMD Group) favours CDU TAFE, which already works in Timor-Leste.

**RTO and industry partners as job pathways:**
- **RTO embedded with an employer:** CQUniversity has trained 1,600+ Cert III apprentices for Thiess in Balikpapan since 1992<sup>[[176]](#ref-176)</sup>; the model can extend to Thiess Australia.
- **RTO linked to selection:** UNE delivers Cert III online for Talent Connect; ARRCS selects from each Jakarta cohort<sup>[[308]](#ref-308) [[310]](#ref-310)</sup>.
- **Industry-association RTO:** NSW's motor trades association (MTA NSW) trains dealer apprentices on site<sup><a id="cite-320"></a>[[320]](#ref-320)</sup>; MTA South Australia's group scheme was the state's largest automotive apprentice employer in 2019<sup><a id="cite-240"></a>[[240]](#ref-240)</sup>.
- **Employer-run training:** Hino and Scania induct recruits themselves<sup><a id="cite-326"></a>[[326]](#ref-326) <a id="cite-327"></a>[[327]](#ref-327)</sup>, reducing pre-arrival training needs.

### Appendix E: Shortlisted employer profiles

#### E.1 Shortlist and scoring method

The full database of **54 mapped sponsors** (Care 13, Kitchen 17 including 2 corporate and 10 regional DAMA bakeries, Trades 24) is in the Data Pack, `1_Employer_Database` (Guide to the Appendices). This appendix profiles the high-potential shortlist only. An employer passed screening with at least one piece of evidence of a labour agreement, DAMA, sponsored job ads or overseas recruitment. Each was then rated 1–5 on five criteria, weighted and multiplied by 20 (a 20–100 score):

| Criterion | Weight | What it measures |
| --- | --- | --- |
| Demand | 25% | How continuously the employer hires Talent Hub occupations<sup><a id="cite-337"></a>[[337]](#ref-337) <a id="cite-300"></a>[[300]](#ref-300) <a id="cite-114"></a>[[114]](#ref-114)</sup> |
| Sponsorship readiness | 25% | Current labour agreement, DAMA or sponsorship history<sup>[[15]](#ref-15) [[7]](#ref-7) [[333]](#ref-333)</sup> |
| Cohort capacity | 20% | Workers it could take per intake |
| Occupation alignment | 20% | Match with the ten feasible occupations |
| Southeast Asian readiness | 10% | Existing Filipino, Indonesian or other Southeast Asian workforce or recruitment<sup>[[323]](#ref-323) [[292]](#ref-292) [[310]](#ref-310) [[120]](#ref-120)</sup> |

Worked example: Programmed is rated 5 / 5 / 4 / 5 / 5, giving (0.25×5 + 0.25×5 + 0.2×4 + 0.2×5 + 0.1×5) × 20 = 96. Agreements were checked on 8 December 2026 against the Home Affairs register at 30 September 2026 and must be rechecked before outreach<sup>[[15]](#ref-15)</sup>. "Experienced only" means the employer recruits job-ready workers; "experienced or trainee" means it will also take trainees once they have a year of documented work.

**Shortlist and waves.** Fifteen employers, five per stream, form the high-potential shortlist in Section 2.5. Six are Wave 1 pilot anchors: ARRCS, BaptistCare, Accor, Voyages, Programmed and Civmec. Nine are Wave 2: Estia Health, Opal HealthCare and Calvary (Care); Minor Hotels, Ferguson Plarre Bakehouses and Davies Bakery (Kitchen); and WesTrac, Monadelphous and Higgins Coatings (Trades). Tables E.2–E.4 also cover next-tier and watch-list sponsors, including DAMAs expiring in 2027 (ARRCS NT, Estia Health SA Regional, Australian Venue Co FNQ) that must be renewed before 2027–28 nominations.

#### E.2 Care

Thirteen aged care providers are scored (11 in Tiers 1–2). The seven outreach targets (five shortlisted):

| Employer (score, tier) | Agreements | Profile and pitch | Wave; intake/yr |
| --- | --- | --- | --- |
| BaptistCare (94, Tier 1) | ACILA (NSW/ACT 2024–29; WA 2025–30) | Faith-based provider, 12,000+ staff; lists Indonesian staff in its WA workforce breakdown<sup>[[120]](#ref-120) [[264]](#ref-264)</sup>. Pitch pre-trained CHC33021 graduates, employer-paid | Wave 1 co-anchor (10 places); 10–20 |
| Estia Health (94, Tier 1) | ACILA, Company Specific, Skilled Refugee Pilot (all 2024–29); SA Regional DAMA (2022–27, verify renewal) | ~100 homes; overseas applications portal; 20 Indonesia-linked staff<sup><a id="cite-272"></a>[[272]](#ref-272) <a id="cite-271"></a>[[271]](#ref-271)</sup> | Wave 2 (2028); 10–20 |
| Opal HealthCare (92, Tier 1) | ACILA; South West DAMA (both 2024–29) | ~150 homes; 220 sponsorships in 2025, mainly nurses<sup><a id="cite-291"></a>[[291]](#ref-291) <a id="cite-290"></a>[[290]](#ref-290) <a id="cite-289"></a>[[289]](#ref-289)</sup> | Wave 2 or Wave 1 backup; 10–20 |
| Calvary (92, Tier 1) | ACILA (2024–29); Skilled Refugee Pilot (2026–31) | ~57 aged care homes; central international recruitment team<sup><a id="cite-267"></a>[[267]](#ref-267)</sup> | Wave 2 or Wave 1 backup; 10–20 |
| ARRCS (91, Tier 1) | ACILA (2026–31); NT DAMA (2022–27, verify renewal) | Remote NT and regional SA; the only provider with proven Indonesian offshore hires (16 from cohort 1, ~22 expected from cohort 2)<sup>[[310]](#ref-310)</sup>. Complement Talent Connect, not compete | Wave 1 anchor (10 places); 20 |
| Bupa Aged Care (90, Tier 1) | ACILA (2024–29); FNQ, Great South Coast and SA Regional DAMAs | ~60 homes; overseas-candidate FAQ, no Indonesian cohort yet<sup><a id="cite-266"></a>[[266]](#ref-266)</sup> | Wave 2; 10–20 |
| Lutheran Aged Care Albury (82, Tier 2) | ACILA (2023–28); Orana DAMA (2026–31) | Regional NSW; recruited 26 Filipino workers through Groworx<sup><a id="cite-285"></a>[[285]](#ref-285) <a id="cite-274"></a>[[274]](#ref-274)</sup> | Wave 2; 5–10 |

*Other Tier 2: Catholic Healthcare (81)<sup><a id="cite-268"></a>[[268]](#ref-268)</sup>, Uniting NSW/ACT (80), Southern Cross Care SA (80)<sup><a id="cite-303"></a>[[303]](#ref-303)</sup>, IRT (76)<sup><a id="cite-282"></a>[[282]](#ref-282) <a id="cite-281"></a>[[281]](#ref-281)</sup>; Tier 3: Curtin Heritage Living (71, onshore hires only)<sup><a id="cite-312"></a>[[312]](#ref-312)</sup>, Indochinese Aged Care (66)<sup><a id="cite-280"></a>[[280]](#ref-280)</sup>. Source: Home Affairs list of current labour agreements; employer and media reports<sup>[[15]](#ref-15)</sup>; provider details checked against the Aged Care Quality and Safety Commission register<sup><a id="cite-115"></a>[[115]](#ref-115)</sup>.*

#### E.3 Kitchen

| Employer (score, tier) | Occupations; entry | Agreements | Profile and pitch | Wave; intake/yr |
| --- | --- | --- | --- | --- |
| Accor ANZ (94, Tier 1) | Chefs, cooks; experienced or trainee | FNQ DAMA (2024–29); South West DAMA (to May 2029, moving to WA State DAMA)<sup>[[15]](#ref-15) <a id="cite-166"></a>[[166]](#ref-166)</sup> | ~135 hotels in Indonesia give a ready source of documented kitchen experience<sup>[[273]](#ref-273)</sup>; advertises 482 chef sponsorship<sup>[[261]](#ref-261)</sup> | Wave 1 (shares 15 kitchen places); 5–15 |
| Voyages / Ayers Rock Resort (91, Tier 1) | Chefs, cooks; experienced or trainee | NT DAMA (2024–29; 2026–31) | Remote NT resort with staff village; 163 Fijian PALM workers<sup>[[146]](#ref-146) [[305]](#ref-305)</sup>; confirm DAMA continuity after 2026 sale | Wave 1 (shares 15 kitchen places); 5–15 |
| Minor Hotels (89, Tier 2) | Chefs, cooks; experienced only | NT DAMA (2024–29); East Kimberley DAMA (2026–31)<sup><a id="cite-299"></a>[[299]](#ref-299)</sup> | ~60 Australian properties and Bali resorts that can supply kitchen experience<sup><a id="cite-288"></a>[[288]](#ref-288)</sup> | Wave 2; 5–10 |
| Australian Venue Co (80, Tier 2) | Chefs, cooks; experienced only | FNQ DAMA (to Aug 2027, verify renewal) | 200+ venues; public international chef program<sup><a id="cite-263"></a>[[263]](#ref-263)</sup> | Wave 2; 5–10 |
| Sodexo (76, Tier 2) | Chefs, cooks; experienced only | Standard 482 (past offshore chef campaign) | Remote mining-site catering; past offshore chef campaign<sup><a id="cite-302"></a>[[302]](#ref-302)</sup> | Wave 2; 5–10 |
| Ferguson Plarre Bakehouses (78, Tier 2) | Bakers, pastrycooks; experienced only | Company Specific (Jan 2025–Jan 2030)<sup>[[15]](#ref-15)</sup> | Keilor Park central bakehouse and 85+ Victorian stores; the agreement removes the factory and franchise barrier on the standard 482 | Wave 2 (2028; 2027 if early letter of intent) |
| Davies Bakery (78, Tier 2) | Bakers; experienced only | Company Specific (May 2024–May 2029)<sup>[[15]](#ref-15)</sup> | Large wholesale bakery, Broadmeadows VIC; the agreement removes the wholesale-distribution barrier | Wave 2 (2028; 2027 if early letter of intent) |

*Note: Ten regional bakeries and patisseries also hold DAMA agreements (WA, NT, QLD, SA), e.g. Karratha Bakery, Pilbara Bakehouse and Summit Bakehouse; Vasse Bakery's South West DAMA ends November 2027. Merivale (61) is a Tier 3 monitor<sup><a id="cite-287"></a>[[287]](#ref-287)</sup>. Source: Home Affairs list of current labour agreements; employer reports (row-level citations in table).*

#### E.4 Trades

| Employer (score, tier) | Occupations; entry | Agreements | Profile and pitch | Wave; intake/yr |
| --- | --- | --- | --- | --- |
| Programmed (96, Tier 1) | Welders; experienced or trainee | On-hire labour agreement (2025–30) | PERSOL group labour hire; placed 10 Filipino welders (Appendix F.2)<sup>[[292]](#ref-292)</sup>. Pitch Indonesia as a second source, with no 482 assessment | Wave 1 anchor (10 places); 10–20 |
| Civmec (92, Tier 1) | Welders; experienced or trainee | Company agreement and Pilbara DAMA (both 2026–31) | Heavy engineering, ~3,000–4,000 staff, in-house RTO; international trades call-outs<sup>[[270]](#ref-270) <a id="cite-269"></a>[[269]](#ref-269)</sup>. Civmec's defence work requires security clearance (inferred from public listings) | Wave 1 (5 places); 5–10 |
| WesTrac (90, Tier 1) | Metal fitters, heavy-diesel mechanics; experienced only | WA DAMA (2025–30); Goldfields DAMA (2023–28) | Caterpillar dealer, WA and NSW/ACT | Wave 2; 5–15 |
| Monadelphous (90, Tier 1) | Metal fitters, welders; experienced only | Goldfields DAMA (2025–30) | Engineering and maintenance contractor; shutdown and sustaining-capital crews | Wave 2; 5–15 |
| Higgins Coatings (88, Tier 2) | Painters; experienced or trainee | Townsville DAMA (2024–29) | National commercial painter, 25+ branches; highest-scoring painter sponsor | Wave 2; 5–10 |
| BMD Group (70, Tier 2) | Carpenters; experienced only | NT DAMA (2024–29) | Civil contractor, 2,300+ staff<sup><a id="cite-265"></a>[[265]](#ref-265)</sup>; formwork carpenters for NT projects | Wave 2; 5–10 |
| Hino dealers, Scania, Komatsu (unscored) | Heavy-vehicle and plant mechanics; experienced only | Dealer sponsorship and regional DAMAs; standard 482 | Hino recruited 20 Filipino technicians<sup>[[326]](#ref-326) <a id="cite-275"></a>[[275]](#ref-275)</sup>; Scania hired 15 through selection trips<sup>[[327]](#ref-327)</sup>; Komatsu advertises sponsorship to plant mechanics abroad<sup><a id="cite-284"></a>[[284]](#ref-284)</sup> | Wave 3 (2028); 5–10 each |

*Optional heavy-vehicle OEM profiles (`AUR31116` / `AUR31216`):* Hino dealers, Scania and Komatsu are retained here as an optional heavy-vehicle appendix note for Wave 3/later cohorts, distinct from the primary body track of Light Vehicle mechanics (`AUR30620`, whose light-vehicle dealer sponsorship remains unverified; Section 1.2).

*Note: Other Tier 1–2 trades sponsors include Mineral Resources (86), Altrad (85), Hofmann Engineering, Weir Minerals and Liebherr (81 each) for fitters; Drouin West Timber & Truss and WTD Constructions (79) for carpenters (factory framing reduces the timber-framing gap, Risk O5); and Benchmark, Registered and Snyders Painting (70) for painters. Austal (79) is a Tier 3 monitor, as defence vetting may block non-citizens<sup><a id="cite-262"></a>[[262]](#ref-262)</sup>. Welders and painters have the thinnest coverage. Volume residential builders rely on subcontractors who cannot sponsor 482 workers. Source: Home Affairs list of current labour agreements and DAMA register<sup>[[15]](#ref-15) [[7]](#ref-7)</sup>; employer reports (row-level citations in table).*

#### E.5 Screened out and intermediaries

Screened out: Marriott, IHG and Hilton (work rights required)<sup><a id="cite-286"></a>[[286]](#ref-286)</sup>; ALH, Solotel and Redcape<sup><a id="cite-307"></a>[[307]](#ref-307)</sup>; major contractors with no overseas trades recruitment; labour hire without sponsorship evidence<sup><a id="cite-306"></a>[[306]](#ref-306)</sup>; quick-service chains with under-18 workforces<sup><a id="cite-276"></a>[[276]](#ref-276)</sup>; and plant-operator and electrician recruiters outside the ten occupations<sup><a id="cite-165"></a>[[165]](#ref-165) <a id="cite-260"></a>[[260]](#ref-260) [[334]](#ref-334)</sup>. Intermediaries already doing this from the Philippines (Talyer Auto Academy<sup><a id="cite-304"></a>[[304]](#ref-304)</sup>; Peloton WorkReady, 12,000+ placements<sup><a id="cite-319"></a>[[319]](#ref-319)</sup>) show the role the Talent Hub could play for Indonesia. Training partners can also open employer networks: CQUniversity trains Thiess apprentices in Balikpapan<sup>[[176]](#ref-176)</sup>, and industry-association RTOs such as MTA NSW reach member dealerships<sup>[[320]](#ref-320) [[240]](#ref-240)</sup>.

### Appendix F: Benchmark case studies

#### F.1 ARRCS – Indonesian care workforce model

ARRCS, a Darwin-based not-for-profit aged care provider, added Indonesia in 2026 on top of its PALM workforce<sup>[[310]](#ref-310) [[323]](#ref-323) <a id="cite-145"></a>[[145]](#ref-145)</sup>.

| Component | How it works | Who delivers it |
| --- | --- | --- |
| Sourcing | Registered nurses from Binawan University, Jakarta; 1,100 applicants for 25 places (cohort 2)<sup>[[311]](#ref-311) [[310]](#ref-310)</sup> | Talent Connect |
| Training | Cert III Individual Support online, up to 5 months, plus 120 placement hours in Indonesia<sup>[[311]](#ref-311) [[37]](#ref-37)</sup> | Talent Connect + UNE |
| Selection | ARRCS recruiters select each cohort in Jakarta<sup>[[310]](#ref-310)</sup> | ARRCS |
| Volume | 16 hired from cohort 1; ~22 from cohort 2; cohorts of ~20–25<sup>[[310]](#ref-310) [[323]](#ref-323)</sup> | – |
| Migration | Aged care labour agreement (2026–31) and NT DAMA (2022–27)<sup>[[15]](#ref-15)</sup> | ARRCS (sponsor) |
| Funding | Seeded with A$153,500 from IA-CEPA Katalis; later cohorts self-funded by participants<sup>[[311]](#ref-311) [[310]](#ref-310)</sup> | Workers |

**Lessons:** train offshore, work onshore; over-qualified intake lowers employer risk with a new source country; repeat business is the proof point; scale comes from adding employers, not bigger cohorts. The Talent Hub could replicate the offshore Cert III, placement hours and selection trips, and partner with Talent Connect rather than compete for the same nurses. Like ARRCS's later cohorts, students fund portable tuition; unlike them, no recruitment cost is ever recovered. Note that ARRCS's proof is registered-nurse graduates (Binawan University), whereas the Talent Hub's high-school/NEET pool conversion and training duration (6–12 months (CHC33021); about 5 months for nurse graduates (ARRCS)) are planning assumptions.

#### F.2 Programmed – Filipino welding pipeline

Programmed (PERSOL Group, ~20,500 staff)<sup><a id="cite-278"></a>[[278]](#ref-278)</sup> built a migration pathway for welders in the Illawarra<sup>[[292]](#ref-292)</sup>.

| Component | How it works |
| --- | --- |
| Sourcing and testing | Licensed Philippine recruitment partner; accredited weld testing before selection |
| Migration | Sponsor accreditation and on-hire labour agreement (2025–30); visas took 6–8 months |
| Assessment | TRA assessment mandatory for Philippine welders under IMMI 18/039; Indonesians are exempt |
| Volume | 10 workers (2 in Sep 2025, 8 in early 2026) after ~2 years of partner-building |
| Support and social licence | In-house onboarding and pastoral care; framed as complementing 40+ local apprentices |

*Source: Programmed (27 November 2025); Home Affairs list of current labour agreements; IMMI 18/039<sup>[[292]](#ref-292) [[15]](#ref-15) [[103]](#ref-103)</sup>.*

**Lessons:** the employer keeps the trust-critical parts and partners handle sourcing and testing; test before workers fly; an on-hire agreement multiplies demand across host employers; expect a long build and a small first wave. Indonesia can be pitched as a second source: weaker English (EF EPI 469 vs 565)<sup>[[247]](#ref-247)</sup> but no mandatory TRA assessment and comparable industrial experience<sup>[[217]](#ref-217) [[219]](#ref-219)</sup>.

#### F.3 What the existing Indonesian campuses send to Australia

| Provider (Indonesian site) | Trained in Indonesia | Sent to work in Australia | Visas |
| --- | --- | --- | --- |
| UNE Partnerships (Talent Connect / Binawan, Jakarta) | Cohorts of 20–25 nurses; 1,100 applicants for 25 places (cohort 2) | 16 confirmed (cohort 1, ARRCS); about 22 expected from cohort 2<sup>[[310]](#ref-310)</sup> | Aged care labour agreement<sup>[[308]](#ref-308)</sup> |
| CQUniversity (Thiess, Balikpapan) | More than 1,600 apprentices since 1992 (completion above 95%); 2025 intake 54; about 2,000 applications a year<sup>[[176]](#ref-176)</sup> | Not reported; graduates mainly work for Thiess in Indonesia | Not reported |
| Holmesglen (Universitas Muhammadiyah Tangerang English centre, 2014–2020, concluded; ongoing PT ODG Technical Skill Development Centre electrical trades facility, East Jakarta) | Over 10,000 English-centre graduates; teacher and electrotechnology training<sup>[[178]](#ref-178)</sup> | Not a work pipeline | – |
| Melbourne Polytechnic (Bali) | Not published | Not reported | – |

*Note: Table F.3 covers the four Tier 1 providers with ongoing Indonesian campuses or centres. CDU TAFE (Tier 2) has no permanent Indonesian campus<sup>[[170]](#ref-170) [[169]](#ref-169)</sup>. Offshore delivery works; migration volume is not yet proven.*

*Source: Provider and partner public reports (row-level citations in table).*

#### F.4 Japan and Fuji Academy benchmark

Japan is the closest benchmark for the Talent Hub: it draws on the same Indonesian workforce, and a Japanese-run caregiver school operates in BSD City (Section 2.1).

**Japan and Australia compared**

| Indicator | Care: aged care and caregiving (Japan) / health care and social assistance (Australia) | Hospitality and food service (Japan) / accommodation and food services (Australia) | Construction (both markets) |
| --- | --- | --- | --- |
| **Japan benchmark** | | | |
| Projected labour shortage, end FY2028 | ~259,000 | ~256,000 | ~360,000 |
| Acceptance cap to end FY2028: SSW (i) only | 126,900 | 50,000 | 76,000 |
| Acceptance cap to end FY2028: SSW (i) + Employment for Skill Development (ESD) | 160,700 | 55,300 | 199,500 |
| Indonesian SSW (i) workers, June 2026 | 26,433 | 4,335 | 8,962 |
| **Australian market** | | | |
| Primary temporary skilled visa grants (2023–24)* | 8,000 | 4,780 | 4,210 |
| Primary temporary skilled visa grants (2024–25)* | 10,860 | 10,770 | 5,510 |
| Indonesian primary grants (2024–25) | Not separately reported | 425 (selected occupations) | Not separately reported |
| **Strategic alignment** | | | |
| Existing offshore recruitment evidence | ARRCS Indonesian nursing graduate cohorts | Established Indonesian chef migration | Programmed Filipino welder recruitment |
| Recommended priority | Primary | Secondary | Third |

*Note: caps run to the end of FY2028 and include the ESD trainee route from April 2027<sup><a id="cite-222"></a>[[222]](#ref-222)</sup>; food-service SSW was 98.2% full by August 2026 and new applications are frozen<sup><a id="cite-325"></a>[[325]](#ref-325) <a id="cite-223"></a>[[223]](#ref-223)</sup>; Indonesians held 25.2% of SSW (i) visas (107,242, June 2026)<sup>[[221]](#ref-221)</sup>. *Australian columns are whole ANZSIC divisions, not care or hospitality unit groups. Full caveats: Appendix G.3.*

*Source: Immigration Services Agency of Japan<sup>[[222]](#ref-222) [[221]](#ref-221)</sup>; Department of Home Affairs<sup>[[24]](#ref-24) [[11]](#ref-11)</sup>; ARRCS<sup>[[310]](#ref-310)</sup> and Programmed<sup>[[292]](#ref-292)</sup> recruitment reports.*

**Fuji Academy program detail.** Fuji Academy opened in D-HUB in November 2025; the 600+ trainees below were sent to Japan by its operator before that opening (by October 2025), so they are not D-HUB placements.

- **Program:** a published 6-month intensive curriculum (Japanese to Japanese-Language Proficiency Test (JLPT) level, work culture, caregiving practice, interview preparation; 480 practical hours for non-nursing intakes), about 9–12 months end-to-end.<sup>[[332]](#ref-332) [[329]](#ref-329)</sup>
- **Scale:** more than 600 trainees sent to Japan by October 2025, 264 awaiting departure.<sup>[[330]](#ref-330)</sup>
- **Cost to student:** about Rp 45 million tuition, covering training, board and meals; the flight is included once a candidate is placed.
- **Placement:** the school arranges employer interviews during and after training.
- **Routes:** Technical Intern Training and SSW, up to 10 years in Japanese aged care.<sup>[[330]](#ref-330)</sup>
- **Ownership and placement rates are unverified** (Appendix G.3).<sup>[[328]](#ref-328)</sup>

Fuji Academy is the nearest working proof of the model this report proposes, and is marked on Figure 2.7.

An Australian care stream (§2.2.4) could be benchmarked against Fuji Academy on intake, training length, completion and placement. Diploma holders mirror ARRCS's over-qualified intake, which lowers employer risk.

### Appendix G: Data and methodological limitations

#### G.0 Data cut-off and source vintages

Sources were captured between 25 November and 10 December 2026 with an analysis cut-off of 25 November 2026. Australian series have different reference months (employment February 2026, vacancies August 2026, job ads October 2026, visa holders 30 September 2026). The main older sources, each the latest available at the cut-off:

| Source (vintage) | Used for | Why pre-2026 / action |
| --- | --- | --- |
| JSA Employment Projections, May 2025–May 2035<sup>[[72]](#ref-72)</sup> | 2030 and 2035 growth | The 2026–2036 release came out on 8 December 2026, after model lock; refresh before the pilot |
| Home Affairs BP0014, Jul–Dec 2025 (8,901 grants across the nine ranked occupations)<sup>[[3]](#ref-3)</sup> | Occupation funnel | Funnel uses the half-year extract; refresh on full-year data |
| Home Affairs FOI releases (refusals 2023–25; overstayers June 2023)<sup>[[5]](#ref-5) [[6]](#ref-6) <a id="cite-10"></a>[[10]](#ref-10)</sup> | Refusal risk; Risk E2 | Not routinely published |
| ACILA offshore split, to early 2025<sup>[[313]](#ref-313)</sup> | Employer offshore hiring | Latest public tally |
| ABS Census 2021<sup>[[94]](#ref-94)</sup> | Indonesian factor | 2026 Census tables due in 2027 |
| Australian Institute of Health and Welfare (AIHW) aged care workforce survey 2023<sup>[[123]](#ref-123)</sup> | Overseas-born share, vacancies | Latest edition |
| BP2MI placements 2024; BPS Sakernas Aug 2025; ILOSTAT 2024<sup>[[208]](#ref-208) [[198]](#ref-198) <a id="cite-224"></a>[[224]](#ref-224)</sup> | Indonesian supply | Published with one- to two-year lags |
| Employer case studies and DAMA evidence, 2019–2025 | Appendix E | Re-verify during Wave 1 outreach |

*Full register (17 sources): Data Pack, `0_Cover_Guide`.*

#### G.1 Australian demand data (Section 1)

| Area | Limitation | Implication / mitigation |
| --- | --- | --- |
| Online job ads | Ads cover major job boards only; many roles are filled without advertising (aged care: ~43,000 reported vacancies vs ~10,000 ads) | Treat ads as a floor; read with shortage ratings, vacancies and projections |
| Census 2021 baseline | Indonesian factor and sector shares rely on 2021 Census data collected during COVID border closures | Treat Indonesia-born counts as floors; BP0014 grant shares confirm the same pattern |
| National-only ratings | The shortage list has no state ratings; state projections assume national occupation growth | Show state demand through employment, ads and vacancies |
| Small cells | JSA cells under 1,000 and Census cells under 10 are unreliable (TAS, NT, ACT) | Flag small cells; avoid conclusions from them |
| Composite demand scores | Scores are ordinal and depend on the set and weights | Read close scores as bands, not a strict order |

**Reconciliation notes.**

- **Healthcare workforce:** 639,000 (Method B) vs 597,000 (Method A cross-check); 573,700 in 11 direct care roles and 65,400 in 10 indirect roles. Carers total 376,300 across all industries, of whom 326,700 (86.8%) work in healthcare<sup>[[94]](#ref-94) [[74]](#ref-74)</sup>. Indonesia-born: 2,152 in the 2021 Census (0.45%); the 0.44% (~2,794) is a modelled 2026 estimate.
- **Care demand:** three of four carer roles are in shortage (on balance); personal care workers are not rated in shortage, so their case rests on projected growth (+13.8% to 2030), care minutes and 43,000 provider-reported vacancies<sup>[[77]](#ref-77)</sup>.
- **Hospitality vacancies:** 33,700 (ABS headline, August 2026, −10.6%)<sup>[[95]](#ref-95)</sup> vs 34,000 (ABS Labour Account state series, June quarter 2026)<sup>[[96]](#ref-96)</sup>; state figures are supporting detail only.
- **Ads per 100 employed:** sector tables use the October 2026 three-month average; the demand model uses the Q1 2026 quarterly sum, about 2.3–2.7× higher. Compare within one table only. About 46.5% of pastrycooks work in manufacturing and 32.5% in hospitality.
- **Construction:** 20,000 vacancies (August 2026, +2.6%)<sup>[[95]](#ref-95)</sup>; ads for licensed trades held up while licence-free trades fell (carpenters −12.2%, painters −9.8%)<sup>[[73]](#ref-73)</sup>; 87.9% of residential leavers exit the industry<sup>[[127]](#ref-127)</sup>.
- **Training costs:** provider fee schedules, 2026 (some list 2027 intakes), at Rp 12,200 per A$1; the healthcare figure averages several providers.
- **Indonesia-born bakers and pastrycooks:** 383 (2021 Census occupation × birthplace extract behind the Indonesian factor, A.2)<sup>[[94]](#ref-94)</sup>; an earlier extract used in the manufacturing analysis gave 381. Both are 2021 Census counts; the report uses 383 throughout, and 381 would give a factor of about 3.29× rather than 3.31×.
- **Indonesia-born blue-collar share (§1.1):** the 29.6% (against 45.8% Thai-, 38.8% Vietnamese- and 35.4% Filipino-born) is a Census TableBuilder extract that could not be re-run for this report; read it as indicative.

#### G.2 Migration, qualification and employer mapping (Section 2)

| Area | Limitation | Implication / mitigation |
| --- | --- | --- |
| Funnel judgement | Rules U5–U7 and the 20% Indonesian factor weight are judgement; places 4–8 reorder under other weights | Re-run sensitivity if policy changes |
| Funnel Step 1 metric | Job openings sum a stock (ads) and a flow (projected change) | Update to a consistent flow metric in future refreshes; use the Section 1 model for pure demand |
| Visa windows | The funnel uses half-year grants; §4 uses full-year grants | Do not compare the two directly |
| RTO delivery | Scope verified on 14 December 2026, but no provider has confirmed delivery in BSD City; D-HUB 100% foreign ownership unconfirmed; RTOs registered with Victorian or WA regulators remain regulated by them for offshore delivery, as we understand it; to be confirmed with the regulator | Confirm commercially, with the regulator, and through Indonesian counsel before contracting |
| Employer register | Agreements checked 8 December 2026 change over time; 2029 volumes are indicative employer capacity, not a forecast | Recheck before each outreach wave |

**Visa conversion evidence.** Low grant numbers could mean Indonesians apply and are refused. The public evidence points elsewhere:

| Stage | Best public evidence | What it shows |
| --- | --- | --- |
| Selected into a program | Talent Connect: 1,100 applicants for 25 places; 16 of 20 trainees hired<sup>[[308]](#ref-308) [[310]](#ref-310)</sup> | Selection is the steepest filter |
| Employer sponsors from offshore | 583 of 2,649 ACILA visas to offshore applicants (to early 2025)<sup>[[313]](#ref-313)</sup> | Offshore hiring is a small share |
| Visa decided once lodged | 482 refusal rate, Mar 2024–Mar 2025: 1.1% offshore, 2.9% onshore (all nationalities)<sup>[[6]](#ref-6)</sup> | Once nominated, almost every visa is granted |
| Indonesian context | Offshore refusals across 15 visa subclasses: 8.3–17.1% a month for Indonesians vs 6.6–11.2% for all<sup>[[5]](#ref-5)</sup> | Not specific to work visas |

The drop-out sits before the visa application, so the Talent Hub should track program conversion (applicants → trainees → hires). **Volume cross-check:** the 2029 range of 80–304 placements a year (Base 155) compares with roughly 10,200 primary 482 grants a year in just five of the occupations (personal care assistant ~1,000, chef ~6,360, cook ~1,560, welder ~850, metal fabricator 450+), so the Base case is about 1.5% of that narrower base<sup>[[24]](#ref-24) [[67]](#ref-67)</sup>. Indonesians already receive about 4% of chef grants<sup>[[11]](#ref-11) [[25]](#ref-25)</sup>. The constraint is employers willing to hire offshore, not visa ceilings.

**Other channels.** The IA-CEPA Skills Development Exchange pilot (up to 400 placements in 2026–27 and 500 in 2027–28, excluding aged care) is a supplementary exchange channel, not a 482 route<sup><a id="cite-137"></a>[[137]](#ref-137)</sup>.

#### G.3 Indonesian labour-market and supply data

| Area | Limitation | Implication / mitigation |
| --- | --- | --- |
| Indonesian occupation data | Public BPS tables give 1-digit occupations only; ILOSTAT 2024 2-digit tables are a proxy (e.g. 2.47 million metal and machinery trades workers)<sup>[[224]](#ref-224) [[197]](#ref-197)</sup> | Treat trade-level pools as upper bounds; validate through partner recruitment |
| Indonesian administrative data | BP2MI records 2 placements to Australia in 2024 against 1,180 Indonesian primary temporary skilled grants in 2024–25 and 2,696 Indonesian primary 482 holders at 30 September 2026 (a stock built up over several years); two provincial BPS unemployment counts are corrected (Kalimantan Utara 15,349; Papua Selatan 11,668) | Size the corridor from Home Affairs records |

**Japan and Fuji Academy benchmark caveats.**

- **Japan figures:** Japan's caps run to March 2029 and cover both SSW and the new trainee route (from April 2027); construction's 199,500 places are mostly trainee places<sup>[[222]](#ref-222)</sup>. Food-service SSW reached 98.2% of its cap by August 2026 and new applications were frozen<sup>[[325]](#ref-325) [[223]](#ref-223)</sup>. The Australian comparison columns are whole ANZSIC divisions, not care or hospitality occupations.
- **Fuji Academy:** a Japanese-run caregiver training centre in the D-HUB Biomedical Campus since November 2025 (PT Japan Care Support Indonesia; verified licence SIP3MI 0295010150134; six-month curriculum)<sup> [[330]](#ref-330) [[332]](#ref-332)</sup>. Its corporate ownership, the Rp 45 million student fee (indicative benchmark; not published) and placement completion rates are **not independently verified**. More than 600 trainees had been sent to Japan by October 2025<sup>[[330]](#ref-330)</sup>. Its bundled, student-paid cost model cannot transfer to Australia (Appendix D.3).

#### G.4 Risk assessment limitations

Likelihood, impact and owners in Section 3 and Appendix H are qualitative judgements against the Appendix A.6 definitions, not actuarial probabilities. They should be re-calibrated with the Hub operator and partner employers before the 2027 pilot.

**Disclaimers.**
1. The cost and payback figures are indicative employer unit economics, not a business case, P&L or return analysis for the Hub operator.
2. Statements on D-HUB ownership, Law 18/2017 and tuition finance summarise published sources and are not legal advice; confirm with Indonesian and Australian counsel.

### Appendix H: Full risk register

All 36 risks, with the IDs used in Section 3. Ratings follow Appendix A.6. Partner and lead roles are illustrative (the Hub operator would decide them): the Hub operator Project Lead; the Hub operator Employer Partnerships Lead; Program Director (to be appointed); D-HUB leasing contact; the Hub operator finance contact; External Migration Counsel (Australia); Indonesian Legal Counsel; the RTO partner; the P3MI partner; and partner employers.

#### H.1 Policy and visa risks

| ID | Risk | Evidence | Likelihood | Impact | Rating | Mitigation | Illustrative partner / lead role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **P1** | Salary floor (A$79,423) excludes entry roles | CSIT A$79,423 from 1 July 2026 (DAMA concession A$71,481); ACILA floor A$51,222<sup>[[18]](#ref-18) [[256]](#ref-256) [[138]](#ref-138)</sup> | High | Medium | High (6) | Use labour agreements and DAMAs; target roles near the floor; lead with Care | the Hub operator Employer Partnerships Lead; partner employers |
| **P2** | Kitchen, general mechanics and non-resources fitters outside first-priority processing | Ministerial Directions 121/122 prioritise healthcare, construction and resources; offshore ranks below onshore<sup>[[30]](#ref-30) [[292]](#ref-292)</sup> | High | Medium | High (6) | Weight the pilot towards Care; plan 6–8 month visa timelines; lodge complete applications | Program Director (to be appointed) |
| **P3** | Migration policy change (including after an election) | Major party migration policies differ; net overseas migration forecast 245,000 in 2026–27<sup><a id="cite-249"></a>[[249]](#ref-249) <a id="cite-315"></a>[[315]](#ref-315)</sup> | Medium | High | High (6) | Build policy-change contingency across multiple visa streams and occupations | the Hub operator Project Lead; External Migration Counsel |
| **P4** | Assessment exemption for Indonesians removed | IMMI 18/039 and OSAP country lists can be amended as Indonesian volumes grow<sup>[[103]](#ref-103) [[79]](#ref-79)</sup> | Medium | Medium | Medium (4) | Keep pre-departure skills testing, Australian Cert III credentials and assessment-ready documents | Program Director; RTO partner |
| **P5** | Talent Hub Cert III treated as an overseas qualification | CWA (A$595) or ANMAC (A$545) assessments apply to offshore Cert III<sup>[[228]](#ref-228) [[226]](#ref-226) [[256]](#ref-256)</sup> | High | Medium | High (6) | Budget assessments; obtain written confirmation from assessors | RTO partner |
| **P6** | Skills-assessment rule changes, delays and fee increases | TRA delays and fee rises; OSAP rules for listed passports from 1 Dec 2026; VETASSESS stopped Fitter-Welder and Pastrycook applications<sup>[[82]](#ref-82) [[83]](#ref-83) [[79]](#ref-79) [[231]](#ref-231)</sup> | Medium | Medium | Medium (4) | Check TRA country lists before each cohort; route fitter-welders and pastrycooks through TRA; build in lead time | Program Director; RTO partner |
| **P7** | Indonesian regulatory change | Ongoing amendments to Law 18/2017 and KP2MI regulations<sup>[[217]](#ref-217) [[213]](#ref-213) [[209]](#ref-209)</sup> | Medium | High | High (6) | Retain Indonesian counsel; engage KP2MI early | Indonesian Legal Counsel; the Hub operator Project Lead |
| **P8** | Sponsor compliance burden deters employers | 28-day labour market testing and ongoing obligations<sup>[[21]](#ref-21) [[248]](#ref-248)</sup> | Medium | Medium | Medium (4) | Provide an employer compliance toolkit and advertising templates | the Hub operator Employer Partnerships Lead; External Migration Counsel |
| **P9** | Licensing delays electricians and plumbers | Provisional licence, supervised work and gap training block direct placement | High | Medium | High (6) | Exclude from 2027–28 (Rule U1); consider later for employers willing to supervise | the Hub operator Project Lead |

#### H.2 Market and employer risks

| ID | Risk | Evidence | Likelihood | Impact | Rating | Mitigation | Illustrative partner / lead role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **M1** | Few employers hire offshore; Indonesian demand unproven | 583 of 2,649 ACILA visas went offshore; Indonesian 482 volume far below India and the Philippines<sup>[[313]](#ref-313) [[25]](#ref-25)</sup> | High | High | Critical (9) | Secure letters of intent before training starts (during Wave 1 employer outreach); begin with proven offshore sponsors | the Hub operator Employer Partnerships Lead |
| **M2** | Competition from the Philippines, India and Nepal | Rivals dominate sponsored migration and score higher on English (EF EPI 2026)<sup>[[25]](#ref-25) [[247]](#ref-247)</sup> | High | Medium | High (6) | Position Indonesia as a complementary source with verified Australian-standard training, weld testing and audited payroll records | the Hub operator Employer Partnerships Lead |
| **M3** | Aged care labour agreement requires a union MoU | ACILA requires an employer–union MoU<sup>[[256]](#ref-256)</sup> | Medium | Medium | Medium (4) | Partner with employers already holding an active ACILA | the Hub operator Employer Partnerships Lead; partner care employers |
| **M4** | Single care partner dependency | ARRCS's Indonesian intake is tied to Talent Connect<sup>[[310]](#ref-310)</sup> | Medium | High | High (6) | Secure a second aged care agreement holder during Wave 1 outreach (by April 2027) | the Hub operator Employer Partnerships Lead |
| **M5** | Reliance on time-limited agreements | Some DAMAs expire in 2027; South West DAMA endorsements move to the WA State DAMA<sup>[[15]](#ref-15) [[166]](#ref-166)</sup> | Medium | Medium | Medium (4) | Diversify employers; recheck the register before each wave | the Hub operator Employer Partnerships Lead |
| **M6** | Employers may struggle to pay upfront costs | Aged care margins under pressure; sponsorship, levy and placement outlays<sup>[[314]](#ref-314) [[248]](#ref-248) [[213]](#ref-213)</sup> | High | Medium | High (6) | Prioritise stronger providers; stage employer payments; explore IA-CEPA Katalis co-funding; confirm funding at pilot funding confirmation (Section 4.3) | the Hub operator Project Lead; the Hub operator finance contact |
| **M7** | Retention, regional housing and sponsor switching | 27% rural aged care turnover; regional rental shortages; 482 holders may switch sponsors within 180 days<sup><a id="cite-253"></a>[[253]](#ref-253) <a id="cite-246"></a>[[246]](#ref-246) <a id="cite-241"></a>[[241]](#ref-241) <a id="cite-243"></a>[[243]](#ref-243) <a id="cite-309"></a>[[309]](#ref-309) <a id="cite-109"></a>[[109]](#ref-109)</sup> | High | Medium | High (6) | On-hire sponsorship; staged employer payments (e.g. 40/30/30 with a 6–12 month replacement guarantee); housing, pastoral care and a 2-year path to PR | Program Director; partner employers |
| **M8** | Japan competes for the same workers | 26,433 Indonesian SSW caregivers; Fuji Academy in BSD City<sup>[[330]](#ref-330) [[221]](#ref-221)</sup> | High | Medium | High (6) | Compete on Australian Award pay (~A$71,800) and the 2-year path to PR | Program Director |
| **M9** | Demand eases as the labour market cools | Unemployment 4.9% (October 2026); vacancies 31.2% below the May 2022 peak | Medium | Medium | Medium (4) | Focus on occupations in persistent shortage; review quarterly | the Hub operator Project Lead |
| **M10** | Carer growth slows to 2030 | Growth slows from >10% to ~2% a year as NDIS cost growth is moderated | High | Medium | High (6) | Treat 61,100 new jobs as a conservative baseline; keep personal care workers (+13.8%) | the Hub operator Project Lead |
| **M11** | Hospitality vacancies falling | Vacancies down 10.6% to 33,700<sup>[[95]](#ref-95)</sup>; industry growth below average | Medium | Medium | Medium (4) | Limit to kitchen roles with rising ads; target QLD, WA and VIC | the Hub operator Employer Partnerships Lead |
| **M12** | Manufacturing flat; focus trades grow slowly | Employment −1.6% over five years; focus trades ~+3% to 2030 | Medium | Low | Low (2) | Stay with shortage trades; avoid general factory work | the Hub operator Project Lead |
| **M13** | WA and NT construction weakens | Projected growth to 2035 lowest in WA (+6%) and NT (+5%) | Medium | Low | Low (2) | Anchor construction placements in VIC, NSW and QLD | the Hub operator Employer Partnerships Lead |
| **M14** | Ads falling for licence-free construction trades | Carpenters −12.2%, painters −9.8% to October 2026 | Medium | Medium | Medium (4) | Monitor quarterly; confirm employer demand before training | the Hub operator Employer Partnerships Lead |
| **M15** | High construction turnover | ~8% annual workforce loss; 87.9% of residential leavers exit | Medium | Medium | Medium (4) | Build pre-departure preparation and onshore retention support | Program Director; partner employers |

#### H.3 Operational risks

| ID | Risk | Evidence | Likelihood | Impact | Rating | Mitigation | Illustrative partner / lead role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **O1** | English proficiency | EF EPI 2026: 469 (73rd of 117); IELTS 5.0–6.0 required<sup>[[247]](#ref-247)</sup>; Care high-school/NEET pool conversion and 6–12 month CHC33021 duration (vs ~5 months for ARRCS nurse graduates) are planning assumptions | High | High | Critical (9) | Embed IELTS preparation in all pathways; select at 5.0; lead with Care | Program Director; RTO partner |
| **O2** | Lack of formal pay evidence | TRA and visa rules require verifiable payroll; cash work excluded<sup>[[83]](#ref-83) [[88]](#ref-88)</sup> | High | High | Critical (9) | Require 12+ months of genuine, market-paid employment with BPJS, tax and bank records (at partner employers or potential Group operating divisions), audited before the trainee pathway launches | Program Director; External Migration Counsel |
| **O3** | P3MI licence capital and deposit | A direct licence needs Rp 6.5 billion plus permits<sup>[[217]](#ref-217) [[219]](#ref-219)</sup> | High | Medium | High (6) | Partner with a licensed P3MI (when delivery partners are confirmed, before enrolment) | the Hub operator Project Lead |
| **O4** | D-HUB 100% foreign ownership unconfirmed | Guidance ties 100% SEZ education ownership to top universities; vocational training untested<sup>[[328]](#ref-328) [[135]](#ref-135) <a id="cite-203"></a>[[203]](#ref-203)</sup> | Medium | Medium | Medium (4) | Confirm with Indonesian counsel; keep the 67% IA-CEPA joint venture as fallback | D-HUB leasing contact; Indonesian Legal Counsel |
| **O5** | Carpentry skills mismatch | Australian timber framing vs Indonesian masonry<sup><a id="cite-239"></a>[[239]](#ref-239)</sup> | High | Medium | High (6) | Framing bridging training; experienced carpenters only; target factory-framing employers | RTO partner |
| **O6** | Timeline slippage | Comparable pipelines took up to two years to first arrivals<sup>[[292]](#ref-292)</sup> | High | Medium | High (6) | Separate enrolment and arrival targets; run Wave 1 outreach February–April 2027 | the Hub operator Project Lead |
| **O7** | Assessor document rules unclear | Acceptance of Indonesian transcripts, placement records and payslips needs confirmation<sup>[[228]](#ref-228) [[227]](#ref-227) [[88]](#ref-88)</sup> | Medium | High | High (6) | Obtain written confirmation from TRA, CWA and ANMAC | Program Director; RTO partner |
| **O8** | Care pre-departure screening | Police and health checks add lead time<sup>[[132]](#ref-132)</sup> | Medium | Low | Low (2) | Start checks early in training | Program Director |
| **O9** | RTO partner not secured | Scope verified on 14 December 2026, but no provider has confirmed delivery in BSD City; set-up takes 6–12 months | Medium | High | High (6) | Shortlist two RTOs per stream; sign at the delivery-partner check (July 2027) | Program Director (to be appointed); D-HUB leasing contact |

#### H.4 Reputational and ethical risks

| ID | Risk | Evidence | Likelihood | Impact | Rating | Mitigation | Illustrative partner / lead role |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **E1** | Recruitment debt and worker exploitation | ABF ordered a NSW aged care provider to repay A$118,197 to 13 workers (Aug 2026); criminal liability for wage theft and modern slavery<sup>[[1]](#ref-1) <a id="cite-2"></a>[[2]](#ref-2) <a id="cite-119"></a>[[119]](#ref-119) <a id="cite-112"></a>[[112]](#ref-112) <a id="cite-28"></a>[[28]](#ref-28) <a id="cite-244"></a>[[244]](#ref-244)</sup> | Medium | Critical | Critical (8) | Employer Pays Principle; Indonesian and Australian legal sign-off on the tuition / recruitment-cost firewall; licensed P3MI only; audit the recruitment chain (Appendix D.3) | Program Director; P3MI partner; External Migration Counsel |
| **E2** | Overstaying and cash work after arrival | About 1,800 Indonesian unlawful non-citizens (June 2023)<sup>[[10]](#ref-10) [[28]](#ref-28)</sup> | Low | Medium | Low (2) | Visa monitoring, pastoral care and a clear path to PR | Partner employers; Program Director |
| **E3** | Fake recruiters using the project name | KP2MI removed 7,907 fake job ads in 2026<sup>[[322]](#ref-322) <a id="cite-321"></a>[[321]](#ref-321)</sup> | High | Medium | High (6) | One verified recruitment channel; published anti-scam warnings | Program Director |

*Source: Project team risk assessment; evidence from government, regulatory, industry and media sources (row-level citations in tables).*

### Appendix I: Master pathway flowcharts

Three pathways cover all ten feasible occupations. Benchmarks are in Appendix F.

| Pathway | Occupations | Training and assessment | Work-experience requirement | Visa → PR |
| --- | --- | --- | --- | --- |
| Care trainee (Figure I.1) | Aged and disabled carers; personal care workers | CHC33021 Cert III with 120 placement hours; CWA (A$595) or ANMAC (A$545); IELTS 5.0 overall | None after qualification | Aged care labour agreement 482 → 186 after 2 years |
| Experienced worker (Figure I.2) | Kitchen: chefs, cooks, bakers and pastrycooks. Trades: welders, metal fitters, motor mechanics, carpenters, painters | RPL or trade test (AS/NZS ISO 9606 for welders); no 482 assessment for Indonesians; IELTS 5.0 each band | 12+ months' formal paid work in the last 5 years | Standard 482 or DAMA → 186 TRT after 2 years (or 494 → 191) |
| Optional later-cohort work-experience pathway (Figure I.3) | Cooks, welders and painters, where employers accept trainees | Cert III at BSD City; IELTS preparation | 12+ months' genuine, market-paid employment with verifiable payroll, e.g. at potential affiliated industrial and hospitality businesses operating divisions (subject to subsidiary agreement); independent legal check | Standard 482 or DAMA → 186 TRT |

*Source: Authors' pathway synthesis (§2.2–2.3; Appendices C and F).*

**Pathways by occupation**

Care is fastest to job-ready and chefs rank first overall. Indonesian passport holders need no mandatory skills assessment for a 482 (IMMI 18/039), so the 482 and 186 TRT route carry no assessment fee; an Australian Cert III still satisfies the qualification requirement and makes any later TRA MSA (A$795, for the 494 or Direct Entry 186) a documents-only check.

| Stream | Occupation | Qualification and test | Paid work required (482; PR) | Visa to PR |
| --- | --- | --- | --- | --- |
| **Care** | Aged and Disabled Carers; Personal Care Workers | CHC33021; CWA A$595 or ANMAC A$545; IELTS 5.0 (5.5 for 186) | None | ACILA 482 → 186 after 2 yrs |
| **Kitchen** | Cooks | SIT30821; A$0 TRA | 1+ yr; 3 yrs | 482 / DAMA → 186 / 494 |
| | Chefs | SIT40521 Cert IV; A$0 TRA | 1+ yr supervisory; 3 yrs | 482 → 186 TRT |
| | Bakers and Pastrycooks (from 2028) | FBP30521 or SIT31021<sup>[[59]](#ref-59) [[63]](#ref-63)</sup>; A$0 for 482<sup>[[103]](#ref-103)</sup>; A$795 TRA MSA for 494 / 186 Direct Entry<sup>[[82]](#ref-82)</sup> | 1+ yr; 3 yrs | 482 / labour agreement or DAMA → 186 TRT or 494 |
| **Trades** | Metal Fitters, Welders | MEM30219 (RPL) or MEM31925 + ISO 9606 test; A$0 TRA | 1+ yr; 3 yrs | 482 / on-hire labour agreement → 186 TRT or 494 → 191 |
| | Carpenters, Painters | CPC30326 (+ timber-framing bridging) or CPC30620; White Card; A$0 TRA | 1+ yr; 3 yrs | 482 / 494 (DAMA for painters) → 186 or 191 |
| | Motor Mechanics | AUR30620 or diesel RPL; A$0 TRA | 1+ yr; 3 yrs | 482 → 186 TRT |

*Bakers and Pastrycooks: 482 and 186 Direct Entry exclude franchise and factory roles, and median earnings (A$73,684) sit below the CSIT, so labour agreements and DAMAs matter; not Priority 1 for processing<sup>[[30]](#ref-30)</sup>. Source: Project team pathway synthesis; benchmark pipelines: Appendix F.*

![Figure I.1: Care trainee pathway (promoted 2027 pilot pathway, Section 4.2)](../figures/ws2/report/fig_v2_pathway_care.png)

![Figure I.2: Kitchen and trades experienced-worker pathway (promoted 2027 pilot pathway, Section 4.2)](../figures/ws2/report/fig_v2_pathway_experienced.png)

![Figure I.3: Optional later-cohort work-experience pathway (trainee-to-skilled via operating-division employment)](../figures/ws2/report/fig_v2_pathway_trainee_group.png)

