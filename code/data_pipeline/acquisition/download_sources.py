"""Re-download the official source files into raw_data/ (Agent 1: data acquisition).

    python3 src/acquisition/download_sources.py [RAW_DIR]

Standard library only. Downloads each file as published, unmodified. Files that already
exist are skipped. Government sites sometimes move or replace files after a new release:
a failed URL is reported, and the rest still download. The capture date for the
original collection was 25-26 November 2026; a re-run today may get newer releases.

Four sources were captured from web pages and APIs rather than downloaded as files
(Home Affairs occupation list JSON, Workforce Australia vacancy API, SEEK search pages,
Your Career profile pages). See browser_capture.js for how they were captured.
"""
import sys, time, urllib.request
from pathlib import Path

RAW = Path(sys.argv[1] if len(sys.argv) > 1 else "raw_data")
UA = {"User-Agent": "Mozilla/5.0 (research download; BSD City Talent Hub feasibility study)"}

JSA = "https://www.jobsandskills.gov.au/sites/default/files"
ABS_LFS = "https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia-detailed/mar-2026"
ABS_ANZ = "https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022"
DEWR = "https://www.dewr.gov.au/download"

FILES = {
    "jobs_skills_australia/occupation_shortage_list_2026": [
        f"{JSA}/2026-10/2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx",
        f"{JSA}/2026-10/2026_unit_group_shortage_list_-_4_digit_anzsco.xlsx",
        f"{JSA}/2026-10/2026%20OSL%20Key%20Findings%20Report%20Downloadable%20Figures%20and%20Tables.xlsx",
        f"{JSA}/2026-10/2026_osl_key_findings_report.pdf",
        f"{JSA}/2026-10/2026_osd_report.pdf",
        f"{JSA}/2026-10/2026_osd_report_downloadable_figures_and_tables.xlsx",
        f"{JSA}/2026-10/2026_osl_methodology.pdf",
    ],
    "jobs_skills_australia/occupation_shortage_list_2025": [
        f"{JSA}/2025-10/2025%20Occupation%20Shortage%20List%20-%206%20digit%20ANZSCO%20and%20OSCA.xlsx",
        f"{JSA}/2025-10/2025%20Unit%20Group%20Shortage%20List%20-%204%20digit%20ANZSCO.xlsx",
    ],
    "jobs_skills_australia/employment_projections": [
        f"{JSA}/2025-11/employment_projections_-_may_2025_to_may_2035.xlsx",
        f"{JSA}/2025-12/employment_projection_-_summary.pdf",
    ],
    "jobs_skills_australia/internet_vacancy_index_oct2026": [
        f"{JSA}/2026-11/internet_vacancies_anzsco4_occupations_states_and_territories_-_october_2026.xlsx",
        f"{JSA}/2026-11/internet_vacancies_anzsco4_occupations_jsa_remoteness_and_northern_australia_classification_-_october_2026.xlsx",
        f"{JSA}/2026-11/internet_vacancies_anzsco2_occupations_states_and_territories_-_october_2026.xlsx",
        f"{JSA}/2026-11/internet_vacancies_anzsco_skill_level_states_and_territories_-_october_2026.xlsx",
    ],
    "your_career/profile_datasets": [
        f"{JSA}/2026-07/ANZSCO%20Occupation%20data%20-%20February%202026.xlsx",
        f"{JSA}/2026-04/industry_data_-_february_2026.xlsx",
    ],
    "abs/labour_force_detailed_mar2026": [f"{ABS_LFS}/{t}.xlsx" for t in ("EQ06", "EQ07a", "EQ08", "EQ09")],
    "abs/anzsco_2022": [
        f"{ABS_ANZ}/anzsco%202022%20structure%20062023.xlsx",
        f"{ABS_ANZ}/anzsco%202022%20index%20of%20principal%20titles%2C%20alternative%20titles%20and%20specialisations%20062023.xlsx",
        f"{ABS_ANZ}/anzsco%202022%20correspondence%20tables.xlsx",
    ],
    "dewr": [
        (f"{DEWR}/17559/australian-apprenticeships-priority-list-1-april-2026/42585/australian-apprenticeships-priority-list-1-april-2026/pdf",
         "australian_apprenticeships_priority_list_1_april_2026.pdf"),
        (f"{DEWR}/13750/australian-apprenticeships-priority-list-factsheet/41876/australian-apprenticeships-priority-list-factsheet/pdf",
         "australian_apprenticeships_priority_list_factsheet.pdf"),
    ],
    "home_affairs": [
        ("https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-31-dec-2025.pdf",
         "VISAtemp-res-skilled-report-31-dec-2025.pdf"),  # name the cleaning scripts look for
    ],
}


def name_of(url):
    return urllib.request.url2pathname(url.rsplit("/", 1)[1])


def main():
    ok, failed = 0, []
    for folder, items in FILES.items():
        d = RAW / folder
        d.mkdir(parents=True, exist_ok=True)
        for item in items:
            url, name = item if isinstance(item, tuple) else (item, name_of(item))
            dst = d / name
            if dst.exists():
                print("skip  ", dst); ok += 1; continue
            try:
                with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=120) as r:
                    dst.write_bytes(r.read())
                print("saved ", dst); ok += 1
            except Exception as e:  # keep going; report at the end
                print("FAILED", url, "->", e); failed.append(url)
            time.sleep(1)
    print(f"\n{ok} files present, {len(failed)} failed")
    if failed:
        print("Failed URLs (check the source page for a newer file name):", *failed, sep="\n  ")


if __name__ == "__main__":
    main()
