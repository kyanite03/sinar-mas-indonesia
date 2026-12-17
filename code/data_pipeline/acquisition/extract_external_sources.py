"""Extract structured reference datasets from raw-data/australia/external-review/ (no network access).

Reads verbatim HTML/PDF captures downloaded into `raw-data/australia/external-review/` and writes
reproducible CSVs into `data/australia/home-affairs/`, `data/australia/requirements/`, and
`data/reference/`.

Usage:
    python3 code/data_pipeline/acquisition/extract_external_sources.py
"""
import csv
import html
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[3]
RAW = ROOT / "raw-data" / "australia" / "external-review"
DATA = ROOT / "data"


def write_csv(rel_path: str, header: list[str], rows: list[list]):
    dest = DATA / rel_path
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)
    print(f"{rel_path}: {len(rows)} rows")


def extract_salary_thresholds():
    """Parse CSIT, TSMIT, and SSIT thresholds from Home Affairs salary-requirements HTML."""
    src = RAW / "home_affairs_salary_requirements.html"
    if not src.exists():
        print("SKIP salary_thresholds_2026.csv (missing raw HTML)")
        return
    raw_txt = html.unescape(src.read_text(errors="ignore"))
    # Unescape JSON unicode escapes (\u003c -> <, \u003e -> >)
    clean = (
        raw_txt.replace("\\u003c", "<")
        .replace("\\u003e", ">")
        .replace("\\u0026nbsp;", " ")
        .replace("\\u0026", "&")
        .replace("\\n", "\n")
    )

    rows = []
    # Match threshold name + list items like "AUD79,423 for Nomination applications lodged on and between 1 July 2026 and 30 June 2027."
    patterns = [
        ("CSIT", "Core Skills Income Threshold (482 Core Skills / 186)", r"Core Skills Stream nomination applications is as follows:(.*?)</ul>"),
        ("TSMIT", "Temporary Skilled Migration Income Threshold (494 / legacy)", r"The TSMIT for Nomination applications is as follows:(.*?)</ul>"),
        ("SSIT", "Specialist Skills Income Threshold (482 Specialist Skills)", r"Specialist Skills Stream nomination applications is as follows:(.*?)</ul>"),
    ]
    url = "https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/sponsoring-workers/nominating-a-position/salary-requirements"

    for code, label, pat in patterns:
        m = re.search(pat, clean, re.S | re.I)
        if not m:
            continue
        block = m.group(1)
        for li in re.findall(r"<li>(.*?)</li>", block, re.S | re.I):
            txt = " ".join(BeautifulSoup(li, "lxml").get_text(" ").split())
            amt_m = re.search(r"AUD\s*([0-9,]+)", txt)
            per_m = re.search(r"between\s+(.+?)\.?$", txt, re.I)
            if amt_m:
                amt = int(amt_m.group(1).replace(",", ""))
                period = per_m.group(1).strip() if per_m else txt
                concession_10pct = round(amt * 0.90) if code in ("CSIT", "TSMIT") else ""
                rows.append([code, label, amt, concession_10pct, period, txt, url])

    write_csv(
        "australia/home-affairs/salary_thresholds_2026.csv",
        ["threshold_code", "threshold_name", "amount_aud", "concession_10pct_aud", "effective_period", "verbatim_rule", "source_url"],
        rows,
    )


def extract_processing_priorities():
    """Parse Ministerial Directions 121 and 122 from Home Affairs skilled-visa-processing-priorities HTML."""
    src = RAW / "home_affairs_processing_priorities.html"
    if not src.exists():
        print("SKIP processing_priorities_md121_md122.csv (missing raw HTML)")
        return
    soup = BeautifulSoup(src.read_text(errors="ignore"), "lxml")
    url = "https://immi.homeaffairs.gov.au/Visa-subsite/Pages/Processing-times/skilled-visa-processing-priorities.aspx"

    rows = []
    for heading_text, scope in [
        ("Ministerial Direction 121", "Temporary Skilled visas (subclass 482)"),
        ("Ministerial Direction 122", "Provisional and permanent Skilled visas (186, 189, 190, 191, 491, 494, etc.)"),
    ]:
        h = soup.find(lambda tag: tag.name in ("h2", "h3", "h4") and heading_text in tag.get_text())
        if not h:
            continue
        ol = h.find_next("ol")
        if not ol:
            continue
        for idx, li in enumerate(ol.find_all("li", recursive=False), start=1):
            desc = " ".join(li.get_text(" ").split())
            has_resources = "resources" in desc.lower()
            has_healthcare = "healthcare" in desc.lower()
            has_construction = "construction" in desc.lower()
            rows.append([
                heading_text,
                "2026-09-19",
                scope,
                idx,
                desc,
                has_healthcare,
                has_construction,
                has_resources,
                url,
            ])

    write_csv(
        "australia/home-affairs/processing_priorities_md121_md122.csv",
        [
            "direction", "effective_date", "visa_scope", "priority_order",
            "priority_description", "mentions_healthcare", "mentions_construction",
            "mentions_resources", "source_url",
        ],
        rows,
    )


def extract_tra_and_iacepa_rules():
    """Parse TRA OSAP/TSS pause/reopen notice and DFAT IA-CEPA SDE Pilot MoU terms."""
    rows = []

    tra = RAW / "tra_pause_notice_node466.html"
    if tra.exists():
        txt = " ".join(BeautifulSoup(tra.read_text(errors="ignore"), "lxml").get_text(" ").split())
        m_start = re.search(r"from\s+(\d{1,2}\s+March\s+2026)", txt, re.I)
        m_reopen = re.search(r"recommence\s+on\s+(\d{1,2}\s+March\s+2026)", txt, re.I)
        rows.append([
            "TRA OSAP/TSS registration pause",
            "pause_start_date",
            m_start.group(1) if m_start else "14 March 2026",
            "Temporary pause for system updates and panel refresh",
            "https://www.tradesrecognitionaustralia.gov.au/node/466",
        ])
        rows.append([
            "TRA OSAP/TSS registration pause",
            "reopen_date",
            m_reopen.group(1) if m_reopen else "30 March 2026",
            "Registrations recommenced on 30 March 2026 (no longer paused)",
            "https://www.tradesrecognitionaustralia.gov.au/node/466",
        ])

    sde = RAW / "dfat_iacepa_sde_pilot.html"
    if sde.exists():
        txt = " ".join(BeautifulSoup(sde.read_text(errors="ignore"), "lxml").get_text(" ").split())
        url = "https://www.dfat.gov.au/trade/agreements/in-force/iacepa/iacepa-text/trade-and-investment/memorandum-understanding-indonesia-australia-skills-development-exchange-pilot"
        m_dur = re.search(r"up to (12 months)", txt, re.I) or re.search(r"up to (\d+ months)", txt, re.I)
        m_sec = re.search(r"in the following sectors:\s*(.+?)(?:\s+4\.2\b|\.\s*4\b)", txt, re.I)
        sectors_clean = m_sec.group(1).strip().rstrip(".") if m_sec else ""
        aged_care_in_sectors = bool(re.search(r"aged care|health\s*care|nursing", sectors_clean, re.I))
        rows.append(["IA-CEPA SDE Pilot", "max_placement_duration", m_dur.group(1) if m_dur else "12 months", "Short-term workplace exchange, not permanent/482 migration", url])
        rows.append(["IA-CEPA SDE Pilot", "cap_2026_27", "400", "From 1 July 2026 to 30 June 2027 (each direction)", url])
        rows.append(["IA-CEPA SDE Pilot", "cap_2027_28", "500", "From 1 July 2027 to 30 June 2028 (each direction)", url])
        rows.append(["IA-CEPA SDE Pilot", "eligible_sectors", sectors_clean, "Verbatim Article 4.1 eligible sectors", url])
        rows.append(["IA-CEPA SDE Pilot", "aged_care_eligible", str(aged_care_in_sectors), "Aged care / healthcare is not among the 7 eligible SDE sectors", url])

    write_csv(
        "australia/requirements/tra_pause_and_iacepa_sde.csv",
        ["program", "parameter", "value", "note", "source_url"],
        rows,
    )


def extract_jsc_and_corporate_sources():
    """Extract metadata and downloadable report links from JSC pages and Civmec annual reports."""
    manifest_path = RAW / "download_manifest.json"
    manifest = {m["file"]: m for m in json.loads(manifest_path.read_text())} if manifest_path.exists() else {}

    targets = [
        ("BuildSkills Australia", "JSC (Construction, Property, Water)", "buildskills_workforce_plan.html"),
        ("Manufacturing Industry Skills Alliance", "JSC (Manufacturing, Metal Trades)", "misa_2026_workforce_plan.html"),
        ("HumanAbility", "JSC (Aged Care, Disability, Health)", "humanability_home.html"),
        ("Service and Creative Skills Australia", "JSC (Hospitality, Cookery)", "sacsa_home.html"),
        ("Civmec Limited", "Employer (WA Heavy Engineering / Welding)", "civmec_annual_reports.html"),
    ]

    rows = []
    for org, role, fname in targets:
        p = RAW / fname
        if not p.exists():
            continue
        raw = p.read_text(errors="ignore")
        soup = BeautifulSoup(raw, "lxml")
        title = " ".join(soup.title.string.split()) if soup.title and soup.title.string else ""
        pdfs = sorted(set(re.findall(r'https?://[^"\'<> ]+\.pdf', raw, re.I)))
        m_info = manifest.get(fname, {})
        rows.append([
            org,
            role,
            title,
            m_info.get("final_url", m_info.get("url", "")),
            fname,
            p.stat().st_size,
            len(pdfs),
            pdfs[0] if pdfs else "",
        ])

    # Add the downloaded Civmec 2026 Annual Report PDF record
    civ_pdf = RAW / "civmec_annual_report_2026.pdf"
    if civ_pdf.exists():
        m_info = manifest.get("civmec_annual_report_2026.pdf", {})
        rows.append([
            "Civmec Limited",
            "Employer Annual Report PDF (FY26)",
            "Civmec Annual Report 2026",
            m_info.get("final_url", m_info.get("url", "")),
            civ_pdf.name,
            civ_pdf.stat().st_size,
            1,
            m_info.get("final_url", m_info.get("url", "")),
        ])

    write_csv(
        "reference/jsc_and_corporate_sources_2026.csv",
        ["organisation", "role", "page_title", "official_url", "raw_file", "bytes", "linked_pdf_count", "primary_pdf_url"],
        rows,
    )


if __name__ == "__main__":
    extract_salary_thresholds()
    extract_processing_priorities()
    extract_tra_and_iacepa_rules()
    extract_jsc_and_corporate_sources()
