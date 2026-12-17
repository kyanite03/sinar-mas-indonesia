"""Public alternatives to BPS SILASTIK microdata (Pool B sizing + Provincial TPT).

Run in WSL (where internet access and BPS_API_KEY are configured):
    export BPS_API_KEY="your_key_here"
    python code/data_pipeline/acquisition/fetch_ilostat_and_bps_api.py

1. ILOSTAT (FREE, NO KEY NEEDED — derived directly from BPS Sakernas microdata!):
   Downloads Indonesia employment by ISCO-08 2-digit occupation (sub-major groups:
   e.g. 53 Personal Care Workers, 51 Personal Service Workers [cooks/chefs],
   72 Metal/Machinery Trades [welders, fitters, mechanics], 71 Building Trades
   [carpenters, painters]) cross-tabulated by sex / informal status where available.
   Bulk URLs: https://rplumber.ilo.org/data/indicator/?id=<INDICATOR>&ref_area=IDN&format=.csv

2. BPS WebAPI (uses user's BPS_API_KEY):
   Queries Jawa Barat (domain 3200) and Banten (domain 3600) plus National (0000)
   for TPT by highest education completed (SMA Umum vs SMK) to cleanly resolve
   §2.4.1 without 403 scraping issues.
"""
import os
from pathlib import Path
import urllib.request
import urllib.parse
import json

OUT = Path("data/indonesia/public_api_pull_2026-12-10")
OUT.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# PART 1: ILOSTAT Open API (BPS Sakernas harmonised to ISCO-08 2-digit)
# ---------------------------------------------------------------------------
ILOSTAT_INDICATORS = {
    # Employment by sex and occupation - ISCO-08 level 2 (thousands)
    "idn_emp_sex_isco2.csv": "EMP_TEMP_SEX_OC2_NB_A",
    # Employment by sex, age and occupation - ISCO-08 level 1 (thousands)
    "idn_emp_sex_age_isco1.csv": "EMP_TEMP_SEX_AGE_OCU_NB_A",
    # Informal employment by sex and occupation - ISCO-08 level 1 (thousands)
    "idn_informal_sex_isco1.csv": "EMP_NIFL_SEX_OCU_NB_A",
    # Employment by sex, status in employment and occupation - ISCO-08 level 1
    "idn_emp_sex_ste_isco1.csv": "EMP_TEMP_SEX_STE_OCU_NB_A",
}


def fetch_ilostat() -> None:
    print("=== Fetching ILOSTAT public Sakernas/ISCO-08 CSVs for Indonesia (IDN) ===")
    for filename, ind_id in ILOSTAT_INDICATORS.items():
        url = f"https://rplumber.ilo.org/data/indicator/?id={ind_id}&ref_area=IDN&format=.csv"
        dest = OUT / filename
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=45) as resp:
                data = resp.read()
            dest.write_bytes(data)
            lines = data.decode("utf-8", errors="ignore").splitlines()
            print(f"  OK  {filename} ({len(lines)} rows) <- {ind_id}")
        except Exception as exc:
            print(f"  ERR {filename} ({ind_id}): {exc}")


# ---------------------------------------------------------------------------
# PART 2: BPS WebAPI (Provincial TPT by Education: Jabar 3200, Banten 3600, Nat 0000)
# ---------------------------------------------------------------------------
def search_bps_tables(api_key: str, domain: str, keyword: str) -> None:
    q = urllib.parse.quote(keyword)
    url = f"https://webapi.bps.go.id/v1/api/list/model/statictable/domain/{domain}/keyword/{q}/key/{api_key}/"
    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            payload = json.loads(resp.read().decode("utf-8"))
        out_path = OUT / f"bps_search_{domain}_{keyword.replace(' ', '_')}.json"
        out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        items = payload.get("data", [None, []])
        count = len(items[1]) if isinstance(items, list) and len(items) > 1 and isinstance(items[1], list) else 0
        print(f"  OK  domain={domain} keyword='{keyword}' -> {count} tables saved to {out_path.name}")
    except Exception as exc:
        print(f"  ERR domain={domain} keyword='{keyword}': {exc}")


def main() -> None:
    fetch_ilostat()
    api_key = os.environ.get("BPS_API_KEY", "").strip()
    if not api_key:
        print("\n[INFO] BPS_API_KEY env var not set; skipping BPS WebAPI queries.")
        print("       Run: export BPS_API_KEY='<key>' && python code/data_pipeline/acquisition/fetch_ilostat_and_bps_api.py")
        return
    print("\n=== Querying BPS WebAPI for TPT by Education & KBJI ===")
    for dom in ("0000", "3200", "3600"):
        search_bps_tables(api_key, dom, "Pengangguran Terbuka Pendidikan")
        search_bps_tables(api_key, dom, "Jenis Pekerjaan Utama")


if __name__ == "__main__":
    main()
