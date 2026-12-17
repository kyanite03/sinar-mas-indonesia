"""Check whether the BPS WebAPI exposes the labour tables that fail on bps.go.id.

Run on your own computer (not shared):
  Windows PowerShell:  $env:BPS_KEY = "<your key>"
                       python code/data_pipeline/acquisition/bps_api_check.py
Output: bps_api_subject520_vars.json (list of dynamic tables the API offers for Tenaga Kerja)
        bps_api_matches.json (static tables whose title matches the missing ones)
API notes (fixed 2 Dec 2026):
  - The API's subject id for Tenaga Kerja is 6, not the website's 520.
  - The website's failing "type-3" tables are *static tables* in the API (model/statictable),
    fetched via /v1/api/view/domain/0000/model/statictable/lang/ind/id/<table_id>/key/<key>/
  - Dynamic-table data needs a year: .../model/data/.../var/<id>/th/<year-1900>/
The key is read from the BPS_KEY environment variable and never written to disk.
"""
import json, os, sys, urllib.parse, urllib.request

KEY = os.environ.get("BPS_KEY")
if not KEY:
    sys.exit("Set the BPS_KEY environment variable first (see top of file).")

BASE = "https://webapi.bps.go.id/v1/api/list"
VIEW = "https://webapi.bps.go.id/v1/api/view"
HERE = os.path.dirname(os.path.abspath(__file__))
TARGETS = ["umur dan jenis kegiatan",  # BPS titles it "Golongan Umur"
           "pendidikan tertinggi yang ditamatkan dan jenis kegiatan",
           "provinsi dan jenis kegiatan"]

def get(path, base=BASE):
    url = f"{base}/{path}/key/{KEY}/"
    try:
        with urllib.request.urlopen(url, timeout=60) as r:
            return json.load(r)
    except Exception as e:  # never let the key leak into error messages
        raise RuntimeError(str(e).replace(KEY, "***")) from None

# 1. Every variable (table) the API lists under Tenaga Kerja (API subject 6)
items, page = [], 1
while True:
    j = get(f"model/var/lang/ind/domain/0000/subject/6/page/{page}")
    if j.get("data-availability") != "available":
        print("API response:", json.dumps(j)[:500]); break
    meta, rows = j["data"][0], j["data"][1]
    items += rows
    if page >= meta.get("pages", 1): break
    page += 1
os.makedirs(os.path.join(HERE, "..", "..", "..", "raw-data", "indonesia"), exist_ok=True)
json.dump(items, open(os.path.join(HERE, "..", "..", "..", "raw-data", "indonesia", "bps_api_subject520_vars.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"{len(items)} dynamic tables listed under Tenaga Kerja")

# 2. The failing website tables are static tables: search them by keyword and pull each one
matches, out = [], {}
for t in TARGETS:
    q = urllib.parse.quote("jenis kegiatan" if "jenis kegiatan" in t else t)
    j = get(f"model/statictable/lang/ind/domain/0000/keyword/{q}")
    rows = j["data"][1] if j.get("data-availability") == "available" else []
    matches += [v for v in rows if t in v.get("title", "").lower() and v not in matches]
for v in matches:
    tid = v["table_id"]
    print("Fetching static table", tid, v["title"][:90])
    try:
        d = get(f"domain/0000/model/statictable/lang/ind/id/{tid}", base=VIEW)["data"]
        out[str(tid)] = {"title": v["title"], "updated": d.get("updt_date"), "html_table": d.get("table")}
    except Exception as e:
        out[str(tid)] = {"title": v["title"], "error": str(e)}
json.dump(out, open(os.path.join(HERE, "..", "..", "..", "raw-data", "indonesia", "bps_api_matches.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=1)
print(f"{len(matches)} matching static tables saved to bps_api_matches.json" if matches
      else "No matching tables: the API doesn't expose them either.")
