"""Fetch and extract BPS WebAPI provincial unemployment (TPT & count) by education for Banten (3600), Jawa Barat (3200), and DKI Jakarta (3100).

Reads BPS_API_KEY (or BPS_KEY) from environment or local gitignored `.env` at repo root.
Saves raw JSON to `raw-data/indonesia/bps_provincial_education_data.json` (gitignored)
and writes clean CSV to `data/indonesia/14_unemployment_by_education_bsd_provinces.csv`.

Usage:
    python3 code/data_pipeline/acquisition/bps_provincial_fetch.py
"""
import csv
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
RAW_OUT = ROOT / "raw-data" / "indonesia" / "bps_provincial_education_data.json"
CSV_OUT = ROOT / "data" / "indonesia" / "14_unemployment_by_education_bsd_provinces.csv"


def load_key() -> str:
    key = os.environ.get("BPS_API_KEY") or os.environ.get("BPS_KEY")
    if key:
        return key.strip()
    env_file = ROOT / ".env"
    if env_file.exists():
        for line in env_file.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            if k.strip() in ("BPS_API_KEY", "BPS_KEY") and v.strip():
                return v.strip().strip('"').strip("'")
    sys.exit("Missing BPS_API_KEY (set env var or place in gitignored .env).")


KEY = load_key()
BASE = "https://webapi.bps.go.id/v1/api"


def api_get(path: str):
    url = f"{BASE}/{path}/key/{KEY}/"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        raise RuntimeError(str(e).replace(KEY, "***")) from None


# (domain_code, province_name, var_id, metric_type)
TARGETS = [
    ("3600", "Banten", 1011, "tpt_pct"),
    ("3600", "Banten", 1003, "unemployed_persons"),
    ("3200", "Jawa Barat", 988, "tpt_pct"),
    ("3100", "DKI Jakarta", 1282, "tpt_pct"),
]
# BPS year codes = year - 1900 (126 = 2026, 125 = 2025, 124 = 2024)
YEARS = [126, 125, 124]


def main():
    raw_dump = {}
    rows = []

    for dom, prov, vid, metric in TARGETS:
        for th in YEARS:
            year = 1900 + th
            tag = f"{dom}_var{vid}_{year}"
            try:
                j = api_get(f"list/model/data/lang/ind/domain/{dom}/var/{vid}/th/{th}")
            except Exception as e:
                print(f"{tag}: error {e}")
                continue
            if j.get("data-availability") != "available":
                print(f"{tag}: not available")
                continue
            raw_dump[tag] = j
            vervars = {str(x["val"]): x["label"] for x in j.get("vervar", [])}
            turvars = {str(x["val"]): x["label"] for x in j.get("turvar", [])}
            turtahuns = {str(x["val"]): x["label"] for x in j.get("turtahun", [])}
            v_id = str(j["var"][0]["val"])
            v_label = j["var"][0]["label"]
            dc = j.get("datacontent", {})
            count = 0
            for vv_id, vv_lbl in vervars.items():
                for tv_id, tv_lbl in turvars.items():
                    for tt_id, tt_lbl in turtahuns.items():
                        k = f"{vv_id}{v_id}{tv_id}{th}{tt_id}"
                        if k in dc:
                            rows.append([
                                dom, prov, vid, v_label, metric, year, tt_lbl, vv_lbl, tv_lbl, dc[k],
                            ])
                            count += 1
            print(f"{tag} ({prov} {metric} {year}): {count} cells")

    RAW_OUT.parent.mkdir(parents=True, exist_ok=True)
    RAW_OUT.write_text(json.dumps(raw_dump, ensure_ascii=False, indent=2), encoding="utf-8")

    CSV_OUT.parent.mkdir(parents=True, exist_ok=True)
    with CSV_OUT.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "domain", "province", "var_id", "var_title", "metric",
            "year", "period", "education", "breakdown", "value",
        ])
        w.writerows(rows)
    print(f"\nSaved {len(rows)} rows to {CSV_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
