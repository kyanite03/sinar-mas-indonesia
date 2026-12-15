#!/usr/bin/env bash
# Rebuild report/Final_Report_DRAFT.md by concatenating the section files in
# sections/ in filename order. The section files are the edit units; this file
# is the single rendered document.
set -euo pipefail
cd "$(dirname "$0")"

out=Final_Report_DRAFT.md

cat sections/[0-9][0-9]-*.md > "$out"

echo "Rebuilt $out ($(wc -l < "$out") lines from $(ls sections/[0-9][0-9]-*.md | wc -l) section files)"

# Release QA: glossary / acronym consistency (fails the build on any issue)
python3 check_acronyms.py "$out"
