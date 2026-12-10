## Appendices

### Appendix A: Data and methodology

*Methods are below (A.1–A.6); the employer scoring method is in Appendix E.4.*

#### A.1 Occupation funnel (407 occupations to 18 realistic and 9 priority groups)

The screen starts from 407 six-digit occupations at ANZSCO 2022 skill levels 2–5, grouped into 132 four-digit unit groups so that visa and job-ad data line up<sup>[[272]](#ref-272)</sup>. (While the ABS has begun transitioning from ANZSCO to the Occupation Standard Classification for Australia, OSCA, ANZSCO 2022 is retained here for cross-dataset alignment with Home Affairs visa lists and JSA's IVI<sup><a id="cite-61"></a>[[61]](#ref-61)</sup>.) Skill level 2 is included so that Chef goes through the same tests as every other occupation. 67 unit groups have a visa pathway. Step 2 uses Home Affairs' complete **BP0014** primary subclass 482 grant dataset for July–December 2025<sup>[[50]](#ref-50)</sup>, eliminating the top-15 truncation bias of BR0008. Eight rules (U1–U8) then remove unrealistic occupations; each occupation is counted against the first rule it fails:

| Rule | Removes | Occupations removed |
| --- | --- | --- |
| U1 | State licence plus a compulsory practical assessment in Australia | 2 (Electricians, Plumbers) |
| U2 | Only route is a DAMA, and the DAMA test failed or is unproven | 3 |
| U3 | Fewer than 5,000 employed: too small for repeat cohorts | 11 |
| U4 | Fewer than 500 job openings: too few jobs, or shrinking | 18 |
| U5 | Child-safety and reputational risk | 1 (Child Carers) |
| U6 | High employer trust needed before unsupervised work | 2 (Truck Drivers, Earthmoving Plant Operators) |
| U7 | Needs a degree or diploma in Indonesia, or no Indonesian training route | 10 (incl. all ANZSCO 312x building/engineering technicians & draftspersons) |
| U8 | Fewer than 50 primary 482 grants in six months (Jul–Dec 2025, BP0014), unless a bulk recruiter with a labour agreement exists | 2 (Gardeners/Landscape Gardeners 22; Hotel Service Managers 47) |
| **Total** | | **49** |

Eighteen realistic unit groups remain (2 Care + 16 Trades & hospitality). The top **nine priority groups** (Visa × Demand ≥ 80; each with ≥ 300 grants in six months and ≥ 2,500 job openings) advance to Step 7 penetration re-ranking. The remaining nine realistic groups sit below that scale threshold as secondary candidates, led by **Bakers and Pastrycooks** (323 grants, 1,462 openings, score 76.5) and **Bricklayers and Stonemasons** (137 grants, 1,476 openings, score 70.8), followed by seven smaller trades (64–139 grants: Airconditioning & Refrigeration Mechanics, Electronics Trades Workers, Wall & Floor Tilers, Plasterers, Automotive Electricians, Cabinetmakers, and Butchers).

![Figure A.1: Occupations removed by each rule](../figures/2_occupation_access/A1_unrealistic_rules.png)

*Rules U5–U7 and the 20% penetration weight are the authors' judgement. Full method: [Ranking methodology](../docs/METHODOLOGY.md).*

#### A.2 Indonesian sponsorship re-rank

Indonesian index = the occupation's Indonesian share of its FY 2025–26 primary 482 grants ÷ the national Indonesian share of all 482 grants (1.79%), from Home Affairs BP0014. An index of 1.0 means Indonesians are sponsored in that occupation at the national average rate. The penetration score is the percentile of that index among the 118 unit groups with at least 100 grants in the year; because the reference population is fixed, a group's score does not change when a different set of occupations reaches this step. Final score = 0.8 × visa × demand score + 0.2 × penetration score, with both terms z-standardised across the nine before weighting — so the coefficients match their actual influence — and the result re-expressed on the visa × demand scale. The re-rank gives: Chefs 97.6, Personal Care Workers 96.9, Motor Mechanics 92.7, Metal Fitters 90.7, Aged and Disabled Carers 90.3, Cooks 89.6, Carpenters 89.3, Welders 87.9, Painters 81.5. Chefs, Personal Care Workers and Motor Mechanics hold first to third at any penetration weight from 0% to 60%; places 4–8 lie within 2.8 points and reorder at other weights. The order is unchanged for every minimum-grant threshold tested for the reference population (50 to 1,000)<sup>[[272]](#ref-272)</sup>.

*This replaces an earlier version that used the ABS Census 2021 penetration index (Indonesia-born share of the occupation ÷ Indonesia-born share of all employed workers), min–max scaled across the nine. The census measures the existing Indonesia-born workforce — including students, permanent residents and family-stream arrivals — and was counted on 10 August 2021, while the border was closed to most temporary visa holders; it is not a measure of sponsorship. The two agree where it matters most (both put kitchens first and carpentry last) but disagree sharply on care: the census puts Aged and Disabled Carers near parity at 0.90, while only 2 of that group's 531 grants went to Indonesians. The census index is still reported in §1.1.2 and figure 1.5 as context.*

#### A.3 RTO partner ranking

Providers are ranked in strict tiers (Indonesian presence first, then offshore experience), and within a tier by coverage of the final nine. Coverage is weighted by occupation rank: a full mark (✔) counts the occupation's full weight and a related-scope mark (○) half; the maximum is 45. Providers with no offshore delivery found are listed last (Tier 5), not ruled out<sup>[[272]](#ref-272)</sup>.

#### A.4 Route B and C scoring

- **Route B suitability** = 0.5 × final occupation score + 0.25 × Indonesian supply score + 0.25 × RTO evidence score.
- **Route C time to visa-ready** = nominal Cert III duration delivered with placement + 1 year of documented paid work. Occupations whose Cert III is apprenticeship-only (Metal Fitter) or that need a Cert IV (Chef) are excluded<sup>[[272]](#ref-272)</sup>.

#### A.5 Sizing Pool B with Sakernas microdata

Request a custom tabulation or microdata from BPS (silastik.bps.go.id) for *Sakernas Agustus 2025*: employed persons aged 15+ by **KBJI 2014 four-digit occupation** × age group × employment status × province, with education (SMA and SMK separate) and years in the current job if available, as weighted counts with relative standard errors. The occupation codes are 5321, 5322, 5120, 3434, 7231, 7233, 7223, 7212, 7214, 7115 and 7131. Private-sector buyers need an NPWP (tax number), a usage abstract and a data use agreement<sup>[[228]](#ref-228)<a id="cite-229"></a>[[229]](#ref-229)</sup>.

#### A.6 Risk ratings

Each risk is rated on likelihood and impact over the 2027 pilot and the 2028 scale-up. Ratings are the authors' judgement against the definitions below. The evidence behind each likelihood rating is cited in the register.

| Likelihood | Definition |
|---|---|
| High | Already happening, or required by a rule in force: it will affect the pilot unless mitigated |
| Medium | Plausible in 2027–28: partial evidence, or it depends on a decision by a third party (an employer, a regulator, a government) |
| Low | Needs a policy change or an unusual event; no current evidence |

| Impact | Definition |
|---|---|
| High | Would stop a stream or the pilot, or cause serious harm to workers or to the Talent Hub's reputation |
| Medium | Delays placements by months, materially raises the cost per worker, or caps one stream's volume |
| Low–medium | Affects some candidates or one employer; a workaround already exists |
| Low | Absorbed in normal operations |

A risk is scored numerically as **Likelihood (1 = Low, 2 = Medium, 3 = High) × Impact (1 = Low, 2 = Medium, 3 = High, 4 = Critical)**, yielding Low (1–2), Medium (3–4), High (6), and Critical (8–9) bands plotted on the risk matrix (Figure 2.1). Non-sequential IDs in §2 (`P1–P8`, `M1–M8`, `O1–O11`, `E1–E2`) match the master register in Appendix H, which holds the remaining secondary risks.

### Appendix B: Visa and skills assessment reference

#### B.1 Visa requirements reference

| Pathway | Salary floor | English | Age | Experience / qualification | Notes |
| --- | --- | --- | --- | --- | --- |
| 482 Core Skills<sup>[[39]](#ref-39)[[36]](#ref-36)</sup> | A$79,423 or market rate | IELTS 5.0 each band<sup><a id="cite-59"></a>[[59]](#ref-59)</sup> | No limit | 1 year in last 5 + qualification | Indonesians exempt from mandatory assessment<sup>[[60]](#ref-60)</sup> |
| 482/494 Labour agreement & DAMA<sup>[[32]](#ref-32)[[27]](#ref-27)</sup> | Up to 10% off (A$71,481); A$51,222 floor aged care (Award ~A$71,800) | About 5.0 overall; lower bands in some agreements | 482 none; 494 under 45 (up to 50–55 under DAMA/MILA) | Set by agreement | Unlocks non-CSOL roles; employer holds a 5-year agreement |
| 494 Regional (standard)<sup><a id="cite-37"></a>[[37]](#ref-37)<a id="cite-41"></a>[[41]](#ref-41)[[35]](#ref-35)</sup> | A$79,423 | 6.0 each band | Under 45 | 3 years + skills assessment | 191 PR after 3 years in a regional area |
| 407 Training<sup><a id="cite-45"></a>[[45]](#ref-45)<a id="cite-61"></a>[[61]](#ref-61)</sup> | Award or training wage | 4.5 average | 18+ | 12 months' study or experience | No PR; offshore lodgement and grant from 12 Nov 2026 |
| 462 Work & Holiday<sup>[[46]](#ref-46)</sup> | Fair Work award minimum | 4.5 average | 18–30 inclusive | Degree or 2 years university | 12 months, up to 3 years with specified work; 6-month employer cap. From 1 Dec 2026, Indonesian first-time applicants must enter an online ImmiAccount ballot before applying<sup><a id="cite-49"></a>[[49]](#ref-49)</sup> (A$25 fee); the Indonesian government support letter (SDUWHV) is no longer required<sup><a id="cite-24"></a>[[24]](#ref-24)</sup>; no direct PR path. |
| IA-CEPA<sup>[[146]](#ref-146)</sup> | Follows the underlying visa | — | 18–30 for the training pilot | Intra-corporate, contractual or trainee | No separate blue-collar visa |

#### B.2 Skills assessment authorities and fees

| Occupation | Authority | Fee (A$) | Notes |
| --- | --- | --- | --- |
| Welder (First Class) (322313) | TRA | 795 (MSA); review 610<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482 applicant. Needed for the 494 and permanent visas. Document-only; typical processing 120 days, currently longer<sup>[[99]](#ref-99)[[98]](#ref-98)<a id="cite-95"></a>[[95]](#ref-95)</sup> |
| Metal Fabricator (322311) | TRA | 795 (MSA); review 610<sup>[[99]](#ref-99)</sup> | As for Welder<sup><a id="cite-245"></a>[[245]](#ref-245)</sup> |
| Bricklayer (331111) (assessed, not recommended) | TRA | 795 (MSA); review 610<sup>[[99]](#ref-99)</sup> | Not on the mandatory 482 list for any country.<sup>[[60]](#ref-60)</sup> White Card in Australia<sup><a id="cite-94"></a>[[94]](#ref-94)</sup> |
| Motor Mechanic (General) (321211) / Diesel Motor Mechanic (321212) | TRA | 795 (MSA)<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482; needed for the 494 and permanent visas<sup>[[60]](#ref-60)</sup> |
| Metal Fitter (323211) / Metal Machinist (323214) | TRA | 795 (MSA)<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482; needed for the 494 and permanent visas<sup>[[99]](#ref-99)[[98]](#ref-98)<a id="cite-95"></a>[[95]](#ref-95)</sup> |
| Carpenter (331212) | TRA | 795 (MSA)<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482; needed for the 494 and permanent visas<sup>[[99]](#ref-99)[[98]](#ref-98)<a id="cite-95"></a>[[95]](#ref-95)</sup> |
| Painting Trades Worker (332211) | TRA | 795 (MSA)<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482; needed for the 494 and permanent visas<sup>[[99]](#ref-99)[[98]](#ref-98)<a id="cite-95"></a>[[95]](#ref-95)</sup> |
| Cook (351411) / Chef (351311) | TRA | 795 (MSA)<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482; needed for the 494 and permanent visas<sup>[[99]](#ref-99)[[98]](#ref-98)<a id="cite-95"></a>[[95]](#ref-95)</sup> |
| Plant / Excavator Operator (721211 / 721214) | VETASSESS (DAMA assessment) | 1,096 (applicant outside Australia); 1,205.60 inside<sup>[[247]](#ref-247)</sup> | DAMA only. Each DAMA sets its own experience rule (e.g. NT: Cert III + 1 year, or 2 years).<sup><a id="cite-170"></a>[[170]](#ref-170)<a id="cite-193"></a>[[193]](#ref-193)<a id="cite-246"></a>[[246]](#ref-246)</sup> VETASSESS fees rose from 9 Sep 2026; check at lodgement<sup>[[247]](#ref-247)</sup> |
| Skilled Meat Worker (070499) | MINTRAC-registered assessor | Set by the assessor | Video-recorded practical assessment<sup>[[255]](#ref-255)</sup> |
| Aged or Disabled Carer | Community Work Australia | 595<sup>[[239]](#ref-239)</sup> | Police check and NDIS worker screening also required |
| Nursing Support Worker / PCA | ANMAC | 545<sup>[[153]](#ref-153)</sup> | — |

Note: TRA temporarily paused new OSAP and TSS assessment registrations from 14 March 2026 for system updates and panel refresh; registrations recommenced on 30 March 2026.<sup><a id="cite-105"></a>[[105]](#ref-105)<a id="cite-106"></a>[[106]](#ref-106)<a id="cite-214"></a>[[214]](#ref-214)</sup> Indonesian passport holders are exempt from the mandatory 482 assessment regardless (see §1.2.2).

*482 refusal rates and the grants-versus-applications evidence are in §1.1.4.*

### Appendix C: Meat processing detail

#### C.1 Occupations

| Occupation (code)<sup><a id="cite-83"></a>[[83]](#ref-83)</sup> | Skill level | On CSOL? | 2026 shortage<sup><a id="cite-79"></a>[[79]](#ref-79)</sup> | Route | Talent Hub fit |
| --- | --- | --- | --- | --- | --- |
| Meat Process Worker (831311) | 5 | No | Not rated | Some DAMAs (Orana, Murray)<sup><a id="cite-192"></a>[[192]](#ref-192)<a id="cite-321"></a>[[321]](#ref-321)<a id="cite-191"></a>[[191]](#ref-191)</sup> | Trainable in weeks; no visa route of its own |
| Meat Boner and Slicer (831211) | 4 | No | Shortage | MILA as Skilled Meat Worker; DAMAs<sup>[[255]](#ref-255)<a id="cite-188"></a>[[188]](#ref-188)[[192]](#ref-192)</sup> | Needs 2 years' paid work at partner export abattoirs |
| Slaughterer (831212) | 4 | No | No shortage | MILA; DAMAs<sup>[[255]](#ref-255)[[188]](#ref-188)</sup> | As above; halal niche<sup>[[141]](#ref-141)</sup> |
| Butcher or Smallgoods Maker (351211) | 3 | Yes | Shortage (all states) | Standard 482/186<sup>[[100]](#ref-100)</sup> | Same model as Cook |

Occupation screen ranks (of 379, from the earlier occupation screen used in the first draft, not the Appendix A.1 funnel): Butcher #28, Boner/Slicer #312, Slaughterer #352, Meat Process Worker #361.<sup><a id="cite-273"></a>[[273]](#ref-273)</sup> The screen scores every ANZSCO 2022 occupation in major groups 3, 4, 7 and 8 at skill levels 3–5 on shortage, growth, trainability and visa access, using shortage ratings,<sup>[[79]](#ref-79)</sup> vacancies,<sup>[[73]](#ref-73)</sup> projections,<sup>[[72]](#ref-72)</sup> workforce age,<sup><a id="cite-84"></a>[[84]](#ref-84)</sup> earnings and education,<sup><a id="cite-74"></a>[[74]](#ref-74)<a id="cite-91"></a>[[91]](#ref-91)</sup> visa lists,<sup>[[38]](#ref-38)</sup> 482 grants<sup>[[43]](#ref-43)</sup> and the apprenticeship priority list.<sup><a id="cite-87"></a>[[87]](#ref-87)</sup>

#### C.2 Meat Industry Labour Agreement (MILA) key terms

- **Covered occupation & visas:** Skilled Meat Worker (070499), covering Slaughterer and Boner/Slicer tasks, via Subclass 482 (up to 4 years), Subclass 494 (regional, 5 years), and Subclass 186.
- **English:** IELTS 5.0 overall, no minimum per band — the lowest bar in §1.2.
- **Experience:** 482 needs 2 years at an acceptable meat processing establishment (or 9 months at an Australian plant on a 457/482); 186 requires 3 years in Australia.
- **Skills check:** Practical assessment against Cert III Meat Processing by a MINTRAC-registered assessor, video-recorded with proof of identity.<sup><a id="cite-111"></a>[[111]](#ref-111)<a id="cite-110"></a>[[110]](#ref-110)<a id="cite-109"></a>[[109]](#ref-109)</sup>
- **Pay:** Meat Industry Award and full CSIT (A$79,423); Category 3 regional plants can pay 90% (A$71,481)<sup>[[255]](#ref-255)[[259]](#ref-259)</sup>.
- **Limits:** Overseas workers capped at one-third of a plant's workforce; annual nomination ceilings; no on-hire; labour market testing required; recruitment costs cannot be recovered from workers. Whether Indonesian export abattoirs qualify as an "acceptable meat processing establishment" must be confirmed against the official MILA template before commitment.

Industry context: PALM workers make up about a third of the red meat processing workforce, and processors have warned that recent visa processing changes could slow skilled meat worker visas.<sup>[[284]](#ref-284)<a id="cite-282"></a>[[282]](#ref-282)<a id="cite-283"></a>[[283]](#ref-283)</sup>

### Appendix D: Delivering training in Indonesia and legal detail

#### D.1 Offshore delivery rules (RTO Standards, ASQA, transnational model)

- **RTO Standards:** The 2025 Standards apply in full when an Australian RTO delivers in Indonesia, with no separate offshore rules. Talent Hub trainers in Indonesia must hold Australian trainer credentials and relevant industry experience. The Indonesian partner must operate under a written third-party agreement with the RTO and cannot issue certificates. Placement sites must allow trainees to genuinely gain the required skills. The Australian RTO stays fully responsible for quality, exactly as if the training happened in Australia.<sup><a id="cite-65"></a>[[65]](#ref-65)[[57]](#ref-57)<a id="cite-133"></a>[[133]](#ref-133)</sup>
- **ASQA:** No separate approval is needed for offshore delivery; the RTO notifies ASQA of the overseas delivery location, including any site where a partner regularly delivers on its behalf.<sup>[[93]](#ref-93)</sup> Two conditions: the RTO is regulated by ASQA, and the qualification is already on its scope (a change of scope needs formal approval).<sup>[[92]](#ref-92)</sup> RTOs registered with the Victorian or Western Australian regulators may need to move to ASQA first; this should be confirmed with the regulator, as at least one TAC-registered provider delivers offshore.<sup>[[178]](#ref-178)</sup> The RTO must then notify ASQA of the Indonesian delivery location as soon as possible, and of any third-party agreement within 30 days of starting and ending.<sup>[[93]](#ref-93)[[57]](#ref-57)</sup>
- **Transnational training model:** the Australian Government formally recognises Australian VET qualifications delivered partly in Indonesia and partly in Australia. The offshore component must be taught face-to-face, no more than 60% of the course can be completed in Australia, and the RTO must comply fully with the 2025 Standards. Components requiring Australian workplaces or licensing must be completed in Australia.<sup><a id="cite-88"></a>[[88]](#ref-88)[[142]](#ref-142)</sup>

**Delivery of qualifications outside the final nine**

| Qualification | Where it can be delivered | Australia-only steps |
| --- | --- | --- |
| Bricklaying, concreting | Mostly Indonesia, if the site closely simulates an Australian worksite<sup><a id="cite-129"></a>[[129]](#ref-129)<a id="cite-114"></a>[[114]](#ref-114)</sup> | White Card |
| Scaffolding, rigging, steelfixing | Split<sup><a id="cite-119"></a>[[119]](#ref-119)<a id="cite-117"></a>[[117]](#ref-117)<a id="cite-121"></a>[[121]](#ref-121)</sup> | White Card + licence<sup><a id="cite-185"></a>[[185]](#ref-185)</sup> |
| Plumbing family | Split<sup><a id="cite-125"></a>[[125]](#ref-125)<a id="cite-126"></a>[[126]](#ref-126)<a id="cite-127"></a>[[127]](#ref-127)<a id="cite-128"></a>[[128]](#ref-128)<a id="cite-131"></a>[[131]](#ref-131)</sup> | White Card, registration, licensing<sup><a id="cite-167"></a>[[167]](#ref-167)</sup> |
| UEE30820 Electrician | Mostly Australia; an RTO can't deliver a licence-ready qualification offshore<sup><a id="cite-137"></a>[[137]](#ref-137)</sup> | 11297NAT gap course, supervised work, licence<sup>[[241]](#ref-241)</sup> |
| CPC40120 Cert IV Building & Construction | Mostly Indonesia<sup><a id="cite-130"></a>[[130]](#ref-130)</sup> | White Card; builder licensing |

#### D.2 Ownership and licensing (IA-CEPA)

| Area | What is allowed |
| --- | --- |
| Ownership (IA-CEPA) | Up to 67% Australian ownership, usually as a joint venture<sup>[[147]](#ref-147)</sup> |
| Location | No geographic limits within Indonesia<sup>[[147]](#ref-147)</sup> |
| Qualifications | Indonesian qualification levels 1–5; all ASQA-registered Australian qualifications; short courses<sup>[[147]](#ref-147)[[146]](#ref-146)</sup> |
| Trainers | Australian trainer requirements accepted<sup>[[147]](#ref-147)</sup> |
| Licensing | Business licence through OSS, plus a Ministry of Manpower (Kemnaker) training licence. Business code for technical training: KBLI 85571 (formerly 78421); hospitality and other training areas have separate codes. Foreign-owned providers may need a cooperation agreement with an accredited Indonesian training centre (LPK)<sup>[[222]](#ref-222)[[309]](#ref-309)</sup> |
| Future changes | IA-CEPA General Review under way, with calls to raise the 67% cap<sup>[[145]](#ref-145)</sup> |

Inside BSD City's D-HUB special economic zone, the zone's developer lists 100% foreign ownership among its facilities, which would allow a fully foreign-owned vocational school (Government Regulation 38/2024)<sup>[[343]](#ref-343)</sup>; this needs confirming by Indonesian counsel (§1.3.5).

#### D.3 Indonesian placement law (Law 18/2017 on the Protection of Indonesian Migrant Workers)

- **Worker eligibility:** a prospective migrant worker must be at least 18, physically and mentally healthy, and registered for social security (Article 5). Workers must also be registered through the government system; those who leave outside it are treated as "non-procedural" and get limited state protection.<sup>[[216]](#ref-216)</sup>
- **Three placement implementers:** the government agency (KP2MI/BP2MI), a licensed placement company (P3MI), or a company placing workers for its own business (KP2MI/BP2MI Regulation 2/2026, Art. 3(2); in force 5 March 2026). It replaced the Ministry of Manpower's 2019 placement-procedures regulation, which was revoked in January 2026.<sup>[[216]](#ref-216)[[223]](#ref-223)[[219]](#ref-219)</sup>
- **P3MI licence (SIP3MI):** at least Rp5 billion paid-up capital, a Rp1.5 billion guarantee deposit in a state bank, a three-year placement and protection plan, and adequate facilities (Article 54).<sup>[[216]](#ref-216)</sup> Each recruitment drive needs a recruitment permit (SIP2MI) (PP 59/2021).<sup>[[215]](#ref-215)</sup> Required documents include a placement agreement signed before the employment contract and departure.
- **Placement costs:** KP2MI Regulation 17/2025 (set 19 August 2025) replaced BP2MI Regulation 9/2020, which had waived placement costs, including the work visa, for 10 listed informal-sector occupations, among them caregivers.<sup>[[217]](#ref-217)</sup> Under the new rule the placement-cost components (training, competency certification, agency services, work visa, flights, medical checks and social security) are the employer's burden by default. Costs can fall on the worker where destination-country rules, international law, a bilateral agreement or a P3MI–employer cooperation agreement allow it, with the worker directed to government financing programs.<sup>[[220]](#ref-220)</sup> Legal commentators argue this conflicts with Law 18/2017, which bars charging workers placement costs.<sup><a id="cite-261"></a>[[261]](#ref-261)</sup> The February 2026 KP2MI Regulation 2/2026 P3MI templates likewise allow some amounts to be borne by the worker.<sup><a id="cite-219"></a>[[219]](#ref-219)</sup> On our reading of the rules, the safer policy is for the Talent Hub to apply zero cost to workers in every stream; Indonesian counsel should confirm the position for Australian placements.
- **The Talent Hub is not a licensed P3MI.** It would need to partner with one or apply itself (Rp 6.5 billion in capital and deposit)<sup>[[215]](#ref-215)[[216]](#ref-216)</sup>. If it partners, training costs must be paid by the employer or the Talent Hub, not the trainee — which fits Australia's ban on sponsors recovering costs, but means the Australian employer bears more of the cost than in a worker-pays market. Fuji Academy's Japan program in BSD City already operates under these rules.

#### D.4 Australian sponsor obligations

- **No cost recovery:** sponsors cannot ask visa holders to pay recruitment, sponsorship or nomination costs, including migration agent fees and the SAF levy (Australian Border Force). This applies even if the worker agrees.<sup>[[39]](#ref-39)</sup>
- **Salary thresholds:** Core Skills stream nominations must pay at least the Core Skills Income Threshold of A$79,423 (up from A$76,515), or the market rate if higher. The same figure is the TSMIT for subclass 494. This rules out most entry-level hospitality and labouring roles unless an agreement provides a concession.<sup>[[36]](#ref-36)</sup>
- **Labour market testing (LMT):** before most 482 and 494 nominations, employers must advertise the job for at least 28 days on at least two national platforms, within the four months before lodging. Poor LMT evidence remains a common reason nominations are refused.<sup>[[39]](#ref-39)[[37]](#ref-37)</sup>
- **Ongoing duties:** equal terms with Australian workers, working only in the nominated occupation, no on-hire to unrelated businesses, record keeping and cooperating with inspectors. Obligations generally run until two to five years after sponsorship ends.<sup>[[39]](#ref-39)</sup>

### Appendix E: Employer database and evidence

#### E.1 Care stream employers

Care employers come from a separate search and were shortlisted on evidence of sponsorship and Southeast Asian recruitment. Two (ARRCS and Curtin Heritage Living) also appeared in the hospitality and construction screen and were scored on the 100-point scale; the rest are not yet scored.

| Employer | Final-nine occupations | Sponsorship evidence | Southeast Asian / Indonesian recruitment evidence | Score (tier) |
| --- | --- | --- | --- | --- |
| ARRCS (NT/SA) | Aged and Disabled Carers; Personal Care Workers | Aged care labour agreement 2026–31; NT DAMA<sup>[[3]](#ref-3)</sup> | 16 + ~22 Indonesian hires via Talent Connect<sup>[[331]](#ref-331)</sup> | 91 (Tier 1) |
| BaptistCare (NSW/ACT, WA) | Aged and Disabled Carers | Labour agreement<sup>[[4]](#ref-4)</sup> | Filipino and Indonesian staff named in its modern slavery statement; Indonesian employee story<sup>[[155]](#ref-155)[[281]](#ref-281)</sup> | Not scored |
| Opal HealthCare | Aged and Disabled Carers | 220 sponsorships in 2025 (mainly nurses); overseas nurse page<sup>[[318]](#ref-318)[[317]](#ref-317)<a id="cite-316"></a>[[316]](#ref-316)</sup> | 9 Indonesia-linked staff on LinkedIn | Not scored |
| Calvary | Aged and Disabled Carers | Labour agreement; international recruitment page<sup>[[15]](#ref-15)[[288]](#ref-288)</sup> | 14 Indonesia-linked staff on LinkedIn | Not scored |
| Lutheran Aged Care Albury | Aged and Disabled Carers | Overseas recruitment program<sup>[[311]](#ref-311)</sup> | 26 Filipino recruits via Groworx<sup>[[299]](#ref-299)</sup> | Not scored |
| Curtin Heritage Living (Perth) | Aged and Disabled Carers | Aged care labour agreement (onshore hires so far)<sup><a id="cite-9"></a>[[9]](#ref-9)<a id="cite-56"></a>[[56]](#ref-56)</sup> | Onshore hires so far | 71 (Tier 3) |
| IRT (Illawarra Retirement Trust) | Aged and Disabled Carers | Supports overseas-qualified nurses (7 in 2024–25)<sup><a id="cite-308"></a>[[308]](#ref-308)<a id="cite-307"></a>[[307]](#ref-307)</sup> | Not stated | Not scored |
| Estia Health | Aged and Disabled Carers | Overseas applications page; open roles<sup><a id="cite-297"></a>[[297]](#ref-297)<a id="cite-296"></a>[[296]](#ref-296)</sup> | 20 Indonesia-linked staff on LinkedIn | Not scored |
| Southern Cross Care (SA) | Aged and Disabled Carers | Sponsorship program<sup><a id="cite-325"></a>[[325]](#ref-325)</sup> | Filipino sponsorship case study<sup>[[325]](#ref-325)</sup> | Not scored |
| Bupa Aged Care | Aged and Disabled Carers | Sponsor<sup><a id="cite-286"></a>[[286]](#ref-286)<a id="cite-20"></a>[[20]](#ref-20)</sup> | Not stated | Not scored |
| Uniting NSW/ACT | Aged and Disabled Carers | Sponsor<sup>[[20]](#ref-20)</sup> | Not stated | Not scored |
| Catholic Healthcare | Aged and Disabled Carers | Sponsor<sup><a id="cite-290"></a>[[290]](#ref-290)[[20]](#ref-20)</sup> | Not stated | Not scored |
| Indochinese Aged Care | Aged and Disabled Carers | Sponsor; open roles<sup><a id="cite-305"></a>[[305]](#ref-305)</sup> | Southeast Asian community focus<sup>[[305]](#ref-305)</sup> | Not scored |

Provider service details were checked against the Aged Care Quality and Safety Commission register.<sup><a id="cite-152"></a>[[152]](#ref-152)</sup>

#### E.2 Trades & hospitality stream employers (chefs, cooks and trades)

**Scored employers** (10 of the 16 scored in the screen of 35; the scoring method is in E.4)

| Employer | Sector | Final-nine occupations | Entry route taken | Visa route evidence | Score | Tier |
| --- | --- | --- | --- | --- | --- | --- |
| Programmed Skilled Workforce | Labour hire (trades) | Welders and Fabricators | B or C | On-hire labour agreement 2025–30;<sup>[[17]](#ref-17)</sup> Philippines welder program<sup>[[319]](#ref-319)</sup> | 96 | 1 |
| Accor ANZ | Hotels | Chefs; Cooks | B or C | FNQ and South West DAMAs (South West DAMA ends Dec 2026);<sup>[[2]](#ref-2)<a id="cite-197"></a>[[197]](#ref-197)</sup> sponsored chef ads<sup>[[277]](#ref-277)</sup> | 94 | 1 |
| Civmec | Heavy engineering | Welders and Fabricators | B or C | Company labour agreement and Pilbara DAMA (both 2026–31);<sup>[[12]](#ref-12)</sup> 482 considered; international trades call-out<sup>[[292]](#ref-292)<a id="cite-291"></a>[[291]](#ref-291)</sup> | 92 | 1 |
| Voyages / Ayers Rock Resort | Remote resort | Chefs; Cooks | B or C | NT DAMA (two entities, 2024–29 and 2026–31);<sup>[[19]](#ref-19)</sup> 163 Fijian PALM workers<sup>[[149]](#ref-149)</sup> | 91 | 1 |
| Minor Hotels | Hotels | Chefs; Cooks | B or C (not verified) | NT DAMA (Oaks); East Kimberley DAMA<sup>[[16]](#ref-16)<a id="cite-322"></a>[[322]](#ref-322)</sup> | 89 | 2 |
| Australian Venue Co | Pubs | Chefs; Cooks | B only | FNQ DAMA;<sup>[[18]](#ref-18)</sup> international chef program<sup>[[280]](#ref-280)</sup> | 80 | 2 |
| Austal | Shipbuilding | Welders and Fabricators | B or C | None found; defence vetting may block non-citizens<sup><a id="cite-278"></a>[[278]](#ref-278)</sup> | 79 | 3 |
| Sodexo | Remote catering | Chefs; Cooks | B only | Past offshore chef program (lapsed)<sup>[[324]](#ref-324)</sup> | 76 | 2 |
| BMD Group | Civil | Carpenters and Joiners (also steel fixer, plant operator) | B only | NT DAMA<sup>[[5]](#ref-5)</sup> | 70 | 2 |
| Merivale | Premium venues | Chefs | B only | Sponsored 482/186 ads<sup><a id="cite-313"></a>[[313]](#ref-313)</sup> | 61 | 3 |

Civmec's score rose from 87 to 92 when the official list showed its company labour agreement and Pilbara DAMA (both from September 2026). One tier is set on judgement rather than score: Austal (79) stays in Tier 3 because it has no Australian sponsorship evidence and defence vetting may block non-citizens.

**Motor mechanic employers** (added after alignment with the final nine; not yet scored, shortlisted on evidence of overseas mechanic recruitment)

| Employer | Occupations | Entry route taken | Visa route evidence | Overseas recruitment evidence |
| --- | --- | --- | --- | --- |
| Hino Australia (dealer network) | Heavy vehicle technician (Diesel Motor Mechanic) | B only | Dealers sponsor; visa not stated in public reports | 20 Filipino technicians from late 2019; second round under way<sup>[[336]](#ref-336)[[300]](#ref-300)</sup> |
| Scania Australia | Heavy vehicle technician | B only | Not stated in public reports | 15 Filipino technicians with AUR31116<sup>[[337]](#ref-337)</sup> |
| Komatsu Australia | Plant mechanic | B only | Approved Business Sponsor; visa sponsorship advertised<sup>[[310]](#ref-310)</sup> | Advertises to candidates living abroad |
| Talyer Auto Academy (intermediary) | Motor mechanic | B only | Not stated | Places experienced Filipino mechanics in Australian workshops<sup>[[326]](#ref-326)</sup> |

#### E.3 Screened out

Marriott, IHG and Hilton (work rights required or no evidence);<sup><a id="cite-312"></a>[[312]](#ref-312)</sup> ALH, Solotel and Redcape;<sup><a id="cite-341"></a>[[341]](#ref-341)</sup> CPB, John Holland, Laing O'Rourke and Downer (no overseas trades recruitment); WorkPac, Chandler Macleod and CoreStaff (labour hire without sponsorship evidence);<sup><a id="cite-340"></a>[[340]](#ref-340)</sup> quick-service chains such as Hungry Jack's, Domino's and Nando's (mainly under-18 workforces; the academy takes 18+ only);<sup><a id="cite-14"></a>[[14]](#ref-14)<a id="cite-301"></a>[[301]](#ref-301)</sup> Busselton Civil & Plant Hire and Delaware North (evidence too weak);<sup><a id="cite-7"></a>[[7]](#ref-7)[[197]](#ref-197)</sup> Fulton Hogan and General Excavators (below the shortlist cut).<sup><a id="cite-13"></a>[[13]](#ref-13)[[271]](#ref-271)</sup>

*Scored, then dropped after alignment with the final nine*, because they recruit plant operators or electricians, which are outside the final nine:

| Employer | Sector | Occupations | Visa route evidence | Score | Tier |
| --- | --- | --- | --- | --- | --- |
| Corps Earthmoving | Civil (Pilbara) | Plant operator | Pilbara DAMA<sup><a id="cite-8"></a>[[8]](#ref-8)<a id="cite-195"></a>[[195]](#ref-195)</sup> | 71 | 2 |
| ACCIONA | Major contractor | Electrician, lineworker | Company labour agreement 2026–31; GTS agreement 2023–28<sup><a id="cite-1"></a>[[1]](#ref-1)<a id="cite-276"></a>[[276]](#ref-276)</sup> | 71 | 3 |
| Dolan Civil | Civil (NT) | Plant operator | Two NT DAMAs<sup><a id="cite-10"></a>[[10]](#ref-10)</sup> | 62 | 3 |
| Burgess Earthmoving | Civil (NSW) | Plant operator | Orana DAMA<sup><a id="cite-6"></a>[[6]](#ref-6)</sup> | 53 | 3 |

#### E.4 Scoring methodology

Screening came first: an employer passed only with at least one piece of evidence of a labour agreement, a DAMA agreement, sponsored job ads or overseas recruitment. Each employer that passed was rated from 1 (low) to 5 (high) on five criteria; the score out of 100 is the weighted average of those ratings × 20.

| Criterion | Weight | What it measures | Data source |
| --- | --- | --- | --- |
| Demand | 25% | How continuously the employer hires in the Talent Hub's occupations | Job-ad sample from SEEK and Workforce Australia (25 Nov 2026); careers pages<sup><a id="cite-274"></a>[[274]](#ref-274)<a id="cite-323"></a>[[323]](#ref-323)<a id="cite-339"></a>[[339]](#ref-339)</sup> |
| Sponsorship readiness | 25% | Current labour agreement, DAMA or sponsorship history | Home Affairs list of current labour agreements (current at 30 Sep 2026; checked 8 Dec 2026); DAMA lists; sponsored job ads<sup>[[12]](#ref-12)[[27]](#ref-27)[[270]](#ref-270)</sup> |
| Cohort capacity | 20% | How many workers it could take per intake (Low 1–2 = 1 … High 20–100+ = 5) | Employer size and sites; reported cohort sizes (ARRCS, Programmed, Voyages)<sup>[[331]](#ref-331)[[319]](#ref-319)</sup> |
| Occupation alignment | 20% | Match with the Talent Hub's strongest occupations (plant operators capped at Medium; scored before alignment with the final nine) | §1.2 eligibility findings matched to employer ads |
| Southeast Asia readiness | 10% | Existing Filipino, Indonesian or other Southeast Asian workforce or recruitment | News, employer releases, PALM data, modern slavery statements, LinkedIn searches<sup><a id="cite-150"></a>[[150]](#ref-150)[[149]](#ref-149)[[155]](#ref-155)</sup> |

Worked example: Programmed is rated 5 / 5 / 4 / 5 / 5, giving (0.25×5 + 0.25×5 + 0.2×4 + 0.2×5 + 0.1×5) × 20 = 96. Each employer's training model was recorded separately and not scored: A develops workers internally, B expects job-ready workers, C uses labour hire. Aged care employers were not run through this scale; they were shortlisted on evidence of sponsorship and Southeast Asian recruitment, and would need to be scored before final outreach.

### Appendix F: Benchmark case studies

#### F.1 ARRCS – Indonesian care workforce model

ARRCS is a Darwin-based not-for-profit aged care provider serving remote NT and regional SA. Indonesia is a layer on top of PALM (used since 2021–22), added in 2026.<sup>[[331]](#ref-331)[[327]](#ref-327)[[150]](#ref-150)</sup>

| Component | How it works | Who delivers it |
| --- | --- | --- |
| Sourcing | Registered nurses from Binawan University, Jakarta; intake 2 drew 1,100 applicants for 25 places<sup>[[332]](#ref-332)[[331]](#ref-331)</sup> | Talent Connect (Living Well Senior Communities) |
| Training | Cert III Individual Support online, up to 5 months (UNE) + 120 placement hours in Living Well's Indonesian facilities<sup>[[332]](#ref-332)[[112]](#ref-112)</sup> | Talent Connect + UNE (offshore) |
| Selection | ARRCS recruiters travel to Jakarta to select from each cohort<sup>[[331]](#ref-331)</sup> | ARRCS |
| Volume | 16 hired from cohort 1; ~22 from cohort 2 (Sep 2026); cohort 3 started Oct 2026; intakes of ~20–25<sup>[[331]](#ref-331)[[327]](#ref-327)</sup> | – |
| Migration | ARRCS holds an aged care industry labour agreement plus an NT DAMA (no SA DAMA appears on the official list); reporting says the workers are employed under the labour agreement<sup>[[3]](#ref-3)</sup> | ARRCS (sponsor) |
| Funding | Seeded with A$153,500 from IA-CEPA Katalis; later cohorts self-funded by participants<sup>[[332]](#ref-332)[[331]](#ref-331)</sup> | Workers |

Key lessons: train offshore, work onshore; over-qualified intake (RNs into PCW roles) lowers employer risk with a new source country; the intermediary owns sourcing/training/cohort assembly; repeat business is the proof point (ARRCS has returned twice); cohorts of ~20 match what one regional employer can absorb — scale comes from adding employers. For the Talent Hub, this case points to replicating the offshore Cert III, placement hours and selection trips; avoiding the worker-pays funding; and partnering with Talent Connect rather than competing for the same nurse pool.

#### F.2 Programmed – Filipino welding pipeline

Programmed (PERSOL Group, ~20,500 staff)<sup><a id="cite-303"></a>[[303]](#ref-303)</sup> built a migration pathway for boilermakers and welders in the Illawarra.<sup>[[319]](#ref-319)</sup>

| Component | How it works | Who delivers it |
| --- | --- | --- |
| Sourcing | "Trusted recruitment and migration specialists" in the Philippines<sup>[[319]](#ref-319)</sup> | Partner (DMW-licensed channel) |
| Testing | Accredited weld testing and skills assessment before selection<sup>[[319]](#ref-319)</sup> | Partner (accredited test centre) |
| Migration | Programmed holds sponsor accreditation and an on-hire labour agreement (Jun 2025–Jun 2030); visas take 6–8 months<sup>[[319]](#ref-319)[[17]](#ref-17)</sup> | Programmed + lawyers |
| Assessment rule | TRA assessment mandatory for Philippine-passport welders/fabricators under IMMI 18/039 — Indonesians are exempt<sup>[[60]](#ref-60)</sup> | TRA-approved RTO |
| Volume | 10 workers: 2 started Sep 2025, 8 due early 2026, after ~2 years of partner-building<sup>[[319]](#ref-319)</sup> | – |
| Support | Onboarding, pastoral care, settlement, led by a former Filipino migrant worker<sup>[[319]](#ref-319)</sup> | Programmed (in-house) |
| Social licence | Framed as complementing 40+ local apprentices<sup>[[319]](#ref-319)</sup> | Programmed |

Key lessons: the employer keeps the trust-critical parts (employer of record, settlement, messaging) and partners own in-country sourcing and testing; test before you fly; an on-hire labour agreement multiplies demand across host employers; expect a long build and a small first wave. The case for pitching Indonesia as a second source country, not a replacement: weaker English (EF EPI 471 vs 569)<sup>[[248]](#ref-248)</sup> but no mandatory TRA assessment,<sup>[[60]](#ref-60)</sup> comparable industrial experience (Batam shipyards, oil & gas, mining), and similar sending-country compliance.<sup>[[216]](#ref-216)[[234]](#ref-234)</sup>

#### F.3 Elements the Talent Hub could replicate

*Consolidated in §1.3.8 ("What the Talent Hub could own, partner on or share") to avoid duplication.*

#### F.4 What the existing Indonesian campuses send to Australia

| Provider (Indonesian site) | Trained in Indonesia | Sent to work in Australia | Visas |
| --- | --- | --- | --- |
| UNE Partnerships (Talent Connect / Binawan, Jakarta) | Cohorts of 20–25 nurses; 1,100 applicants for 25 places (cohort 2) | 16 confirmed (cohort 1, ARRCS); about 22 expected from cohort 2<sup>[[331]](#ref-331)</sup> | Aged care labour agreement<sup>[[329]](#ref-329)</sup> |
| CQUniversity (Thiess, Balikpapan) | More than 1,600 apprentices since 1992 (completion above 95%); 2025 intake 54; about 2,000 applications a year<sup>[[204]](#ref-204)</sup> | Not reported; graduates mainly work for Thiess in Indonesia | Not reported |
| Holmesglen (Muhammadiyah Foundation; centre at UMT) | Over 10,000 English-centre graduates; teacher and electrotechnology training<sup>[[205]](#ref-205)</sup> | Not a work pipeline | – |
| Melbourne Polytechnic (Bali) | Not published | Not reported | – |

### Appendix G: Indonesian labour data tables

The cleaned Indonesian datasets (files 00–13) are in the repository's [data/indonesia/](../data/indonesia) folder; the list of figures and data sources at the end of the References traces every figure to its file.

| File | Contents | Source |
| --- | --- | --- |
| 01 | Labour force activity by age group, 2008–2025 | BPS Sakernas<sup>[[227]](#ref-227)</sup> |
| 02 | Unemployed by age group and work history, 2021–2025 | BPS Sakernas<sup>[[227]](#ref-227)</sup> |
| 04 | Labour force activity by province, 2008–2026 (map, Figure 1.20) | BPS Sakernas<sup>[[227]](#ref-227)</sup> |
| 05–07 | Unemployment rates by age group, education and province | BPS Sakernas<sup>[[227]](#ref-227)</sup> |
| 08 | Employed by occupation (1-digit) × education, February 2026 | BPS Sakernas<sup>[[227]](#ref-227)</sup> |
| 11 | BNSP-certified workers by province, 2026 | Kemnaker Satudata<sup>[[218]](#ref-218)</sup> |
| 12 | Construction workforce and certificates by province, 2025 | Kementerian PU<sup>[[233]](#ref-233)</sup> |
| 13 | Migrant worker placements by destination, scheme and province, 2024 | Kemnaker Satudata / BP2MI<sup>[[218]](#ref-218)</sup> |
| placements_by_occupation_2024 | Migrant worker placements by occupation title, 2024 (Figure 1.22) | BP2MI<sup>[[221]](#ref-221)</sup> |
| [`international/taiwan_mol_indonesian_workers_2025.csv`](../data/international/taiwan_mol_indonesian_workers_2025.csv) | Indonesian migrant workers in Taiwan by sector, 2025 | Taiwan MOL<sup>[[347]](#ref-347)</sup> |
| [`international/hk_immd_fdh_by_nationality_2016_2025.csv`](../data/international/hk_immd_fdh_by_nationality_2016_2025.csv) | Foreign domestic helpers in Hong Kong by nationality, 2016–2025 | Hong Kong ImmD<sup>[[348]](#ref-348)</sup> |
| [`international/sg_mom_foreign_workforce_numbers.csv`](../data/international/sg_mom_foreign_workforce_numbers.csv) | Singapore foreign workforce numbers by pass type, Dec 2021–Jun 2026 | Singapore MOM<sup>[[349]](#ref-349)</sup> |

**Indonesia's youth unemployment, production workforce and migrant-worker flows confirm ample candidate supply** *(selected BPS, Kemnaker and BP2MI indicators)*

| Indicator | Value | Date |
| --- | --- | --- |
| Total unemployed | 7.38 million | Aug 2026<sup>[[224]](#ref-224)</sup> |
| Unemployed aged 15–29 (share of all unemployed) | 5.03 million (67%) | Aug 2025<sup>[[227]](#ref-227)</sup> |
| Youth NEET, aged 15–29 | about 15.8 million | Aug 2025<sup>[[227]](#ref-227)</sup> |
| Unemployment rate, SMK graduates | 8.6% | Aug 2025<sup>[[227]](#ref-227)</sup> |
| Workers in production, transport and labouring jobs (of whom SMA/SMK) | 43.2 million (18.3 million) | Feb 2026<sup>[[227]](#ref-227)</sup> |
| Average net monthly pay, employees / casual non-farm workers | Rp 3.29 million / Rp 1.92 million | Feb 2026<sup>[[226]](#ref-226)</sup> |
| BNSP-certified workers, Q1–Q3 | about 1.05 million | 2026<sup>[[218]](#ref-218)</sup> |
| Migrant worker placements (care-related) | 297,434 (about 60,000) | 2024<sup>[[221]](#ref-221)</sup> |

*Limits:* public BPS tables give occupation at the 1-digit level only and do not cross age × education × occupation; trade-level counts need Sakernas microdata (Appendix A.5).

### Appendix H: Full Risk Register (Workstream 1 and Workstream 2)

This appendix records the **eight secondary Workstream 2 risks** not shown in the main Risks section, followed by all **16 Workstream 1 demand-side and data-limitation risks** and WS1 methodological limitations.

#### H.1 Secondary Workstream 2 risks

| ID | Group | Risk | Evidence | Likelihood | Impact | Rating | Mitigation | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P7 | Policy and visa | Skills-assessment delays and fee changes | TRA processing delays and periodic fee increases<sup>[[95]](#ref-95)</sup> | Medium | Medium | Medium (4) | Build assessment lead time into cohort planning; review fees regularly | Talent Hub; RTO partner |
| P10 | Policy and visa | Sponsor compliance burden deters employers | 28-day labour market testing and ongoing sponsor obligations<sup>[[39]](#ref-39)<a id="cite-48"></a>[[48]](#ref-48)</sup> | Medium | Medium | Medium (4) | Provide employer compliance toolkit and LMT templates | Talent Hub operator; employers |
| M10 | Market and employer | Retention, regional housing and sponsor switching | 27% rural aged care turnover; regional rental shortages; expanded 482 mobility conditions<sup><a id="cite-264"></a>[[264]](#ref-264)<a id="cite-258"></a>[[258]](#ref-258)<a id="cite-254"></a>[[254]](#ref-254)<a id="cite-256"></a>[[256]](#ref-256)<a id="cite-330"></a>[[330]](#ref-330)</sup> | High | Medium | High (6) | Increase pastoral support, housing planning and retention support | Talent Hub operator; employers |
| M12 | Market and employer | Japan competes for the same workers | 26,433 Indonesian SSW caregivers (Jun 2026) and Fuji Academy operating in BSD City<sup>[[345]](#ref-345)[[236]](#ref-236)</sup> | High | Medium | High (6) | Compete on higher Australian Award pay (~A$71,800/yr) and 2-year PR pathway | Talent Hub operator |
| O7 | Operational | Timeline slippage | Comparable offshore pipelines (Programmed) took up to two years to first arrivals<sup>[[319]](#ref-319)</sup> | High | Medium | High (6) | Separate enrolment and arrival targets; begin Wave 1 outreach in Dec 2026 | Talent Hub operator |
| O9 | Operational | Assessor document rules unclear | Acceptance of Indonesian transcripts, payslips and placement records needs verification<sup>[[240]](#ref-240)[[154]](#ref-154)[[108]](#ref-108)</sup> | Medium | High | High (6) | Obtain written confirmation of acceptable evidence from TRA, CWA and ANMAC | Talent Hub; RTO partner |
| O10 | Operational | Care worker pre-departure screening | Police checks, NDIS Worker Screening and health checks add lead time<sup>[[144]](#ref-144)</sup> | Medium | Low | Low (2) | Start screening checks early in the training cycle | Talent Hub |
| E3 | Reputational and ethical | Fake recruiters using project name | Widespread overseas job scams (KP2MI removed 7,907 fake job ads in 2026; DMW shut 5 firms)<sup><a id="cite-314"></a>[[314]](#ref-314)<a id="cite-293"></a>[[293]](#ref-293)</sup> | High | Medium | High (6) | Use a single verified official recruitment channel and publish anti-scam warnings | Talent Hub operator |

#### H.2 Workstream 1 demand-side and data-limitation risks

| Group | Risk | Likelihood | Impact | Mitigation | Owner | Source |
|---|---|---|---|---|---|---|
| Market and employer | Demand eases as the labour market cools: unemployment rose to 4.9% in October 2026 and ABS vacancies are 31.2% below their May 2022 peak | Medium | Medium | Focus on occupations in persistent shortage (in every shortage list since 2022) rather than cyclical demand; re-check demand before each cohort with a quarterly tracker | Talent Hub operator (WS1 tracker) | §1.2 |
| Market and employer | Carer growth slows from more than 10% a year to about 2% a year to 2030 as governments moderate NDIS cost growth to 8% a year | High | Medium | Read the 61,100 new jobs as a conservative baseline; ageing and Support at Home still lift demand; keep nursing support and personal care workers (projected +13.8%) in the care stream | Talent Hub operator | §1.4.1 |
| Market and employer | Hospitality vacancies are falling (33,700, −10.6% on a year earlier) and industry growth (+3.5% to 2030) is below the all-industry rate | Medium | Medium | Limit hospitality to kitchen roles, whose ads are rising (chefs +11.6%, cooks +12.3%); target Queensland, WA and Victoria | Talent Hub operator | §1.4.4 |
| Market and employer | Manufacturing is flat (employment −1.6% over five years) and focus trades are projected to grow only about 3% to 2030 | Medium | Low–medium | Stay with the four shortage trades; avoid general factory work, which is not on the shortage list | Talent Hub operator | §1.4.3 |
| Market and employer | Construction demand in WA and the NT weakens as resource projects wind down (projected growth +6% and +5% to 2035) | Medium | Low–medium | Anchor construction placements in Victoria, NSW and Queensland, where growth and funded pipelines are strongest | Talent Hub operator | §1.4.2 |
| Market and employer | Online ads for licence-free trades are falling (carpenters −12.2%, painters −9.8% on October 2025) even though both are in shortage | Medium | Medium | Monitor quarterly; rely on shortage ratings and projected growth (carpenters +6.4% to 2030) as well as ads; confirm demand with employers before training | Talent Hub operator | §1.4.2 |
| Market and employer | High staff turnover undermines placements: construction loses about 8% of its workforce a year, and 87.9% of residential leavers move out of the industry | Medium | Medium | Build retention support (pre-departure preparation, in-country support) into the program design | Talent Hub operator; employers | §1.4.2 |
| Policy and visa | Skills assessment rules change: from 1 December 2026 carpenters from certain countries must use the full offshore route, and VETASSESS stopped assessing fitter-welders and pastrycooks in March 2026 | Medium | Medium | Confirm with TRA whether Indonesian carpenters are affected and which body now assesses fitter-welders and pastrycooks, before these occupations enter a cohort | WS1 / WS2 | §1.4.2, §1.7 |
| Policy and visa | Licensing for electricians and plumbers (provisional licence, supervised work and gap training) delays placement for the trades with the strongest growth | High | Medium | Excluded from 2027–28 (Rule U1); viable only as an onshore-supervised Phase 2+ model for employers willing to sponsor and supervise | Talent Hub operator; employers | §1.4.2 |
| Data limitations | Online job ads undercount demand: JSA counts ads on major job boards only, and many jobs are filled without being advertised (for example, aged care providers reported about 43,000 vacancies in 2023 against about 10,000 direct care ads) | High | Medium | Treat ads as a minimum and read them alongside shortage ratings, ABS vacancies and projections (the standard's definition of demand) | WS1 | §1.1, §1.4.1 |
| Data limitations | Census 2021 was taken during border closures, so Indonesian counts (about 2,800 in healthcare) are a floor, and the 2021 industry mix and capital city split may have shifted by 2026 | High | Low–medium | Report Indonesian figures as conservative; cross-check the healthcare workforce with a second method (597,000 against 639,000) | WS1 | §1.1, §1.4.1 |
| Data limitations | Shortage ratings and occupation projections are national only, and state projections assume the national occupation growth rate | High | Medium | Show state and regional demand through employment, ads, vacancies and projected industry growth; flag that ratings are national | WS1 | §1.1, §1.5 |
| Data limitations | Small cells (TAS, NT, ACT, indirect roles, Census cells under 10) are unreliable | High | Low | Flag small numbers in every table and avoid conclusions from them | WS1 | §1.1 |
| Data limitations | Two occupation-level job ad series use broad groups: capital city vs regional ads are only published at the 2-digit level, so carer figures include childcare workers and teachers' aides | Medium | Low–medium | Use 4-digit national figures for occupation-level conclusions | WS1 | §1.5 |
| Data limitations | Outsourcing hides indirect workers (for example, contract cleaners and caterers in hospitals are counted in other industries) | Medium | Low | State the caveat; read indirect healthcare roles as a lower bound | WS1 | §1.1 |
| Data limitations | Some figures still need confirming: manufacturing output (may be 2024 rather than 2025–26), the source of the Philippines' 29.6% share of manufacturing grants, and construction GDP (2023–24 rather than 2025–26) | Medium | Low | Confirm before the report is final; label the year where unconfirmed | WS1 | §1.4.2, §1.4.3 |

#### H.3 Additional scope and exchange-rate notes (Workstream 1)
*(Data-limitation caveats for online job ads, Census 2021, national shortage ratings, small cells, and indirect outsourcing are recorded in Table H.2 above.)*
- **Costs use slightly different exchange rates** (Rp 12,192 to Rp 12,212 per A$1, depending on the day each price was checked), and some fees are for 2027 intakes.
- **Agriculture and horticulture, and meat processing, were not analysed by WS1.** The reasons given for not prioritising them draw on projected employment and pathway evidence rather than a full WS1 sector analysis.
- **The cross-industry top 10 is still being ranked** (§1.6).
