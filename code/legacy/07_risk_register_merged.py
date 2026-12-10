"""Merged WS2 Risk Register builder (R1-R27) — 10 December 2026.

Drop-in replacement for `code/pipeline/analysis/07_risk_register.py` in the public repository.
Merges:
  - Existing R1-R18 (with 9 Dec re-ratings on R5, R9, R11, R14, R15, R16 per Appendix A.6)
  - Team SharePoint P/M/O/E risk list (WS2_Risks.md, 10 Dec 2026):
      * 18 existing risks mapped 1-to-1 (P1=R1, P2=R2, P4=R3, P5=R4, P6=R5,
        M1=R6, M2=R7, M3=R8, M7=R9, M5=R10, M12=R11,
        O1=R12, O2=R13, O3=R14, O4=R15, O5=R16, E1=R17, E2=R18)
      * 9 new WS2 risks added as R19-R27 (P7, P8, P10, M8, M10, O7, O9, O10, E3)
      * O11 ("Evidence and data gaps") excluded from WS2 operational register and
        routed to WS1 Data Limitations (per teammate note).

Note: Uses public anonymized owner strings ("Talent Hub operator", "Developer")
so the local client-submission build can substitute client entity names
while keeping the public repository anonymized.

Run from repo root:
    python code/pipeline/analysis/07_risk_register.py
Outputs:
    data/outputs/risk/risk_register.csv
Then regenerate Figure 2.1 / 3.1:
    python code/report/figures.py   # chart 22 -> figures/5_risks/22_risk_matrix.png
"""
from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[2]
OUT_CSV = ROOT / "data" / "outputs" / "risk" / "risk_register.csv"

# Columns compatible with existing risk_register.csv + new traceability fields
FIELDNAMES = [
    "id",
    "team_code",
    "group",
    "main_report",
    "risk",
    "likelihood",
    "impact",
    "priority",
    "mitigation",
    "owner",
    "citations",
]

RISKS = [
    # --- Existing R1-R18 (aligned to Appendix A.6 + 9 Dec re-ratings) ---
    ("R1", "P1", "Policy and visa", "Yes",
     "The Core Skills Income Threshold (A$79,499 from 1 July 2026) excludes most entry-level roles",
     "High", "Medium", "No",
     "Use labour agreements and DAMAs, which allow concessions; target occupations on the Core Skills list; lead with care",
     "Talent Hub operator; employers", "[125][264]"),
    ("R2", "P2", "Policy and visa", "Yes",
     "Hospitality and trades sit outside first-priority visa processing, and offshore applicants rank below onshore ones",
     "High", "Medium", "No",
     "Weight the pilot to care (first priority); plan 6–8-month visa timelines for hospitality and welding; lodge decision-ready applications",
     "Talent Hub operator", "[42][21][260]"),
    ("R3", "P4", "Policy and visa", "Yes",
     "Migration policy tightens or election-driven cuts reduce temporary skilled intake (NOM forecast 245,000 in 2026–27; Opposition pledged caps)",
     "Medium", "Medium", "No",
     "Both major parties pledge to protect skilled, care and construction visas; land pilot arrivals ahead of election cycle; spread placements across streams",
     "Talent Hub operator", "[300][301]"),
    ("R4", "P5", "Policy and visa", "Yes",
     "Indonesia is added to the mandatory 482 skills-assessment list (IMMI 18/039)",
     "Low", "Low–medium", "No",
     "Keep pre-departure practical skills testing and MSA-ready documentation regardless",
     "Talent Hub", "[8][77]"),
    ("R5", "P6", "Policy and visa", "Yes",
     "A Certificate III completed in Indonesia is treated as an overseas qualification, so care graduates need a skills assessment",
     "High", "Low–medium", "No",
     "Budget A$545–595 assessments (6–12 weeks) with Community Work Australia or ANMAC; obtain written confirmation",
     "RTO partner", "[265][266]"),
    ("R6", "M1", "Market and employer", "Yes",
     "Few employers hire offshore, and demand for Indonesian workers is unproven (583 of 2,649 ACILA visas offshore to early 2025; JSA 2025 SID confirms onshore growth outpaces flat offshore grants)",
     "High", "High", "Yes",
     "Letters of intent before training starts; begin with employers already running offshore pipelines",
     "Talent Hub operator (employer engagement)", "[44][128]"),
    ("R7", "M2", "Market and employer", "Yes",
     "Competition from the Philippines, India and Nepal, which supply far more sponsored workers (Philippines 11.6x, India 38.7x Indonesia's employer-sponsored PRs in 2024–25)",
     "High", "Medium", "No",
     "Sell the assessment exemption, pre-tested cohorts and documented work experience as a complementary source country",
     "Talent Hub operator", "[3][10]"),
    ("R8", "M3", "Market and employer", "Yes",
     "New care partners must sign a tripartite union MoU (ANMF, HSU/HWU or UWU) before they can sponsor under ACILA",
     "Medium", "Low–medium", "No",
     "Partner first with the 11+ providers that already hold active aged care labour agreements on Home Affairs' 30 Sep 2026 register",
     "Talent Hub operator; care employers", "[5][130]"),
    ("R9", "M7", "Market and employer", "Yes",
     "Employers' labour agreements change or lapse: South West DAMA is not renewed beyond Dec 2026, affecting two shortlisted employers that hold other routes",
     "High", "Low–medium", "No",
     "Recheck the official Home Affairs list before each outreach wave; diversify across multiple DAMAs and national LAs",
     "Talent Hub operator", "[130][186]"),
    ("R10", "M5", "Market and employer", "Yes",
     "Single care partner dependency: ARRCS's Indonesian intake is tied to Talent Connect",
     "Medium", "High", "No",
     "Secure a second Tier-1 aged care agreement holder (BaptistCare, Estia, Opal, Calvary or Bupa) by February 2027",
     "Talent Hub operator", "[14]"),
    ("R11", "M12", "Market and employer", "Yes",
     "Japan's caregiver programs recruit from the same pool, including Fuji Academy in BSD City (600+ trainees sent by Oct 2025; 26,433 Indonesian SSW caregivers by June 2026)",
     "High", "Medium", "No",
     "Compete on pay and the direct 2-year route to permanent residence (ACILA 482 to 186); lead trades streams where Japan's intake is smaller",
     "Talent Hub operator", "[303][314]"),
    ("R12", "O1", "Operational", "Yes",
     "English proficiency: Indonesia scores 471 (low) on the EF EPI 2025",
     "High", "High", "Yes",
     "Build IELTS training into the curriculum; select at 5.0; lead with care, which has the lowest English bar",
     "Talent Hub; RTO partner", "[10]"),
    ("R13", "O2", "Operational", "Yes",
     "Candidates lack formal pay evidence (chefs, trades): 57.93% of Indonesian workers are informal (Aug 2026) and cash-paid work does not count",
     "High", "High", "Yes",
     "Require 12+ months on the developer's group or partner payroll before application",
     "Talent Hub; employers in Indonesia", "[79][284]"),
    ("R14", "O3", "Operational", "Yes",
     "No suitable licensed P3MI partner is secured; applying for a licence directly needs Rp6.5bn in capital and deposit",
     "Low", "High", "No",
     "Shortlist and partner with an existing licensed P3MI (many already operate)",
     "Talent Hub operator", "[117]"),
    ("R15", "O4", "Operational", "Yes",
     "Full foreign ownership of a vocational training provider in D-HUB SEZ is not confirmed in law; government guidance ties 100% SEZ education ownership to foreign universities meeting QS Top-100 and non-profit criteria",
     "High", "Low–medium", "No",
     "Confirm with Indonesian counsel before structuring the campus; fall back to a 67% IA-CEPA joint venture",
     "Developer; Indonesian counsel", "[268][112][323]"),
    ("R16", "O5", "Operational", "Yes",
     "Carpentry skills mismatch: Australian residential work is mainly timber framing, Indonesian construction mainly masonry",
     "High", "Low–medium", "No",
     "Defer carpenters to 2028; limit to Route B with framing-specific gap training or prefab-framing sponsors",
     "RTO partner", "[320]"),
    ("R17", "E1", "Worker protection", "Yes",
     "Recruitment debt, fee recovery and exploitation (Aug 2026 ABF sanction A$118,197 on NSW aged care provider; wage theft criminalised; proposed failure-to-prevent modern slavery offence)",
     "Medium", "High", "No",
     "Employer-paid model; licensed P3MI partner only; audit recruitment chain",
     "Talent Hub operator; P3MI partner", "[299][306][307][330][331][332][333][334]"),
    ("R18", "E2", "Worker protection", "Yes",
     "Overstaying and cash work after arrival (~1,800 Indonesian unlawful non-citizens at 30 June 2023)",
     "Low", "Low–medium", "No",
     "Pastoral care; visa compliance support; a clear route to permanent residence",
     "Employers; Talent Hub (pre-departure)", "[321]"),

    # --- New WS2 Risks R19-R27 merged from team SharePoint list (10 Dec 2026) ---
    ("R19", "P7", "Policy and visa", "No",
     "Skills-assessment processing delays and fee increases at TRA, Community Work Australia or ANMAC",
     "Medium", "Medium", "No",
     "Build 6–12 week assessment buffers into cohort timelines; review authority fees annually",
     "Talent Hub; RTO partner", "[29][163][265][266]"),
    ("R20", "P8", "Policy and visa", "Yes",
     "Indonesian regulatory change: amendments to Law 18/2017, KP2MI reforms or sector moratoriums disrupt outbound placement",
     "Medium", "High", "No",
     "Retain Indonesian legal counsel; maintain active engagement with KP2MI",
     "Talent Hub operator; Indonesian counsel", "[117][122][306][307]"),
    ("R21", "P10", "Policy and visa", "No",
     "Sponsor compliance burden, labour market testing and rising onshore visa charges (A$1,500 onshore charge in 2026) deter smaller employers",
     "Medium", "Medium", "No",
     "Provide employer compliance toolkits and templates; prioritise experienced accredited sponsors and labour-agreement holders",
     "Talent Hub operator; employers", "[344][345][346]"),
    ("R22", "M8", "Market and employer", "Yes",
     "Employer financial strain limits willingness to pay upfront training and relocation costs (aged care margins under pressure despite ~A$3m/day agency-staff spend)",
     "High", "Medium", "No",
     "Prioritise financially stronger national providers; benchmark fees against avoided agency-staffing costs",
     "Talent Hub operator", "[340][341]"),
    ("R23", "M10", "Market and employer", "No",
     "Post-arrival turnover, regional housing shortages and sponsor switching (27% rural aged care turnover; 2024 visa mobility reforms allow 180 days to switch sponsor)",
     "High", "Medium", "No",
     "Embed regional accommodation planning, pastoral care and a clear 2-year PR retention track",
     "Talent Hub operator; employers", "[338][339][340][342][343]"),
    ("R24", "O7", "Operational", "No",
     "Program timeline slippage: comparable offshore pipelines took 12–24 months from setup to first arrivals",
     "High", "Medium", "No",
     "Separate cohort enrolment targets from Australian arrival targets; start outreach in Dec 2026",
     "Talent Hub operator", "[14][21]"),
    ("R25", "O9", "Operational", "No",
     "Assessor document verification rules for Indonesian certificates, employment letters and payroll records remain ambiguous until tested",
     "Medium", "High", "No",
     "Obtain written checklists and pre-vetted sample templates from CWA, ANMAC and TRA before Cohort 1 enrolment",
     "Talent Hub; RTO partner", "[79][265][266][284]"),
    ("R26", "O10", "Operational", "No",
     "Care worker pre-departure screening delays (Indonesian SKCK police checks, NDIS Worker Screening, health medicals)",
     "Medium", "Low–medium", "No",
     "Initiate police, medical and NDIS screening midway through training rather than post-graduation",
     "Talent Hub", "[265]"),
    ("R27", "E3", "Worker protection", "No",
     "Fake recruiters and social-media job scams misuse the Talent Hub brand (KP2MI removed 7,907 fake job ads in 2026; Philippines DMW shut 5 firms over illegal Australia recruitment)",
     "High", "Medium", "No",
     "Operate a single official application channel; publish zero-fee applicant notices and report impersonators to KP2MI",
     "Talent Hub operator", "[335][336][337]"),
]


def main() -> None:
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(FIELDNAMES)
        writer.writerows(RISKS)
    print(f"Wrote {len(RISKS)} merged WS2 risks to {OUT_CSV}")
    priorities = [r[0] for r in RISKS if r[7] == "Yes"]
    main_cnt = sum(1 for r in RISKS if r[3] == "Yes")
    print(f"Priority (High/High): {priorities} | Main-report highlighted: {main_cnt}/{len(RISKS)}")


if __name__ == "__main__":
    main()
