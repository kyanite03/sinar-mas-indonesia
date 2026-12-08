"""
Step 2 - DAMA opportunity analysis.

Tests whether Designated Area Migration Agreements (DAMAs) give a usable
migration pathway for occupations that are not on the Core Skills
Occupation List (CSOL), with a focus on heavy equipment.

Inputs are recorded by hand from each DAMA's published occupation list and
from government sources (see docs/SOURCES.md). The script applies four
pass/fail gates, calculates an indicative ranking score and writes:

    data/outputs/dama/dama_master.csv
    data/outputs/dama/occupation_dama_penetration.csv
    data/outputs/dama/dama_vacancy_analysis.csv
    data/outputs/dama/high_potential_dama_occupations.csv
    data/outputs/dama/dama_combined.csv       (the four tables joined: one row per occupation)
"""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parents[2] / "data" / "outputs" / "dama"
OUT.mkdir(parents=True, exist_ok=True)


def write_csv(name, header, rows):
    with open(OUT / name, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)


# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------

# The 13 DAMAs: region, Designated Area Representative (DAR), list version,
# English concession, salary concession, age concession, PR pathway,
# status note, capacity note, source.
DAMAS = [
 # region, DAR, list_version, english, salary, age, pr, status_note, annual_cap_note, source
 ("Adelaide City (SA)", "Skilled & Business Migration SA", "Nov 2026 (via asiapacificgroup)", "Per occupation", "Per occupation", "Up to 55", "ENS 186", "Runs to 31 Jan 2027", "n/a", "migration.sa.gov.au; asiapacificgroup.com"),
 ("East Kimberley / Kimberley (WA)", "East Kimberley CCI", "v6.1, 24 Oct 2025", "Per occupation", "Per occupation", "Up to 55", "ENS 186", "Renamed Kimberley DAMA Dec 2023", "n/a", "ekcci.com.au occupation list v6.1"),
 ("Far North Queensland (QLD)", "Cairns Chamber of Commerce", "v7.7, 23 Jul 2026", "Per occupation", "Per occupation (TSMIT/CSIT)", "Up to 55 (SESR/ENS)", "ENS 186", "Effective 22 Mar 2025; 226 entries", "n/a", "cairnschamber.com.au FNQ list v7.7"),
 ("Goulburn Valley (VIC)", "Greater Shepparton City Council", "2025 approved list (Aug 2026 update exists)", "Per occupation", "Per occupation", "Per occupation", "Per occupation", "139 entries", "n/a", "gvdama.com.au 2025 list; oneuedu"),
 ("Great South Coast (VIC)", "Warrnambool City Council", "Website table", "Some occupations", "Per occupation", "Up to 55", "Per occupation", "113 occupations; extended for 7th year", "~100 endorsed workers/yr under previous agreement (limit reached 2 yrs running)", "gscdama.warrnambool.vic.gov.au"),
 ("Northern Territory", "NT Government (MigrationNT)", "NT DAMA III (325 occupations)", "Per occupation", "85% of CSIT where NT market rate below CSIT", "Up to 55 (50 for SL5)", "ENS 186 after 2 yrs in NT", "Executed 19 Mar 2025", "Up to 1,500 nominations/yr", "dtbar.nt.gov.au; workvisalawyers.com.au"),
 ("Orana (NSW)", "RDA Orana", "Apr 2024 list (+2025 endorsement form)", "Per occupation", "Per occupation", "Up to 55 (50 for SL5)", "TSS/SID to ENS", "~129-131 occupations; covers Orana, Central West, Murray, Riverina", "n/a", "rdaorana.org.au; rdamurray.org.au"),
 ("Pilbara (WA)", "RDA Pilbara", "Dec 2024 (146 occupations)", "Per occupation", "Per occupation (TSMIT/CSIT)", "Up to 55", "SESR PR pathway", "NO FIFO/DIDO - positions must live and work in Karratha, Port Hedland or East Pilbara", ">1,720 workers endorsed to Jul 2025", "rdapilbara.org.au; rda.gov.au case study"),
 ("South Australia Regional", "Skilled & Business Migration SA", "Nov 2026 (322 entries)", "Per occupation", "Per occupation", "Up to 55", "ENS 186", "Runs to 31 Jan 2027", "n/a", "migration.sa.gov.au; asiapacificgroup.com"),
 ("South West (WA)", "Shire of Dardanup", "Aug 2024 list", "Per occupation", "Per occupation", "Up to 55", "Yes", "NOT renewed beyond Dec 2026 - transitions to WA DAMA", "n/a", "dardanup.wa.gov.au; harvey.wa.gov.au"),
 ("Goldfields (WA)", "City of Kalgoorlie-Boulder", "Jan 2025 list (~145 occupations)", "Per occupation", "Per occupation", "Up to 50/55", "Yes", "Extended to 31 Dec 2026 only", "500 nominations in Year 2 (historic)", "ckb.wa.gov.au; migratio.com.au"),
 ("Townsville North Queensland (QLD)", "Townsville Enterprise", "Jun 2025 list (~209-214 occupations)", "Per occupation", "10% TSMIT reduction for some", "Up to 55", "Per occupation", "TNQ DAMA v2 from 10 Feb 2025", "n/a", "townsvilleenterprise.com.au Jun 2025 list"),
 ("Western Australia (statewide)", "DTWD Migration Services", "Live list read Oct-Nov 2026 (358 regional / 271 Perth)", "IELTS 5.0 for SL3-4 (not client-facing/WHS roles)", "No reduction - must meet TSMIT/CSIT ($79,423 from Jul 2026)", "Up to 55", "186 after 2 yrs regional / 3 yrs Perth", "Regional DAMA must be used first where occupation is on it", "Perth capped at 50% allocation", "migration.wa.gov.au; migratio.com.au; migrationdreamz.com.au"),
]

# Short names, in the same order as DAMAS.
DAMA_NAMES = ["Adelaide City", "Kimberley", "FNQ", "Goulburn Valley", "Great South Coast",
              "NT", "Orana", "Pilbara", "SA Regional", "South West", "Goldfields",
              "Townsville", "WA DAMA"]

# Focus occupations: name, ANZSCO code, skill level, and whether each DAMA
# lists it (Y = listed, N = not listed, ? = not verified).
OCCUPATIONS = [
 ("Earthmoving Plant Operator (General)","721211",4,{"FNQ":"Y","NT":"Y","Orana":"Y","Pilbara":"Y","South West":"Y","Goldfields":"Y","Kimberley":"Y","Goulburn Valley":"Y","WA DAMA":"Y (regional only)","SA Regional":"N","Adelaide City":"N","Townsville":"N","Great South Coast":"?"}),
 ("Excavator Operator","721214",4,{"NT":"Y","Pilbara":"Y","South West":"Y","Kimberley":"Y","WA DAMA":"Y (regional only)","Orana":"Y","FNQ":"N","Goldfields":"N","SA Regional":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Loader Operator","721216",4,{"South West":"Y","Pilbara":"Y","Goldfields":"Y","Kimberley":"Y","WA DAMA":"Y (regional only)","Orana":"Y","NT":"N","FNQ":"N","SA Regional":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Backhoe Operator","721212",4,{"South West":"Y","Pilbara":"Y","SA Regional":"Y","WA DAMA":"Y (regional only)","Orana":"Y","NT":"N","FNQ":"N","Goldfields":"N","Kimberley":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"N?","Great South Coast":"?"}),
 ("Bulldozer Operator","721213",4,{"Orana":"Y","WA DAMA":"Y (regional only)","NT":"N","FNQ":"N","Pilbara":"N","South West":"N","Goldfields":"N","Kimberley":"N","SA Regional":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Grader Operator","721215",4,{"WA DAMA":"Y (Perth + regional)","NT":"N","FNQ":"N","Orana":"N","Pilbara":"N","South West":"N","Goldfields":"N","Kimberley":"N","SA Regional":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Driller","712211",4,{"Orana":"Y","South West":"Y","Goldfields":"Y","Townsville":"Y","SA Regional":"Y","WA DAMA":"Y (Perth + regional)","NT":"N","FNQ":"N","Pilbara":"N","Kimberley":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Scaffolder","821712",4,{"Pilbara":"Y","Goldfields":"Y","WA DAMA":"Y (regional only)","NT":"N","FNQ":"N","Orana":"N","South West":"N","Kimberley":"N","SA Regional":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Steel Fixer","821713",4,{"South West":"Y","Pilbara":"Y","SA Regional":"Y","WA DAMA":"Y (regional only)","NT":"N","FNQ":"N","Orana":"N","Goldfields":"N","Kimberley":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Road Traffic Controller","899923",5,{"Pilbara":"Y","NT":"Y","FNQ":"N","Orana":"N","South West":"N","Goldfields":"N","Kimberley":"N","SA Regional":"N","Townsville":"N","WA DAMA":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Aged or Disabled Carer","423111",4,{"FNQ":"Y","NT":"Y","Orana":"Y","Pilbara":"Y","South West":"Y","Goldfields":"Y","Kimberley":"Y","Townsville":"Y","SA Regional":"Y","WA DAMA":"Y (Perth + regional)","Goulburn Valley":"Y","Great South Coast":"Y","Adelaide City":"N"}),
 ("Bus Driver","731211",4,{"NT":"Y","Pilbara":"Y","Kimberley":"Y","FNQ":"N (731212 Charter/Tour only)","WA DAMA":"N (731212 regional only)","Orana":"N","South West":"N","Goldfields":"N","SA Regional":"N","Townsville":"N","Adelaide City":"N","Goulburn Valley":"?","Great South Coast":"?"}),
 ("Truck Driver (General)","733111",4,{"FNQ":"Y","NT":"Y","Orana":"Y","Pilbara":"Y","South West":"Y","Goldfields":"Y","Kimberley":"Y","Townsville":"Y","SA Regional":"Y","WA DAMA":"Y (Perth + regional)","Goulburn Valley":"Y","Great South Coast":"Y (per JSA CSOL submission)","Adelaide City":"N"}),
]

# Demand, visa-grant and employer evidence gathered for the focus occupations.
EVIDENCE = [
 ("Earthmoving Plant Operator (General)","National","Unit group 7212 employment 51,400; JSA lists +300 annual employment growth","JSA occupation profile 7212","DAMA labour agreements held by: Burgess Earthmoving (Orana), Multiquip Aggregates (Orana), Corps Earthmoving (Pilbara), Busselton Civil & Plant Hire (South West), ETS Earthworks (WA DAMA), Dolan Civil (NT), Wombarra Civil Construction (NT), General Excavators (NT DAMA III), Neill Earthmoving (DAMA, Jun 2026), N.T. Excavation & Demolition (NT)","oneuedu.com labour agreement register (mirrors Home Affairs list)"),
 ("Excavator Operator","NT (Alice Springs)","Sponsored excavator/plant operator ad (482/186), $75-85k, Jan 2026","visasponsor.jobs - APJ Concrete","Same civil/earthmoving DAMA holders as above","oneuedu.com"),
 ("Excavator / Loader / Dozer / Grader","Goldfields (Kalgoorlie)","Residential (non-FIFO) operator roles advertised","employmenthero - Hampton Mining & Civil","Most Goldfields operator ads are FIFO ex Perth","seek.com.au search pages"),
 ("Excavator / Dozer / Loader / Grader","Pilbara","Large volume of operator ads, but mostly FIFO/casual shutdown roles","seek / careerone / indeed","Pilbara DAMA bars FIFO/DIDO roles, so most mining operator demand cannot use it","rdapilbara.org.au employer eligibility"),
 ("Truck Driver (General)","Pilbara","37 truck drivers endorsed by Apr 2024 (of 634 total endorsements)","RDA Pilbara CEO update Apr 2024","On 12 of 13 DAMAs; ATA cites ~28,000 unfilled truck driver roles nationally","JSA CSOL submissions (ATA, ALC)"),
 ("Aged or Disabled Carer","National (all LA types)","401 Labour Agreement 482 grants FY2024-25 (+336 Nursing Support Worker, +1,003 Personal Care Assistant)","JSA 2025 Skills in Demand report, Table 8","Aged Care Industry Labour Agreements: 2,649 visas in first 18 months, only 583 to offshore applicants","The Weekly SOURCE citing Home Affairs"),
 ("All Machinery Operators & Drivers (ANZSCO major group 7)","National","Only 290 primary 482 grants in FY2024-25 across all streams and nationalities (0.4% of 68,200)","Home Affairs Temporary Resident (Skilled) report 30 Jun 2025, Table 1.12","Skill level 4: 2,970 grants; Indonesia: 1,180 primary 482 grants (all occupations)","Home Affairs"),
 ("All occupations","National","Labour Agreement stream 482 grants: 2,641 (FY23), 4,267 (FY24), 5,654 (FY25)","JSA 2025 SID report","3,263 businesses held active DAMA agreements (Feb 2026); 5,771 labour agreements total (Jul 2026)","visaplan.au / RACC summarising Home Affairs list"),
]

# Assessment per occupation: demand, growth and training feasibility ratings
# (H/M/L), migration type, gate results G1-G4, and a note.
ASSESSMENT = {
 "Earthmoving Plant Operator (General)":("H","M","H","B - DAMA","Pass","Partial","Partial","Pass","Best heavy-equipment candidate; NT Type H needs Cert III + 1 yr post-qual experience, or 2 yrs overseas experience"),
 "Excavator Operator":("H","M","H","B - DAMA","Pass","Partial","Partial","Pass","Not on FNQ, TNQ, Goldfields or SA lists; WA DAMA regional only"),
 "Loader Operator":("M","M","H","B - DAMA","Pass","Unverified","Unverified","Pass","Mostly WA DAMAs; WA regional DAMAs (South West, Goldfields) expire Dec 2026"),
 "Backhoe Operator":("M","M","H","B - DAMA","Pass","Unverified","Unverified","Pass","Mainly civil construction / councils"),
 "Bulldozer Operator":("M","M","H","D - No scalable pathway","Fail","Unverified","Unverified","Pass","Only Orana + WA DAMA (regional)"),
 "Grader Operator":("M","M","M","D - No scalable pathway","Fail","Unverified","Unverified","Partial","WA DAMA only"),
 "Driller":("M","M","M","B - DAMA","Pass","Unverified","Unverified","Partial","Mining/exploration; needs drilling experience"),
 "Scaffolder":("M","M","M","B - DAMA (WA only)","Pass","Unverified","Unverified","Partial","High Risk Work Licence must be gained in Australia; all 3 DAMAs are in WA"),
 "Steel Fixer":("M","M","H","B - DAMA","Pass","Unverified","Unverified","Pass","South West, Pilbara, SA Regional, WA DAMA"),
 "Road Traffic Controller":("L","M","M","D - No scalable pathway","Fail","Unverified","Unverified","Partial","Skill level 5, low wage; state traffic-control tickets"),
 "Aged or Disabled Carer":("H","H","M","C - Labour Agreement (ILA) + DAMA","Pass","Pass","Pass","Partial","Strongest pathway overall, but labour agreement visas mostly go to people already in Australia; WA English concession excludes client-facing roles"),
 "Bus Driver":("L","L","L","D - No scalable pathway","Pass (3)","Unverified","Unverified","Fail","Needs Australian licence + passenger accreditation"),
 "Truck Driver (General)":("H","L","L","B - DAMA","Pass","Pass","Partial","Partial/Fail","On 12 DAMAs, but Australian heavy-vehicle licences generally can't be converted from Indonesian ones; MC licence requires holding HR/HC first"),
}

RATING_POINTS = {"H": 90, "M": 60, "L": 30}
RATING_LABEL = {"H": "High", "M": "Medium", "L": "Low"}
VERDICT_ORDER = {"PASS": 3, "CONDITIONAL": 2, "UNPROVEN": 1, "FAIL": 0}


# ---------------------------------------------------------------------------
# Rules
# ---------------------------------------------------------------------------

def penetration_band(n):
    """Group the number of DAMAs listing an occupation into a band."""
    if n == 0:
        return "None"
    if n == 1:
        return "Localised (1)"
    if n <= 4:
        return "Multiple regional (2-4)"
    if n <= 8:
        return "Repeated national regional (5-8)"
    return "Systemic (9+)"


def gate_verdict(gates):
    """PASS if all gates pass, FAIL if any fails, CONDITIONAL if at least two
    pass and none are unverified, otherwise UNPROVEN."""
    if all(g.startswith("Pass") for g in gates):
        return "PASS"
    if any(g.startswith("Fail") for g in gates):
        return "FAIL"
    if sum(g.startswith("Pass") for g in gates) >= 2 and "Unverified" not in gates:
        return "CONDITIONAL"
    return "UNPROVEN"


def opportunity_score(demand, n_damas, growth, feasibility):
    """Indicative 0-100 ranking score. Only compares occupations within the
    same verdict; the gates decide viability."""
    penetration = n_damas / len(DAMAS) * 100
    return round(0.35 * RATING_POINTS[demand] + 0.25 * penetration
                 + 0.25 * RATING_POINTS[growth] + 0.15 * RATING_POINTS[feasibility], 1)


# ---------------------------------------------------------------------------
# Stage 1: DAMA master list (one row per DAMA x occupation it lists)
# ---------------------------------------------------------------------------

master = []
for (region, dar, version, english, salary, age, pr, status, capacity, source), short in zip(DAMAS, DAMA_NAMES):
    for occupation, code, skill, presence in OCCUPATIONS:
        listed = presence.get(short, "?")
        if listed.startswith("N") and not listed.startswith("N?"):
            continue
        master.append([region, dar, version, occupation, code, skill, listed,
                       english, salary, age, pr, status, capacity, source])

write_csv("dama_master.csv",
          ["dama_region", "dar", "list_version", "occupation", "anzsco", "skill_level", "present",
           "english_concession_policy", "salary_concession_policy", "age_concession", "pr_pathway",
           "dama_status_note", "capacity_note", "source"],
          master)

# ---------------------------------------------------------------------------
# Stage 2: penetration (how many DAMAs list each occupation)
# ---------------------------------------------------------------------------

n_damas = {}
penetration = []
for occupation, code, skill, presence in OCCUPATIONS:
    listed_in = [d for d in DAMA_NAMES if presence.get(d, "?").startswith("Y")]
    unverified = [d for d in DAMA_NAMES if presence.get(d, "?") in ("?", "N?")]
    n_damas[occupation] = len(listed_in)
    penetration.append([occupation, code, "No (CSOL, 456-458 occupations; verify on legislation.gov.au)",
                        len(listed_in), len(unverified), "; ".join(listed_in), penetration_band(len(listed_in))]
                       + [presence.get(d, "?") for d in DAMA_NAMES])

write_csv("occupation_dama_penetration.csv",
          ["occupation", "anzsco", "on_csol", "number_of_damas_confirmed", "unverified_damas",
           "damas_present_in", "penetration_band"] + DAMA_NAMES,
          penetration)

# ---------------------------------------------------------------------------
# Stage 3: demand and employer evidence
# ---------------------------------------------------------------------------

write_csv("dama_vacancy_analysis.csv",
          ["occupation", "region", "demand_or_vacancy_evidence", "evidence_source",
           "employer_or_capacity_evidence", "employer_source"],
          EVIDENCE)

# ---------------------------------------------------------------------------
# Stage 4: gates, verdict and score
# ---------------------------------------------------------------------------

results = []
for occupation, code, skill, presence in OCCUPATIONS:
    demand, growth, feasibility, migration, g1, g2, g3, g4, note = ASSESSMENT[occupation]
    n = n_damas[occupation]
    results.append([occupation, code, RATING_LABEL[demand], n, RATING_LABEL[growth], migration,
                    RATING_LABEL[feasibility], g1, g2, g3, g4, gate_verdict([g1, g2, g3, g4]),
                    opportunity_score(demand, n, growth, feasibility), note])

results.sort(key=lambda r: (-VERDICT_ORDER[r[11]], -r[12]))

write_csv("high_potential_dama_occupations.csv",
          ["occupation", "anzsco", "vacancies_demand_proxy", "number_of_damas", "growth", "migration_type",
           "academy_feasibility", "G1_pathway", "G2_proof_of_use", "G3_employer_pull",
           "G4_academy_feasibility", "gate_verdict", "dama_opportunity_score_indicative", "notes"],
          results)

for r in results:
    print(f"{r[0]:<40} DAMAs={r[3]:<3} {r[11]:<12} score={r[12]}")


# ==================================================================================================
# Combine the outputs above into one table (dama_combined.csv): gate results, score, evidence and
# a Y/N/? column for each DAMA.
# ==================================================================================================
DATA = OUT

DAMA_NAMES = ["Adelaide City", "Kimberley", "FNQ", "Goulburn Valley", "Great South Coast",
              "NT", "Orana", "Pilbara", "SA Regional", "South West", "Goldfields",
              "Townsville", "WA DAMA"]


def read_csv(name):
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


results = read_csv("high_potential_dama_occupations.csv")      # already ranked
penetration = {r["occupation"]: r for r in read_csv("occupation_dama_penetration.csv")}
evidence = read_csv("dama_vacancy_analysis.csv")


def evidence_for(occupation):
    """Join all evidence rows that mention the occupation (matched on its first word)."""
    hits = [e for e in evidence
            if e["occupation"] == occupation or occupation.split()[0] in e["occupation"]]
    demand = " | ".join(f'{e["region"]}: {e["demand_or_vacancy_evidence"]} [{e["evidence_source"]}]' for e in hits)
    employer = " | ".join(f'{e["employer_or_capacity_evidence"]} [{e["employer_source"]}]' for e in hits)
    return demand, employer


columns = ["rank", "occupation", "anzsco", "gate_verdict", "dama_opportunity_score_indicative",
           "number_of_damas", "unverified_damas", "penetration_band", "damas_present_in", "on_csol",
           "migration_type", "vacancies_demand_proxy", "growth", "academy_feasibility",
           "G1_pathway", "G2_proof_of_use", "G3_employer_pull", "G4_academy_feasibility", "notes",
           "demand_evidence", "employer_evidence"] + [f"dama_{d}" for d in DAMA_NAMES]

rows = []
for rank, result in enumerate(results, 1):
    pen = penetration[result["occupation"]]
    demand, employer = evidence_for(result["occupation"])
    row = {"rank": rank, "unverified_damas": pen["unverified_damas"],
           "penetration_band": pen["penetration_band"], "damas_present_in": pen["damas_present_in"],
           "on_csol": pen["on_csol"], "demand_evidence": demand, "employer_evidence": employer}
    row.update({k: result[k] for k in columns if k in result})
    row.update({f"dama_{d}": pen[d] for d in DAMA_NAMES})
    rows.append(row)

with open(DATA / "dama_combined.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()
    writer.writerows(rows)

print(f"Wrote {len(rows)} occupations to dama_combined.csv")
