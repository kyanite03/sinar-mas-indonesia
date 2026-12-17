"""Step 4 - employers: mapping (long-list, shortlist, screened-out), then absorption and partnership scoring.
Run: python3 code/data_pipeline/analysis/04_employers.py  ->  data/outputs/employers/*.csv

Part 1, mapping:
Employer evidence is hand-coded from web research (26 Nov 2026); sources in docs/SOURCES.md (employer mapping).
Scope rules: Hungry Jack's excluded (mainly under-18 workforce; academy is 18+ only).

Part 2, absorption and partnership scoring:
Score = Demand 25% + Sponsorship 25% + Cohort capacity 20% + Occupation alignment 20% + SE Asia readiness 10%.
Tiers are partly judgement (see TIER dict).

Data as at 26 Nov 2026.
"""
import csv, os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "data", "outputs", "employers")
os.makedirs(OUT, exist_ok=True)

LA = "Home Affairs 'List of current labour agreements' (current at 30 Sep 2026; checked 8 Dec 2026; data/australia/home-affairs/labour_agreements_current_2026-09-30.json). Earlier research used the oneuedu.com mirror"

H = [
 dict(company_name="Accor Australia & New Zealand Hospitality", sector="Hospitality - hotel group",
  occupation_types="Chef; Cook; Commis/Demi/CDP; Sous Chef",
  active_vacancies="Yes - continuous chef roles on careers.accor.com (Sofitel, Novotel, Pullman, MGallery; Sydney, Melbourne, Cairns, Noosa)",
  migration_pathway_evidence="Head Chef ad (Pullman Palm Cove Sea Temple, Mar 2025) states visa sponsorship available; some metro ads exclude sponsorship",
  international_recruitment_evidence="Global operator; Australia-NZ workforce ~18,000 'Heartists'; Accor also operates widely in Indonesia (not re-verified this pass)",
  labour_agreement_evidence="Two active DAMA labour agreements held by the ANZ operating entity (ABN 74002462017)",
  dama_evidence="FNQ DAMA 08 Jul 2024-07 Jul 2029 (227 occupations); South West DAMA 22 May 2024-21 May 2029 (127 occupations) - note South West DAMA is not renewed beyond Dec 2026 and moves to WA DAMA",
  location="National; DAMA-covered sites in Cairns/FNQ and WA South West", website="https://careers.accor.com/global/en/australia",
  employee_count="~18,000 (AU+NZ)", sites="Hundreds of hotels nationally", geographic_coverage="National",
  evidence_source="careers.accor.com/global/en/australia; visasponsor.jobs (Accor Head Chef, Palm Cove); oneuedu.com/.../accor-australia-and-new-zealand-hospitality-pty-limited-96 and -pty-ltd-97; " + LA,
  demand=5, migration=5, fit=5,
  assessment="Top hospitality target. Already holds DAMA agreements in two regions and advertises sponsored chef roles in FNQ. Indonesian footprint gives a natural home-country recruitment and training link. Engage Accor ANZ Talent/People team and FNQ cluster GMs."),
 dict(company_name="Voyages Tourism Australia (Ayers Rock Resort; now owned by Journey Beyond)", sector="Hospitality - remote resort",
  occupation_types="Chef; Cook (Chef - Cook Level); Commis; Demi; CDP; Executive Pastry Chef",
  active_vacancies="Yes - rolling 'Chef Opportunities (Relocate to Yulara, NT)' and 'Chef (Cook Level)' ads; Commis Chef at $31.84/hr",
  migration_pathway_evidence="NT DAMA III labour agreement; relocation assistance, staff accommodation and shift meals provided",
  international_recruitment_evidence="PALM scheme: 163 Fijian hospitality workers employed at Ayers Rock Resort (palmscheme.gov.au)",
  labour_agreement_evidence="Two NT DAMA agreements: Voyages Indigenous Tourism Australia (Nov 2024-Nov 2029) and Voyages Tourism Australia (Aug 2026-Aug 2031)",
  dama_evidence="NT DAMA III, 13 Nov 2024-12 Nov 2029 (333 occupations)",
  location="Yulara (Uluru), NT; also Mossman Gorge, QLD", website="https://www.voyages.com.au/careers/new-positions-available",
  employee_count="Not verified (5+ hotels, 15 dining outlets)", sites="Ayers Rock Resort (5+ hotels), Mossman Gorge Centre", geographic_coverage="NT, Far North QLD",
  evidence_source="voyages.com.au chef ads; palmscheme.gov.au/node/305; oneuedu.com/.../voyages-indigenous-tourism-australia-pty-ltd-5220; travelweekly.com.au (Journey Beyond acquisition, Mar 2026)",
  demand=4, migration=5, fit=5,
  assessment="Strongest proof of an offshore cohort model: already absorbs a 160+ worker Pacific cohort with on-site accommodation and an in-house training academy (NITA). NT DAMA concessions apply. Ownership changed to Journey Beyond in Mar 2026 - confirm the DAMA agreement and PALM deed carried over."),
 dict(company_name="Hungry Jack's Pty Ltd", sector="Quick service restaurant",
  occupation_types="Cook; Fast-food supervisor/restaurant manager (DAMA occupations)",
  active_vacancies="Yes - continuous store-level hiring across 480+ restaurants",
  migration_pathway_evidence="Multiple DAMA labour agreements (company has its own agreements, not franchisee-only)",
  international_recruitment_evidence="No public offshore recruitment campaign found; DAMA use implies sponsorship of overseas/onshore visa holders",
  labour_agreement_evidence="5 DAMA labour agreement records under ABN 25008747073",
  dama_evidence="FNQ DAMA 10 Aug 2023-09 Aug 2028 (226 occ); Pilbara DAMA; NT DAMA (333 occ); a further agreement ending 22 Jul 2030 (144 occ); 5th record not opened",
  location="National; DAMA sites FNQ, Pilbara, NT", website="https://www.hungryjacks.com.au",
  employee_count="19,000-30,000 (company figures vary by source)", sites="480+ restaurants", geographic_coverage="National",
  evidence_source="oneuedu.com/.../hungry-jacks-pty-ltd-2258 to -2262; app.hungryjacks.com.au/about-hj-s; itnews.com.au (30,000 staff, Jul 2025)",
  demand=5, migration=5, fit=3,
  assessment="Most extensive DAMA user among the QSR targets (5 agreements). Fit is moderate: roles are mostly lower-skill cook/supervisor, so it suits Cook graduates in regional stores more than chef pathways. Nando's and Domino's showed no comparable evidence."),
 dict(company_name="Minor Hotels Australasia (Oaks, Avani, NH)", sector="Hospitality - hotel group",
  occupation_types="Chef; Cook; hotel service roles",
  active_vacancies="Expansion: ~60 AU properties; 6+ openings in 2025; group targets ~40 new ANZ properties",
  migration_pathway_evidence="DAMA labour agreements in two regions; a second agreement was added in Mar 2026 (expanding use)",
  international_recruitment_evidence="Thai-owned group with large Asian portfolio; Asia-based talent pool (Indonesian properties not re-verified)",
  labour_agreement_evidence="Two active DAMA agreements (ABN 70113972366)",
  dama_evidence="NT DAMA III 08 May 2024-07 May 2029 (333 occ); Kimberley DAMA from 18 Mar 2026-17 Mar 2031 (192 occ)",
  location="National, QLD-heavy (29 of ~60 sites); Darwin; Cable Beach (Broome)", website="https://www.minorhotels.com",
  employee_count="Not verified", sites="~60 properties in Australia", geographic_coverage="National",
  evidence_source="oneuedu.com/.../oaks-hotels-and-resorts-limited-3515 and minor-hotels-australasia-limited-3208; scrapehero (60 AU locations, Jan 2025); hospitalitynet (850 properties by 2027)",
  demand=4, migration=5, fit=4,
  assessment="Adding DAMA regions (Kimberley 2026) while expanding the network. Asian parent makes an Indonesia-trained pipeline an easy sell. Approach Minor Hotels Australasia COO / People team."),
 dict(company_name="Australian Venue Co (Queensland Venue Co. Pty Ltd)", sector="Hospitality - pub/venue group",
  occupation_types="Chef; Cook; Venue managers",
  active_vacancies="Yes - 'International Chefs & Managers: Live & Work in Australia' program page marked 'Now Hiring'",
  migration_pathway_evidence="Employer-sponsored visa pathway page; offers support toward sponsored visa costs; 482/186 info page for visa holders",
  international_recruitment_evidence="Dedicated international chef/manager recruitment program (source countries not stated)",
  labour_agreement_evidence="DAMA labour agreement held by the QLD operating entity (ABN 57079861626)",
  dama_evidence="FNQ DAMA 12 Aug 2022-11 Aug 2027 (227 occ)",
  location="National: Sydney, Melbourne, Brisbane, Gold Coast, Cairns, Darwin, Perth + regional", website="https://www.ausvenueco.com.au/career-program/international-chefs-managers-live-work-in-australia/",
  employee_count="Not verified", sites="200+ venues", geographic_coverage="National",
  evidence_source="ausvenueco.com.au international program and /visa-holders; oneuedu.com/.../queensland-venue-co.-pty-ltd-3903",
  demand=4, migration=4, fit=4,
  assessment="Only pub group with a public international chef program plus a DAMA. FNQ agreement ends Aug 2027 - check renewal. Good fit for Chef/Cook graduates willing to go regional."),
 dict(company_name="Sodexo Australia (remote site catering)", sector="Food services - remote/FIFO catering",
  occupation_types="Chef; Cook",
  active_vacancies="Yes - FIFO/DIDO chef EOIs across QLD and WA remote sites",
  migration_pathway_evidence="EOIs offer 'local visa sponsorship' for existing 482 holders case by case; earlier offshore program offered 482 sponsorship with PR pathway",
  international_recruitment_evidence="Offshore 'Chefs wanted in Australia' campaign: paid flights, arrival program, 3 months capped shared accommodation, 482 visa (listing since expired)",
  labour_agreement_evidence="None found",
  dama_evidence="None found",
  location="Remote mine/resource sites QLD, WA, NT (FIFO from Brisbane, Darwin, Perth)", website="https://au.sodexo.com",
  employee_count="Not verified", sites="Multiple remote sites", geographic_coverage="QLD, WA, NT",
  evidence_source="jobs.smartrecruiters.com/Sodexo (744000057083426, 744000059522443); builtin.com Sodexo chef EOI; sodexojobs.co.uk 'Chefs wanted in Australia' (search snippet; page now shows 0 jobs)",
  demand=4, migration=4, fit=4,
  assessment="Has run a full offshore chef intake package before (flights, housing, 482-to-PR). Remote camp kitchens use structured menus, which suits academy graduates. Weak point: the offshore listing has lapsed, so confirm it is still active. FIFO roles cannot use DAMAs that bar FIFO."),
 dict(company_name="Merivale", sector="Hospitality - premium venue group",
  occupation_types="Chef; Head Chef; Sous Chef; CDP",
  active_vacancies="Yes - e.g. Head Chef, The Whale (Narooma, NSW South Coast), Jul 2026",
  migration_pathway_evidence="Ads tagged 482/186; 'visa sponsorship may be available'",
  international_recruitment_evidence="'Calling all chefs - opportunities in Australia' overseas campaign (2021) with relocation support and partner sponsorship",
  labour_agreement_evidence="None found",
  dama_evidence="None found",
  location="Sydney + new regional NSW venues", website="https://www.merivale.com",
  employee_count="Not verified", sites="90+ venues", geographic_coverage="NSW (mainly Sydney)",
  evidence_source="visasponsor.jobs (Merivale Head Chef The Whale, 25 Jul 2026); leisurejobs.com/job/2862488",
  demand=4, migration=3, fit=3,
  assessment="Proven 482/186 sponsor that has recruited chefs offshore, but it hires for premium kitchens and senior roles. Better as a later-stage destination for experienced graduates than as a first placement partner."),
]

C = [
 dict(company_name="Programmed Skilled Workforce (PERSOL group)", sector="Labour hire - trades/industrial",
  occupation_types="Welder; Boilermaker/Metal Fabricator; Plant Operator; trades",
  active_vacancies="Yes - surge demand for boilermakers/welders (Illawarra); mobile workforce of 15,000+ a week",
  migration_pathway_evidence="On-hire labour agreement (lets it sponsor and place overseas workers with host clients); visa pathways set up with migration lawyers",
  international_recruitment_evidence="Philippines welder pipeline: partners in PH, accredited weld testing, skills assessment, pastoral care; 2 welders arrived 1 Sep 2025, 8 more due early 2026",
  labour_agreement_evidence="Industry On-Hire labour agreement 20 Jun 2025-19 Jun 2030 (ABN 66005585811)",
  dama_evidence="None found (on-hire agreement used instead)",
  location="National, 50+ branches; Unanderra (Wollongong) workshop", website="https://skilled.programmed.com.au",
  employee_count="~20,500 (2025)", sites="50+ branches", geographic_coverage="National + NZ",
  evidence_source="programmed.com.au/meeting-wollongongs-workforce-needs; oneuedu.com/labour-agreements/programmed-skilled-workforce-pty-ltd-3837; ibisworld (20,476 employees)",
  demand=5, migration=5, fit=5,
  assessment="Best construction match: already runs the exact model the project proposes (offshore source partner, then weld testing, then visa, then placement) and holds an on-hire agreement. Limits: the on-hire agreement covers CSOL occupations only, with salary about CSIT x 120% (~$91.8k), and no ENS/PR stream. Pitch Indonesia as a second source country after the Philippines."),
 dict(company_name="Civmec Construction & Engineering", sector="Heavy engineering / construction",
  occupation_types="Welder (incl. Special Class); Metal Fabricator; Pipe Fitter; Steel Fixer; Mobile Plant Operator; Carpenter (apprentices)",
  active_vacancies="Yes - continuous welder/special-class welder/pipe fitter ads (Henderson WA, FIFO/DIDO projects)",
  migration_pathway_evidence="Ads state '482 visa sponsorship considered' and require a VETASSESS skills assessment for international/visa-sponsored candidates",
  international_recruitment_evidence="'International Job Seekers for Civil Trades in Australia - EOI' (steel fixers, mobile plant operators, mechanics); ads posted on PH JobStreet",
  labour_agreement_evidence="Company-specific labour agreement 16 Sep 2026-15 Sep 2031 and Pilbara DAMA 15 Sep 2026-14 Sep 2031 (Home Affairs list of current labour agreements (30 Sep 2026))",
  dama_evidence="Pilbara DAMA from Sep 2026 (Port Hedland sites); Henderson is Perth metro, outside it",
  location="Henderson WA (HQ), Newcastle NSW, Gladstone QLD, Port Hedland WA", website="https://careers.civmec.com.au",
  employee_count="~3,000 (Jun 2025)", sites="4 major facilities", geographic_coverage="WA, NSW, QLD",
  evidence_source="careers.civmec.com.au (Welder Special Class; International Job Seekers EOI); hirenata.com Civmec pipe fitter (482 considered); wiki (3,000 staff 2025); " + LA,
  demand=5, migration=5, fit=5,
  assessment="Openly invites overseas tradespeople, sponsors on 482, and since Sep 2026 holds a company-specific labour agreement and a Pilbara DAMA. Runs its own RTO, which helps with gap training. Welder/fabricator demand is continuous on defence and resources work. Strong first-wave partner for Indonesian welders."),
 dict(company_name="Corps Earthmoving (CORPS group)", sector="Civil / earthmoving",
  occupation_types="Earthmoving Plant Operator; Excavator, Loader, Grader, Dozer Operator; Truck Driver (MC)",
  active_vacancies="Yes - 14 open roles (Jul 2026), incl. residential Karratha All-Round Operators, Mobile Plant Operators, Final Trim Grader, MC Driver",
  migration_pathway_evidence="Pilbara DAMA labour agreement; residential roles match the Pilbara DAMA rule that workers must live locally (no FIFO)",
  international_recruitment_evidence="None found publicly",
  labour_agreement_evidence="DAMA labour agreement (ABN 90650586511)",
  dama_evidence="Pilbara DAMA 20 Oct 2023-19 Oct 2028 (147 occupations)",
  location="Karratha WA; Pilbara and Kimberley projects", website="https://employmenthero.com/jobs/organisations/the-corps-group/ (careers)",
  employee_count="Not verified", sites="Karratha base + project sites", geographic_coverage="Pilbara, Kimberley",
  evidence_source="employmenthero.com CORPS job listings (2026); oneuedu.com/.../corps-earthmoving-pty-ltd-1172",
  demand=4, migration=5, fit=4,
  assessment="Best plant-operator DAMA prospect found: actively hiring operators for residential roles, which is the only kind Pilbara DAMA allows. Graduates will need verified operator experience and an HR licence path."),
 dict(company_name="Dolan Civil Pty Ltd", sector="Civil / earthmoving",
  occupation_types="Earthmoving Plant Operator; Excavator Operator; civil trades",
  active_vacancies="No direct ads found this pass; NT civil operator demand strong (multiple peers advertising)",
  migration_pathway_evidence="Two NT DAMA agreements: original 2023 and a further agreement from Jan 2026, which points to repeat use",
  international_recruitment_evidence="None found publicly",
  labour_agreement_evidence="2 DAMA labour agreements (ABN 64605397304)",
  dama_evidence="NT DAMA 19 May 2023-18 May 2028; NT DAMA III 13 Jan 2026-12 Jan 2031 (333 occ)",
  location="Darwin NT (0836)", website="Not verified",
  employee_count="Not verified", sites="Darwin region", geographic_coverage="NT",
  evidence_source="oneuedu.com/.../dolan-civil-pty-ltd-1431 and -1432; careerone/seek NT operator listings",
  demand=3, migration=5, fit=4,
  assessment="Taking out a second agreement in 2026 strongly suggests it is actually nominating workers. The NT DAMA III operator route needs Cert III + 1 yr post-qualification experience, or 2 yrs overseas experience. Confirm current vacancies by direct call."),
 dict(company_name="BMD Group (BMD Urban / BMD Constructions)", sector="Civil / infrastructure contractor",
  occupation_types="Plant Operator; Carpenter; Steel Fixer; civil labour",
  active_vacancies="Yes - 'record pipeline'; regional EAs approved 2025-26 (QLD/NT, WA, AWU major projects)",
  migration_pathway_evidence="BMD Urban holds NT DAMA III agreement",
  international_recruitment_evidence="BMD International division exists; no offshore trades recruitment found",
  labour_agreement_evidence="DAMA labour agreement - BMD Urban (ABN 65158035539)",
  dama_evidence="NT DAMA III 16 May 2024-15 May 2029 (333 occ)",
  location="Brisbane HQ; QLD, NT, NSW, WA, VIC, ACT", website="https://www.bmd.com.au",
  employee_count="2,300+", sites="National projects", geographic_coverage="National",
  evidence_source="oneuedu.com/.../bmd-urban-702; bmdgroup.global/about; fairworkmate (BMD QLD & NT EA 2026)",
  demand=4, migration=4, fit=4,
  assessment="Mid-tier contractor with structured workforce programs and an NT DAMA. Good entry point for Indonesian carpenters and operators on NT projects."),
 dict(company_name="ACCIONA Construction Australia", sector="Major contractor - infrastructure/renewables",
  occupation_types="Electrician; Powerline worker; Excavator Operator; Plant Mechanic",
  active_vacancies="Yes - e.g. Excavator Operator (Mudgee), tunnel plant mechanic; renewables/transmission build-out",
  migration_pathway_evidence="Company-specific labour agreement (Apr 2026); accredited sponsor",
  international_recruitment_evidence="'Electricians and Transmission Power Lineworkers - Make the Move to Australia' campaign (UK) with visa sponsorship and relocation",
  labour_agreement_evidence="Company-specific LA 30 Apr 2026-29 Apr 2031 (1 occupation, not published); GTS - Established business agreement 31 May 2023-30 May 2028",
  dama_evidence="None found",
  location="Sydney, Brisbane, Melbourne + regional NSW projects", website="https://www.acciona.com.au",
  employee_count="3,000+ (ANZ)", sites="Project-based", geographic_coverage="National + NZ",
  evidence_source="oneuedu.com/.../acciona-construction-australia-pty-ltd-8039; visasponsor.jobs ACCIONA electricians campaign; indeed (ACCIONA excavator Mudgee); applywave (accredited sponsor)",
  demand=5, migration=4, fit=3,
  assessment="Only Tier-1 contractor with clear offshore trades recruitment plus a fresh labour agreement. It currently recruits from the UK, and electrician licensing makes Indonesian entry harder. Approach for electrical/lineworker cohorts once licensing pathways (e.g. OTSR) are mapped."),
 dict(company_name="Burgess Earthmoving Pty Ltd", sector="Civil / earthmoving",
  occupation_types="Earthmoving Plant Operator; Excavator/Loader Operator; Truck Driver",
  active_vacancies="No ads found this pass",
  migration_pathway_evidence="Orana DAMA labour agreement renewed/issued Aug 2025",
  international_recruitment_evidence="None found publicly",
  labour_agreement_evidence="DAMA labour agreement (ABN 82002974496)",
  dama_evidence="Orana DAMA 25 Aug 2025-24 Aug 2030 (130 occupations)",
  location="Wagga Wagga NSW (2650) - Riverina, within Orana DAMA coverage", website="Not verified",
  employee_count="Not verified", sites="Not verified", geographic_coverage="Riverina / Central West NSW",
  evidence_source="oneuedu.com/.../burgess-earthmoving-pty-ltd-835",
  demand=2, migration=5, fit=4,
  assessment="Holds a fresh 5-year DAMA, which shows clear intent to sponsor, but there is no current hiring evidence. Contact directly to confirm the volume and occupations nominated."),
 dict(company_name="Austal Australia", sector="Shipbuilding / metal fabrication",
  occupation_types="Welder (aluminium/TIG); Metal Fabricator; Pipe Fitter",
  active_vacancies="Yes - 'regular monthly recruitment cycles' for welders; 'Fabricators & Welders Wanted - Major New Project'",
  migration_pathway_evidence="No Australian sponsorship evidence found",
  international_recruitment_evidence="Runs Philippine (Balamban, Cebu) and Vietnam yards; Cebu runs welder/fabricator trainee batches (ATP/PTTP) of TESDA-trained welders - no evidence of transfers to Australia",
  labour_agreement_evidence="None found",
  dama_evidence="None found",
  location="Henderson WA; service centres Darwin, Cairns", website="https://careers.austal.com",
  employee_count="Not verified (Austal Philippines 300+)", sites="Henderson + 2 AU service centres", geographic_coverage="WA, NT, QLD",
  evidence_source="careers.austal.com welder ads (Jun 2026); careers-page.com/austal-philippines",
  demand=5, migration=2, fit=4,
  assessment="Strategic watch: steady welder demand under the Strategic Shipbuilding Agreement, plus an SE Asian training base. Defence security clearance rules may limit overseas hires. Test interest before investing effort."),
 dict(company_name="Fulton Hogan Australia", sector="Civil / roads contractor",
  occupation_types="Plant Operator; civil labour; asphalt crews",
  active_vacancies="Regular civil hiring (not quantified this pass)",
  migration_pathway_evidence="Holds a labour agreement under the Skilled Refugee Pilot",
  international_recruitment_evidence="Refugee-pathway hiring (migrant workforce channel); no offshore SE Asia recruitment found",
  labour_agreement_evidence="Skilled Refugee Pilot LA 30 Apr 2024-29 Apr 2029 (ABN 66637368088)",
  dama_evidence="None found",
  location="National (VIC-registered management entity)", website="https://www.fultonhogan.com",
  employee_count="Not verified", sites="National depots", geographic_coverage="National + NZ",
  evidence_source="oneuedu.com/.../fulton-hogan-australia-management-pty-ltd-1800",
  demand=4, migration=3, fit=2,
  assessment="Shows willingness to run migrant programs, but through a refugee channel, not offshore skilled hiring. Low priority unless it widens its labour agreement."),
 dict(company_name="General Excavators (NT)", sector="Civil / earthmoving",
  occupation_types="Excavator Operator; Earthmoving Plant Operator",
  active_vacancies="No ads found this pass",
  migration_pathway_evidence="NT DAMA agreement holder (confirmed on the official list, 30 Sep 2026)",
  international_recruitment_evidence="None found",
  labour_agreement_evidence="NT DAMA 15 Oct 2024-14 Oct 2029 (Home Affairs list of current labour agreements (30 Sep 2026))",
  dama_evidence="NT DAMA III",
  location="NT", website="Not verified",
  employee_count="Not verified", sites="Not verified", geographic_coverage="NT",
  evidence_source="oneuedu.com labour-agreement register",
  demand=2, migration=4, fit=3,
  assessment="Conditional. Agreement exists but there is no demand signal. Keep on the long-list for an NT operator cohort pitch alongside Dolan Civil."),
]

SCREENED = [
 ("IHG Hotels & Resorts","Hospitality","Chef ads seen; no sponsorship or labour agreement found"),
 ("Hilton","Hospitality","No sponsorship or labour agreement evidence found"),
 ("Marriott","Hospitality","Chef ads require full Australian working rights"),
 ("Solotel","Hospitality","No sponsorship evidence found"),
 ("ALH Hotels (Endeavour Group)","Hospitality","Many chef vacancies; aggregator listings flag no sponsorship; no LA found"),
 ("Redcape Hospitality","Hospitality","No evidence found"),
 ("Hungry Jack's","QSR","Holds 5 DAMA agreements, but its store workforce is mostly under 18; the academy only takes students 18+, so graduates would not fit its roles"),
 ("Nando's Australia","QSR","No sponsorship or labour agreement evidence found"),
 ("Domino's Australia","QSR","No sponsorship/LA evidence found; youth-heavy QSR workforce (academy is 18+ only)"),
 ("CPB Contractors","Construction","No sponsorship/LA evidence found (EA has standard foreign-labour clauses)"),
 ("John Holland","Construction","Listed as accredited sponsor (third-party site only); no trades recruitment evidence"),
 ("Laing O'Rourke Australia","Construction","No sponsorship/LA evidence found"),
 ("Downer Group","Construction","Accredited sponsor per third-party site; no offshore trades program; builds local apprentice pipelines"),
 ("WorkPac","Labour hire","States it cannot employ candidates without existing work rights"),
 ("Chandler Macleod","Labour hire","No evidence found"),
 ("CoreStaff","Labour hire","No evidence found"),
 ("Constructability Recruitment","Labour hire","No evidence found"),
 ("Busselton Civil & Plant Hire","Civil","South West DAMA holder (prior research) but no hiring evidence; South West DAMA ends Dec 2026"),
 ("Delaware North (Mindil Beach Casino)","Hospitality","NT site hiring but no labour agreement found"),
]

COLS = ["company_name","sector","occupation_types","active_vacancies","migration_pathway_evidence",
        "international_recruitment_evidence","labour_agreement_evidence","dama_evidence","location","website",
        "evidence_source","assessment","employee_count","sites","geographic_coverage",
        "demand_score","migration_readiness_score","talent_hub_fit_score","total_score"]

def rows(data, group):
    out = []
    for d in data:
        r = {k: d.get(k, "") for k in COLS}
        r["demand_score"], r["migration_readiness_score"], r["talent_hub_fit_score"] = d["demand"], d["migration"], d["fit"]
        r["total_score"] = d["demand"] + d["migration"] + d["fit"]
        r["_group"] = group
        out.append(r)
    out.sort(key=lambda r: (-r["total_score"], -r["migration_readiness_score"], -r["talent_hub_fit_score"]))
    return out

import re
def fix_urls(s):
    return re.sub(r"oneuedu\.com/\.\.\./", "https://www.oneuedu.com/en-US/labour-agreements/", s)

def write(name, rs, cols):
    for r in rs:
        if "evidence_source" in r: r["evidence_source"] = fix_urls(r["evidence_source"])
    with open(f"{OUT}/{name}", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader(); w.writerows(rs)

H = [d for d in H if not d["company_name"].startswith("Hungry Jack")]
h, c = rows(H, "Hospitality"), rows(C, "Construction")

comb = sorted(h + c, key=lambda r: (-r["total_score"], -r["migration_readiness_score"], -r["talent_hub_fit_score"]))
for r in comb: r["sector_group"] = r["_group"]
write("combined_employer_database.csv", comb, ["sector_group"] + COLS)

short = [r for r in comb if r["total_score"] >= 10][:15]
for i, r in enumerate(short, 1):
    r["rank"] = i
    m = r["migration_readiness_score"]
    r["priority_tier"] = "Tier 1 - engage now" if r["total_score"] >= 13 else ("Tier 2 - engage 2027" if r["total_score"] >= 11 else "Tier 3 - later-stage")
write("high_potential_employer_shortlist.csv", short,
      ["rank","priority_tier","company_name","sector_group","occupation_types","location",
       "demand_score","migration_readiness_score","talent_hub_fit_score","total_score",
       "labour_agreement_evidence","dama_evidence","international_recruitment_evidence","assessment","evidence_source","website"])

with open(f"{OUT}/screened_out_employers.csv","w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["company_name","sector","reason_excluded"]); w.writerows(SCREENED)

print(len(h), len(c), len(comb), len(short))
for r in short: print(r["rank"], r["total_score"], r["priority_tier"], r["company_name"])


# ==================================================================================================
# Part 2: employer absorption & partnership scoring
# ==================================================================================================
W = dict(demand=.25, sponsor=.25, cohort=.20, align=.20, sea=.10)
CAP = {"High": 5, "Medium/High": 4, "Medium": 3, "Low/Medium": 2, "Low": 1}
ALN = {"High": 5, "Medium/High": 4, "Medium": 3, "Low/Medium": 2, "Low": 1}

# d=demand, s=sponsorship readiness, sea=SE Asia readiness (1-5); cap/aln are categorical
E = [
 dict(company="Programmed Skilled Workforce", sector="Labour hire (trades)", target_occupations="Welder; Metal Fabricator (boilermaker); Plant Operator",
  cap="Medium/High", cap_note="Mobile workforce of 15,000+/week; first migration project = 10 Filipino welders (2 arrived Sep 2025, 8 due early 2026). Scale beyond ~10 per intake not yet proven",
  sponsorship_history="On-hire labour agreement Jun 2025-Jun 2030; accredited sponsor; places sponsored workers with host clients",
  migrant_workforce_history="Philippines pipeline built over 2 years: PH recruitment partners, accredited weld testing, skills assessment, migration lawyers, pastoral care",
  aln="High", aln_note="Welder/Fabricator = project initial-cohort trades (job-ready, low-med trust)",
  training_model="A + C (own RTO/GTO, 40+ Illawarra apprentices; is itself the labour-hire channel)",
  d=5, s=5, sea=5,
  key_risk="On-hire LA: CSOL occupations only, salary about CSIT x 120% (~$91.8k), no ENS/PR stream",
  evidence="programmed.com.au/meeting-wollongongs-workforce-needs (27 Nov 2025); oneuedu.com programmed-skilled-workforce-pty-ltd-3837"),
 dict(company="Accor Australia & New Zealand", sector="Hotels", target_occupations="Chef; Cook",
  cap="Medium/High", cap_note="~18,000 ANZ staff; continuous chef hiring. DAMA access limited to FNQ (and South West until Dec 2026); metro sites need standard 482 at CSIT",
  sponsorship_history="FNQ DAMA (2024-29) + South West DAMA (2024-29); sponsored Head Chef ad (Palm Cove)",
  migrant_workforce_history="Refugee/migrant hiring program (target 100 placements by end-2025); largest international hotel operator in Indonesia (135 hotels, 28,000+ keys)",
  aln="High", aln_note="Chef/Cook = project hospitality stream",
  training_model="A (Accor Academy, paid internship program with 22 institutions, Indigenous traineeship)",
  d=5, s=5, sea=4,
  key_risk="No evidence yet of moving Indonesian staff to AU; FNQ DAMA is the main concession route",
  evidence="careers.accor.com; visasponsor.jobs Accor Head Chef; oneuedu.com accor-...-96/-97; food4media.com (Mercure Solo, Jan 2026); hospitalitynet 4127775"),
 dict(company="Voyages / Ayers Rock Resort (Journey Beyond)", sector="Remote resort", target_occupations="Cook; Chef (Commis to CDP); hospitality worker",
  cap="High", cap_note="Already houses and employs a 163-worker Fijian PALM cohort; staff village, meals, relocation support",
  sponsorship_history="NT DAMA: two entities (2024-29; Aug 2026-31)",
  migrant_workforce_history="163 Fijian PALM hospitality workers at Yulara",
  aln="High", aln_note="Cook/Chef core demand; DAMA gives Cook access",
  training_model="A (National Indigenous Training Academy on site; mentor-led kitchens)",
  d=4, s=5, sea=3,
  key_risk="Ownership moved to Journey Beyond (Mar 2026) - confirm the DAMA and PALM deed carried over; Pacific (not SE Asian) cohort",
  evidence="palmscheme.gov.au/node/305; voyages.com.au careers; oneuedu.com voyages-...-5220; travelweekly.com.au"),
 dict(company="ARRCS (Australian Regional & Remote Community Services)", sector="Aged care (regional/remote)", target_occupations="Aged or Disabled Carer; Personal Care Worker; Nursing Support Worker",
  cap="Medium/High", cap_note="Recruited 16 from Talent Connect cohort 1 and returning for cohort 2 (~22); intakes ~20-25 each",
  sponsorship_history="Aged Care Industry Labour Agreement (Feb 2026-31); NT DAMA (Nov 2022-Nov 2027)",
  migrant_workforce_history="Directly recruits Indonesian RNs in Jakarta (via Talent Connect) as PCWs - the only shortlisted employer with proven Indonesian intake",
  aln="High", aln_note="Aged carer = project initial cohort (job-ready, medium trust, English caveat)",
  training_model="A (offshore Cert III Individual Support + 120 hrs placement before arrival, via partner)",
  d=4, s=5, sea=5,
  key_risk="Pipeline already served by Talent Connect (Living Well Seniors Communities) - the project must partner or differentiate",
  evidence="theweeklysource.com.au (ARRCS returns to Indonesia, Aug 2026); oneuedu.com australian-regional-and-remote-community-services-limited-455/-5495/-6503"),
 dict(company="Minor Hotels Australasia (Oaks/Avani/NH)", sector="Hotels", target_occupations="Chef; Cook",
  cap="Medium/High", cap_note="~60 AU properties and expanding, but DAMA access only at NT and Kimberley sites",
  sponsorship_history="NT DAMA III (2024-29); Kimberley DAMA added Mar 2026",
  migrant_workforce_history="Thai-owned; operates in Bali (Anantara Uluwatu, Avani Seminyak; more Anantara in pipeline); no AU migrant cohort evidence",
  aln="High", aln_note="Chef/Cook",
  training_model="A/B (group programs exist; AU kitchen training model not verified)",
  d=4, s=5, sea=4,
  key_risk="DAMA footprint small (Darwin, Broome); metro roles need standard 482",
  evidence="oneuedu.com oaks-hotels-and-resorts-limited-3515, minor-hotels-australasia-limited-3208; media.minorhotels.com (Bali)"),
 dict(company="Civmec", sector="Heavy engineering / construction", target_occupations="Welder (incl. Special Class); Metal Fabricator; Pipe Fitter; Steel Fixer; Mobile Plant Operator",
  cap="Medium/High", cap_note="~3,000 staff; continuous welder ads; international EOI for civil trades",
  sponsorship_history="Company-specific labour agreement and Pilbara DAMA (both Sep 2026-31); 482 sponsorship 'considered'; requires VETASSESS for visa-sponsored applicants",
  migrant_workforce_history="International EOI campaign; ads posted on PH JobStreet; no confirmed cohort found",
  aln="High", aln_note="Welder/Fabricator plus Steel Fixer/Plant (later cohort)",
  training_model="A (in-house RTO, apprentice program incl. carpenters, fabricators)",
  d=5, s=5, sea=3,
  key_risk="Occupations under the company-specific agreement are not published; Pilbara DAMA covers Pilbara sites only",
  evidence="careers.civmec.com.au (Welder Special Class; International Job Seekers EOI); hirenata.com Civmec pipe fitter; ph.jobstreet.com/job/95483885; Home Affairs labour agreement list (30 Sep 2026)"),
 dict(company="Hungry Jack's", sector="QSR", target_occupations="Cook (QSR); shift supervisor",
  cap="Medium/High", cap_note="480+ stores, but sponsorship only possible at DAMA-region stores (FNQ, Pilbara, NT, +2)",
  sponsorship_history="5 DAMA labour agreements (FNQ 2023-28, Pilbara, NT, others)",
  migrant_workforce_history="None published",
  aln="Medium", aln_note="Cook only, in a QSR setting - risk of under-using chef-trained graduates",
  training_model="A (structured QSR onboarding - inferred, not verified)",
  d=5, s=5, sea=2,
  key_risk="Low skill depth; graduates may churn to better kitchens",
  evidence="oneuedu.com hungry-jacks-pty-ltd-2258..2262; app.hungryjacks.com.au"),
 dict(company="Australian Venue Co", sector="Pub/venue group", target_occupations="Chef; Cook",
  cap="Medium/High", cap_note="200+ venues; international chef & manager program; DAMA via QLD entity only",
  sponsorship_history="FNQ DAMA (QLD Venue Co, 2022-Aug 2027); sponsorship-cost support offered",
  migrant_workforce_history="International chef recruitment program (source countries not stated)",
  aln="High", aln_note="Chef/Cook",
  training_model="B (recruits qualified chefs)",
  d=4, s=4, sea=2,
  key_risk="FNQ agreement expires Aug 2027",
  evidence="ausvenueco.com.au international program; oneuedu.com queensland-venue-co.-pty-ltd-3903"),
 dict(company="Austal Australia", sector="Shipbuilding", target_occupations="Welder (aluminium/TIG); Metal Fabricator; Pipe Fitter",
  cap="Medium/High", cap_note="Monthly welder recruitment cycles at Henderson under the Strategic Shipbuilding Agreement",
  sponsorship_history="None found in Australia",
  migrant_workforce_history="Runs Philippine (Cebu, 300+ staff) and Vietnam yards; batches of TESDA-trained welder trainees in PH",
  aln="High", aln_note="Welder/Fabricator",
  training_model="A (trainee batches in PH; apprentices)",
  d=5, s=2, sea=4,
  key_risk="No AU sponsorship evidence; defence security vetting may block non-citizens",
  evidence="careers.austal.com (Jun 2026); careers-page.com/austal-philippines"),
 dict(company="Sodexo Australia (remote catering)", sector="Remote/FIFO catering", target_occupations="Chef; Cook",
  cap="Medium", cap_note="Has run an offshore chef intake (flights, housing, 482); current EOIs only for onshore 482 holders",
  sponsorship_history="482 sponsorship (offshore program, now lapsed); case-by-case local sponsorship",
  migrant_workforce_history="Offshore 'Chefs wanted in Australia' campaign (source country not stated)",
  aln="High", aln_note="Chef/Cook",
  training_model="B (expects Cert III + FIFO experience)",
  d=4, s=4, sea=2,
  key_risk="Offshore program not currently live; FIFO roles cannot use most DAMAs",
  evidence="jobs.smartrecruiters.com/Sodexo; builtin.com Sodexo EOI"),
 dict(company="Corps Earthmoving", sector="Civil / earthmoving", target_occupations="Earthmoving Plant Operator; Excavator, Loader, Grader Operator",
  cap="Medium", cap_note="Mid-size Pilbara contractor; 14 open roles (Jul 2026); residential Karratha roles",
  sponsorship_history="Pilbara DAMA 2023-28",
  migrant_workforce_history="None found",
  aln="Medium", aln_note="Plant operator = pilot stream only (DAMA-only, volume ceiling)",
  training_model="B (expects tickets, multi-skilled experience, Rio Tinto inductions)",
  d=4, s=5, sea=1,
  key_risk="Needs experienced operators with HR licence; local housing in Karratha",
  evidence="employmenthero.com CORPS jobs; oneuedu.com corps-earthmoving-pty-ltd-1172"),
 dict(company="ACCIONA Construction Australia", sector="Major contractor", target_occupations="Electrician; Lineworker; Excavator Operator",
  cap="Medium", cap_note="3,000+ ANZ staff; offshore electrician campaign (UK)",
  sponsorship_history="Company-specific LA (Apr 2026-31); GTS - Established business agreement (2023-28); accredited sponsor",
  migrant_workforce_history="UK-sourced trades recruitment; no SE Asia",
  aln="Medium", aln_note="Electrician = supervised-licence entrant (OTSR + provisional licence); high trust",
  training_model="A for staff (global graduate program); B for trades",
  d=5, s=4, sea=1,
  key_risk="Electrical licensing pathway for Indonesian electricians unproven",
  evidence="oneuedu.com acciona-construction-australia-pty-ltd-8039; visasponsor.jobs ACCIONA campaign"),
 dict(company="Curtin Heritage Living", sector="Aged care (Perth)", target_occupations="Aged or Disabled Carer; PCW",
  cap="Medium", cap_note="~330 staff; first Aged Care ILA in Australia (MoU covers up to 570 workers over 5 yrs)",
  sponsorship_history="Aged Care Industry Labour Agreement since May 2023",
  migrant_workforce_history="About half of staff on temporary visas; has not yet brought in workers from offshore",
  aln="High", aln_note="Aged carer",
  training_model="B/A (retains and up-skills onshore migrant staff)",
  d=3, s=4, sea=2,
  key_risk="Uses ILA for onshore retention, not offshore intake",
  evidence="minister.homeaffairs.gov.au (15 May 2023); theweeklysource.com.au (12 months on, ACILA); oneuedu.com curtin-heritage-living-inc-1223"),
 dict(company="BMD Group", sector="Civil / infrastructure", target_occupations="Carpenter; Steel Fixer; Plant Operator",
  cap="Medium", cap_note="2,300+ staff; NT DAMA via BMD Urban only",
  sponsorship_history="NT DAMA III (BMD Urban, 2024-29)",
  migrant_workforce_history="None found",
  aln="Medium/High", aln_note="Carpenter (initial cohort) + plant/steel fixer (later)",
  training_model="A for engineers (Engineers Australia program); B for trades",
  d=4, s=4, sea=1,
  key_risk="DAMA limited to NT urban-development work",
  evidence="oneuedu.com bmd-urban-702; bmdgroup.global"),
 dict(company="Dolan Civil", sector="Civil / earthmoving", target_occupations="Earthmoving Plant Operator; Excavator Operator",
  cap="Low/Medium", cap_note="Darwin civil contractor; size not verified",
  sponsorship_history="Two NT DAMA agreements (2023, Jan 2026)",
  migrant_workforce_history="None found",
  aln="Medium", aln_note="Plant pilot stream",
  training_model="B",
  d=3, s=5, sea=1,
  key_risk="No current ads found",
  evidence="oneuedu.com dolan-civil-pty-ltd-1431/-1432"),
 dict(company="Merivale", sector="Premium venues", target_occupations="Chef (senior)",
  cap="Medium", cap_note="90+ venues; hires for premium/senior kitchens",
  sponsorship_history="482/186 sponsored ads; 2021 offshore chef campaign",
  migrant_workforce_history="Offshore chef recruitment (2021)",
  aln="Medium", aln_note="Chef, but senior/premium bar above graduate level",
  training_model="A (Merivale Academy) but hires experienced chefs",
  d=4, s=3, sea=1,
  key_risk="Skill bar too high for graduates in year 1",
  evidence="visasponsor.jobs Merivale Head Chef; leisurejobs.com/job/2862488"),
 dict(company="Burgess Earthmoving", sector="Civil / earthmoving", target_occupations="Earthmoving Plant Operator",
  cap="Low", cap_note="Regional NSW contractor; no ads found",
  sponsorship_history="Orana DAMA Aug 2025-30",
  migrant_workforce_history="None found",
  aln="Medium", aln_note="Plant pilot stream",
  training_model="B",
  d=2, s=5, sea=1,
  key_risk="No demand signal",
  evidence="oneuedu.com burgess-earthmoving-pty-ltd-835"),
]

E = [e for e in E if not e["company"].startswith("Hungry Jack")]
for e in E:
    c, a = CAP[e["cap"]], ALN[e["aln"]]
    raw = W["demand"]*e["d"] + W["sponsor"]*e["s"] + W["cohort"]*c + W["align"]*a + W["sea"]*e["sea"]
    e.update(cohort_score=c, align_score=a, score=round(raw/5*100))
E.sort(key=lambda e: (-e["score"], -e["s"], -e["sea"]))

TIER = {"Programmed Skilled Workforce":1, "Accor Australia & New Zealand":1, "Voyages / Ayers Rock Resort (Journey Beyond)":1,
        "ARRCS (Australian Regional & Remote Community Services)":1, "Civmec":1,
        "Minor Hotels Australasia (Oaks/Avani/NH)":2, "Hungry Jack's":2, "Australian Venue Co":2, "Sodexo Australia (remote catering)":2,
        "Corps Earthmoving":2, "BMD Group":2}
for e in E: e["tier"] = {1:"Tier 1 - contact first", 2:"Tier 2 - contact next"}.get(TIER.get(e["company"]), "Tier 3 - monitor")

cols = ["company","sector","target_occupations","cohort_capacity","sponsorship_history","migrant_workforce_history",
        "occupation_alignment","talent_hub_readiness_score","tier","training_model","cohort_capacity_basis","alignment_basis",
        "demand_score","sponsorship_readiness_score","cohort_capacity_score","occupation_alignment_score","se_asia_readiness_score",
        "key_risk","evidence_source"]
with open(f"{OUT}/employer_absorption_analysis.csv","w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(cols)
    for e in E:
        w.writerow([e["company"],e["sector"],e["target_occupations"],e["cap"],e["sponsorship_history"],e["migrant_workforce_history"],
                    e["aln"],e["score"],e["tier"],e["training_model"],e["cap_note"],e["aln_note"],
                    e["d"],e["s"],e["cohort_score"],e["align_score"],e["sea"],e["key_risk"],e["evidence"]])

REASON = {
 "Programmed Skilled Workforce":"Already runs an offshore welder pipeline (PH) with weld testing and pastoral care; on-hire LA lets it place sponsored workers at many host sites. Pitch Indonesia as source country #2.",
 "Accor Australia & New Zealand":"Largest hotel operator in both AU and Indonesia (135 hotels); FNQ DAMA plus sponsored chef ads; own academy. Indonesian properties can supply the 1-2 yrs experience visas need.",
 "Voyages / Ayers Rock Resort (Journey Beyond)":"Proven cohort absorber (163 Fijian PALM workers) with housing and an on-site training academy; NT DAMA gives Cook access.",
 "ARRCS (Australian Regional & Remote Community Services)":"Only employer already recruiting Indonesians offshore (Talent Connect cohorts); holds Aged Care ILA + NT DAMA.",
 "Minor Hotels Australasia (Oaks/Avani/NH)":"Asian-owned group with Bali properties and two DAMAs (NT, Kimberley); expanding AU network.",
 "Corps Earthmoving":"Pilbara DAMA holder actively hiring residential plant operators - the partner for the optional 5-place plant pilot; expects experienced, ticketed operators.",
 "Civmec":"Continuous welder demand, international trades EOI, company-specific labour agreement and Pilbara DAMA (Sep 2026), in-house RTO for gap training.",
 "Hungry Jack's":"Biggest DAMA user in QSR (5 agreements) - volume for Cook graduates in regional stores, but low skill depth.",
 "Australian Venue Co":"Public international chef program + FNQ DAMA; check renewal before Aug 2027.",
 "Austal Australia":"Constant welder demand and an SE Asian welder training base, but no AU sponsorship evidence and defence vetting risk.",
 "Sodexo Australia (remote catering)":"Has run a full offshore chef intake package; remote structured kitchens suit graduates; program currently lapsed.",
}
FIRST = {1:"Contact Dec 2026-Feb 2027", 2:"Contact Q1-Q2 2027", 3:"Monitor; revisit mid-2027"}
with open(f"{OUT}/partnership_priority_rankings.csv","w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["rank","company","score","reason","first_contact_priority","tier","pilot_role_2027"])
    ROLE = {"Programmed Skilled Workforce":"Welder/Fabricator - 10-15 places", "Corps Earthmoving":"Plant operator - 5 places (optional)", "Civmec":"Welder/Fabricator - 5-10 places",
            "Accor Australia & New Zealand":"Chef/Cook (FNQ) - 5-10 places", "Voyages / Ayers Rock Resort (Journey Beyond)":"Cook - 5-10 places",
            "ARRCS (Australian Regional & Remote Community Services)":"Aged carer - 10 places"}
    for i, e in enumerate(E[:10], 1):
        t = TIER.get(e["company"], 3)
        w.writerow([i, e["company"], e["score"], REASON[e["company"]], f"P{t} - {FIRST[t]}", e["tier"], ROLE.get(e["company"], "Second cohort (2028)" if t==2 else "Not in pilot")])

# Occupation demand table (Q1)
OCC = [
 ("Programmed Skilled Workforce","Welder","Continuous","programmed.com.au Wollongong article (Nov 2025)"),
 ("Programmed Skilled Workforce","Metal Fabricator (Boilermaker)","Continuous","programmed.com.au Wollongong article"),
 ("Programmed Skilled Workforce","Plant Operator (FIFO dozer/mobile plant)","Regular","jobstralia.com Karratha listing (Programmed/PERSOLKELLY)"),
 ("Civmec","Welder / Special Class Welder","Continuous","careers.civmec.com.au Welder Special Class; Henderson Welder (Apr 2025)"),
 ("Civmec","Metal Fabricator / Boilermaker","Regular","careers.civmec.com.au; prosple (apprentices: boilermakers, welders)"),
 ("Civmec","Pipe Fitter","Regular","careers.civmec.com.au Pipe Fitter; hirenata.com"),
 ("Civmec","Steel Fixer","Occasional (EOI)","careers.civmec.com.au International Job Seekers EOI"),
 ("Civmec","Mobile Plant Operator","Occasional (EOI)","careers.civmec.com.au International Job Seekers EOI"),
 ("Civmec","Carpenter (apprentice)","Regular","au.prosple.com/graduate-employers/civmec"),
 ("Accor Australia & New Zealand","Chef (Commis to Head Chef)","Continuous","careers.accor.com (Sofitel, Novotel, Pullman, MGallery listings)"),
 ("Accor Australia & New Zealand","Cook","Regular","careers.accor.com; FNQ DAMA occupation list"),
 ("Voyages / Ayers Rock Resort (Journey Beyond)","Cook (Chef - Cook Level)","Continuous","voyages.com.au 'Chef (Cook Level) Opportunities'"),
 ("Voyages / Ayers Rock Resort (Journey Beyond)","Chef (Commis/Demi/CDP/Pastry)","Continuous","voyages.com.au 'Chef Opportunities'"),
 ("Voyages / Ayers Rock Resort (Journey Beyond)","Hospitality worker","Regular","palmscheme.gov.au (PALM cohort roles)"),
 ("ARRCS (Australian Regional & Remote Community Services)","Personal Care Worker / Aged Carer","Continuous (cohort intakes)","theweeklysource.com.au (Aug 2026)"),
 ("ARRCS (Australian Regional & Remote Community Services)","Nursing Support Worker","Inferred (ILA occupation)","Home Affairs labour agreement list (ARRCS Aged Care ILA)"),
 ("Minor Hotels Australasia (Oaks/Avani/NH)","Chef / Cook","Inferred (DAMA + openings)","oneuedu.com Minor DAMAs; minorhotels expansion releases"),
 ("Australian Venue Co","Chef","Regular","ausvenueco.com.au international chef program"),
 ("Australian Venue Co","Cook","Regular","ausvenueco.com.au"),
 ("Austal Australia","Welder (aluminium/TIG)","Continuous (monthly cycles)","careers.austal.com (Jun 2026)"),
 ("Austal Australia","Metal Fabricator","Regular","careers.austal.com Fabricator/Welder"),
 ("Austal Australia","Pipe Fitter","Regular","careers.austal.com Pipe Fitters"),
 ("Sodexo Australia (remote catering)","Chef","Regular","jobs.smartrecruiters.com/Sodexo EOIs (QLD, WA)"),
 ("Sodexo Australia (remote catering)","Cook","Occasional","Sodexo remote-site listings"),
 ("Corps Earthmoving","Earthmoving Plant Operator (all-rounder)","Regular","employmenthero.com CORPS (Jul 2026)"),
 ("Corps Earthmoving","Grader / Dozer Operator","Regular","employmenthero.com CORPS"),
 ("Corps Earthmoving","Loader / Excavator Operator","Regular","employmenthero.com CORPS"),
 ("Corps Earthmoving","Truck Driver (MC)","Regular","employmenthero.com CORPS"),
 ("ACCIONA Construction Australia","Electrician","Occasional (campaign)","visasponsor.jobs ACCIONA electricians campaign"),
 ("ACCIONA Construction Australia","Excavator Operator","Occasional","au.indeed.com (Mudgee)"),
 ("Curtin Heritage Living","Aged or Disabled Carer","Regular","theweeklysource.com.au"),
 ("BMD Group","Carpenter / Steel Fixer / Plant Operator","Inferred (EA coverage, no ads pulled)","fairworkmate BMD EAs 2025-26"),
 ("Dolan Civil","Earthmoving Plant Operator","Inferred (DAMA only)","oneuedu.com Dolan Civil"),
 ("Merivale","Chef (Head/Sous)","Regular","visasponsor.jobs Merivale"),
 ("Burgess Earthmoving","Earthmoving Plant Operator","Inferred (DAMA only)","oneuedu.com Burgess"),
]
with open(f"{OUT}/employer_occupation_demand.csv","w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["company","occupation","frequency","source"]); w.writerows(OCC)

X = [
 ("Care Workforce Academy","ARRCS (Tier 1); Curtin Heritage Living (Tier 3)","Aged or Disabled Carer; PCW; Nursing Support Worker","Aged Care Industry Labour Agreement (anywhere) or DAMA","10","Offshore Cert III + placement already proven by Talent Connect for ARRCS. English concession limits for client-facing roles. Shortlist has only two care employers - expand the care long-list"),
 ("Hospitality Kitchen Academy (Cook/Chef)","Accor, Voyages (Tier 1); Minor Hotels, AVC, Sodexo (Tier 2); Merivale (Tier 3)","Cook; Chef","Chef via CSOL 482; Cook mainly via DAMA (FNQ, NT, Kimberley, Pilbara)","15","Strongest employer depth. Accor's Indonesian hotels can supply the 1-2 yrs experience the visa needs"),
 ("Fabrication & Welding Academy","Programmed, Civmec (Tier 1); Austal (Tier 3)","Welder; Metal Fabricator; Pipe Fitter","Company-specific LA or CSOL 482 (Civmec) / On-hire LA (Programmed)","20","Best first-wave stream: job-ready, low-med trust, an existing PH model to copy. Train to AS/NZS ISO 9606 / AS 1796 and TRA standards; VETASSESS for Civmec"),
 ("Construction Trades Academy","BMD Group (Tier 2); Civmec (apprentice carpenters); ACCIONA (electricians, Tier 3)","Carpenter; Steel Fixer; Electrician","CSOL 482; NT DAMA (BMD)","0 (2028)","Thin employer evidence for carpenters/bricklayers/plumbers in this shortlist. Needs a dedicated employer search (builders, HIA/MBA members) before launch"),
 ("Plant Operations Pilot","Corps Earthmoving (Tier 2); Dolan Civil, Burgess Earthmoving (Tier 3); Programmed (labour-hire channel)","Earthmoving Plant / Excavator / Loader Operator","DAMA only (Pilbara residential, NT DAMA III, Orana)","5 (optional)","DAMA-only, so volume is capped; employers expect experienced ticketed operators (Category B). Keep as a small 2027 add-on with 1 yr of Indonesian site experience"),
]
with open(f"{OUT}/academy_stream_crosswalk.csv","w",newline="",encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["academy_stream","potential_employers","occupations","visa_pathway","suggested_2027_pilot_places","notes"]); w.writerows(X)

for e in E: print(e["score"], e["tier"], e["company"])

# Part 3, employers by school stream (report section 1.5 and Appendix E.1-E.2).
# The school's occupations split by what the visa needs at entry (final_group in
# data/outputs/ranking/step3_5_visa_x_demand_categorised.csv):
#   Unskilled - care: a Certificate III is enough, no prior paid work
#   Skilled   - chefs, cooks and trades: Certificate III plus 1 year's documented paid work, reached by
#               Route B (experienced workers) or Route C (trainees plus a work placement)
# entry_route (skilled employers): "B or C" = develops workers internally, so takes Route C graduates;
#   "B only" = expects job-ready, experienced workers. From the training model in employer_absorption_analysis.csv
#   (A develops internally, B expects job-ready) and, for unscored employers, their recruitment evidence.
# Aged care and motor mechanic employers come from separate searches and are not scored on the 100-point scale.
# status: shortlist = in the 16-employer shortlist; long-list = kept for later waves; monitor = watch for a new
# agreement or demand signal.
SS = [
 # school_stream, employer, final-nine occupations, visa route, score, tier, status, indicative intake per year, entry_route
 ("Unskilled", "ARRCS", "Aged and Disabled Carers; Personal Care Workers", "Aged care labour agreement 2026-31; NT DAMA", "91", "1", "shortlist", "20", "n/a (care)"),
 ("Unskilled", "BaptistCare", "Aged and Disabled Carers", "Labour agreement", "", "", "shortlist", "10-20", "n/a (care)"),
 ("Unskilled", "Opal HealthCare", "Aged and Disabled Carers (published evidence covers nurses)", "Aged care labour agreement and South West DAMA (DPG Services Pty Ltd)", "", "", "shortlist", "10-20", "n/a (care)"),
 ("Unskilled", "Calvary", "Aged and Disabled Carers", "Labour agreement", "", "", "shortlist", "10-20", "n/a (care)"),
 ("Unskilled", "Lutheran Aged Care Albury", "Aged and Disabled Carers", "Labour agreement or regional route to confirm", "", "", "shortlist", "5-10", "n/a (care)"),
 ("Unskilled", "Curtin Heritage Living", "Aged and Disabled Carers", "Aged care labour agreement (onshore hires so far)", "71", "3", "monitor", "", "n/a (care)"),
 ("Unskilled", "IRT", "Aged and Disabled Carers", "Supports overseas-qualified nurses", "", "", "long-list", "", "n/a (care)"),
 ("Unskilled", "Estia Health", "Aged and Disabled Carers", "Overseas applications page", "", "", "long-list", "", "n/a (care)"),
 ("Unskilled", "Southern Cross Care (SA)", "Aged and Disabled Carers", "Sponsorship program", "", "", "long-list", "", "n/a (care)"),
 ("Unskilled", "Bupa Aged Care", "Aged and Disabled Carers", "Sponsor", "", "", "long-list", "", "n/a (care)"),
 ("Unskilled", "Uniting NSW/ACT", "Aged and Disabled Carers", "Sponsor", "", "", "long-list", "", "n/a (care)"),
 ("Unskilled", "Catholic Healthcare", "Aged and Disabled Carers", "Sponsor", "", "", "long-list", "", "n/a (care)"),
 ("Unskilled", "Indochinese Aged Care", "Aged and Disabled Carers", "Sponsor", "", "", "long-list", "", "n/a (care)"),
 ("Skilled", "Programmed", "Welders and Fabricators", "On-hire labour agreement 2025-30", "96", "1", "shortlist", "10-20", "B or C"),
 ("Skilled", "Accor ANZ", "Chefs; Cooks", "Chef 482; FNQ DAMA", "94", "1", "shortlist", "5-15", "B or C"),
 ("Skilled", "Civmec", "Welders and Fabricators", "Company labour agreement and Pilbara DAMA (2026-31)", "92", "1", "shortlist", "5-10", "B or C"),
 ("Skilled", "Voyages / Ayers Rock Resort", "Chefs; Cooks", "NT DAMA; chef 482", "91", "1", "shortlist", "5-15", "B or C"),
 ("Skilled", "Minor Hotels", "Chefs; Cooks", "NT DAMA (Oaks); East Kimberley DAMA", "89", "2", "shortlist", "5-10", "B or C (not verified)"),
 ("Skilled", "Australian Venue Co", "Chefs; Cooks", "FNQ DAMA; chef 482", "80", "2", "shortlist", "5-10", "B only"),
 ("Skilled", "Sodexo", "Chefs; Cooks", "Chef 482", "76", "2", "shortlist", "5-10", "B only"),
 ("Skilled", "BMD Group", "Carpenters and Joiners", "NT DAMA", "70", "2", "shortlist", "5-10", "B only"),
 ("Skilled", "Hino Australia dealer network", "Motor Mechanics", "Standard 482 (dealer sponsors)", "", "", "shortlist", "5-10", "B only"),
 ("Skilled", "Scania Australia", "Motor Mechanics", "Standard 482", "", "", "shortlist", "5-10", "B only"),
 ("Skilled", "Komatsu Australia", "Motor Mechanics", "Standard 482", "", "", "shortlist", "5-10", "B only"),
 ("Skilled", "Austal", "Welders and Fabricators", "None found; defence vetting may block non-citizens", "79", "3", "monitor", "", "B or C"),
 ("Skilled", "Merivale", "Chefs", "Sponsored 482/186 ads", "61", "3", "monitor", "", "B only"),
 ("Skilled", "Talyer Auto Academy (intermediary)", "Motor Mechanics", "Not stated", "", "", "long-list", "", "B only"),
]
with open(f"{OUT}/employers_by_school_stream.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["school_stream", "employer", "final_nine_occupations", "visa_route", "score", "tier", "status", "intake_per_year", "entry_route"]); w.writerows(SS)
FINAL9 = {"Unskilled": ["Aged and Disabled Carers", "Personal Care Workers"],
          "Skilled": ["Chefs", "Cooks", "Motor Mechanics", "Metal Fitters and Machinists", "Welders and Fabricators", "Carpenters and Joiners", "Painters"]}
with open(f"{OUT}/school_stream_coverage.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f); w.writerow(["school_stream", "occupation", "shortlisted_employers", "employers"])
    for st, occs in FINAL9.items():
        for o in occs:
            emp = [r[1] for r in SS if r[0] == st and r[6] == "shortlist" and o in r[2]]
            w.writerow([st, o, len(emp), "; ".join(emp)])
print(f"wrote {len(SS)} employers by school stream")
