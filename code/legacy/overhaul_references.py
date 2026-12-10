"""Overhaul reference numbering by source category across public and internal report drafts.

Orders all references deterministically into source tiers:
  1. Australian Federal Government & Statutory Bodies
  2. Australian State, Territory & Local Governments (incl. Regulators, Regional DAMAs & Public TAFEs/Universities)
  3. Indonesian Government & Statutory Bodies
  4. International Governments & Bodies
  5. Industry Associations, Non-Government Assessing Bodies, Legal & Research Publications
  6. Employers, Private Training Providers, News Media, Market Data & Authors' Analyses
  7A. BSD City / D-HUB SEZ (Publicly Referenceable)
  7B. BSD City / Sinar Mas / Internal Team Sources (Internal Report Only — appended after public block)

Remaps every in-text superscript, anchor (<a id="cite-N">), data-sources citation, and internal
reference cross-link atomically in both:
  - report/Final_Report_DRAFT.md (public)
  - zz_ignore/1_llv_submission/report/Final_Report_Draft_WS2_combined.md (internal)

Usage:
    python3 code/legacy/overhaul_references.py --dry-run
    python3 code/legacy/overhaul_references.py --apply
"""
import argparse
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLIC_PATH = ROOT / "report" / "Final_Report_DRAFT.md"
INTERNAL_PATH = ROOT / "zz_ignore" / "1_llv_submission" / "report" / "Final_Report_Draft_WS2_combined.md"
MAP_CSV = ROOT / "zz_ignore" / "agent working" / "claude" / "reference_renumbering_map_2026-12-10.csv"

CATEGORIES = [
    ("1_aus_fed", "1. Australian Federal Government and Statutory Bodies"),
    ("2_aus_state_local", "2. Australian State, Territory and Local Governments, Regional DAMAs and Public Education Providers"),
    ("3_indo_gov", "3. Indonesian Government and Statutory Bodies"),
    ("4_intl_gov", "4. International Governments and Agencies"),
    ("5_industry_legal", "5. Industry Associations, Assessing Bodies, Legal and Research Publications"),
    ("6_employers_market", "6. Employers, Private Providers, News Media, Market Data and Authors' Analyses"),
    ("7a_bsd_public", "7A. BSD City, D-HUB SEZ and Fuji Academy (Publicly Referenceable)"),
    ("7b_bsd_internal", "7B. BSD City / Sinar Mas / Team Working Notes (Internal Report Only)"),
]
CAT_RANK = {k: i for i, (k, _) in enumerate(CATEGORIES)}


def parse_refs(text: str):
    """Return (prefix_before_refs, {old_num: body_str}, suffix_after_refs)."""
    # Find start of numbered list (either heading "##### 1." or "1. <a id=\"ref-1\">")
    m_start = re.search(r"^##### 1\. ", text, re.M) or re.search(r"^1\.\s+<a id=\"ref-1\"></a>", text, re.M)
    if not m_start:
        raise RuntimeError("Could not find start of numbered references")
    start_idx = m_start.start()
    rest = text[start_idx:]

    # Find end of numbered list (blank line followed by #### <a id="data-sources"> or #### Data sources)
    m_end = re.search(r"\n\n####\s+", rest)
    if not m_end:
        raise RuntimeError("Could not find end of numbered references section")
    end_idx = start_idx + m_end.start()

    ref_block = text[start_idx:end_idx]
    refs = {}
    for line in ref_block.splitlines():
        line = line.strip()
        if not line or line.startswith("##### "):
            continue
        m = re.match(r"^(\d+)\.\s+<a id=\"ref-(\d+)\"></a>(.*)$", line)
        if not m:
            raise RuntimeError(f"Unparsed reference line: {line[:120]}")
        n = int(m.group(2))
        body = m.group(3)
        # Strip leading backlink [^](#cite-N) or [^](#data-sources) so we can reconstruct cleanly
        backlink_m = re.match(r"^(\[\^\]\(#[^)]+\))\s*(.*)$", body)
        if backlink_m:
            backlink = backlink_m.group(1)
            content = backlink_m.group(2)
        else:
            backlink = ""
            content = body
        refs[n] = (backlink, content)

    return text[:start_idx], refs, text[end_idx:]


def classify(old_num: int, content: str) -> tuple[str, int, str]:
    """Return (category_key, sub_rank, sort_key) for deterministic ordering."""
    c = content.lower()

    # 7B: Internal-only BSD / Sinar Mas / Team working notes
    if "site visit notes" in c or "team working notes" in c or "unpublished notes" in c:
        return ("7b_bsd_internal", 0, c)

    # 7A: Publicly referenceable BSD City / D-HUB SEZ / Fuji Academy
    if any(k in c for k in ["dhub-sez.com", "d-hub sez", "kek etki banten", "fuji academy", "pp-no-38-tahun-2024"]):
        return ("7a_bsd_public", 0, c)

    # 3: Indonesian Government & Statutory Bodies
    if any(k in c for k in [
        "republic of indonesia", "peraturan.bpk.go.id", "peraturan.go.id", "jdih.kemnaker.go.id",
        "jdih.bp2mi.go.id", "kemnaker", "bp2mi", "kp2mi", "ministry of manpower",
        "ministry of protection of indonesian", "pusdatin kemenp2mi",
        "bps.", "bps.go.id", "silastik.bps.go.id", "kemendikdasmen", "kementerian pu",
        "data.pu.go.id", "ekon.go.id", "coordinating ministry for economic affairs",
        "iacepa-katalis.org",
    ]):
        sub = 1 if ("law no." in c or "pp-no-" in c or "government regulation" in c) else \
              2 if ("kp2mi" in c or "bp2mi" in c) else \
              3 if ("kemnaker" in c or "ministry of manpower" in c) else \
              4 if ("bps." in c or "bps.go.id" in c) else 5
        return ("3_indo_gov", sub, c)

    # 4: International Governments & Bodies (Japan ISA / MOJ / MHLW / MAFF)
    if any(k in c for k in ["immigration services agency of japan", "moj.go.jp", "mhlw.go.jp", "maff.go.jp"]):
        return ("4_intl_gov", 0, c)

    # 1: Australian Federal Government & Statutory Bodies
    if any(k in c for k in [
        "homeaffairs.gov.au", "department of home affairs", "minister for home affairs",
        "minister for immigration", "data.gov.au", "abf.gov.au", "australian border force",
        "legislation.gov.au", "federal register of legislation", "migration amendment",
        "jobsandskills.gov.au", "jobs and skills australia",
        "dewr.gov.au", "department of employment and workplace relations", "yourcareer.gov.au", "your career",
        "abs.gov.au", "australian bureau of statistics", "abs.",
        "tradesrecognitionaustralia.gov.au", "trades recognition australia",
        "asqa.gov.au", "asqa.", "training.gov.au", "vetnet.gov.au", "vetnet.",
        "education.gov.au", "department of education",
        "health.gov.au", "department of health",
        "agriculture.gov.au", "department of agriculture",
        "dfat.gov.au", "dfat.", "embassy.gov.au",
        "palmscheme.gov.au", "palm scheme",
        "safeworkaustralia.gov.au", "safe work australia",
        "agedcarequality.gov.au", "aged care quality",
        "modernslaveryregister.gov.au", "modern slavery register",
        "fairwork.gov.au", "fair work ombudsman",
        "acecqa.gov.au", "anmac.org.au", "anmac.",
        "humanability.com.au", "buildskills.com.au", "manufacturingalliance.org.au", "sacsa.org.au",
        "ilsc.gov.au", "rda.gov.au", "antislaverycommissioner.gov.au", "anti-slavery commissioner",
    ]):
        sub = 1 if ("home affairs" in c or "homeaffairs" in c or "border force" in c or "data.gov.au" in c or "minister for immigration" in c) else \
              2 if ("legislation.gov.au" in c or "migration amendment" in c) else \
              3 if ("jobs and skills australia" in c or "jobsandskills" in c) else \
              4 if ("abs." in c or "abs.gov.au" in c or "australian bureau of statistics" in c) else \
              5 if ("dewr" in c or "yourcareer" in c or "your career" in c) else \
              6 if ("trades recognition" in c or "asqa" in c or "training.gov.au" in c or "vetnet" in c) else \
              7 if ("dfat" in c or "palm" in c or "education.gov.au" in c or "health.gov.au" in c or "agriculture.gov.au" in c) else \
              8 if ("fairwork" in c or "safeworkaustralia" in c or "agedcarequality" in c or "modernslavery" in c or "anmac" in c or "acecqa" in c) else 9
        return ("1_aus_fed", sub, c)

    # 2: Australian State, Territory & Local Governments, Regional DAMAs & Public TAFEs/Universities
    if any(k in c for k in [
        "dtbar.nt.gov.au", "worksafe.nt.gov.au", "nt department of trade", "nt worksafe",
        "wa.gov.au", "commerce.wa.gov.au", "jobsandskills.wa.gov.au", "wa building and energy",
        "wa government", "tafeinternational.wa.edu.au", "southmetrotafe.wa.edu.au", "northmetrotafe.wa.edu.au",
        "safework.nsw.gov.au", "safework nsw",
        "worksafe.vic.gov.au", "vrqa.vic.gov.au", "bpc.vic.gov.au", "studymelbourne.vic.gov.au",
        "worksafe.qld.gov.au", "tmr.qld.gov.au", "queensland tmr",
        "worksafe.tas.gov.au", "avetars.act.gov.au",
        "harvey.wa.gov.au", "dardanup.wa.gov.au", "ckb.wa.gov.au", "warrnambool.vic.gov.au",
        "rdaorana.org.au", "rdapilbara.org.au", "rdamurray.org.au",
        "cairnschamber.com.au", "townsvilleenterprise", "ekcci.com.au", "gvdama.com.au",
        "tafesa.edu.au", "tafeqld.edu.au", "cqu.edu.au", "cdu.edu.au", "holmesglen.edu.au",
        "boxhill.edu.au", "angliss.edu.au", "kangan.edu.au", "aptc.edu.au", "melbourne polytechnic",
    ]):
        sub = 1 if (".gov.au" in c and not any(x in c for x in ["harvey", "dardanup", "ckb", "warrnambool"])) else \
              2 if any(x in c for x in ["harvey", "dardanup", "ckb", "warrnambool", "rda", "dama", "cairnschamber", "townsville", "ekcci"]) else 3
        return ("2_aus_state_local", sub, c)

    # 5: Industry Associations, Non-Gov Assessing Bodies, Legal & Research Publications
    if any(k in c for k in [
        "acwa.org.au", "communitywork.org.au", "community work australia",
        "vetassess.com.au", "ncver.edu.au", "standards.org.au", "energyskillsaustralia.com.au",
        "masterbuilders.com.au", "hia.com.au", "australian automotive dealer association",
        "motor trade association", "rails.org.au", "ef.com", "ef education first",
        "kpmg.com", "hallandwilcox.com.au", "mondaq.com", "hannantew.com.au",
        "widen.com.au", "australianmigrationlawyers.com.au", "visaenvoy.com",
        "workvisalawyers.com.au", "migratio.com.au", "asiapacificgroup.com",
        "migrationdreamz.com.au", "visalounge.com.au", "doi.org/", "al-risalah",
        "righttoknow.org.au", "claytonutz.com", "minterellison.com", "ceda.com.au", "ahuri.edu.au", "ariia.org.au", "uin-alauddin.ac.id",
    ]):
        sub = 1 if any(x in c for x in ["communitywork", "acwa", "vetassess", "ncver", "standards.org", "energyskills"]) else \
              2 if any(x in c for x in ["masterbuilders", "hia.com", "dealer association", "motor trade", "rails.org", "ef.com"]) else 3
        return ("5_industry_legal", sub, c)

    # 6: Employers, Private Providers, News Media, Market Data & Authors' Analyses
    sub = 1 if ("authors' analysis" in c or "authors' dataset" in c) else 2
    return ("6_employers_market", sub, c)


def remap_text(text: str, mapping: dict[int, int]) -> str:
    """Atomically remap all in-text citations in a SINGLE regex pass (never double-maps)."""
    pat = re.compile(
        r'<a id="cite-(\d+)"></a>\[\[\1\]\]\(#ref-\1\)'
        r'|\[\[(\d+)\]\]\(#ref-\2\)'
        r'|<a id="cite-(\d+)"></a>'
    )

    def repl(m):
        if m.group(1) is not None:
            new = mapping.get(int(m.group(1)), int(m.group(1)))
            return f'<a id="cite-{new}"></a>[[{new}]](#ref-{new})'
        if m.group(2) is not None:
            new = mapping.get(int(m.group(2)), int(m.group(2)))
            return f"[[{new}]](#ref-{new})"
        new = mapping.get(int(m.group(3)), int(m.group(3)))
        return f'<a id="cite-{new}"></a>'

    return pat.sub(repl, text)


def remap_ref_content(content: str, mapping: dict[int, int]) -> str:
    """Remap internal cross-references inside reference text such as 'see [306]'."""
    def repl_see(m):
        old = int(m.group(1))
        new = mapping.get(old, old)
        return f"see [{new}]"

    return re.sub(r"see \[(\d+)\]", repl_see, content)


def build_ref_block(ordered_nums: list[int], refs_dict: dict[int, tuple[str, str]], mapping: dict[int, int], cats: dict[int, str], body_cited: set[int]) -> str:
    lines = []
    current_cat = None
    for old in ordered_nums:
        if old not in refs_dict:
            continue
        cat = cats[old]
        if cat != current_cat:
            current_cat = cat
            cat_title = dict(CATEGORIES)[cat]
            if lines:
                lines.append("")
            lines.append(f"##### {cat_title}")
            lines.append("")
        new = mapping[old]
        backlink, content = refs_dict[old]
        content = remap_ref_content(content, mapping)
        # Update backlink anchor
        if new in body_cited:
            bl = f"[^](#cite-{new}) "
        elif "data-sources" in backlink:
            bl = "[^](#data-sources) "
        else:
            bl = ""
        lines.append(f'{new}. <a id="ref-{new}"></a>{bl}{content}')
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    args = ap.parse_args()

    pub_text = PUBLIC_PATH.read_text(encoding="utf-8")
    int_text = INTERNAL_PATH.read_text(encoding="utf-8")

    pub_pre, pub_refs, pub_suf = parse_refs(pub_text)
    int_pre, int_refs, int_suf = parse_refs(int_text)

    # Union of all reference IDs (preferring public text where both exist, except internal-only 252)
    all_old = sorted(set(pub_refs.keys()) | set(int_refs.keys()))
    cats = {}
    sort_tuples = []
    for n in all_old:
        if n == 252:
            content = int_refs[n][1] if n in int_refs else pub_refs[n][1]
        else:
            content = pub_refs[n][1] if n in pub_refs else int_refs[n][1]
        cat, sub, sk = classify(n, content)
        cats[n] = cat
        sort_tuples.append((CAT_RANK[cat], sub, sk, n))

    sort_tuples.sort()
    ordered_all = [t[3] for t in sort_tuples]

    # Public numbers: 1..N_pub (all non-7b refs); Internal-only 7b refs appended immediately after N_pub
    ordered_pub = [n for n in ordered_all if cats[n] != "7b_bsd_internal" and n in pub_refs]
    ordered_int_only = [n for n in ordered_all if cats[n] == "7b_bsd_internal"]

    mapping = {}
    for i, old in enumerate(ordered_pub, start=1):
        mapping[old] = i
    next_num = len(ordered_pub) + 1
    for old in ordered_int_only:
        mapping[old] = next_num
        next_num += 1

    # Print category summary
    from collections import Counter
    cc = Counter(cats[n] for n in ordered_pub + ordered_int_only)
    print("Category breakdown:")
    for k, title in CATEGORIES:
        nums = [mapping[n] for n in ordered_pub + ordered_int_only if cats[n] == k]
        rng = f"{min(nums)}–{max(nums)}" if nums else "none"
        print(f"  {k:20s} ({cc[k]:3d} refs, #{rng:8s}): {title}")

    if not args.apply:
        print("\nDry run complete. Re-run with --apply to write updated files and crosswalk CSV.")
        return

    # Save crosswalk CSV
    MAP_CSV.parent.mkdir(parents=True, exist_ok=True)
    with MAP_CSV.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["old_num", "new_num", "category", "visibility", "preview"])
        for old in ordered_pub + ordered_int_only:
            vis = "internal_only" if cats[old] == "7b_bsd_internal" else "public_and_internal"
            preview = (int_refs[old][1] if old == 252 else pub_refs.get(old, int_refs.get(old))[1])[:120]
            w.writerow([old, mapping[old], cats[old], vis, preview])
    print(f"Saved crosswalk to {MAP_CSV.relative_to(ROOT)}")

    # Apply to PUBLIC
    new_pub_pre = remap_text(pub_pre, mapping)
    new_pub_suf = remap_text(pub_suf, mapping)
    pub_cited_new = set(int(x) for x in re.findall(r"\[\[(\d+)\]\]\(#ref-\1\)", new_pub_pre))
    new_pub_block = build_ref_block(ordered_pub, pub_refs, mapping, cats, pub_cited_new)
    PUBLIC_PATH.write_text(new_pub_pre + new_pub_block + new_pub_suf, encoding="utf-8")
    print(f"Updated {PUBLIC_PATH.relative_to(ROOT)} ({len(ordered_pub)} refs)")

    # Apply to INTERNAL (merge any public-only additions so 1..N_pub is 100% gap-free and identical, plus 7B at end)
    merged_int_refs = dict(pub_refs)
    merged_int_refs.update(int_refs)
    new_int_pre = remap_text(int_pre, mapping)
    new_int_suf = remap_text(int_suf, mapping)
    int_cited_new = set(int(x) for x in re.findall(r"\[\[(\d+)\]\]\(#ref-\1\)", new_int_pre))
    ordered_int = ordered_pub + ordered_int_only
    new_int_block = build_ref_block(ordered_int, merged_int_refs, mapping, cats, int_cited_new)
    INTERNAL_PATH.write_text(new_int_pre + new_int_block + new_int_suf, encoding="utf-8")
    print(f"Updated {INTERNAL_PATH.relative_to(ROOT)} ({len(ordered_int)} refs)")


if __name__ == "__main__":
    main()
