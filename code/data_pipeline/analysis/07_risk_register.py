"""Step 7: consolidated risk register for the final report (§3) and risk matrix (Figure 3.1).

Run: python3 code/data_pipeline/analysis/07_risk_register.py  ->  data/outputs/risk/risk_register.csv

Updated 11 Dec 2026:
  - All project risks are consolidated in §3 with sequential IDs:
    P1–P9 (Policy & visa), M1–M15 (Market & employer), O1–O8 (Operational), E1–E3 (Reputational & ethical).
  - Data and methodological limitations sit separately in Appendix I (no risk appendix).
  - Scoring: Likelihood (1=Low, 2=Medium, 3=High) x Impact (1=Low, 2=Medium, 3=High, 4=Critical) -> 1–12.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "data" / "outputs" / "risk"
OUT.mkdir(parents=True, exist_ok=True)

LIKELIHOOD = ["Low", "Medium", "High"]
IMPACT = ["Low", "Medium", "High", "Critical"]

# id, group, key_risk, short label, risk, likelihood, impact, rating_label, mitigation, owner, status
R = [
    # A. Policy and Visa (P1–P9)
    ("P1", "Policy and visa", True, "Salary floor (A$79,423) excludes entry roles",
     "Core Skills Income Threshold (A$79,423 from 1 July 2026; 10% DAMA concession A$71,481) excludes most entry-level roles",
     "High", "Medium", "High (6)", "Use labour agreements and DAMAs; target CSOL roles near the floor; lead with care.", "Hub operator; employers", "Existing"),
    ("P2", "Policy and visa", True, "Hospitality & non-resources trades not Priority 1",
     "Hospitality, general mechanics and non-resources metal fitters sit outside first-priority processing under MD 121/122; offshore ranks below onshore",
     "High", "Medium", "High (6)", "Weight pilot towards care; plan 6–8 month visa timelines; lodge complete applications.", "Hub operator", "Existing"),
    ("P3", "Policy and visa", True, "Election-driven cuts to temporary migration",
     "Major party migration policies differ materially; NOM forecast 245,000 in 2026–27",
     "Medium", "High", "High (6)", "Target pilot arrivals before next election; diversify occupations and routes.", "Hub operator", "New"),
    ("P4", "Policy and visa", True, "Indonesian assessment exemption removed",
     "IMMI 18/039 may be amended; Home Affairs retains discretion",
     "Medium", "Medium", "Medium (4)", "Maintain pre-departure skills testing and MSA-ready documentation.", "Talent Hub", "Existing"),
    ("P5", "Policy and visa", True, "Offshore Cert III treated as overseas qual",
     "Certificate III completed in Indonesia treated as overseas qualification, requiring CWA (A$595) or ANMAC (A$545) assessment for care",
     "High", "Medium", "High (6)", "Budget assessments and obtain written confirmation from assessors.", "RTO partner", "Existing"),
    ("P6", "Policy and visa", True, "Skills-assessment rule changes & delays",
     "TRA processing delays/fees; 1 Dec 2026 carpenter offshore route change; VETASSESS stopped fitter-welder/pastrycook assessments (Mar 2026)",
     "Medium", "Medium", "Medium (4)", "Confirm with TRA whether Indonesian carpenters are affected and which body assesses fitter-welders/pastrycooks; build lead time.", "Talent Hub; RTO partner", "New"),
    ("P7", "Policy and visa", True, "Indonesian regulatory change (Law 18/2017)",
     "Ongoing amendments to Law 18/2017 and KP2MI regulations (Reg 17/2025, Reg 2/2026)",
     "Medium", "High", "High (6)", "Retain Indonesian legal counsel and engage KP2MI early.", "Hub operator; Indonesian counsel", "New"),
    ("P8", "Policy and visa", True, "Sponsor compliance burden deters employers",
     "28-day labour market testing and ongoing sponsor obligations deter smaller employers",
     "Medium", "Medium", "Medium (4)", "Provide employer compliance toolkit and LMT templates.", "Hub operator; employers", "New"),
    ("P9", "Policy and visa", True, "Licensing delays electricians & plumbers",
     "Provisional licence, supervised work and gap training block direct placement for fastest-growing construction trades",
     "High", "Medium", "High (6)", "Exclude from 2027–28 (Rule U1); treat as onshore-supervised Phase 2+ option.", "Hub operator; employers", "Demand"),

    # B. Market and Employer (M1–M15)
    ("M1", "Market and employer", True, "Few employers hire offshore",
     "Only 583 of 2,649 ACILA visas went offshore (to early 2025); Indonesian 482 volume far below India/Philippines",
     "High", "High", "Critical (9)", "Secure letters of intent before training starts; begin with proven offshore sponsors.", "Hub operator", "Existing"),
    ("M2", "Market and employer", True, "Competition from Philippines, India & Nepal",
     "Rivals dominate sponsored migration; Philippines (565) and Nepal (518) outscore Indonesia (469) on EF EPI 2026",
     "High", "Medium", "High (6)", "Position Indonesia as complementary source; sell IMMI 18/039 exemption and pre-tested cohorts.", "Hub operator", "Existing"),
    ("M3", "Market and employer", True, "Aged care LA requires union MoU",
     "ACILA requires employer–union MoU",
     "Medium", "Medium", "Medium (4)", "Partner with employers already holding an active ACILA.", "Hub operator; care employers", "Existing"),
    ("M4", "Market and employer", True, "Single care partner dependency",
     "ARRCS Indonesian intake is currently tied to Talent Connect",
     "Medium", "High", "High (6)", "Secure a second aged care labour-agreement holder by February 2027.", "Hub operator", "Existing"),
    ("M5", "Market and employer", True, "Reliance on time-limited agreements",
     "Existing South West DAMA agreements run to approved term; new endorsements transition to WA State DAMA",
     "Medium", "Medium", "Medium (4)", "Diversify employer base and recheck Home Affairs register before each outreach wave.", "Hub operator", "New"),
    ("M6", "Market and employer", True, "Employers struggle with upfront costs",
     "Aged care profitability under pressure; employers spend A$3M/day on agency staff and face sponsorship/SAF/placement outlays",
     "High", "Medium", "High (6)", "Prioritise financially stronger providers; explore IA-CEPA Katalis co-funding for pilot.", "Hub operator", "New"),
    ("M7", "Market and employer", True, "Retention, housing & sponsor switching",
     "27% rural aged care turnover; regional rental shortages; expanded 482 mobility conditions",
     "High", "Medium", "High (6)", "Increase pastoral support, regional housing planning and retention support.", "Hub operator; employers", "New"),
    ("M8", "Market and employer", True, "Japan SSW competes for same workers",
     "26,433 Indonesian SSW caregivers (Jun 2026) and Fuji Academy operating in BSD City",
     "High", "Medium", "High (6)", "Compete on higher Australian Award pay (~A$71,800/yr) and 2-year PR pathway.", "Hub operator", "New"),
    ("M9", "Market and employer", True, "Demand eases as labour market cools",
     "Unemployment rose to 4.9% in Oct 2026; ABS vacancies 31.2% below May 2022 peak",
     "Medium", "Medium", "Medium (4)", "Focus on persistent-shortage occupations (every list since 2022); re-check quarterly.", "Hub operator (demand tracker)", "Demand"),
    ("M10", "Market and employer", True, "Carer growth slows to ~2%/yr to 2030",
     "Carer growth slows from >10%/yr to ~2%/yr to 2030 as governments moderate NDIS cost growth to 8%/yr",
     "High", "Medium", "High (6)", "Read 61,100 new jobs as conservative baseline; retain Nursing Support & Personal Care Workers (+13.8%).", "Hub operator", "Demand"),
    ("M11", "Market and employer", True, "Hospitality vacancies falling (−10.6% YoY)",
     "Hospitality vacancies fell 10.6% YoY to 33,700; projected growth (+3.5% to 2030) trails all industries",
     "Medium", "Medium", "Medium (4)", "Limit hospitality to kitchen roles (chefs +11.6%, cooks +12.3%); target QLD, WA and VIC.", "Hub operator", "Demand"),
    ("M12", "Market and employer", True, "Manufacturing flat; focus trades ~3% growth",
     "Manufacturing employment −1.6% over five years; focus trades projected to grow ~3% to 2030",
     "Medium", "Low", "Low (2)", "Stay with the four shortage trades; avoid general factory work.", "Hub operator", "Demand"),
    ("M13", "Market and employer", True, "WA/NT construction weakens post-resources",
     "Projected construction growth is lower in WA (+6%) and NT (+5%) to 2035 than east-coast states",
     "Medium", "Low", "Low (2)", "Anchor construction placements in VIC, NSW and QLD.", "Hub operator", "Demand"),
    ("M14", "Market and employer", True, "Falling ads for licence-free construction trades",
     "Carpenters (−12.2%) and painters (−9.8%) ads fell YoY to Oct 2026 despite national shortage",
     "Medium", "Medium", "Medium (4)", "Monitor quarterly; rely on shortage ratings and projections; confirm employer demand before training.", "Hub operator", "Demand"),
    ("M15", "Market and employer", True, "High construction staff turnover (~8%/yr)",
     "Construction loses ~8% of workforce annually; 87.9% of residential leavers exit industry",
     "Medium", "Medium", "Medium (4)", "Build pre-departure preparation and onshore retention support into program design.", "Hub operator; employers", "Demand"),

    # C. Operational (O1–O8)
    ("O1", "Operational", True, "English proficiency (EF EPI 469)",
     "Indonesia scores 469 (low, #73 of 117) on EF EPI 2026; IELTS 5.0–6.0 bars apply",
     "High", "High", "Critical (9)", "Embed IELTS preparation in all pathways; select at 5.0; lead with care.", "Talent Hub; RTO partner", "Existing"),
    ("O2", "Operational", True, "Lack of formal pay evidence",
     "TRA and visa rules require verifiable formal payroll records; cash-paid work excluded",
     "High", "High", "Critical (9)", "Require 12+ months on formal developer-group or partner payroll before application.", "Talent Hub; employers", "Existing"),
    ("O3", "Operational", True, "P3MI licence capital & deposit (Rp6.5bn)",
     "Obtaining a P3MI licence directly requires Rp6.5bn capital and deposit plus recruitment permits",
     "High", "Medium", "High (6)", "Partner with an existing licensed P3MI rather than applying directly.", "Hub operator", "Existing"),
    ("O4", "Operational", True, "D-HUB 100% foreign ownership unconfirmed",
     "Government guidance ties 100% SEZ education ownership to QS Top-100 universities; VET untested",
     "Medium", "Medium", "Medium (4)", "Confirm with Indonesian legal counsel; keep 67% IA-CEPA joint venture as fallback.", "Developer; Indonesian counsel", "Existing"),
    ("O5", "Operational", True, "Carpentry timber-framing skills mismatch",
     "Australian residential framing is timber vs Indonesian masonry; MBA proposed gap-training pilot",
     "High", "Medium", "High (6)", "Introduce framing-specific bridging training; Route B experienced carpenters only.", "RTO partner", "Existing"),
    ("O6", "Operational", True, "Timeline slippage (up to 2-year build)",
     "Comparable offshore pipelines (Programmed) took up to two years to first arrivals",
     "High", "Medium", "High (6)", "Separate enrolment and arrival targets; begin Wave 1 outreach in Dec 2026.", "Hub operator", "New"),
    ("O7", "Operational", True, "Assessor document rules unclear",
     "Acceptance of Indonesian transcripts, payslips and placement records needs verification",
     "Medium", "High", "High (6)", "Obtain written confirmation of acceptable evidence from TRA, CWA and ANMAC.", "Talent Hub; RTO partner", "New"),
    ("O8", "Operational", True, "Care worker pre-departure screening",
     "Police certificate (or NDIS Worker Screening Check) and visa health examinations add lead time",
     "Medium", "Low", "Low (2)", "Start screening checks early in the training cycle.", "Talent Hub", "New"),
    ("O9", "Operational", True, "RTO partner not secured",
     "RTO partner not secured",
     "Medium", "High", "High (6)", "Shortlist two RTOs per stream; verify scope on training.gov.au and sign a partnership agreement before Wave 1 letters of intent are converted", "Hub operator", "New"),

    # D. Reputational and Ethical (E1–E3)
    ("E1", "Reputational and ethical", True, "Recruitment debt & worker exploitation",
     "ABF ordered NSW aged care provider to repay A$118,197 to 13 workers (Aug 2026); modern slavery/wage-theft liability",
     "Medium", "Critical", "Critical (8)", "Enforce Employer Pays Principle; licensed P3MI only; audit recruitment chain.", "Hub operator; P3MI partner", "Existing"),
    ("E2", "Reputational and ethical", True, "Overstaying and cash work after arrival",
     "About 1,800 Indonesian unlawful non-citizens in Australia (Jun 2023); non-compliance risks sponsor sanctions",
     "Low", "Medium", "Low (2)", "Strong visa monitoring, pastoral care and clear PR pathway.", "Employers; Talent Hub", "Existing"),
    ("E3", "Reputational and ethical", True, "Fake recruiters using project name",
     "Widespread overseas job scams (KP2MI removed 7,907 fake job ads in 2026; DMW shut 5 firms)",
     "High", "Medium", "High (6)", "Use a single verified official recruitment channel and publish anti-scam warnings.", "Hub operator", "New"),
]

for r in R:
    assert r[5] in LIKELIHOOD and r[6] in IMPACT, r[0]

with open(OUT / "risk_register.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "group", "key_risk", "label", "risk", "likelihood", "impact", "rating_label", "score", "mitigation", "owner", "status"])
    for r in R:
        score = (LIKELIHOOD.index(r[5]) + 1) * (IMPACT.index(r[6]) + 1)
        w.writerow([r[0], r[1], r[2], r[3], r[4], r[5], r[6], r[7], score, r[8], r[9], r[10]])

print(f"wrote {len(R)} risks (all consolidated in §3) to {OUT / 'risk_register.csv'}")
