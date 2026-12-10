#!/usr/bin/env bash
# Build the Kimi/Gamma handoff zip.
#
# Lean default (what Gamma actually needs):
#   report/Final_Report_DRAFT.md + report/FIGURES.md   - the doc and the figure manifest
#   data/  - only the files those two documents and docs/DATA_MAP.md actually reference
#   docs/DATA_MAP.md + docs/SOURCES.md                 - provenance and pathway rules
#   README.md                                          - paste-into-Gamma prompt
#
# Opt-ins for a fuller bundle:
#   --with-figs       the 25 PNGs the report embeds (style reference only)
#   --with-code       pipeline + report scripts (provenance; Gamma cannot run them)
#   --with-sections   the 13 section files (edit units; duplicates the built doc)
#   --full-data       all of data/ except data/reference/ and known artifacts
#
# Usage:  ./make_handoff.sh [--with-figs] [--with-code] [--with-sections] [--full-data]
set -euo pipefail
cd "$(dirname "$0")"
ROOT=$(pwd)

WITH_FIGS=0
WITH_CODE=0
WITH_SECTIONS=0
FULL_DATA=0
for a in "$@"; do
  case "$a" in
    --with-figs) WITH_FIGS=1 ;;
    --with-code) WITH_CODE=1 ;;
    --with-sections) WITH_SECTIONS=1 ;;
    --full-data) FULL_DATA=1 ;;
    *) echo "unknown flag: $a (use --with-figs --with-code --with-sections --full-data)" >&2; exit 1 ;;
  esac
done

./report/build.sh

STAMP=$(date +%Y-%m-%d)
STAGE=$(mktemp -d)
ALLOW=$(mktemp)
trap 'rm -rf "$STAGE" "$ALLOW"' EXIT

mkdir -p "$STAGE/report" "$STAGE/docs"

# 1) report: the built doc and the figure manifest (the two files Gamma reads)
cp report/Final_Report_DRAFT.md report/FIGURES.md "$STAGE/report/"

# 2) data: only files the report, FIGURES.md and DATA_MAP.md actually reference
if [ "$FULL_DATA" = 1 ]; then
  cp -R data "$STAGE/data"
  rm -rf "$STAGE/data/reference"
  rm -f "$STAGE/data/australia/abs/census2021_occupation_totals_check.csv"
  rm -f "$STAGE/data/market/rto_offshore_sites_sourced.csv"
  rm -f "$STAGE/data/outputs/risk/risk_register_merged_2026-12-10.csv"
else
  mkdir -p "$STAGE/data"
  rg -o 'data/[A-Za-z0-9_./-]+\.(csv|json|geojson|xlsx)' \
     report/Final_Report_DRAFT.md report/FIGURES.md docs/DATA_MAP.md \
    | cut -d: -f2 | sort -u > "$ALLOW"
  # DATA_MAP sometimes names files without the data/ prefix - resolve those basenames too
  rg -o '`[A-Za-z0-9_]+\.(csv|json|geojson|xlsx)`' report/Final_Report_DRAFT.md docs/DATA_MAP.md \
    | sed 's/^[^:]*://; s/`//g' | sort -u | while read -r name; do
      find data -name "$name" -not -path 'data/reference/*' -print
    done >> "$ALLOW"
  sort -u "$ALLOW" -o "$ALLOW"
  printf 'data/_manifest.csv\ndata/_coverage.csv\n' >> "$ALLOW"
  while read -r f; do
    if [ -f "$f" ]; then
      mkdir -p "$(dirname "$STAGE/$f")"
      cp "$f" "$STAGE/$f"
    fi
  done < "$ALLOW"
fi

# 3) docs: provenance the AI may need (DATA_MAP traces figure -> CSV; SOURCES holds the pathway rules)
cp docs/DATA_MAP.md docs/SOURCES.md "$STAGE/docs/"

# 4) opt-ins
if [ "$WITH_FIGS" = 1 ]; then
  mkdir -p "$STAGE/reference/figures"
  rg -o 'figures/[A-Za-z0-9_./-]+\.png' report/Final_Report_DRAFT.md \
    | cut -d: -f2 | sort -u | while read -r f; do
    mkdir -p "$(dirname "$STAGE/reference/$f")"
    cp "$f" "$STAGE/reference/$f"
  done
fi
if [ "$WITH_CODE" = 1 ]; then
  cp -R code "$STAGE/code"
  find "$STAGE/code" -type d -name __pycache__ -prune -exec rm -rf {} +
fi
if [ "$WITH_SECTIONS" = 1 ]; then
  cp -R report/sections "$STAGE/report/sections"
fi

# 5) zip README
cat > "$STAGE/README.md" <<'EOF'
# Handoff bundle for Kimi Slides / Gamma (lean build)

Two files drive the job:

- `report/Final_Report_DRAFT.md` - the report text.
- `report/FIGURES.md` - every figure, its source CSV, and the native chart type to rebuild it with.

Supporting material:

- `data/` - only the CSVs the report and the figure manifest actually cite.
- `docs/DATA_MAP.md` - figure -> CSV -> script tracing; `docs/SOURCES.md` - citations and pathway rules.

The `![...](../figures/...)` image links inside the report are intentionally left
unresolved: rebuild each figure as a native chart from its CSV instead.

## Paste this prompt into Kimi/Gamma

Rebuild every figure as a native, editable chart or diagram using only the data
files listed in report/FIGURES.md. Do not embed any PNG. Do not estimate, round,
summarise or re-state any number that is not in the provided data. Use consistent
units, colour scheme and chart styling across the whole document. After
generation, check every chart against its source CSV.
EOF

ZIP="$ROOT/handoff-$STAMP.zip"
rm -f "$ZIP"
( cd "$STAGE" && zip -q -r "$ZIP" . )
echo "Wrote $ZIP ($(du -h "$ZIP" | cut -f1), $(unzip -l "$ZIP" | tail -1 | awk '{print $2}') files)"
