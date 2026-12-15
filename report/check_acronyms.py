#!/usr/bin/env python3
"""Glossary and acronym consistency check for a built report markdown file (stdlib only).

Usage: python3 check_acronyms.py REPORT.md [--verbose] [--names A,B,...]

  --names  extra proper names (e.g. organisation short names) treated like IGNORE; a glossary
           entry listed here is exempt from the first-use rule but must still appear in the body

Scopes (located by heading):
  exec  = "## Executive summary" up to the first "## 1." heading
  body  = "## 1." heading up to "## List of figures" / "## Glossary" (end of the appendices)
Everything before the Executive summary (title, Contents, key visualisations, key abbreviations),
the List of figures, the Glossary, References and anything after are excluded from both scopes.
Each scope must define an acronym at its own first use.

Checks (each must report 0):
  1 glossary-unused     glossary entry whose term (acronym or plain term) never appears in exec+body
  2 acronym-unused      acronym entry where the acronym itself never appears in exec+body
                        (e.g. only the full form is used, so the entry should be a plain term)
  3 first-use           acronym whose first use in a scope is not written "Full form (ACR)"
  4 undefined           acronym-like token (2-7 capitals, used >= 2 times in exec+body) that is
                        neither a glossary entry nor defined inline as "Full form (ACR)" anywhere,
                        and is not in the IGNORE list of names / codes below

  5 key-abbrev        "Key abbreviations" table (front matter) entry that is not a glossary acronym
                        or never appears as an acronym in exec+body

Exit 1 if any count is non-zero, else 0.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

# Tokens that look like acronyms but are names, place codes, codes or units, not jargon to define.
IGNORE = {
    # Australian states / territories and countries
    "NSW", "VIC", "QLD", "WA", "SA", "NT", "ACT", "TAS", "NZ", "UK", "US", "USA", "UAE", "PNG",
    # Roman numerals (Certificate III / IV, Appendix II ...)
    "II", "III", "IV", "VI", "VII", "VIII",
    # Currency / units / generic tokens
    "AUD", "IDR", "USD", "JPY", "PDF", "URL", "CSV", "XLSX", "ID", "OK", "AM", "PM", "UTC",
    "FY", "YE", "YOY", "Q1", "Q2", "Q3", "Q4", "H1", "H2", "N/A", "NA",
    # Indonesian legal-instrument prefixes (Law = UU, Government Regulation = PP, Presidential Reg. = Perpres)
    "UU", "PP", "PT", "TBK", "CV",
    # Region labels used in tables and figure titles (South-East Asia; Australia and New Zealand)
    "SE", "ANZ", "AU",
    # Named organisations, databases and providers used as proper names (not jargon)
    "COVID", "ILOSTAT", "BNI", "BRI", "BTN", "DKI", "CQU", "CDU", "UNE", "RMIT", "IHMS", "UNSW", "ANU", "UTS", "OECD", "ILO", "IOM", "UN",
    "WHO", "ASEAN", "APEC", "G20", "BSD", "AS", "NZS", "ISO",
    # Classification / qualification codes printed as identifiers
    "AUR", "MEM", "CPC", "SIT", "CHC", "FBP", "UEE", "MSF", "BSB", "HLT", "TLI", "RII",
    # CEFR / test levels
    "A1", "A2", "B1", "B2", "C1", "C2", "N4", "N5",
}

GLOSSARY_ALIASES = {
    # glossary term -> regex used to find it in the text (when the term itself is not literal text)
    "Blue-collar (Section 1 definition)": r"blue-collar",
    "Clear / on balance": r"\bon balance\b",
    "Direct / indirect roles": r"\b(?:direct|indirect) (?:care )?roles?\b",
    "Shortage drivers": r"\bshortage drivers?\b",
    "Ads per 100 employed": r"ads per 100 (?:employed|workers)",
    "Care, Kitchen and Trades streams": r"\bCare, Kitchen and Trades\b",
}

# Glossary acronym entries that are proper names with no expansion (exempt from the first-use rule)
NAME_ENTRIES = {"D-HUB"}

H_EXEC = re.compile(r"^## Executive summary\b", re.M)
H_BODY = re.compile(r"^## 1\.", re.M)
H_END = re.compile(r"^## (?:List of figures|Glossary)\b", re.M)
H_GLOSS = re.compile(r"^## Glossary\b", re.M)

MASKS = [
    re.compile(r"<sup>.*?</sup>", re.S),                    # citations
    re.compile(r"\]\([^)\n]*\)"),                           # markdown link / image targets
    re.compile(r"<[^>\n]+>"),                               # HTML tags and attributes
    re.compile(r"https?://[^\s)>\"']+"),                    # bare URLs
    re.compile(r"\{#[^}\n]*\}"),                            # heading ids
]
TOKEN = re.compile(r"(?<![A-Za-z0-9_])(?<![A-Z]-)([A-Z][A-Z0-9&]*[A-Z0-9](?:-[A-Z][A-Z0-9]*)*)(?:s|'s|’s)?(?![A-Za-z0-9_])")
# a token directly after "PT " or before " Group" / " Tbk" is a company name
COMPANY = r"(?:(?<=PT ){t}|{t}(?= (?:[Gg]roup|Tbk)\b))"
STOP = {"the", "of", "and", "for", "a", "an", "in", "on", "to", "by", "or", "at", "with", "from", "under",
        "its", "is", "that", "which", "e.g", "eg", "australian", "australia", "indonesian", "indonesia",
        "indonesia's", "australia's", "national", "former", "name"}


def mask(text: str) -> str:
    for rx in MASKS:
        text = rx.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), text)
    return text


def is_acronym_word(w: str) -> bool:
    w = w.strip()
    if not w or not re.fullmatch(r"[A-Z][A-Za-z0-9&\-]*", w):
        return False
    letters = [c for c in w if c.isalpha()]
    upper = sum(c.isupper() for c in letters)
    return upper >= 2 and upper >= len(letters) - 1


def acronym_rx(acr: str) -> re.Pattern:
    return re.compile(r"(?<![A-Za-z0-9_])(?<![A-Z]-)" + re.escape(acr) + r"(?:s|'s|’s)?(?![A-Za-z0-9_])")


def parse_glossary(text: str) -> list[tuple[str, str]]:
    m = H_GLOSS.search(text)
    if not m:
        raise SystemExit("no '## Glossary' heading found")
    rows = []
    for line in text[m.end():].splitlines():
        if line.startswith("## ") or line.strip() == "---":
            break
        if line.startswith("|") and not line.startswith(("| Term", "|---", "| ---")):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 2:
                rows.append((cells[0], cells[1]))
    return rows


def acronyms_of(term: str) -> list[str]:
    """Acronym entries: 'ABS', 'SMA / SMK', 'EF EPI', 'IA-CEPA'. Plain terms return []."""
    parts = [p.strip() for p in term.split(" / ")]
    if all(all(is_acronym_word(w) for w in p.split()) for p in parts):
        return parts
    return []


def content_words(text: str) -> list[str]:
    words = [w.strip(".,;*`'’()").lower() for w in text.split()]
    return [w for w in words if len(w) > 2 and w not in STOP]


def first_use_ok(scope: str, pos: int, acr: str, meaning: str) -> bool:
    """'Full form (ACR)': the acronym opens a parenthesis and the full form's words precede it.
    The full form is the glossary meaning up to its first colon (or, for non-English names, the
    English gloss after the colon); at least two of its first content words must appear in the
    160 characters before the parenthesis."""
    before = scope[max(0, pos - 160):pos]
    if not before.endswith("("):
        return False
    window = before.lower()
    head, _, desc = meaning.partition(":")
    for words in (content_words(head)[:4], content_words(desc)[:5]):
        if words and sum(w in window for w in words) >= min(2, len(words)):
            return True
    return False


def line_of(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def main(argv: list[str]) -> int:
    names: set[str] = set()
    args: list[str] = []
    it = iter(argv)
    for a in it:
        if a == "--names":
            names |= {n.strip() for n in next(it, "").split(",") if n.strip()}
        elif a.startswith("--names="):
            names |= {n.strip() for n in a.split("=", 1)[1].split(",") if n.strip()}
        elif not a.startswith("-"):
            args.append(a)
    verbose = "--verbose" in argv or "-v" in argv
    if len(args) != 1 or "-h" in argv or "--help" in argv:
        print(__doc__)
        return 2
    path = Path(args[0])
    raw = path.read_text(encoding="utf-8")
    me, mb, mend = H_EXEC.search(raw), H_BODY.search(raw), H_END.search(raw)
    if not (me and mb and mend and me.start() < mb.start() < mend.start()):
        raise SystemExit("could not locate Executive summary / section 1 / List of figures headings")
    masked = mask(raw)
    scopes = {"exec": (me.start(), mb.start()), "body": (mb.start(), mend.start())}
    text = {k: masked[a:b] for k, (a, b) in scopes.items()}
    both = text["exec"] + "\n" + text["body"]

    glossary = parse_glossary(raw)
    gl_acr: dict[str, str] = {}
    gl_words: set[str] = set()   # acronym-like words inside plain glossary terms, e.g. "MD 121/122"
    problems: dict[str, list[str]] = {"glossary-unused": [], "acronym-unused": [], "first-use": [], "undefined": []}

    for term, meaning in glossary:
        acrs = acronyms_of(term)
        if acrs:
            for a in acrs:
                gl_acr[a] = meaning
            if not any(acronym_rx(a).search(both) for a in acrs):
                problems["acronym-unused"].append(f"{term}: acronym never used in the body")
                problems["glossary-unused"].append(f"{term}: not in the body")
            continue
        gl_words |= {w for w in re.split(r"[\s/]+", term) if is_acronym_word(w)}
        pat = GLOSSARY_ALIASES.get(term)
        if pat is None:
            t = re.sub(r"\s*\([^)]*\)", "", term)
            pat = r"(?<![A-Za-z])" + re.escape(t).replace(r"\ ", r"[\s-]+") + r"(?:s|es)?(?![A-Za-z])"
        if not re.search(pat, both, re.I):
            problems["glossary-unused"].append(f"{term}: not in the body")

    # 3: first use in each scope written as "Full form (ACR)"
    for acr, meaning in sorted(gl_acr.items()):
        if acr in names or acr in NAME_ENTRIES:
            continue
        rx = acronym_rx(acr)
        for name, (a, _b) in scopes.items():
            m = rx.search(text[name])
            if m and not first_use_ok(text[name], m.start(), acr, meaning):
                ln = line_of(raw, a + m.start())
                ctx = " ".join(text[name][max(0, m.start() - 60):m.end() + 20].split())
                problems["first-use"].append(f"{acr} [{name}] line {ln}: ...{ctx}...")

    # 4: undefined recurring acronym-like tokens
    counts: dict[str, int] = {}
    first: dict[str, int] = {}
    for m in TOKEN.finditer(both):
        tok = m.group(1)
        caps = sum(c.isupper() for c in tok)
        if not 2 <= caps <= 7:
            continue
        counts[tok] = counts.get(tok, 0) + 1
        first.setdefault(tok, m.start())
    for tok, n in sorted(counts.items()):
        if re.fullmatch(r"FY\d{2,4}", tok):                                # financial-year labels
            continue
        if n < 2 or tok in IGNORE or tok in names or tok in gl_acr or tok in gl_words:
            continue
        if any(tok in a.split("-") or tok in a.split() for a in gl_acr):   # part of a glossary acronym
            continue
        t = re.escape(tok)
        if len(re.findall(COMPANY.format(t=t), both)) == len(re.findall(r"(?<![A-Za-z0-9_])" + t + r"(?![A-Za-z0-9_])", both)):
            continue                                                         # only ever a company name
        if re.search(r"\(" + re.escape(tok) + r"(?:s)?[),;]", both):          # defined inline somewhere
            continue
        problems["undefined"].append(f"{tok} x{n}")

    # 5: front-matter Key abbreviations table
    problems["key-abbrev"] = []
    mk = re.search(r"^#+ Key abbreviations\s*$", raw[:me.start()], re.M)
    if mk:
        for line in raw[mk.end():me.start()].splitlines():
            if line.startswith("|") and not line.startswith(("| Abbreviation", "| ---", "|---")):
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                for abbr in cells[0::2]:
                    for a in (x.strip() for x in abbr.split(" / ")):
                        if a and a not in gl_acr:
                            problems["key-abbrev"].append(f"{a}: not a glossary acronym entry")
                        elif a and not acronym_rx(a).search(both):
                            problems["key-abbrev"].append(f"{a}: not used as an acronym in the body")

    labels = {
        "glossary-unused": "glossary entries absent from the body",
        "acronym-unused": "acronym entries whose acronym never appears in the body",
        "first-use": "acronyms whose first use (exec summary or body) is not 'Full form (ACR)'",
        "undefined": "recurring non-name acronyms in neither the glossary nor an inline definition",
        "key-abbrev": "Key abbreviations entries not in the glossary or not used in the body",
    }
    print(f"check_acronyms: {path}  ({len(glossary)} glossary entries, {len(gl_acr)} acronyms)")
    total = 0
    for k, lab in labels.items():
        items = problems[k]
        total += len(items)
        print(f"  {len(items):3d}  {lab}")
        if items and (verbose or len(items) <= 40):
            for it in items:
                print(f"         - {it}")
    print("PASS" if total == 0 else f"FAIL ({total})")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
