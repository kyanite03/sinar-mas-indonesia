"""Employer scoring additions & updates for `code/data_pipeline/analysis/04_employers.py` (10 Dec 2026).

All labour agreements and DAMAs verified against:
    data/australia/home-affairs/labour_agreements_current_2026-09-30.json (6,382 records)

Appendix E.4 exact weighted scoring formula (calibrated to Programmed=96, Accor=94,
Civmec=92, ARRCS=91, Curtin=71):
    score = (0.25*D + 0.25*S + 0.20*C + 0.20*O + 0.10*SEA) * 20
          = 5*D + 5*S + 4*C + 4*O + 2*SEA
Tier cutoffs:
    Tier 1: >= 90
    Tier 2: 70-89
    Tier 3: < 70 (or manual override, e.g., Curtin Heritage Living=71 -> Tier 3 onshore only;
            Austal=79 -> Tier 3 no LA + defence vetting)
"""


TIER_LABELS = {
    1: "Tier 1 - contact first",
    2: "Tier 2 - contact next",
    3: "Tier 3 - monitor",
}

# Explicit manual tier overrides reconciled with 04_employers.py (TIER dict):
# both Curtin Heritage Living (score 71) and Austal Australia (score 79) score in the 70-89 band
# but are overridden to Tier 3 for structural recruitment barriers documented below.
TIER_OVERRIDES = {
    "Curtin Heritage Living": (3, "Onshore hires only reported at 1-yr mark; small Perth footprint"),
    "Austal Australia": (3, "No AU labour agreement; defence security vetting barrier"),
}


def score_employer(d: int, s: int, c: int, o: int, sea: int) -> int:
    sc = 5 * d + 5 * s + 4 * c + 4 * o + 2 * sea
    assert 20 <= sc <= 100, f"Employer score out of [20, 100]: {sc}"
    return sc


def assign_tier(score: int, employer: str = "", override: int | None = None) -> int:
    if override is not None:
        return override
    if employer in TIER_OVERRIDES:
        return TIER_OVERRIDES[employer][0]
    if score >= 90:
        return 1
    if score >= 70:
        return 2
    return 3


# 1. ALL 13 AGED CARE EMPLOYERS (Unskilled stream — replaces "Not scored" for 11 of 13)
AGED_CARE_SCORED = [
    dict(employer="BaptistCare (NSW/ACT, WA)", legal_entity="BAPTISTCARE NSW & ACT; BAPTISTCARE WA LIMITED",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (NSW/ACT 2024–29); Industry - Aged Care (WA 2025–30)",
         d=5, s=5, c=4, o=5, sea=4, tier_override=None,
         notes="12,000+ staff post-merger; Filipino & Indonesian staff in Modern Slavery Statement [132][133]"),
    dict(employer="Estia Health", legal_entity="ESTIA INVESTMENTS PTY. LTD.",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2024–29); SA Regional DAMA (2022–27); Company Specific (2024–29); Skilled Refugee Pilot (2024–29)",
         d=5, s=5, c=4, o=5, sea=4, tier_override=None,
         notes="Major upgrade from long-list: ~100 homes, 4 active agreements, 20 Indonesia-linked LinkedIn staff [201]"),
    dict(employer="Opal HealthCare", legal_entity="DPG SERVICES PTY LTD",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2024–29); South West DAMA (2024–29; ends Dec 2026)",
         d=5, s=5, c=5, o=4, sea=3, tier_override=None,
         notes="~150 homes; 220 sponsorships in 2025 (mostly nurses [135][136]); confirm offshore Cert III carer use"),
    dict(employer="Calvary", legal_entity="LITTLE COMPANY OF MARY HEALTH CARE LIMITED",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2024–29); Skilled Refugee Pilot (2026–31)",
         d=5, s=5, c=4, o=5, sea=3, tier_override=None,
         notes="~57+ aged care homes nationally; international recruitment page [137]; 14 Indonesia-linked LinkedIn staff"),
    dict(employer="ARRCS", legal_entity="AUSTRALIAN REGIONAL AND REMOTE COMMUNITY SERVICES LIMITED",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2026–31); NT DAMA (2022–27)",
         d=4, s=5, c=4, o=5, sea=5, tier_override=None,
         notes="Existing scored benchmark (91, Tier 1); proven Indonesian nurse-to-carer pipeline via Talent Connect [14]"),
    dict(employer="Bupa Aged Care", legal_entity="Bupa Aged Care Australia Pty Ltd",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2024–29); FNQ DAMA (2023–28); Great South Coast DAMA (2024–29); SA Regional DAMA (2024–29)",
         d=5, s=5, c=4, o=5, sea=2, tier_override=None,
         notes="Major upgrade from long-list: ~60 homes, 4 active sponsorship agreements across national ACILA + 3 DAMAs"),
    dict(employer="Lutheran Aged Care Albury", legal_entity="Lutheran Aged Care Albury",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2023–28); Orana DAMA (2026–31)",
         d=3, s=5, c=3, o=5, sea=5, tier_override=None,
         notes="Dual LA confirmed (replaces 'to confirm'); 26 Filipino recruits via Groworx [139][140]"),
    dict(employer="Catholic Healthcare", legal_entity="CATHOLIC HEALTHCARE LIMITED",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2026–31); Orana DAMA (2024–29)",
         d=4, s=5, c=3, o=5, sea=2, tier_override=None,
         notes="~40+ homes NSW/QLD; brand-new ACILA signed 28 Aug 2026"),
    dict(employer="Uniting NSW/ACT", legal_entity="UNITING (NSW.ACT)",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2023–28)",
         d=4, s=4, c=4, o=5, sea=2, tier_override=None,
         notes="~70 aged care homes NSW/ACT; active ACILA"),
    dict(employer="Southern Cross Care (SA/NT/VIC)", legal_entity="SOUTHERN CROSS CARE (SA, NT & VIC) INCORPORATED",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="NT DAMA (2023–28); SA Regional DAMA (2026–31)",
         d=4, s=4, c=3, o=5, sea=4, tier_override=None,
         notes="Filipino sponsorship case study [203]; sibling entities SCC NSW&ACT and SCC QLD hold ACILA"),
    dict(employer="IRT (Illawarra Retirement Trust)", legal_entity="ILLAWARRA RETIREMENT TRUST",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2024–29)",
         d=4, s=4, c=3, o=5, sea=2, tier_override=None,
         notes="NSW/ACT/QLD community NFP; active ACILA; 7 overseas-qualified nurses in 2024–25 [199]"),
    dict(employer="Curtin Heritage Living", legal_entity="CURTIN HERITAGE LIVING INC.",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2023–28)",
         d=3, s=4, c=3, o=5, sea=2, tier_override=3,
         notes="Existing scored benchmark (71, Tier 3 override: onshore hires only, small Perth footprint)"),
    dict(employer="Indochinese Aged Care", legal_entity="INDOCHINESE AGED CARE LIMITED",
         occupations="Aged and Disabled Carers; Personal Care Workers",
         agreements="Industry - Aged Care (2024–29)",
         d=2, s=4, c=2, o=5, sea=4, tier_override=None,
         notes="Small SE Asian CALD provider (Bonnyrigg, NSW); active ACILA; low cohort capacity"),
]

# 2. NEW UNMAPPED / THIN TRADES EMPLOYERS (Skilled stream — all LA/DAMAs verified at 30 Sep 2026)
NEW_TRADES_EMPLOYERS = [
    # Metal Fitters & Machinists (previously 0 mapped)
    dict(employer="WesTrac Pty Ltd", sector="OEM mining dealer (Cat)",
         occupations="Metal Fitters and Machinists; Motor Mechanics (Heavy Diesel)", entry_route="B only",
         agreements="WA DAMA (2025–30); Goldfields DAMA (2023–28)", d=5, s=5, c=4, o=5, sea=2),
    dict(employer="Monadelphous Group Limited", sector="Mining & industrial maintenance",
         occupations="Metal Fitters and Machinists; Welders and Fabricators", entry_route="B only",
         agreements="Goldfields DAMA (2025–30)", d=5, s=5, c=4, o=5, sea=2),
    dict(employer="Mineral Resources Limited", sector="Mining & mining services",
         occupations="Metal Fitters and Machinists; Motor Mechanics (Heavy Diesel)", entry_route="B only",
         agreements="Company Specific (2024–29)", d=5, s=5, c=4, o=4, sea=2),
    dict(employer="Altrad Services Pty Ltd", sector="Industrial maintenance",
         occupations="Metal Fitters and Machinists; Welders and Fabricators", entry_route="B only",
         agreements="WA DAMA (2025–30); NT DAMA (2025–30)", d=4, s=5, c=4, o=5, sea=2),
    dict(employer="Hofmann Engineering Pty Ltd", sector="Heavy precision engineering",
         occupations="Metal Fitters and Machinists", entry_route="B only",
         agreements="WA DAMA (2026–31)", d=4, s=5, c=3, o=5, sea=2),
    dict(employer="Weir Minerals Australia Ltd", sector="Mining equipment OEM",
         occupations="Metal Fitters and Machinists", entry_route="B only",
         agreements="Goldfields DAMA (2026–31)", d=4, s=5, c=3, o=5, sea=2),
    dict(employer="Liebherr-Australia Pty. Ltd.", sector="Mining equipment OEM",
         occupations="Metal Fitters and Machinists; Motor Mechanics (Heavy Diesel)", entry_route="B only",
         agreements="Adelaide City Tech DAMA (2023–28); SA Regional DAMA (2023–28)", d=4, s=5, c=3, o=5, sea=2),
    dict(employer="Sandvik Mining and Construction Australia", sector="Mining equipment OEM",
         occupations="Metal Fitters and Machinists", entry_route="B only",
         agreements="Orana DAMA (2024–29)", d=4, s=4, c=3, o=5, sea=2),

    # Painters (previously 0 mapped)
    dict(employer="Higgins Coatings Pty Ltd", sector="Commercial painting (25+ branches)",
         occupations="Painters", entry_route="B or C",
         agreements="Townsville DAMA (2024–29)", d=5, s=5, c=4, o=5, sea=1),
    dict(employer="Benchmark Painting Pty Ltd", sector="Commercial painting (WA)",
         occupations="Painters", entry_route="B only",
         agreements="WA DAMA (2025–30)", d=3, s=5, c=2, o=5, sea=1),
    dict(employer="Registered Painters Pty Ltd", sector="Commercial painting (WA)",
         occupations="Painters", entry_route="B only",
         agreements="WA DAMA (2026–31)", d=3, s=5, c=2, o=5, sea=1),
    dict(employer="Snyders Painting Services Pty Ltd", sector="Commercial painting (SA)",
         occupations="Painters", entry_route="B only",
         agreements="SA Regional DAMA (2026–31)", d=3, s=5, c=2, o=5, sea=1),

    # Carpenters & Joiners (expanding beyond BMD Group)
    dict(employer="Drouin West Timber & Truss Pty Ltd", sector="Prefab framing & truss mfg",
         occupations="Carpenters and Joiners", entry_route="B only",
         agreements="Company Specific (2024–29)", d=4, s=5, c=3, o=5, sea=1),
    dict(employer="WTD Constructions Pty Ltd", sector="Housing & remote builder (NT)",
         occupations="Carpenters and Joiners", entry_route="B only",
         agreements="NT DAMA (2025–30)", d=4, s=5, c=3, o=5, sea=1),
    dict(employer="Dahlsens Building Centres Pty. Ltd.", sector="Timber, truss & frame mfg",
         occupations="Carpenters and Joiners", entry_route="B only",
         agreements="FNQ DAMA (2025–30)", d=4, s=5, c=3, o=4, sea=1),
    dict(employer="Allaro Homes Cairns Pty Ltd", sector="Residential builder (FNQ)",
         occupations="Carpenters and Joiners", entry_route="B only",
         agreements="FNQ DAMA (2023–28)", d=3, s=5, c=2, o=5, sea=1),
    dict(employer="Alpha Joinery Pty Ltd", sector="Commercial joinery (NT)",
         occupations="Carpenters and Joiners", entry_route="B only",
         agreements="2x NT DAMA (2023–28; 2025–30)", d=3, s=5, c=2, o=5, sea=1),
    dict(employer="D E Carpenters Pty Ltd", sector="Regional carpentry contractor (WA)",
         occupations="Carpenters and Joiners", entry_route="B only",
         agreements="East Kimberley DAMA (2026–31)", d=3, s=5, c=2, o=5, sea=1),
]

# 3. EXISTING EMPLOYER UPDATES (confirmed 10 Dec 2026)
EXISTING_UPDATES = {
    "Minor Hotels": {
        "entry_route": "B only",  # was "B or C (not verified)"
        "note": "No AU apprentice/trainee sponsorship program; Commis ads require AU/NZ work rights; 482/DAMA for experienced Chefs/Cooks.",
    },
    "Hino Australia dealer network": {
        "visa_route": "Standard 482 (individual dealers act as SBS; transition to 186 TRT) + CMI/CMV Group DAMAs (SA Regional DAMA 2026–31; Goulburn Valley DAMA 2025–30)",
    },
    "Scania Australia": {
        "visa_route": "Standard 482 (formerly 457) with 186 TRT pathway; not on LA/DAMA register",
    },
    "WorkPac (E.3 note)": {
        "note": "Holds active Industry - On-Hire LA (28 Feb 2025–27 Feb 2030) on Home Affairs register, though candidate portal still requires existing work rights [211] — monitor.",
    },
}

# 4. OPTIONAL BP0014 CANDIDATES (#10 Bakers, #11 Bricklayers)
BP0014_OPTIONAL = [
    dict(employer="Ferguson Plarre Bakehouses", legal_entity="FERGUSON PLARRE BAKEHOUSES PTY. LTD.",
         occupation="Bakers", agreements="Company Specific (15 Jan 2025–14 Jan 2030)",
         note="85+ VIC franchise stores supplied from central Keilor Park bakery"),
    dict(employer="Davies Bakery", legal_entity="DAVIES BAKERY PTY LTD",
         occupation="Bakers", agreements="Company Specific (03 May 2024–02 May 2029)",
         note="Large wholesale commercial bakery in Broadmeadows, VIC"),
]


if __name__ == "__main__":
    import csv
    from pathlib import Path

    OUT_CSV = Path(__file__).resolve().parents[3] / "data" / "outputs" / "employers" / "employers_expansion_scored_2026-12-10.csv"
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)

    rows = []
    for row in AGED_CARE_SCORED + NEW_TRADES_EMPLOYERS + BP0014_OPTIONAL:
        has_scores = "d" in row
        sc = score_employer(row["d"], row["s"], row["c"], row["o"], row["sea"]) if has_scores else ""
        t_num = assign_tier(sc, row["employer"], row.get("tier_override")) if has_scores else ""
        t_lbl = TIER_LABELS[t_num] if isinstance(t_num, int) else ""
        ov_reason = TIER_OVERRIDES.get(row["employer"], (None, ""))[1]
        rows.append({
            "employer": row["employer"],
            "occupations": row.get("occupations", row.get("occupation", "")),
            "agreements": row.get("agreements", ""),
            "demand_score": row.get("d", ""),
            "sponsorship_readiness_score": row.get("s", ""),
            "cohort_capacity_score": row.get("c", ""),
            "occupation_alignment_score": row.get("o", ""),
            "se_asia_readiness_score": row.get("sea", ""),
            "talent_hub_readiness_score": sc,
            "score": sc,
            "tier_num": t_num,
            "tier": t_lbl,
            "tier_override_reason": ov_reason,
            "notes": row.get("notes", row.get("note", "")),
        })
    # Invariant check: Curtin Heritage Living (score 71) must resolve to Tier 3 via documented override
    _curtin = [r for r in rows if r["employer"] == "Curtin Heritage Living"]
    assert len(_curtin) == 1 and _curtin[0]["score"] == 71 and _curtin[0]["tier_num"] == 3, "Curtin Tier 3 override invariant failed"

    rows.sort(key=lambda r: (-r["score"] if isinstance(r["score"], int) else -10**9, r["employer"]))
    fieldnames = [
        "employer", "occupations", "agreements",
        "demand_score", "sponsorship_readiness_score", "cohort_capacity_score",
        "occupation_alignment_score", "se_asia_readiness_score",
        "talent_hub_readiness_score", "score", "tier_num", "tier", "tier_override_reason", "notes",
    ]
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fieldnames, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    print(f"wrote {len(rows)} employer scores to {OUT_CSV}")
    print("=== AGED CARE SCORES ===")
    for row in AGED_CARE_SCORED:
        sc = score_employer(row["d"], row["s"], row["c"], row["o"], row["sea"])
        t = assign_tier(sc, row["employer"], row["tier_override"])
        print(f"  {sc:3d} ({TIER_LABELS[t]}) | {row['employer']}")
    print("\n=== NEW TRADES SCORES ===")
    for row in NEW_TRADES_EMPLOYERS:
        sc = score_employer(row["d"], row["s"], row["c"], row["o"], row["sea"])
        t = assign_tier(sc, row["employer"])
        print(f"  {sc:3d} ({TIER_LABELS[t]}) | {row['employer']}")
        print(f"  {sc:3d} (T{t}) | {row['occupations'][:28]:28s} | {row['employer']}")
