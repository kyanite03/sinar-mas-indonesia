## Appendices

### Appendix A: Data and methodology

*Methods are below (A.1–A.7); the employer scoring method is in Appendix E.4.*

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

#### A.7 Workstream 1 sector analysis: definitions and metrics

The Australian demand analysis in Appendix I follows the Workstream 1 sector standards<sup><a id="cite-389"></a>[[389]](#ref-389)</sup>.

- **Universe:** blue-collar occupations, defined as ANZSCO 2022 major groups 3, 4, 7 and 8 at skill levels 3 to 5, with nurses excluded and chefs (skill level 2) kept as a named exception. (The occupation funnel in A.1 screens skill levels 2–5.) Industries follow ANZSIC 2006: construction (Division E), manufacturing (Division C), accommodation and food services (Division H), and healthcare and aged care (subdivisions 84 Hospitals, 85 Medical and Other Health Care Services and 86 Residential Care Services, plus group 879 Other Social Assistance Services; child care, group 871, is excluded).
- **Focus occupations in each sector:** the largest blue-collar occupations by employment and online job ads that are rated in national shortage on the 2026 Occupation Shortage List, with the shortage confidence (clear or on balance) reported for every occupation. In healthcare, 21 unit groups were identified by mapping OSCA 2024 roles to ANZSCO unit groups and classifying each as direct care or indirect support.
- **Demand:** the 2026 shortage rating, supported by online job ads (level and ads per 100 employed) and ABS industry vacancies.
- **Ranking rule:** Workstream 1's cross-industry demand model (top 25s in Tables I.19–I.20). Three screens (no-shortage/clear removal, blue-collar and priority-industry filter, pathway filter) leave 225 occupations in 86 unit groups; each group is then scored on eight demand measures normalised to 0–100 and weighted twice: a present-demand weighting (shortage label 20%, JSA projected growth to May 2030 20%, IVI ads per employed 15%, TNV per employed 15%, 12-month ad momentum 10%, 10-year ad percentile 7.5%, trend log-growth five years 7.5%, log-scaled vacancy volume 5%) and a projected five-year weighting (15/25/10/15/5/10/15/5). Manufacturing also applied a weighted scorecard (Table I.12). The model, its methodology notes and its data workbook are part of the Workstream 1 analysis pack<sup><a id="cite-396"></a>[[396]](#ref-396)</sup>.

X = employment in persons.

| Metric | Formula | Source and notes |
|---|---|---|
| Employment level | JSA trend value × 1,000 | JSA Labour Force Trending, Feb 2026 |
| Year-on-year change | (X this period ÷ X same period last year) − 1 | Same month only: Feb 2026 vs Feb 2025 for employment, Oct 2026 vs Oct 2025 for job ads |
| Historical annual growth (log-linear) | `=EXP(SLOPE(LN(values), years)) − 1`; with missing quarters, `=EXP(SLOPE(IF(values>0,LN(values)),IF(values>0,years))) − 1` (array formula) | JSA national occupation trend, quarterly; Feb 2016–Feb 2026 and Feb 2021–Feb 2026 |
| JSA projected growth, 5-year | (Projected X May 2030 ÷ X May 2025) − 1 | JSA 2025 Employment Projections; headline growth measure |
| JSA projected growth, per year | (1 + 5-year growth)^(1 ÷ 5) − 1 | For comparison with the log-linear rate |
| Projected new jobs | Base X × JSA 5-year growth | Base = sector workforce (Method B) rebased to May 2025, or all-industry X for occupation totals |
| Ads per 100 employed | IVI ads ÷ employed × 100 | IVI three-month average, Oct 2026 ÷ Feb 2026 employment, same occupation and state |
| Sector share of an occupation | Census workers in the sector's ANZSIC classes ÷ Census all-industry workers, same occupation and state | Census 2021, place of work; "nfd" codes excluded |
| Sector workforce 2026 (Method B, main) | Employment Feb 2026 × sector share, by state, summed | Assumes the 2021 industry mix still holds. Healthcare: 639,042 |
| Sector workforce 2026 (Method A, cross-check) | Census 2021 sector count × (sector industry employment Feb 2026 ÷ Feb 2021)^0.9 | Report a range if A and B differ. Healthcare: 597,082 (6.6% below Method B) |
| Indonesia-born share | Census Indonesia-born workers in the sector ÷ all Census workers in the sector | Census 2021, place of work |
| Indonesia-born workers 2026 | Sector workforce 2026 × Indonesia-born share | Assumes the 2021 share still holds; a floor |
| Share of GDP | Industry gross value added ÷ GDP, current prices | ABS National Accounts 2025–26 |

**Data cleaning**

- JSA tables published in thousands were converted to persons (× 1,000).
- "Not further defined" (nfd) occupation and industry codes were excluded from sector shares where they could include out-of-scope industries.
- JSA cells shown as "." (not published) were treated as missing. Log-linear growth skips missing quarters and flags them (in healthcare: kitchenhands, 7 quarters; housekeepers, 3 quarters).
- Small numbers are flagged: JSA cells under 1,000 are indicative and under 5,000 are to be used with caution; Census cells under 10 are unreliable because the ABS randomly adjusts small cells.
- Job ads use the JSA three-month moving average and are compared with the same month a year earlier only, because the series is not seasonally adjusted.
- Healthcare new jobs were rebased to May 2025: the February 2026 workforce was divided by the February 2026 to May 2025 national trend ratio, then multiplied by JSA's five-year growth. Total-row growth is calculated on the same May 2025 base.
- Census counts use place of work.
- Costs are in Australian dollars, with rupiah at the rate on the day each price was checked (Rp 12,192 to Rp 12,212 per A$1)<sup><a id="cite-388"></a>[[388]](#ref-388)</sup>.
- Growth rates whose start point falls in 2020–21 are flagged as COVID-affected and shown alongside the log-linear rate.

### Appendix B: Visa and skills assessment reference

#### B.1 Visa requirements reference

| Pathway | Salary floor | English | Age | Experience / qualification | Notes |
| --- | --- | --- | --- | --- | --- |
| 482 Core Skills<sup>[[39]](#ref-39)[[36]](#ref-36)</sup> | A$79,423 or market rate | IELTS 5.0 each band<sup><a id="cite-59"></a>[[59]](#ref-59)</sup> | No limit | 1 year in last 5 + qualification | Indonesians exempt from mandatory assessment<sup>[[60]](#ref-60)</sup> |
| 482/494 Labour agreement & DAMA<sup>[[32]](#ref-32)[[27]](#ref-27)</sup> | Up to 10% off (A$71,481); A$51,222 floor aged care (Award ~A$71,800) | About 5.0 overall; lower bands in some agreements | 482 none; 494 under 45 (up to 50–55 under DAMA/MILA) | Set by agreement | Unlocks non-CSOL roles; employer holds a 5-year agreement |
| 494 Regional (standard)<sup><a id="cite-37"></a>[[37]](#ref-37)<a id="cite-41"></a>[[41]](#ref-41)[[35]](#ref-35)</sup> | A$79,423 | 6.0 each band | Under 45 | 3 years + skills assessment | 191 PR after 3 years in a regional area |
| 407 Training<sup><a id="cite-45"></a>[[45]](#ref-45)<a id="cite-61"></a>[[61]](#ref-61)</sup> | Award or training wage | 4.5 average | 18+ | 12 months' study or experience | No PR; offshore lodgement and grant from 12 Nov 2026 |
| 462 Work & Holiday<sup>[[46]](#ref-46)</sup> | Fair Work award minimum | 4.5 average | 18–30 inclusive | Degree or 2 years university | 12 months, up to 3 years with specified work; 6-month employer cap. From 1 Dec 2026, Indonesian first-time applicants must enter an online ImmiAccount ballot before applying<sup><a id="cite-49"></a>[[49]](#ref-49)</sup> (A$25 fee); the Indonesian government support letter (SDUWHV) is no longer required<sup><a id="cite-24"></a>[[24]](#ref-24)</sup>; no direct PR path. |
| IA-CEPA<sup>[[146]](#ref-146)</sup> | Follows the underlying visa | — | 18+ (training & SDE pilots) | Intra-corporate, contractual or trainee | No separate blue-collar visa |

#### B.2 Skills assessment authorities and fees

| Occupation | Authority | Fee (A$) | Notes |
| --- | --- | --- | --- |
| Welder (First Class) (322313) | TRA | 795 (MSA); review 610<sup>[[99]](#ref-99)</sup> | Not needed for an Indonesian 482 applicant. Needed for the 494 and permanent visas. Document-only; typical processing 120 days (tracking at 120 days as of July 2026, subject to volume fluctuations)<sup>[[99]](#ref-99)[[98]](#ref-98)</sup> |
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

Care employers come from a separate search and were shortlisted on evidence of sponsorship and Southeast Asian recruitment. All 13 aged care employers are now scored on the calibrated Appendix E.4 formula (the 20–100 scale), with the agreement evidence verified against the official Home Affairs register.

| Employer | Final-nine occupations | Sponsorship evidence | Southeast Asian / Indonesian recruitment evidence | Score (tier) |
| --- | --- | --- | --- | --- |
| ARRCS (NT/SA) | Aged and Disabled Carers; Personal Care Workers | Aged care labour agreement 2026–31; NT DAMA<sup>[[3]](#ref-3)</sup> | 16 + ~22 Indonesian hires via Talent Connect<sup>[[331]](#ref-331)</sup> | 91 (Tier 1) |
| BaptistCare (NSW/ACT, WA) | Aged and Disabled Carers | Labour agreement<sup>[[4]](#ref-4)</sup> | Filipino and Indonesian staff named in its modern slavery statement; Indonesian employee story<sup>[[155]](#ref-155)[[281]](#ref-281)</sup> | 94 (Tier 1) |
| Opal HealthCare | Aged and Disabled Carers | 220 sponsorships in 2025 (mainly nurses); overseas nurse page<sup>[[318]](#ref-318)[[317]](#ref-317)<a id="cite-316"></a>[[316]](#ref-316)</sup> | 9 Indonesia-linked staff on LinkedIn | 92 (Tier 1) |
| Calvary | Aged and Disabled Carers | Labour agreement; international recruitment page<sup>[[15]](#ref-15)[[288]](#ref-288)</sup> | 14 Indonesia-linked staff on LinkedIn | 92 (Tier 1) |
| Lutheran Aged Care Albury | Aged and Disabled Carers | Overseas recruitment program<sup>[[311]](#ref-311)</sup> | 26 Filipino recruits via Groworx<sup>[[299]](#ref-299)</sup> | 82 (Tier 2) |
| Curtin Heritage Living (Perth) | Aged and Disabled Carers | Aged care labour agreement (onshore hires so far)<sup><a id="cite-9"></a>[[9]](#ref-9)<a id="cite-56"></a>[[56]](#ref-56)</sup> | Onshore hires so far | 71 (Tier 3) |
| IRT (Illawarra Retirement Trust) | Aged and Disabled Carers | Supports overseas-qualified nurses (7 in 2024–25)<sup><a id="cite-308"></a>[[308]](#ref-308)<a id="cite-307"></a>[[307]](#ref-307)</sup> | Not stated | 76 (Tier 2) |
| Estia Health | Aged and Disabled Carers | Overseas applications page; open roles<sup><a id="cite-297"></a>[[297]](#ref-297)<a id="cite-296"></a>[[296]](#ref-296)</sup> | 20 Indonesia-linked staff on LinkedIn | 94 (Tier 1) |
| Southern Cross Care (SA) | Aged and Disabled Carers | Sponsorship program<sup><a id="cite-325"></a>[[325]](#ref-325)</sup> | Filipino sponsorship case study<sup>[[325]](#ref-325)</sup> | 80 (Tier 2) |
| Bupa Aged Care | Aged and Disabled Carers | Sponsor<sup><a id="cite-286"></a>[[286]](#ref-286)<a id="cite-20"></a>[[20]](#ref-20)</sup> | Not stated | 90 (Tier 1) |
| Uniting NSW/ACT | Aged and Disabled Carers | Sponsor<sup>[[20]](#ref-20)</sup> | Not stated | 80 (Tier 2) |
| Catholic Healthcare | Aged and Disabled Carers | Sponsor<sup><a id="cite-290"></a>[[290]](#ref-290)[[20]](#ref-20)</sup> | Not stated | 81 (Tier 2) |
| Indochinese Aged Care | Aged and Disabled Carers | Sponsor; open roles<sup><a id="cite-305"></a>[[305]](#ref-305)</sup> | Southeast Asian community focus<sup>[[305]](#ref-305)</sup> | 66 (Tier 3) |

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

Marriott, IHG and Hilton (work rights required or no evidence);<sup><a id="cite-312"></a>[[312]](#ref-312)</sup> ALH, Solotel and Redcape;<sup><a id="cite-341"></a>[[341]](#ref-341)</sup> CPB, John Holland, Laing O'Rourke and Downer (no overseas trades recruitment); Chandler Macleod and CoreStaff (labour hire without sponsorship evidence);<sup><a id="cite-340"></a>[[340]](#ref-340)</sup> WorkPac (holds an active Industry – On-Hire labour agreement 2025–30 on the official register, but its candidate portal still requires existing work rights — monitor, do not screen out on sponsorship grounds);<sup><a id="cite-340"></a>[[340]](#ref-340)</sup> quick-service chains such as Hungry Jack's, Domino's and Nando's (mainly under-18 workforces; the academy takes 18+ only);<sup><a id="cite-14"></a>[[14]](#ref-14)<a id="cite-301"></a>[[301]](#ref-301)</sup> Busselton Civil & Plant Hire and Delaware North (evidence too weak);<sup><a id="cite-7"></a>[[7]](#ref-7)[[197]](#ref-197)</sup> Fulton Hogan and General Excavators (below the shortlist cut).<sup><a id="cite-13"></a>[[13]](#ref-13)[[271]](#ref-271)</sup>

*Scored, then dropped after alignment with the final nine*, because they recruit plant operators or electricians, which are outside the final nine:

| Employer | Sector | Occupations | Visa route evidence | Score | Tier |
| --- | --- | --- | --- | --- | --- |
| Corps Earthmoving | Civil (Pilbara) | Plant operator | Pilbara DAMA<sup><a id="cite-8"></a>[[8]](#ref-8)<a id="cite-195"></a>[[195]](#ref-195)</sup> | 71 | 2 |
| ACCIONA | Major contractor | Electrician, lineworker | Company labour agreement 2026–31; GTS agreement 2023–28<sup><a id="cite-1"></a>[[1]](#ref-1)<a id="cite-276"></a>[[276]](#ref-276)</sup> | 71 | 3 |
| Dolan Civil | Civil (NT) | Plant operator | Two NT DAMAs<sup><a id="cite-10"></a>[[10]](#ref-10)</sup> | 62 | 3 |
| Burgess Earthmoving | Civil (NSW) | Plant operator | Orana DAMA<sup><a id="cite-6"></a>[[6]](#ref-6)</sup> | 53 | 3 |

#### E.4 Scoring methodology

Screening came first: an employer passed only with at least one piece of evidence of a labour agreement, a DAMA agreement, sponsored job ads or overseas recruitment. Each employer that passed was rated from 1 (low) to 5 (high) on five criteria; the score is the weighted average of those ratings × 20, giving a 20–100 scale.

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
| P7 | Policy and visa | Skills-assessment delays and fee changes | TRA processing delays and periodic fee increases<sup><a id="cite-99"></a>[[99]](#ref-99)[[98]](#ref-98)</sup> | Medium | Medium | Medium (4) | Build assessment lead time into cohort planning; review fees regularly | Talent Hub; RTO partner |
| P10 | Policy and visa | Sponsor compliance burden deters employers | 28-day labour market testing and ongoing sponsor obligations<sup>[[39]](#ref-39)<a id="cite-48"></a>[[48]](#ref-48)</sup> | Medium | Medium | Medium (4) | Provide employer compliance toolkit and LMT templates | Talent Hub operator; employers |
| M10 | Market and employer | Retention, regional housing and sponsor switching | 27% rural aged care turnover; regional rental shortages; expanded 482 mobility conditions<sup><a id="cite-264"></a>[[264]](#ref-264)<a id="cite-258"></a>[[258]](#ref-258)<a id="cite-254"></a>[[254]](#ref-254)<a id="cite-256"></a>[[256]](#ref-256)<a id="cite-330"></a>[[330]](#ref-330)</sup> | High | Medium | High (6) | Increase pastoral support, housing planning and retention support | Talent Hub operator; employers |
| M12 | Market and employer | Japan competes for the same workers | 26,433 Indonesian SSW caregivers (Jun 2026) and Fuji Academy operating in BSD City<sup>[[345]](#ref-345)[[236]](#ref-236)</sup> | High | Medium | High (6) | Compete on higher Australian Award pay (~A$71,800/yr) and 2-year PR pathway | Talent Hub operator |
| O7 | Operational | Timeline slippage | Comparable offshore pipelines (Programmed) took up to two years to first arrivals<sup>[[319]](#ref-319)</sup> | High | Medium | High (6) | Separate enrolment and arrival targets; begin Wave 1 outreach in Dec 2026 | Talent Hub operator |
| O9 | Operational | Assessor document rules unclear | Acceptance of Indonesian transcripts, payslips and placement records needs verification<sup>[[240]](#ref-240)[[154]](#ref-154)[[108]](#ref-108)</sup> | Medium | High | High (6) | Obtain written confirmation of acceptable evidence from TRA, CWA and ANMAC | Talent Hub; RTO partner |
| O10 | Operational | Care worker pre-departure screening | Police checks, NDIS Worker Screening and health checks add lead time<sup>[[144]](#ref-144)</sup> | Medium | Low | Low (2) | Start screening checks early in the training cycle | Talent Hub |
| E3 | Reputational and ethical | Fake recruiters using project name | Widespread overseas job scams (KP2MI removed 7,907 fake job ads in 2026; DMW shut 5 firms)<sup><a id="cite-314"></a>[[314]](#ref-314)<a id="cite-293"></a>[[293]](#ref-293)</sup> | High | Medium | High (6) | Use a single verified official recruitment channel and publish anti-scam warnings | Talent Hub operator |

#### H.2 Workstream 1 demand-side and data-limitation risks

| Group | Risk | Likelihood | Impact | Mitigation | Owner | Evidence |
|---|---|---|---|---|---|---|
| Market and employer | Demand eases as the labour market cools: unemployment rose to 4.9% in October 2026 and ABS vacancies are 31.2% below their May 2022 peak | Medium | Medium | Focus on occupations in persistent shortage (in every shortage list since 2022) rather than cyclical demand; re-check demand before each cohort with a quarterly tracker | Talent Hub operator (WS1 tracker) | Table I.2 |
| Market and employer | Carer growth slows from more than 10% a year to about 2% a year to 2030 as governments moderate NDIS cost growth to 8% a year | High | Medium | Read the 61,100 new jobs as a conservative baseline; ageing and Support at Home still lift demand; keep nursing support and personal care workers (projected +13.8%) in the care stream | Talent Hub operator | Table I.4 |
| Market and employer | Hospitality vacancies are falling (33,700, −10.6% on a year earlier) and industry growth (+3.5% to 2030) is below the all-industry rate | Medium | Medium | Limit hospitality to kitchen roles, whose ads are rising (chefs +11.6%, cooks +12.3%); target Queensland, WA and Victoria | Talent Hub operator | Tables I.15–I.16 |
| Market and employer | Manufacturing is flat (employment −1.6% over five years) and focus trades are projected to grow only about 3% to 2030 | Medium | Low–medium | Stay with the four shortage trades; avoid general factory work, which is not on the shortage list | Talent Hub operator | Tables I.10–I.11 |
| Market and employer | Construction demand in WA and the NT weakens as resource projects wind down (projected growth +6% and +5% to 2035) | Medium | Low–medium | Anchor construction placements in Victoria, NSW and Queensland, where growth and funded pipelines are strongest | Talent Hub operator | Figure I.2; Table I.7 |
| Market and employer | Online ads for licence-free trades are falling (carpenters −12.2%, painters −9.8% on October 2025) even though both are in shortage | Medium | Medium | Monitor quarterly; rely on shortage ratings and projected growth (carpenters +6.4% to 2030) as well as ads; confirm demand with employers before training | Talent Hub operator | Table I.9 |
| Market and employer | High staff turnover undermines placements: construction loses about 8% of its workforce a year, and 87.9% of residential leavers move out of the industry | Medium | Medium | Build retention support (pre-departure preparation, in-country support) into the program design | Talent Hub operator; employers | Construction findings<sup><a id="cite-393"></a>[[393]](#ref-393)</sup> |
| Policy and visa | Skills assessment rules change: from 1 December 2026 carpenters from certain countries must use the full offshore route, and VETASSESS stopped assessing fitter-welders and pastrycooks in March 2026 | Medium | Medium | Confirm with TRA whether Indonesian carpenters are affected and which body now assesses fitter-welders and pastrycooks, before these occupations enter a cohort | WS1 / WS2 | Tables I.9 and I.13 |
| Policy and visa | Licensing for electricians and plumbers (provisional licence, supervised work and gap training) delays placement for trades with strong demand (electricians have the strongest projected construction growth, +12% to 2035) | High | Medium | Excluded from 2027–28 (Rule U1); viable only as an onshore-supervised Phase 2+ model for employers willing to sponsor and supervise | Talent Hub operator; employers | Table I.9 |
| Data limitations | Online job ads undercount demand: JSA counts ads on major job boards only, and many jobs are filled without being advertised (for example, aged care providers reported about 43,000 vacancies in 2023 against about 10,000 direct care ads) | High | Medium | Treat ads as a minimum and read them alongside shortage ratings, ABS vacancies and projections (the standard's definition of demand) | WS1 | Appendix A.7; Table I.4 |
| Data limitations | Census 2021 was taken during border closures, so Indonesian counts (about 2,800 in healthcare) are a floor, and the 2021 industry mix and capital city split may have shifted by 2026 | High | Low–medium | Report Indonesian figures as conservative; cross-check the healthcare workforce with a second method (597,000 against 639,000) | WS1 | Appendix A.7; Table I.5 |
| Data limitations | Shortage ratings and occupation projections are national only, and state projections assume the national occupation growth rate | High | Medium | Show state and regional demand through employment, ads, vacancies and projected industry growth; flag that ratings are national | WS1 | Appendix A.7 |
| Data limitations | Small cells (TAS, NT, ACT, indirect roles, Census cells under 10) are unreliable | High | Low | Flag small numbers in every table and avoid conclusions from them | WS1 | Appendix A.7 |
| Data limitations | Two occupation-level job ad series use broad groups: capital city vs regional ads are only published at the 2-digit level, so carer figures include childcare workers and teachers' aides | Medium | Low–medium | Use 4-digit national figures for occupation-level conclusions | WS1 | Appendix A.7 |
| Data limitations | Outsourcing hides indirect workers (for example, contract cleaners and caterers in hospitals are counted in other industries) | Medium | Low | State the caveat; read indirect healthcare roles as a lower bound | WS1 | Table I.4 |
| Data limitations | Some figures still need confirming: manufacturing output (may be 2024 rather than 2025–26), the source of the Philippines' 29.6% share of manufacturing grants, and construction GDP (2023–24 rather than 2025–26) | Medium | Low | Confirm before the report is final; label the year where unconfirmed | WS1 | Tables I.11 and I.14 |

#### H.3 Additional scope and exchange-rate notes (Workstream 1)
*(Data-limitation caveats for online job ads, Census 2021, national shortage ratings, small cells, and indirect outsourcing are recorded in Table H.2 above.)*
- **Costs use slightly different exchange rates** (Rp 12,192 to Rp 12,212 per A$1, depending on the day each price was checked), and some fees are for 2027 intakes.
- **Agriculture and horticulture, and meat processing, were not analysed by WS1.** The reasons given for not prioritising them draw on projected employment and pathway evidence rather than a full WS1 sector analysis.
- **Sector workforce figures are estimates.** They scale all-industry employment by the 2021 Census sector share; for healthcare a second method gives 597,000 against 639,000, so the figure is best read as a range (Appendix A.7).
- **The Workstream 1 cross-industry top 10 of in-demand blue-collar occupations** is ranked twice — present demand and projected five-year demand — by the eight-measure demand model in Appendix A.7; the top 25s are in Tables I.19–I.20.

### Appendix I: Australian labour market figures

Workstream 1's supporting tables for the Australian demand side, by industry. Definitions and formulas are in Appendix A.7; demand-side risks and data limitations are in Appendix H.2–H.3. Figures I.1–I.3 are still to be supplied.

#### I.1 Market overview

**Table I.1. Priority industry scorecard**

| Priority industry | Employment, Feb 2026 | Projected employment growth | Recommended entry occupations | Main entry states | Verdict |
|---|---|---|---|---|---|
| Healthcare and aged care | c. 2.2 million in the industry; c. 639,000 blue-collar | +9.9% (c. 61,100 new blue-collar jobs) to 2030 | Aged and disabled carers; nursing support and personal care workers | NSW, VIC, QLD; WA for Indonesian presence | Strong: lead industry |
| Construction | 1.37 million | +6.9% to 2030; +11.9% to 2035 | Carpenters and joiners; painting trades workers (phase 2: electricians, plumbers) | VIC, NSW, QLD | Strong, phased |
| Manufacturing | 868,056 | +4.9% to 2030; +11.7% to 2035 | Metal fitters and machinists; structural steel and welding; bakers and pastrycooks | QLD, WA (metal); NSW, VIC (food) | Go, focused scope |
| Hospitality | 967,200 | +3.5% to 2030; +10% to 2035 | Cooks; pastrycooks; chefs (exception) | QLD, WA, VIC | Moderate |

*Source: JSA, Labour Force Trending, February 2026; JSA, Employment Projections, May 2025 to May 2035; authors' analysis<sup>[[351]](#ref-351)[[72]](#ref-72)<a id="cite-395"></a>[[395]](#ref-395)</sup>. Healthcare employment covers ANZSIC 84, 85, 86 and 879, excluding child care.*

**Table I.2. Key labour market indicators**

| Indicator | Value | Period |
|---|---|---|
| Unemployment rate (seasonally adjusted) | 4.9%, highest since October 2021 | October 2026 |
| Change in employment | −43,500 persons | October 2026 |
| Participation rate | 66.6% (−0.2 points) | October 2026 |
| ABS job vacancies, all industries | 325,000, 31.2% below May 2022 peak | August 2026 |
| Online job advertisements, all occupations | 220,012 (−0.6% on Oct 2025) | October 2026 |
| Occupations in national shortage | 279 (about 27% of those assessed) | 2026 OSL |
| Vacancy fill rate, shortage vs other occupations | 57% vs 78% | 2026 |
| Old-age dependency ratio | 26.6 rising to about 38 by 2062–63 | 2023 IGR |
| Primary 482 visa grants to Indonesian citizens | 685 (2023–24) to 1,311 (2025–26) | Financial years |
| Indonesia-born population | 92,720 (2021) to 128,140 (2025) | 30 June |

*Source: ABS, Labour Force, Australia, October 2026; ABS, Job Vacancies, Australia, August 2026; JSA, Internet Vacancy Index, October 2026; JSA, 2026 Occupation Shortage List and Shortage Drivers Report; 2023 Intergenerational Report; Department of Home Affairs, BP0014; ABS, Australia's Population by Country of Birth<sup>[[353]](#ref-353)[[354]](#ref-354)[[73]](#ref-73)[[79]](#ref-79)[[350]](#ref-350)<a id="cite-363"></a>[[363]](#ref-363)[[23]](#ref-23)<a id="cite-359"></a>[[359]](#ref-359)</sup>.*

**Table I.3. Online job advertisements for focus occupations against the market, October 2026**

| Industry | Occupation (ANZSCO) | Ads, Oct 2026 | Change on Oct 2025 |
|---|---|---|---|
| Hospitality | Cooks (3514) | 1,302 | +12.3% |
| Hospitality | Chefs (3513) | 3,659 | +11.6% |
| Manufacturing | Structural Steel and Welding (3223) | 1,669 | +13.4% |
| Manufacturing / Hospitality | Bakers and Pastrycooks (3511) | 449 | +7.7% |
| Manufacturing | Metal Fitters and Machinists (3232) | 3,007 | +1.6% |
| Healthcare | Aged and Disabled Carers (4231) | 3,649 | −2.7% |
| Healthcare | Nursing Support and Personal Care Workers (4233) | 1,482 | −7.2% |
| All occupations | All occupations | 220,012 | −0.6% |

*Source: JSA, Internet Vacancy Index, ANZSCO4, October 2026 (three-month moving average, all industries)<sup>[[73]](#ref-73)</sup>.*

#### I.2 Healthcare and aged care

> **Figure I.1 (to be supplied): Blue-collar healthcare workforce by occupation, 2026.** Source: JSA, Labour Force Trending, February 2026; ABS, Census 2021; authors' estimate (Method B). The underlying figures are in Tables I.4 and I.5.

**Table I.4. Blue-collar healthcare occupations: demand and outlook**

| Occupation (ANZSCO) | Type | Online ads, Oct 2026 | Shortage rating (2026 OSL) | JSA growth to May 2030 | Average annual growth, last 10 years | New healthcare jobs, May 2025 to May 2030 |
|---|---|---|---|---|---|---|
| Aged and Disabled Carers (4231) | Direct | 3,649 | Shortage, on balance (3 of 4 roles) | +10.7% | +10.3% | 33,200 |
| Nursing Support and Personal Care Workers (4233) | Direct | 1,482 | No shortage | +13.8% | +1.7% | 13,600 |
| Welfare Support Workers (4117) | Direct | 1,306 | No shortage | +6.0% | +6.5% | 2,800 |
| Dental Assistants (4232) | Direct | 757 | No shortage | +14.5% | +2.4% | 4,200 |
| Medical Technicians (3112) | Direct | 470 | No shortage / regional | +8.0% | +3.7% | 2,100 |
| Ambulance Officers and Paramedics (4111) | Direct | 65 | Shortage (patient transport officers only, on balance) | +11.1% | +5.2% | 2,400 |
| Other direct roles (5 unit groups) | Direct | 2,287 | Mixed | – | – | 1,400 |
| Indirect support roles (10 unit groups) | Indirect | 10,681 | Mostly not rated | +2.1% | – | 1,300 |
| **Total, 21 unit groups** | | **20,697** | | **+9.9%** | – | **61,100** |

*Source: JSA, Internet Vacancy Index, October 2026; JSA, 2026 Occupation Shortage List; JSA, Employment Projections, May 2025 to May 2030; JSA, Labour Force Trending, national occupation trend, February 2016 to 2026; ABS, Census 2021; authors' analysis<sup>[[73]](#ref-73)[[79]](#ref-79)[[72]](#ref-72)[[351]](#ref-351)<a id="cite-358"></a>[[358]](#ref-358)<a id="cite-390"></a>[[390]](#ref-390)</sup>. The healthcare workforce is estimated as February 2026 employment multiplied by the 2021 Census healthcare share (Method B); new jobs apply JSA growth to the May 2025 healthcare workforce. A cross-check (Method A: the 2021 Census healthcare count grown by each healthcare industry's employment growth since 2021) gives a workforce of 597,000. Online ads cover all industries; for indirect roles most ads are outside healthcare. Rows may not add to the total because of rounding.*

**Table I.5. Blue-collar healthcare workforce by state, 2026**

| State | Healthcare blue-collar workforce | Online ads, Oct 2026 (21 groups, all industries) | New jobs to May 2030 | Indonesia-born share (2021) | Est. Indonesia-born workers |
|---|---|---|---|---|---|
| NSW | 187,900 | 5,771 | 17,900 | 0.48% | 890 |
| VIC | 152,400 | 4,498 | 14,700 | 0.38% | 580 |
| QLD | 146,200 | 5,179 | 14,200 | 0.32% | 470 |
| SA | 53,500 | 1,582 | 5,000 | 0.20% | 110 |
| WA | 66,400 | 2,655 | 6,300 | 0.95% | 630 |
| TAS | 18,800 | 359 | 1,800 | 0.12% | 20 |
| NT | 6,000 | 293 | 500 | 1.12% | 70 |
| ACT | 7,800 | 360 | 800 | 0.35% | 30 |
| **Australia** | **639,000** | **20,697** | **61,100** | **0.44%** | **2,790** |

*Source: JSA, Labour Force Trending, state occupation trend, February 2026; ABS, Census 2021 (place of work); JSA, Internet Vacancy Index, October 2026; JSA, Employment Projections<sup>[[351]](#ref-351)[[358]](#ref-358)[[73]](#ref-73)[[72]](#ref-72)</sup>. Indonesia-born estimates are a floor; small state cells are indicative only. Rows may not add to the total because of rounding.*

#### I.3 Construction

> **Figure I.2 (to be supplied): Projected construction employment growth by state and territory, May 2025 to May 2035.** Source: JSA, 2025 Employment Projections (Victoria University), Table 2. Victoria (+15%), New South Wales (+13%) and Queensland (+11%) lead; Western Australia (+6%) and the Northern Territory (+5%) trail.

**Table I.6. Construction employment projections, Australia**

| Measure | May 2025 (baseline) | May 2030 (projected) | May 2035 (projected) |
|---|---|---|---|
| Employment ('000) | 1,348.0 | 1,441.5 | 1,508.9 |
| Share of total employment | 9.2% | 9.2% | 9.1% |
| Change from baseline ('000) | – | +93.5 (+6.9%) | +160.9 (+11.9%) |

*Source: JSA, 2025 Employment Projections (Victoria University), Table 1<sup>[[72]](#ref-72)</sup>.*

**Table I.7. Main construction growth driver by state and territory**

| State / territory | Main growth driver |
|---|---|
| Victoria | Suburban Rail Loop (A\$3.8 billion federal funding) and a target of 800,000 homes by 2034 |
| New South Wales | A\$12.9 billion Sydney Metro West and a target of 377,000 homes by 2029 |
| ACT | A\$577 million Canberra Light Rail Stage 2A, with services from 2028 |
| Queensland | A\$7.1 billion Brisbane 2032 Olympic venues; about 8,000 workers at the 2030–31 peak |
| South Australia | AUKUS submarine construction yard at Osborne; up to 4,000 workers at peak |
| Tasmania | Macquarie Point stadium; more than 1,500 construction jobs |
| Western Australia | Homes under construction up 18%, but mining-related construction easing |
| Northern Territory | Barossa gas project completed; construction work done down 25.7% year on year |

*Source: state budgets and infrastructure agencies<sup><a id="cite-379"></a>[[379]](#ref-379)</sup>.*

**Table I.8. Shortage drivers for the top construction trades, 2026**

| Occupation | Training gap | Retention gap | Experience gap | Main driver |
|---|---|---|---|---|
| Carpenters and joiners | 74% | 17% | 9% | Training gap |
| Electricians | 29% | 8% | 64% | Experience gap |
| Plumbers | 79% | 6% | 15% | Training gap |
| Painting trades workers | – | – | – | Retention gap (2025) |

*Source: JSA, 2026 Occupation Shortage Drivers Report, Tables 3 to 5; JSA, Construction profile (October 2026) for painting trades workers, whose main driver is from JSA's 2025 assessment (the 2026 list records an education and training gap)<sup>[[350]](#ref-350)<a id="cite-352"></a>[[352]](#ref-352)</sup>. Shares may not add to 100% because of rounding.*

**Table I.9. Qualification and recognition pathways for the top four construction trades**

| Occupation | 10-year growth | Qualification | Licence required | Full-fee cost (VIC) | Duration | Recognition outcome (OSAP) | Experience required | Status on arrival |
|---|---|---|---|---|---|---|---|---|
| Carpenters and joiners | +11% | Cert III in Carpentry | No | A\$14k to A\$23k | 3 to 4 yrs | Australian Cert III awarded | 3 yrs (5 without formal training) | Qualified tradesperson |
| Electricians | +12% | Cert III in Electrotechnology | Yes | A\$19k to A\$34k | 3.5 to 4 yrs | Offshore Technical Skills Record | 4 yrs (6 without formal training) | Provisional licence; supervised work and gap training |
| Plumbers | +10% | Cert III in Plumbing | Yes | A\$19k to A\$36k | 4 yrs | Offshore Technical Skills Record | 4 yrs (6 without formal training) | Provisional licence; supervised work and gap training |
| Painting trades workers | +8% | Cert III in Painting and Decorating | No | A\$20k to A\$23k | 3 yrs | Australian Cert III awarded | 3 yrs (5 without formal training) | Qualified tradesperson |

*Source: JSA, 2025 Employment Projections, Table 6; TAFE and RTO course listings, 2026; Trades Recognition Australia, OSAP Guidelines, May 2026<sup>[[72]](#ref-72)[[382]](#ref-382)[[107]](#ref-107)</sup>. Licensing requirements vary by state. Electricians and plumbers are excluded from the 2027–28 pilot under Rule U1 (Appendix A.1). From 1 December 2026, carpenters and joiners from certain countries must use the full offshore assessment route; whether this applies to Indonesian applicants is still to be confirmed with TRA<sup><a id="cite-362"></a>[[362]](#ref-362)</sup>.*

#### I.4 Manufacturing

**Table I.10. Manufacturing focus trades: demand and outlook**

| Measure | Metal Fitters and Machinists (3232) | Structural Steel and Welding (3223) | Bakers and Pastrycooks (3511) | Cabinetmakers (3941) |
|---|---|---|---|---|
| Shortage rating and main cause | Shortage (clear); experience gap | Shortage (clear); training gap | Shortage (clear); training gap | Shortage (on balance); training gap |
| Employed, Feb 2026 (5-year change) | 119,911 (+6.1%) | 79,112 (+4.3%) | 34,238 (+8.4%) | 30,485 (+12.8%) |
| Projected change to May 2030 | +3,643 (+3.0%) | +2,265 (+2.9%) | +1,013 (+3.0%) | +854 (+2.6%) |
| Online ads, Oct 2026 (change on Oct 2025) | 3,007 (+1.6%) | 1,669 (+13.4%) | 449 (+7.7%) | 297 (−10.6%) |
| Ads per 100 employed | 2.5 | 2.1 | 1.3 | 1.0 |
| Indonesian sponsored visas, 2024–25 | 47 | Not in top 10 | 33 | Not in top 10 |
| Fit for Indonesian workers | Strong | Strong | Good | Moderate |

*Source: JSA, 2026 OSL and Shortage Drivers Report; JSA, national occupation trend, February 2026; JSA, Employment Projections, Table 6; JSA, Internet Vacancy Index, October 2026; Department of Home Affairs, Indonesia country profile<sup>[[79]](#ref-79)[[350]](#ref-350)[[351]](#ref-351)[[72]](#ref-72)[[73]](#ref-73)[[31]](#ref-31)</sup>. Employment covers all industries.*

**Table I.11. Manufacturing employment, outlook and focus-trade advertisements by state**

| State | Manufacturing employed, Feb 2026 (5-year change) | Projected growth, May 2025 to May 2035 | Focus-trade ads, Oct 2026 | Per 1,000 of all job ads | 482 visa holders in manufacturing, Sep 2026 |
|---|---|---|---|---|---|
| NSW | 273,300 (+7.5%) | +12.5% | 1,126 | 17 | 4,193 |
| VIC | 266,800 (−2.0%) | +12.4% | 774 | 16 | 3,170 |
| QLD | 172,600 (−2.2%) | +10.7% | 1,529 | 29 | 3,464 |
| SA | 68,000 (−1.6%) | +9.4% | 373 | 25 | 659 |
| WA | 88,500 (+9.2%) | +11.5% | 1,442 | 49 | 2,401 |
| TAS | 19,100 (−0.1%) | +9.0% | 76 | 22 | 152 |
| NT | 3,300 (−4.2%) | +2.6% | 73 | 26 | 170 |
| ACT | 4,400 (+4.7%) | +10.7% | 27 | 6 | 24 |
| **Australia** | **868,056 (−1.6%)** | **+11.7%** | **5,420** | **25** | **14,233** |

*Source: JSA, Labour Force Trending, state industry trend, February 2026; JSA, Employment Projections, states and territories, Table 2; JSA, Internet Vacancy Index, October 2026; Department of Home Affairs, BP0014 visa holders, 30 September 2026<sup>[[351]](#ref-351)[[72]](#ref-72)[[73]](#ref-73)[[23]](#ref-23)</sup>. The state employment rows come from the state trend series and do not add to the national total (they sum to about 896,000). NT and ACT employment estimates are below 5,000 and should be used with caution.*

**Table I.12. Manufacturing occupation scorecard**

| Occupation | Shortage (25%) | Growth (20%) | Scale (15%) | Accessibility (20%) | Indonesian foothold (10%) | Developer-group fit (10%) | Weighted score (of 5) | Rank-sum position |
|---|---|---|---|---|---|---|---|---|
| Metal Fitters and Machinists (3232) | 5 | 4 | 5 | 4 | 4 | 3 | 4.30 | 1st |
| Structural Steel and Welding (3223) | 5 | 5 | 4 | 4 | 2 | 3 | 4.15 | 3rd |
| Bakers and Pastrycooks (3511) | 5 | 4 | 2 | 3 | 4 | 3 | 3.65 | 2nd |
| Cabinetmakers (3941) | 4 | 2 | 2 | 3 | 1 | 3 | 2.70 | 4th |

*Source: authors' assessment, 1 (weak) to 5 (strong), from the data in Tables I.10, I.11 and I.14<sup><a id="cite-392"></a>[[392]](#ref-392)</sup>. Developer-group fit is set at 3 for all four until confirmed. The rank sum combines ads per 100 employed, ad momentum, past growth, projected growth and new vacancies per employed (Appendix A.7).*

**Table I.13. Certification cost per Talent Hub-trained worker**

| Occupation | TRA skills assessment (Pathway 1) | Occupation-specific certificate | Cost per worker (A\$) | Cost per worker (Rp million) | Australian course, international fee (comparison) |
|---|---|---|---|---|---|
| Metal Fitters and Machinists | A\$3,120; A\$5,320 with practical | None required | 3,120 to 5,320 | 38.0 to 64.9 | A\$15,379 to A\$16,020 (3 yrs) |
| Structural Steel and Welding | A\$3,120; A\$5,320 with practical | Weld test to AS/NZS ISO 9606 (on quote) | 3,120 to 5,320 plus weld test | 38.0 to 64.9 plus weld test | A\$15,860 to A\$16,822 (3 yrs) |
| Bakers and Pastrycooks | A\$3,120; A\$5,320 with practical | Food safety certificate (A\$100 to A\$270) | 3,220 to 5,590 | 39.3 to 68.2 | A\$20,200 (1 yr) |
| Cabinetmakers | A\$3,120; A\$5,320 with practical | None required | 3,120 to 5,320 | 38.0 to 64.9 | A\$26,800 (2 yrs) |

*Source: Trades Recognition Australia, fee schedule; TAFE Queensland and Charles Darwin University course pages, checked 3 December 2026; Bank Indonesia transaction rate, 1 December 2026 (Rp 12,192 per A\$1)<sup>[[107]](#ref-107)<a id="cite-381"></a>[[381]](#ref-381)[[202]](#ref-202)[[388]](#ref-388)</sup>. Engineering trades are apprenticeship-only for international students, so the CDU domestic full fee is shown. Visa, travel and English test costs are excluded.*

**Table I.14. Primary 482 visas granted by occupation and citizenship, 2025–26**

| Occupation (all sponsor industries) | Total grants | Philippines | Indonesia | Vietnam | Main source |
|---|---|---|---|---|---|
| Metal Fitters and Machinists (3232) | 990 | 331 (33.4%) | 24 (2.4%) | 0 | Philippines; UK; Zimbabwe |
| Structural Steel and Welding (3223) | 1,650 | 1,054 (63.9%) | 12 (0.7%) | 18 (1.1%) | Philippines |
| Bakers and Pastrycooks (3511) | 654 | 37 (5.7%) | 18 (2.8%) | 103 (15.7%) | Nepal; Vietnam |
| Cabinetmakers (3941) | 132 | 29 (22.0%) | 1 (0.8%) | 2 (1.5%) | Philippines; Colombia |
| All manufacturing-sponsored grants | 5,491 | 29.6% | 75 (1.4%) | 2.5% | Philippines; China; India |

*Source: Department of Home Affairs, BP0014 Temporary Resident (skilled) visas granted, primary applicants, locked 30 September 2026<sup>[[23]](#ref-23)</sup>. Cells under 10 grants are indicative. The source of the Philippines' 29.6% share of manufacturing-sponsored grants is still to be confirmed (Appendix H.2).*

#### I.5 Hospitality

> **Figure I.3 (to be supplied): Hospitality vacancy intensity and vacancies by state, June quarter 2026.** Source: ABS, Labour Account modelled state and territory estimates by industry, June quarter 2026; authors' calculation. The underlying figures are in Table I.16.

**Table I.15. Kitchen occupations: employment, advertisements and shortage rating**

| Occupation (ANZSCO) | Employed, Feb 2026 | Annual change | Online ads, Oct 2026 | Change on Oct 2025 | Ads per 100 employed | Shortage rating | Skill level |
|---|---|---|---|---|---|---|---|
| Chefs (3513) | 133,400 | +4.8% | 3,659 | +11.6% | 2.7 | Shortage (on balance) | 2 |
| Cooks (3514) | 30,700 | −10.2% | 1,302 | +12.3% | 4.2 | Shortage (clear) | 3 |
| Bakers and Pastrycooks (3511) | 34,238 | – | 449 | +7.7% | 1.3 | Shortage (clear) | 3 |

*Source: JSA occupation profiles, February 2026; JSA, Internet Vacancy Index, October 2026; JSA, 2026 Occupation Shortage List<sup>[[74]](#ref-74)[[73]](#ref-73)[[79]](#ref-79)</sup>.*

**Table I.16. Hospitality jobs and vacancies by state, June quarter 2026**

| State | Filled jobs | Share of national jobs | Vacancies | Share of national vacancies | Projected growth to 2035 |
|---|---|---|---|---|---|
| NSW | 420,900 | 32.4% | 7,600 | 22.4% | +9% |
| VIC | 327,300 | 25.2% | 9,500 | 27.9% | +11% |
| QLD | 280,100 | 21.5% | 8,500 | 25.0% | +10% |
| SA | 81,700 | 6.3% | 1,400 | 4.1% | +8% |
| WA | 131,200 | 10.1% | 4,500 | 13.2% | +10% |
| TAS | 26,100 | 2.0% | 1,200 | 3.5% | +6% |
| NT | 11,700 | 0.9% | 500 | 1.5% | +8% |
| ACT | 21,500 | 1.7% | 800 | 2.4% | +10% |
| **Australia** | **1,300,500** | **100%** | **34,000** | **100%** | **+10%** |

*Source: ABS, Labour Account modelled state and territory estimates by industry, June quarter 2026; JSA, Employment Projections<sup><a id="cite-357"></a>[[357]](#ref-357)[[72]](#ref-72)</sup>. Filled jobs include second jobs, so the total exceeds the number of employed persons (967,200; Table I.1).*

**Table I.17. Kitchen occupations: online advertisements and share of employment by state**

| State | Chef ads | Cook ads | Baker and pastrycook ads | Share of chefs | Share of cooks | Share of bakers and pastrycooks |
|---|---|---|---|---|---|---|
| NSW | 1,072 | 416 | 129 | 30.1% | 31.2% | 28.0% |
| VIC | 897 | 294 | 119 | 27.1% | 24.2% | 26.7% |
| QLD | 841 | 285 | 112 | 20.9% | 21.1% | 22.8% |
| SA | 264 | 89 | 27 | 5.4% | 7.2% | 5.9% |
| WA | 422 | 172 | 42 | 11.3% | 10.6% | 12.1% |
| TAS | 53 | 13 | 10 | 2.1% | 2.4% | 2.5% |
| NT | 41 | 16 | 1 | 1.5% | 1.8% | 1.1% |
| ACT | 70 | 16 | 7 | 1.8% | 1.5% | 0.9% |
| **Australia** | **3,659** | **1,302** | **449** | **100%** | **100%** | **100%** |

*Source: JSA, Internet Vacancy Index, October 2026; JSA, State Occupation Trend, February 2026<sup>[[73]](#ref-73)[[351]](#ref-351)</sup>. TAS, NT and ACT counts are small and indicative. Rows may not add to the total because of rounding.*

**Table I.18. Kitchen qualification costs, international students, 2026**

| Occupation | Qualification | Duration | Cost (A\$) | Cost (Rp million) |
|---|---|---|---|---|
| Cooks | Certificate III in Commercial Cookery (SIT30821) | 1 year | 21,840 | 266.5 |
| Pastrycooks | Certificate III in Patisserie (SIT31021) | 1 year | 21,840 | 266.5 |
| Chefs | Certificate III and IV package (SIT30821 and SIT40521) | 1.5 years | 32,760 | 399.8 |
| Chefs | Diploma-level packages, including Diploma of Hospitality Management (SIT50422) | 2 to 2.5 years | 41,980 to 51,200 | 512.3 to 624.8 |
| Cooks (second price point) | Certificate III in Commercial Cookery, TAFE International WA | 2 semesters | 16,890 plus 3,500 to 5,100 materials | 206.1 plus 42.7 to 62.2 |

*Source: William Angliss Institute, International Course Fees 2026; TAFE International WA; exchange rate Rp 12,204 per A\$1 (RBA, 2 December 2026)<sup><a id="cite-380"></a>[[380]](#ref-380)[[381]](#ref-381)[[388]](#ref-388)</sup>. Living costs excluded. Additional costs include materials and uniform (about A\$1,350 a year), student health cover (about A\$779 a year) and Food Safety Supervisor certification (A\$85 to A\$200). TAFE International WA's price for 2027 intakes is A\$17,482 tuition plus A\$3,750 resources and materials<sup>[[211]](#ref-211)</sup>.*

**Table I.19. Present demand ranking: top 25 of 86 pathway-eligible blue-collar groups**

| Demand rank | Occupation (ANZSCO) | Broad category | Shortage rating | Ads per 100 employed | 12-month ad momentum | 10-year ad percentile | Score |
|---|---|---|---|---|---|---|---|
| 1 | Sheetmetal Worker (3222) | Engineering and automotive trades | S, clear | 24.7 | -2.8% | 56 | 66.3 |
| 2 | Chef (3513) | Food and hospitality trades | S, on-balance | 6.3 | +11.6% | 90 | 61.2 |
| 3 | Fitter (General) (3232) | Engineering and automotive trades | S, clear | 6.7 | +1.6% | 68 | 60.3 |
| 4 | Cook (3514) | Food and hospitality trades | S, clear | 9.9 | +12.3% | 38 | 59.7 |
| 5 | Electrician (General) (3411) | Construction and electrical trades | S, clear | 4.5 | +4.5% | 78 | 59.6 |
| 6 | Metal Fabricator (3223) | Engineering and automotive trades | S, clear | 4.9 | +13.4% | 72 | 59.6 |
| 7 | Driller (7122) | Machine operators and drivers | S, clear | 3.3 | +24.9% | 98 | 59.5 |
| 8 | Motor Mechanic (General) (3212) | Engineering and automotive trades | S, clear | 8.6 | -3.2% | 50 | 59.0 |
| 9 | Automotive Electrician (3211) | Engineering and automotive trades | S, clear | 10.5 | -10.2% | 60 | 58.6 |
| 10 | Baker (3511) | Food and hospitality trades | S, clear | 2.9 | +7.7% | 62 | 57.2 |
| 11 | Aged or Disabled Carer (4231) | Care and support | S, on-balance | 2.6 | -2.7% | 68 | 56.7 |
| 12 | Earthmoving Plant Operator (General) (7212) | Machine operators and drivers | S, on-balance | 6.7 | +6.0% | 87 | 54.9 |
| 13 | Aircraft Maintenance Engineer (Avionics) (3231) | Engineering and automotive trades | S, clear | 3.6 | +10.3% | 72 | 53.3 |
| 14 | Airconditioning and Mechanical Services Plumber (3341) | Construction trades | S, clear | 3.5 | -1.1% | 80 | 52.8 |
| 15 | Butcher or Smallgoods Maker (3512) | Food and hospitality trades | S, clear | 2.8 | -14.7% | 42 | 52.5 |
| 16 | Electrical Linesworker / Electrical Line Mechanic (3422) | Construction and electrical trades | S, clear | 3.6 | -0.6% | 81 | 50.8 |
| 17 | Motion Picture Projectionist (7119) | Machine operators and drivers | NS, on-balance | 20.8 | +6.7% | 79 | 50.6 |
| 18 | Airconditioning and Refrigeration Mechanic (3421) | Construction and electrical trades | S, clear | 5.4 | -6.9% | 77 | 50.5 |
| 19 | Scaffolder (8217) | Other labourers | S, clear | 3.1 | +13.5% | 85 | 50.4 |
| 20 | Signwriter (3996) | Other | S, clear | 1.3 | +20.3% | 50 | 50.1 |
| 21 | Vehicle Body Builder (3242) | Engineering and automotive trades | S, clear | 1.0 | +17.7% | 49 | 49.9 |
| 22 | Plasterer (Wall and Ceiling) (3332) | Construction trades | S, clear | 0.6 | +27.7% | 91 | 49.2 |
| 23 | Child Care Worker (4211) | Care and support | S, clear | 5.1 | -20.1% | 55 | 49.1 |
| 24 | Beauty Therapist (4511) | Care and support | S, clear | 2.3 | -3.6% | 59 | 49.0 |
| 25 | Personal Care Assistant (4233) | Care and support | NS, on-balance | 5.1 | -7.2% | 60 | 48.8 |

*Source: Workstream 1 demand model<sup>[[396]](#ref-396)</sup>; JSA, 2026 Occupation Shortage List<sup>[[79]](#ref-79)</sup>; JSA, Internet Vacancy Index, February 2026 quarter ÷ employed<sup>[[73]](#ref-73)[[351]](#ref-351)</sup>; JSA, Total New Vacancies<sup><a id="cite-397"></a>[[397]](#ref-397)</sup>. Scores are the weighted 0–100 totals behind the ranks.*

**Table I.20. Projected five-year demand ranking: top 25 of 86 pathway-eligible blue-collar groups**

| Demand rank | Occupation (ANZSCO) | Broad category | Shortage rating | Projected growth to May 2030 | Trend growth, 5 years | Score |
|---|---|---|---|---|---|---|
| 1 | Chef (3513) | Food and hospitality trades | S, on-balance | +5.8% | +24.1% | 64.4 |
| 2 | Aged or Disabled Carer (4231) | Care and support | S, on-balance | +10.7% | +55.1% | 64.3 |
| 3 | Electrician (General) (3411) | Construction and electrical trades | S, clear | +6.7% | +22.8% | 62.2 |
| 4 | Sheetmetal Worker (3222) | Engineering and automotive trades | S, clear | +5.3% | -27.4% | 60.5 |
| 5 | Driller (7122) | Machine operators and drivers | S, clear | +3.8% | +15.1% | 60.4 |
| 6 | Fitter (General) (3232) | Engineering and automotive trades | S, clear | +3.0% | +6.1% | 60.1 |
| 7 | Automotive Electrician (3211) | Engineering and automotive trades | S, clear | +3.3% | +20.8% | 59.2 |
| 8 | Metal Fabricator (3223) | Engineering and automotive trades | S, clear | +2.9% | +5.8% | 59.2 |
| 9 | Motor Mechanic (General) (3212) | Engineering and automotive trades | S, clear | +2.7% | +7.8% | 58.3 |
| 10 | Baker (3511) | Food and hospitality trades | S, clear | +3.0% | +11.4% | 57.8 |
| 11 | Personal Care Assistant (4233) | Care and support | NS, on-balance | +13.8% | +20.2% | 56.2 |
| 12 | Cook (3514) | Food and hospitality trades | S, clear | +6.0% | -27.5% | 55.9 |
| 13 | Earthmoving Plant Operator (General) (7212) | Machine operators and drivers | S, on-balance | +1.2% | +3.1% | 55.5 |
| 14 | Airconditioning and Mechanical Services Plumber (3341) | Construction trades | S, clear | +5.2% | +23.0% | 55.5 |
| 15 | Electrical Linesworker / Electrical Line Mechanic (3422) | Construction and electrical trades | S, clear | +0.8% | +34.3% | 53.1 |
| 16 | Butcher or Smallgoods Maker (3512) | Food and hospitality trades | S, clear | +4.5% | -3.2% | 53.0 |
| 17 | Child Care Worker (4211) | Care and support | S, clear | +1.0% | +36.0% | 51.6 |
| 18 | Aircraft Maintenance Engineer (Avionics) (3231) | Engineering and automotive trades | S, clear | +1.0% | -15.6% | 51.3 |
| 19 | Scaffolder (8217) | Other labourers | S, clear | +1.3% | +17.2% | 51.1 |
| 20 | Beauty Therapist (4511) | Care and support | S, clear | +4.2% | +20.3% | 51.1 |
| 21 | Diving Instructor (Open Water) (4523) | Care and support | NS, on-balance | +5.9% | +42.5% | 51.0 |
| 22 | Carpenter and Joiner (3312) | Construction trades | S, clear | +6.4% | +10.7% | 50.9 |
| 23 | Signwriter (3996) | Other | S, clear | +4.7% | +18.1% | 50.9 |
| 24 | Airconditioning and Refrigeration Mechanic (3421) | Construction and electrical trades | S, clear | +2.3% | +4.2% | 50.9 |
| 25 | Diver (3999) | Other | NS, on-balance | +6.7% | +12.0% | 50.7 |

*Source: as Table I.19, with the five-year weights in Appendix A.7; JSA, Employment Projections, May 2025 to May 2030<sup>[[72]](#ref-72)</sup>. Trend growth is the fitted employment trend, February 2022 to February 2026, compounded to five years.*

### Appendix J: Other materials considered

*Materials gathered and reviewed during the Workstream 1 and Workstream 2 analysis that are not otherwise cited in the report body. They are recorded here, against their numbered entries in the References, for completeness and to support later stages of the work.*

- [[25]](#ref-25) Department of Home Affairs. ["Company-specific labour agreements"](https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/labour-agreements/types-of-labour-agreements/company-specific-labour-agreements).
- [[30]](#ref-30) Department of Home Affairs. ["FOI DA25/03/00106: subclass 186 grants by stream"](https://www.homeaffairs.gov.au/foi/files/2025/da-250300106-document-released.PDF).
- [[44]](#ref-44) Department of Home Affairs. ["Temporary resident (skilled) report, 31 December 2025: summary of key statistics"](https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-summary-31-dec-2025.pdf).
- [[68]](#ref-68) Jobs and Skills Australia. ["2021 Skills Priority List findings: Machinery Operators and Drivers"](https://www.jobsandskills.gov.au/sites/default/files/2021-12/7%20Machinery%20Operators%20and%20Drivers.pdf).
- [[70]](#ref-70) Jobs and Skills Australia. ["2026 Occupation Shortage List, 6-digit ANZSCO and OSCA (xlsx)"](https://www.jobsandskills.gov.au/sites/default/files/2026-10/2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx). October 2026.
- [[75]](#ref-75) Jobs and Skills Australia. ["Occupation profile 4231 Aged and Disabled Carers"](https://jobsandskills.gov.au/data/occupation-and-industry-profiles/occupations/4231-aged-and-disabled-carers).
- [[76]](#ref-76) Jobs and Skills Australia. ["Occupation profile 7212 Earthmoving Plant Operators"](https://jobsandskills.gov.au/data/occupation-and-industry-profiles/occupations/7212-earthmoving-plant-operators).
- [[81]](#ref-81) Australian Bureau of Statistics. *Occupation Standard Classification for Australia (OSCA)*. [https://www.abs.gov.au/statistics/classifications/osca-occupation-standard-classification-australia](https://www.abs.gov.au/statistics/classifications/osca-occupation-standard-classification-australia)
- [[82]](#ref-82) Australian Bureau of Statistics. ["ANZSCO 2022 unit-group pages (codes, skill levels, indicative qualifications, licensing notes)"](https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022/browse-classification).
- [[86]](#ref-86) Department of Employment and Workplace Relations. ["Australian Apprenticeships Priority List factsheet"](https://www.dewr.gov.au/download/13750/australian-apprenticeships-priority-list-factsheet/41876/australian-apprenticeships-priority-list-factsheet/pdf). Updated 22 December 2025.
- [[89]](#ref-89) DEWR (Minister). ["More apprentices to build Australia's future"](https://ministers.dewr.gov.au/giles/more-apprentices-build-australias-future).
- [[102]](#ref-102) Trades Recognition Australia. ["Offshore Skills Assessment Program: eligibility"](https://www.tradesrecognitionaustralia.gov.au/node/126).
- [[164]](#ref-164) Regional Development Australia. ["RDA Pilbara Designated Area Migration Agreement case study"](https://www.rda.gov.au/case-study/rda-pilbara-designated-area-migration-agreement-dama).
- [[166]](#ref-166) ACT AVETARS. ["CPC30920 Certificate III in Scaffolding"](https://www.avetars.act.gov.au/qualifications/CPC30920-CQS).
- [[168]](#ref-168) Jobs and Skills WA. ["Scaffolder"](https://www.jobsandskills.wa.gov.au/jobswa/occupations/scaffolder).
- [[169]](#ref-169) NT Department of Trade, Business and Asian Relations. ["New designated area migration agreement signed (NT DAMA III)"](https://dtbar.nt.gov.au/news/2025/new-designated-area-migration-agreement-signed).
- [[172]](#ref-172) Queensland TMR. ["Traffic Controller Accreditation Scheme"](https://www.tmr.qld.gov.au/business-industry/Accreditations/Traffic-Controller-Accreditation-Scheme.aspx).
- [[174]](#ref-174) SafeWork NSW. ["High risk work licences"](https://www.safework.nsw.gov.au/licences-and-registrations/licences/high-risk-work-licences).
- [[175]](#ref-175) SafeWork NSW. ["Traffic control work training"](https://www.safework.nsw.gov.au/licences-and-registrations/licences/traffic-controller-training).
- [[182]](#ref-182) WorkSafe Queensland. ["General construction induction"](https://www.worksafe.qld.gov.au/safety-and-prevention/hazards/workplace-hazards/construction/general-construction-induction).
- [[186]](#ref-186) WorkSafe WA. ["High risk work licensing"](https://www.wa.gov.au/government/multi-step-guides/high-risk-work-licensing).
- [[189]](#ref-189) East Kimberley Chamber of Commerce and Industry. ["Kimberley DAMA Occupation List v6.1"](https://www.ekcci.com.au/wp-content/uploads/2025/10/Kimberley-DAMA-Occupation-List-public-version-v6.1.pdf). 24 October 2025.
- [[190]](#ref-190) Goulburn Valley DAMA. ["Approved Occupation List 2025"](https://www.gvdama.com.au/wp-content/uploads/2025/04/GV-DAMA-Approved-Occupation-List-2025.pdf).
- [[194]](#ref-194) RDA Pilbara. ["Employer eligibility (no FIFO/DIDO)"](https://rdapilbara.org.au/employer-eligibility); ["CEO update, April 2024"](https://www.rdapilbara.org.au/post/from-the-rda-pilbara-ceo-april-2024).
- [[196]](#ref-196) Shire of Dardanup. ["South West DAMA occupation list"](https://www.dardanup.wa.gov.au/Profiles/dardanup/Assets/ClientData/DAMA_Docs/DAMA_Occupation_List_details_2025.pdf).
- [[198]](#ref-198) Townsville Enterprise. ["Townsville North Queensland DAMA occupation list"](https://s3-ap-southeast-2.amazonaws.com/os-data-2/townsvilleenterprise-com-au/documents/townsville_north_queensland_occupation_list_june2025.pdf). June 2025.
- [[199]](#ref-199) Warrnambool City Council. ["Great South Coast DAMA approved occupations"](https://gscdama.warrnambool.vic.gov.au/approved-occupations); ["extension and annual cap"](https://gscdama.warrnambool.vic.gov.au/great-south-coast-dama-extended-year).
- [[213]](#ref-213) TAFE SA. ["Certificate III in Civil Construction Plant Operations"](https://www.tafesa.edu.au/xml/course/aw/aw_TP01289.aspx).
- [[225]](#ref-225) BPS. Indikator Pasar Tenaga Kerja Indonesia, Februari 2026. [https://www.bps.go.id/id/publication/2026/06/26/f00a5821056e518c20d1546e/indikator-pasar-tenaga-kerja-indonesia-februari-2026.html](https://www.bps.go.id/id/publication/2026/06/26/f00a5821056e518c20d1546e/indikator-pasar-tenaga-kerja-indonesia-februari-2026.html)
- [[242]](#ref-242) NCVER. ["Apprentice and trainee completion rates 2025"](https://ncver.edu.au/research-and-statistics/publications/all-publications/apprentice-and-trainee-completion-rates-2025).
- [[243]](#ref-243) NCVER. ["Apprentices and trainees 2025: December quarter"](https://ncver.edu.au/research-and-statistics/publications/all-publications/apprentices-and-trainees-2025-december-quarter).
- [[249]](#ref-249) HIA. ["Best grade for trades"](https://hia.com.au/our-industry/housing/in-focus/2026/02/best-grade-for-trades). February 2026.
- [[251]](#ref-251) Master Builders Australia. ["Construction apprenticeships sink to 5-year low"](https://masterbuilders.com.au/construction-apprenticeships-sink-to-5-year-low/).
- [[253]](#ref-253) Asia Pacific Group. ["South Australian DAMAs: occupation lists summary"](https://asiapacificgroup.com/?p=11188). November 2026.
- [[266]](#ref-266) Visa Lounge. ["Mining, DAMA and labour agreements: visa pathways for regional employers"](https://visalounge.com.au/mining-dama-labour-agreements-visa-pathways-for-regional-employers/).
- [[269]](#ref-269) Work Visa Lawyers. ["NT DAMA occupation list"](https://www.workvisalawyers.com.au/services/labour-agreements/designated-area-migration-agreement-dama/nt-dama/occupation-list/).
- [[294]](#ref-294) E&MJ. ["Simulator training helps miners improve efficiency amid persistent cost pressures"](https://www.e-mj.com/departments/operating-strategies/simulator-training-helps-miners-improve-efficiency-amid-persistent-cost-pressures/).
- [[295]](#ref-295) Employment Hero. ["The CORPS Group jobs (Karratha)"](https://employmenthero.com/jobs/organisations/the-corps-group/).
- [[302]](#ref-302) IBISWorld. ["Australia industry reports"](https://my.ibisworld.com/collections/geography/australia). Subscription database.
- [[304]](#ref-304) Immersive Technologies. ["Green operator training"](https://www.immersivetechnologies.com/solutions/Green-Operator-Training.htm).
- [[333]](#ref-333) The Weekly SOURCE. ["One year later: how are aged care industry labour agreements going?"](https://theweeklysource.com.au/government-policy/one-year-later-how-are-aged-care-industry-labour-agreements-going?amp=1).
- [[355]](#ref-355) Australian Bureau of Statistics. ["Australian System of National Accounts, 2025–26"](https://www.abs.gov.au/statistics/economy/national-accounts/australian-system-national-accounts/latest-release). Cat. 5204.0, Tables 1 and 5.
- [[356]](#ref-356) Australian Bureau of Statistics. ["Australian National Accounts: State Accounts, 2025–26"](https://www.abs.gov.au/statistics/economy/national-accounts/australian-national-accounts-state-accounts/latest-release).
- [[360]](#ref-360) Australian National University. *Indonesian diaspora factsheet*. 2024.
- [[361]](#ref-361) Austrade. *Education and training – Indonesia*.
- [[364]](#ref-364) Committee for Economic Development of Australia (CEDA). *Duty of care: meeting the aged care workforce challenge*. 2021.
- [[365]](#ref-365) Australian Institute of Health and Welfare. *2023 Aged Care Provider Workforce Survey*. 28 August 2024.
- [[366]](#ref-366) Australian Institute of Health and Welfare, GEN Aged Care Data. *Support at Home Program Data Report, November to December 2025*.
- [[367]](#ref-367) Ageing Australia. *Workforce Strategy*.
- [[368]](#ref-368) Australian National Audit Office. *Design and Early Implementation of Residential Aged Care Reforms*.
- [[369]](#ref-369) Department of Social Services. *National Cabinet commits to a sustainable NDIS*. 2023.
- [[370]](#ref-370) Australian Government. ["2026–27 Federal Budget"](https://budget.gov.au). 12 May 2026.
- [[371]](#ref-371) BuildSkills Australia. *Residential Construction Mobility Study* and housing workforce analysis.
- [[372]](#ref-372) Housing Industry Association. *All Hands on Deck* and analysis of the 2021 Census.
- [[373]](#ref-373) Master Builders Australia. *Future-proofing construction: a workforce blueprint*. 2023.
- [[374]](#ref-374) Manufacturing Industry Skills Alliance (MISA). *National Manufacturing Workforce Plan*. 2026.
- [[375]](#ref-375) Ai Group. Analysis of recent migrants in manufacturing. 2025.
- [[376]](#ref-376) Accommodation Australia. *Pre-Budget Submission 2026–27*. 2026.
- [[377]](#ref-377) Tourism Research Australia. *Tourism Forecasts for Australia 2025 to 2030*. December 2025.
- [[378]](#ref-378) Food Standards Australia New Zealand. *Food safety management tools*.
- [[383]](#ref-383) training.gov.au. ["MEM30219 Certificate III in Engineering – Mechanical Trade"](https://training.gov.au/Training/Details/MEM30219).
- [[384]](#ref-384) training.gov.au. ["FBP30521 Certificate III in Baking"](https://training.gov.au/Training/Details/FBP30521).
- [[385]](#ref-385) training.gov.au. ["MSF30322 Certificate III in Cabinet Making and Timber Technology"](https://training.gov.au/Training/Details/MSF30322).
- [[386]](#ref-386) training.gov.au. ["SIT31021 Certificate III in Patisserie"](https://training.gov.au/Training/Details/SIT31021).
- [[387]](#ref-387) training.gov.au. ["SIT40521 Certificate IV in Kitchen Management"](https://training.gov.au/Training/Details/SIT40521).
- [[391]](#ref-391) Authors' analysis (Workstream 1). *Findings: Australian healthcare* (healthcare costs and qualifications). December 2026.
- [[394]](#ref-394) Authors' analysis (Workstream 1). *Hospitality findings*. December 2026.
