"""Extract complete Subclass 482 primary grant counts by ANZSCO unit group from Home Affairs BP0014.

Reads the pivot cache inside `raw-data/australia/home-affairs-bp0014/bp0014_granted_2026-09-30.xlsx`
(no network access) and writes `data/australia/home-affairs/bp0014_482_grants_by_unit_group.csv`.

Usage:
    python3 code/data_pipeline/acquisition/extract_bp0014.py
"""
import csv
import re
import zipfile
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "raw-data" / "australia" / "home-affairs-bp0014" / "bp0014_granted_2026-09-30.xlsx"
OUT = ROOT / "data" / "australia" / "home-affairs" / "bp0014_482_grants_by_unit_group.csv"

NS = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
TAG_R = f"{{{NS}}}r"


def load_shared_items(z: zipfile.ZipFile):
    root = ET.fromstring(z.read("xl/pivotCache/pivotCacheDefinition1.xml"))
    ns = {"m": NS}
    fields = []
    for cf in root.findall(".//m:cacheField", ns):
        si = cf.find("m:sharedItems", ns)
        vals = []
        if si is not None:
            for ch in list(si):
                vals.append(ch.attrib.get("v"))
        fields.append((cf.attrib.get("name"), vals))
    return fields


def main():
    if not RAW.exists():
        raise FileNotFoundError(f"Missing raw BP0014 workbook: {RAW}")

    with zipfile.ZipFile(RAW) as z:
        fields = load_shared_items(z)
        idx = {name: i for i, (name, _) in enumerate(fields)}
        i_fy = idx["Financial Year of Visa Grant"]
        i_q = idx["Financial Year Quarter"]
        i_loc = idx["Client Location"]
        i_sc = idx["Visa Subclass"]
        i_app = idx["Applicant Type"]
        i_ug = idx["Nominated Occupation (Unit Group)"]
        i_cit = idx["Citizenship Country"]
        i_tot = idx["Total"]

        v_fy = fields[i_fy][1]
        v_q = fields[i_q][1]
        v_loc = fields[i_loc][1]
        v_sc = fields[i_sc][1]
        v_app = fields[i_app][1]
        v_ug = fields[i_ug][1]
        v_cit = fields[i_cit][1]

        # Valid indices for 482 Primary
        ok_sc = {i for i, v in enumerate(v_sc) if v and v.startswith("482")}
        ok_app = {i for i, v in enumerate(v_app) if v == "Primary"}
        fy_2526 = v_fy.index("2025-26")
        fy_2425 = v_fy.index("2024-25")
        q_h1 = {i for i, v in enumerate(v_q) if v in ("Q1 (Jul-Sep)", "Q2 (Oct-Dec)")}
        loc_off = v_loc.index("Outside Australia")
        cit_id = v_cit.index("Indonesia")

        # Accumulators keyed by raw unit group string
        h1_2526 = defaultdict(int)
        fy_2526_tot = defaultdict(int)
        fy_2526_off = defaultdict(int)
        fy_2526_id = defaultdict(int)
        fy_2425_tot = defaultdict(int)

        with z.open("xl/pivotCache/pivotCacheRecords1.xml") as f:
            for event, elem in ET.iterparse(f, events=("end",)):
                if elem.tag != TAG_R:
                    continue
                children = list(elem)
                sc_val = int(children[i_sc].attrib["v"]) if "v" in children[i_sc].attrib else -1
                if sc_val in ok_sc:
                    app_val = int(children[i_app].attrib["v"]) if "v" in children[i_app].attrib else -1
                    if app_val in ok_app:
                        fy_val = int(children[i_fy].attrib["v"]) if "v" in children[i_fy].attrib else -1
                        if fy_val in (fy_2526, fy_2425):
                            tot_ch = children[i_tot]
                            tot = int(float(tot_ch.attrib.get("v", "0")))
                            ug_idx = int(children[i_ug].attrib["v"])
                            ug_str = v_ug[ug_idx]
                            if fy_val == fy_2425:
                                fy_2425_tot[ug_str] += tot
                            else:
                                fy_2526_tot[ug_str] += tot
                                q_val = int(children[i_q].attrib["v"])
                                if q_val in q_h1:
                                    h1_2526[ug_str] += tot
                                if int(children[i_loc].attrib["v"]) == loc_off:
                                    fy_2526_off[ug_str] += tot
                                if int(children[i_cit].attrib["v"]) == cit_id:
                                    fy_2526_id[ug_str] += tot
                elem.clear()

    all_ugs = sorted(set(h1_2526) | set(fy_2526_tot) | set(fy_2425_tot))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for ug_str in all_ugs:
        m = re.match(r"^(\d{4})\s+(.*)$", ug_str or "")
        code = m.group(1) if m else ""
        title = m.group(2).strip() if m else (ug_str or "")
        rows.append([
            code,
            title,
            h1_2526[ug_str],
            fy_2526_tot[ug_str],
            fy_2526_off[ug_str],
            fy_2526_id[ug_str],
            fy_2425_tot[ug_str],
        ])

    with OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "unit_group", "title", "grants_482_h1_2025_26", "grants_482_fy_2025_26",
            "grants_482_fy_2025_26_offshore", "grants_482_fy_2025_26_indonesia", "grants_482_fy_2024_25",
        ])
        w.writerows(rows)
    print(f"{OUT.relative_to(ROOT)}: {len(rows)} unit groups")

    # Quick print of key trades/care/hospitality unit groups
    watch = {"3513", "3514", "4233", "4231", "3212", "3232", "3223", "3312", "3322", "3511", "3311", "3334", "3512", "3121", "3411", "3341"}
    print("\nKey unit groups (BP0014 primary 482 grants):")
    for r in sorted([x for x in rows if x[0] in watch], key=lambda x: -x[2]):
        print(f"  {r[0]} {r[1]:44s} H1_25-26={r[2]:5d}  FY25-26={r[3]:5d}  Offshore={r[4]:5d}  Indo={r[5]:4d}")


if __name__ == "__main__":
    main()
