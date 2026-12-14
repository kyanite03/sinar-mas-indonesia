"""Regenerate the data block of web-apps/RTO_offshore_footprint.html from the RTO CSVs.

Sources of truth (read only):
  data/outputs/rto/rto_partner_ranking.csv  rank, tier, scope (<occ>_status), offshore marks (<occ>_offshore) and
                                            ev_status (Y = AUR32721 Cert III Automotive EV Technology on current scope)
  data/market/rto_offshore_sites.csv        offshore sites, home campuses, statuses, off_map, historical and
                                            approx_location flags (every listed provider has at least one row)

The script writes the JS constants P, OFF, OCC and EV between the marker comments
`// BEGIN GENERATED DATA` and `// END GENERATED DATA` inside the page's main <script>.
On the first run (no markers yet) it removes the hand-written P, OFF and OCC
definitions and inserts the block where P used to be.

Ranks, tiers, statuses, site lists, historical and approximate-location flags, occupation marks
and the EV list come from the CSVs.
The overlays below add what the CSVs do not hold: richer descriptions and flags kept from the
pre-refresh app and the revised wording from report section 2.3.4 (14 Dec 2026).

Site flags used by the page:  h  concluded (hollow pin)        a   advisory role only (hollow, dashed)
                              om outside the map frame (listed) ix  left out of the Greater Jakarta inset and count
                              ap approximate / city-level position (distances shown with "~")
                              sh campus shared with another listed provider

Run:  .venv/bin/python code/report/src/build_rto_webapp.py [--dry-run]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
RANK_CSV = ROOT / "data/outputs/rto/rto_partner_ranking.csv"
SITES_CSV = ROOT / "data/market/rto_offshore_sites.csv"
HTML = ROOT / "web-apps/RTO_offshore_footprint.html"

BEGIN = "// BEGIN GENERATED DATA (code/report/src/build_rto_webapp.py; edit the CSVs or the script, not this block)"
END = "// END GENERATED DATA"

# Ranking-CSV provider name -> page id (existing ids kept; short ids for providers added 14 Dec 2026)
ID_BY_PROVIDER = {
    "CQUniversity": "cqu",
    "Melbourne Polytechnic": "mp",
    "Holmesglen Institute": "hol",
    "University of New England (UNE)": "une",
    "TAFE Queensland": "tq",
    "CDU TAFE": "cdu",
    "The Gordon Institute of TAFE": "gor",
    "TAFE SA": "tsa",
    "RMIT University (vocational)": "rmit",
    "TAFE NSW": "tnsw",
    "Chisholm Institute": "chi",
    "South West TAFE": "swt",
    "Box Hill Institute": "bh",
    "William Angliss Institute": "wa",
    "South Metropolitan TAFE": "smt",
    "North Metropolitan TAFE": "nmt",
    "Kangan Institute": "kan",
    "SuniTAFE": "suni",
    "Federation University TAFE": "fed",
}

# Status wording that the CSV does not carry (report 2.3.4: every Tier 2 Indonesian project has ended; UNE is online)
STATUS_OVERRIDES = {
    "une": "Ongoing online cohorts (2025–26)",
    "cdu": "Past Katalis co-design for Indonesia; Dili delivery",
    "tq": "APTC ongoing; Indonesia: Surabaya (ended July 2024) + online",
    "gor": "One pilot (July–August 2026), concluded",
}

# Per-site overlays, keyed by (id, site name as in the sites CSV).
# "kept": coordinates / descriptions / flags carried over from the pre-refresh app (richer than the CSV).
# "rev":  wording and flags from the 14 Dec 2026 revision (report 2.3.4).
SITE_OVERLAYS = {
    # kept
    ("hol", "TSDC (PT ODG), Cipayung, East Jakarta"): {
        "c": [107.00, -6.36], "ix": 1, "ap": 1,
        "d": "Electrotechnology on Holmesglen curriculum, with PT ODG Nusantara Jaya (approx. position)"},
    ("smt", "Charles Telfair Campus, Mauritius"): {"sh": "North Metro TAFE"},
    ("nmt", "Charles Telfair Campus, Mauritius"): {
        "sh": "South Metro TAFE", "d": "Graphic Design and Interior Design under offshore delivery agreement"},
    # rev
    ("hol", "Universitas Muhammadiyah Tangerang"): {
        "d": "English language training centre with Muhammadiyah, 2014–2020 (concluded)"},
    ("une", "Binawan University, Jakarta"): {
        "d": "Online delivery: Cert III Individual Support (CHC33021) to Binawan University nurses in Jakarta, "
             "with Talent Connect (IA-CEPA Katalis); pinned at the university"},
    ("tq", "Ciputra University, Surabaya"): {
        "d": "Digital literacy training with Katalis and Traveloka (July 2024; concluded)"},
    ("gor", "Butchery Training Centre, Jakarta"): {
        "ap": 1,
        "d": "Pilot, July–August 2026 (concluded): accredited skill sets only (food safety, meat preparation); "
             "city-level location"},
    ("tsa", "Islamic Fashion Institute, Bandung"): {
        "a": 1,
        "d": "Advisory: agreement (April 2017) for curriculum development, pathways and staff training; "
             "no delivery (concluded)"},
    ("rmit", "Jakarta (Kemenko Perekonomian programme)"): {
        "ix": 1, "ap": 1,
        "d": "Bespoke cyber-security workforce training with Kemenko Perekonomian, Infinite Learning and Innova8 "
             "(February 2025; concluded); not an accredited final-nine qualification. City-level location: "
             "the venue is not published"},
    ("kan", "ACE Cambodia, Phnom Penh (knowledge partner)"): {
        "ap": 1,
        "d": "Advisory only: Automotive Centre of Excellence with Cambodia's labour ministry and RMA Cambodia; "
             "designed and developed with Kangan as knowledge partner (not accredited delivery). City-level location"},
    ("kan", "China (teaching agreements)"): {
        "d": "Advisory only: diploma and teacher training through cooperative agreements; locations not published"},
    ("kan", "iACE, Gujarat, India (knowledge partner)"): {
        "d": "Advisory only: non-accredited automotive courses and teacher training with the Gujarat Government "
             "and Maruti Suzuki, since 2016"},
}

# Occupation keys in the page's nine-column order (care fills both care columns: same qualification CHC33021)
OCC_COLUMNS = ["care", "cook", "care", "mech", "fitter", "welder", "carpenter", "painter", "chef"]
OCC_LABEL = {"care": "Personal Care Workers; Aged and Disabled Carers", "cook": "Cooks", "mech": "Motor Mechanics",
             "fitter": "Metal Fitters", "welder": "Welders", "carpenter": "Carpenters", "painter": "Painters",
             "chef": "Chef"}
OCC_TEXT_ORDER = ["care", "cook", "mech", "fitter", "welder", "carpenter", "painter", "chef"]


# Wording for the "Our occupations delivered offshore" column
OCC_QUALIFIER = {("cqu", "mech"): "heavy diesel", ("cqu", "welder"): "fabrication"}
OFF_WHERE = {"cqu": "Thiess, Balikpapan", "mp": "Bali campus", "une": "Binawan, Jakarta", "cdu": "Timor-Leste",
             "tq": "APTC Pacific campuses", "wa": "CAHM/SLIIT, Sri Lanka"}
NONE_NOTE = {
    "hol": "English, electrotechnology",
    "gor": "Jakarta pilot: accredited skill sets only",
    "tsa": "Sri Lanka cookery by RPL; Indonesia advisory",
    "rmit": "cyber-security training",
    "tnsw": "accounting, hospitality; cookery by RPL in Nepal",
    "chi": "diplomas in China; Sri Lanka pilot",
    "swt": "Diploma of Accounting",
    "bh": "licensed partners, Singapore",
    "smt": "Mauritius: business, health",
    "nmt": "design qualifications",
    "kan": "advisory only",
    "suni": "advisory and micro-credentials",
    "fed": "advisory only",
}

# Est. yearly offshore intake: kept from the pre-refresh app; "–" (not estimated) for providers added 14 Dec 2026
INTAKE = {"cqu": "~55", "hol": "~800*", "une": "~40–50", "mp": "Not published", "cdu": "Not published",
          "tq": "1,200+*", "gor": "Not published", "smt": "Not published", "nmt": "Not published",
          "bh": "Not published", "wa": "Not published", "kan": "Not published"}

SITE_KEYS = ["n", "c", "h", "a", "om", "ix", "ap", "sh", "d"]


def flag(v) -> bool:
    return str(v).strip() in {"1", "1.0", "True", "true"}


def mark(row: pd.Series, k: str) -> str:
    off, scope = row[f"{k}_offshore"].strip(), row[f"{k}_status"].strip()
    if off == "Y":
        return "◆"
    if off == "online":
        return "◇"
    return "✔" if scope == "Y" else "–"


def off_text(pid: str, marks: dict[str, str]) -> str:
    parts = []
    for k in OCC_TEXT_ORDER:
        if marks[k] in "◆◇":
            q = OCC_QUALIFIER.get((pid, k))
            parts.append(OCC_LABEL[k] + (f" ({q})" if q else ""))
    if not parts:
        note = NONE_NOTE.get(pid)
        return "None verified" + (f" ({note})" if note else "")
    txt = "; ".join(parts)
    extra = [x for x in ("online only" if "◇" in marks.values() else None, OFF_WHERE.get(pid)) if x]
    return txt + (f" — {', '.join(extra)}" if extra else "")


def js(v) -> str:
    """Compact JS literal: unquoted keys, JSON strings and numbers."""
    if isinstance(v, dict):
        return "{" + ",".join(f"{k}:{js(x)}" for k, x in v.items()) + "}"
    if isinstance(v, list):
        return "[" + ",".join(js(x) for x in v) + "]"
    if isinstance(v, float):
        return repr(round(v, 4)).rstrip("0").rstrip(".") if v != int(v) else str(int(v))
    return json.dumps(v, ensure_ascii=False)


def build() -> tuple[str, list[dict]]:
    rank = pd.read_csv(RANK_CSV, dtype=str).fillna("")
    sites = pd.read_csv(SITES_CSV, dtype=str).fillna("")
    unknown = set(rank["provider"]) - set(ID_BY_PROVIDER)
    if unknown:
        sys.exit(f"Unmapped providers in {RANK_CSV.name}: {sorted(unknown)} (add them to ID_BY_PROVIDER)")
    stray = set(sites["provider_id"]) - set(ID_BY_PROVIDER.values())
    if stray:
        sys.exit(f"Unknown provider_id in {SITES_CSV.name}: {sorted(stray)}")

    for col in ("ev_status",):
        if col not in rank:
            sys.exit(f"{RANK_CSV.name} has no {col} column (rerun code/pipeline/analysis/06_rto_and_streams.py)")
    if "approx_location" not in sites:
        sys.exit(f"{SITES_CSV.name} has no approx_location column")
    providers, off, occ, ev = [], {}, {}, []
    used_overlays = set()
    for _, r in rank.sort_values("rank", key=lambda s: s.astype(int)).iterrows():
        pid, t, rk = ID_BY_PROVIDER[r["provider"]], int(r["tier"]), int(r["rank"])
        rows = sites[sites["provider_id"] == pid]
        if len(rows):
            first = rows.iloc[0]
            for col, want in (("rank", rk), ("tier", t)):
                bad = rows[rows[col].astype(int) != want]
                if len(bad):
                    sys.exit(f"{pid}: {col} in {SITES_CSV.name} {sorted(set(bad[col]))} != ranking CSV {want}")
            n, home = first["provider"], first["home_campus"]
            h = [float(first["home_lon"]), float(first["home_lat"])]
            st = first["status"]
            site_objs = []
            for _, s in rows.iterrows():
                o = {"n": s["site"]}
                if s["site_lon"] and s["site_lat"]:
                    o["c"] = [float(s["site_lon"]), float(s["site_lat"])]
                if flag(s["historical"]):
                    o["h"] = 1
                if flag(s["off_map"]) or "c" not in o:
                    o["om"] = 1
                if flag(s["approx_location"]):
                    o["ap"] = 1
                o["d"] = s["site_detail"]
                ov = SITE_OVERLAYS.get((pid, s["site"]))
                if ov:
                    o.update(ov)
                    used_overlays.add((pid, s["site"]))
                site_objs.append(o)
        else:
            sys.exit(f"{pid}: no sites in {SITES_CSV.name} (every listed provider needs at least one row)")
        if t == 5:  # Tier 5 = offshore advisory only: every site is an advisory role, not delivery
            for o in site_objs:
                o["a"] = 1
        site_objs = [{k: o[k] for k in SITE_KEYS if k in o} for o in site_objs]
        providers.append({"r": rk, "id": pid, "n": n, "t": t, "home": home, "h": h,
                          "st": STATUS_OVERRIDES.get(pid, st), "s": site_objs})
        marks = {k: mark(r, k) for k in OCC_TEXT_ORDER}
        occ[pid] = "".join(marks[k] for k in OCC_COLUMNS)
        off[pid] = [off_text(pid, marks), INTAKE.get(pid, "–")]
        if r["ev_status"] == "Y":  # EV tag: AUR32721 (Cert III Automotive EV Technology) on current scope
            ev.append(pid)

    missing = set(SITE_OVERLAYS) - used_overlays
    if missing:
        sys.exit(f"Site overlays with no matching CSV row (site renamed?): {sorted(missing)}")

    lines = [BEGIN, "const P=["]
    for i, p in enumerate(providers):
        head = {k: p[k] for k in ("r", "id", "n", "t", "home", "h", "st")}
        sl = ",\n    ".join(js(s) for s in p["s"])
        lines.append(f" {js(head)[:-1]},\n  s:[{sl}]}}" + ("," if i < len(providers) - 1 else ""))
    lines.append("];")
    lines.append("const OFF={" + ",".join(f"{k}:{js(v)}" for k, v in off.items()) + "};")
    lines.append("const OCC={" + ",".join(f"{k}:{js(v)}" for k, v in occ.items()) + "};")
    lines.append("const EV=" + js(ev) + ";")
    lines.append(END)
    return "\n".join(lines) + "\n", providers


def inject(html: str, block: str) -> str:
    if BEGIN.split(" (")[0] in html:
        pat = re.compile(r"^// BEGIN GENERATED DATA.*?^// END GENERATED DATA\n", re.S | re.M)
        if len(pat.findall(html)) != 1:
            sys.exit("Expected exactly one generated-data block")
        return pat.sub(lambda _: block, html)
    # first run: drop the hand-written P, OFF and OCC, put the block where P was
    for name, pat in (("OFF", r"^const OFF=\{.*?\};\n"), ("OCC", r"^const OCC=\{.*?\};\n")):
        html, k = re.subn(pat, "", html, count=1, flags=re.M)
        if k != 1:
            sys.exit(f"Could not find the hand-written {name} definition")
    html, k = re.subn(r"^const P=\[\n.*?^\];\n", lambda _: block, html, count=1, flags=re.S | re.M)
    if k != 1:
        sys.exit("Could not find the hand-written P definition")
    return html


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true", help="print the block instead of writing the HTML")
    args = ap.parse_args()
    block, providers = build()
    if args.dry_run:
        print(block)
        return
    html = HTML.read_text(encoding="utf-8")
    new = inject(html, block)
    HTML.write_text(new, encoding="utf-8")
    n_sites = sum(len(p["s"]) for p in providers)
    tiers = {t: sum(p["t"] == t for p in providers) for t in range(1, 6)}
    print(f"{HTML.relative_to(ROOT)}: {len(providers)} providers, {n_sites} sites, tiers {tiers}"
          + ("" if new != html else " (unchanged)"))


if __name__ == "__main__":
    main()
