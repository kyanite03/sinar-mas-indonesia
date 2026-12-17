"""Raw downloads -> the CSVs in data/australia, data/market and data/reference. No network access.

The raw files are not published: docs/SOURCES.md gives the download link for each one. Save them
anywhere inside raw-data/ at the repository root (gitignored). Folder layout does not matter: files are
found by name, so one flat folder works. Then run from anywhere:

    python3 code/data_pipeline/extract.py                 # rebuild data/ in place
    python3 code/data_pipeline/extract.py --out /tmp/x    # write to another folder instead (same sub-folders)
    python3 code/data_pipeline/extract.py --bp0019 <unzipped BP0019 xlsx folder>   # also rebuild the BP0019 extract

Two sources are PDFs and need `pdftotext -layout` (poppler-utils); without it they are skipped:
the Home Affairs temporary resident (skilled) report (482 grants) and the DEWR apprenticeship priority list.

One function per source batch, merged from three earlier scripts with their code unchanged:
  jsa_abs_home_affairs()  JSA projections, 2026 OSL, JSA occupation/industry profiles, ABS EQ06/EQ08,
                          Home Affairs occupation lists, 482 grants (PDF)
  osl2025_listings_dewr() 2025 OSL state ratings, SEEK + Workforce Australia listings, keyword vacancy
                          totals, employers seen in listings, DEWR apprenticeship priority list (PDF)
  ivi_profiles_anzsco()   JSA Internet Vacancy Index, Your Career profile pages, ABS EQ07a/EQ09,
                          ANZSCO 2022 structure and title index, JSA OSL/OSD report tables
  bp0019()                Home Affairs BP0019 pivot cache -> Indonesia and four peer countries
  country_profile()       Home Affairs Indonesia country profile page (tables 1-4) -> one long table
Each function writes to a staging folder; route() then moves every file to its place in data/.
"""
import argparse, csv, datetime as dt, glob, html, json, os, re, shutil, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
import openpyxl
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

# staging file name -> path under data/ (None = written by the extraction but not kept)
ROUTE = {
    "employment_projections_occupation.csv": "australia/jsa", "employment_projections_industry.csv": "reference",
    "employment_projections_state.csv": "reference", "shortage_status_occupation.csv": "australia/jsa",
    "shortage_status_unit_group.csv": "australia/jsa", "occupation_profile.csv": "australia/jsa",
    "industry_overview.csv": "reference", "employment_current_occupation_state.csv": "reference",
    "employment_current_industry_state.csv": "reference", "visa_occupation_lists.csv": "australia/home-affairs",
    "visa_482_grants_by_occupation.csv": "australia/home-affairs", "visa_482_grants_by_citizenship.csv": "reference",
    "shortage_status_occupation_2025_by_state.csv": "australia/jsa", "shortage_status_unit_group_2025_by_state.csv": "reference",
    "vacancies_workforce_australia_listings.csv": None, "vacancies_seek_listings.csv": None,   # stacked into market/job_listings.csv
    "current_vacancies.csv": "reference/keyword_vacancy_totals.csv", "employers_from_listings.csv": "market",
    "apprenticeship_priority_occupations.csv": "australia/dewr", "apprenticeship_priority_qualifications.csv": "reference",
    "current_vacancies_ivi.csv": None,   # same values as ivi_occupation_state_latest.csv
    "ivi_occupation_state_latest.csv": "australia/jsa", "ivi_occupation_state_timeseries.csv": "reference",
    "ivi_occupation_remoteness_latest.csv": "australia/jsa", "ivi_occupation_remoteness_timeseries.csv": "reference",
    "ivi_sa4_remoteness_concordance.csv": "reference", "ivi_occupation2_state_latest.csv": "reference",
    "ivi_skill_level_state_latest.csv": "reference", "your_career_profiles.csv": "australia/jsa",
    "employment_age_by_occupation_submajor.csv": "australia/abs", "employment_industry_by_occupation_major.csv": "reference",
    "anzsco_2022_structure.csv": "australia/abs", "anzsco_2022_title_index.csv": "reference",
    "osl_2026_key_findings_tables.csv": "reference", "osd_2026_report_tables.csv": "reference",
    "bp0019_indonesia_and_peers.csv": "australia/home-affairs",
    "country_profile_indonesia.csv": "australia/home-affairs",
}
BP0019_COUNTRIES = {"Indonesia", "India", "Philippines", "Vietnam", "Nepal"}


def pdf_text(pdf, tmp):
    """pdftotext -layout, or None if poppler-utils is not installed."""
    if not shutil.which("pdftotext"):
        return None
    out = Path(tmp) / (Path(pdf).stem + ".txt")
    subprocess.run(["pdftotext", "-layout", str(pdf), str(out)], check=True)
    return str(out)

def jsa_abs_home_affairs(R, O, report_txt):
    """R: flat folder of raw files; O: staging folder; report_txt: text of the 482 report PDF or None."""
    def rows(fname, sheet, start):
        wb = openpyxl.load_workbook(f"{R}/{fname}", read_only=True, data_only=True)
        for row in wb[sheet].iter_rows(min_row=start, values_only=True):
            yield row


    def num(v):
        if v is None:
            return None
        if isinstance(v, (int, float)):
            return v
        s = str(v).strip().replace(',', '')
        if s in ('', 'N/A', 'na', 'np', '-', '*'):
            return None
        try:
            return float(s)
        except ValueError:
            return None


    def k(v):  # '000 -> persons
        return None if v is None else round(v * 1000)


    def pct(v, dp=2):
        return None if v is None else round(v * 100, dp)


    def write(name, header, data):
        with open(f"{O}/{name}", 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(data)
        print(f"{name}: {len(data)} rows")


    def code(v):
        if v is None:
            return None
        if isinstance(v, float) and v.is_integer():
            v = int(v)
        return str(v).strip()


    # ---------- 1. Employment projections by occupation (JSA, May 2025 -> May 2035) ----------
    PROJ = 'employment_projections_-_may_2025_to_may_2035.xlsx'
    out = []
    for r in rows(PROJ, 'Table_6 Occupation Unit Group', 10):
        if r[0] is None or not isinstance(r[0], (int, float)):
            continue
        lvl, nfd, c, occ, sk = r[0:5]
        b, p30, p35, ch5, g5, ch10, g10 = [num(x) for x in r[5:12]]
        out.append([code(c), occ, int(lvl), {1: 'major', 2: 'sub-major', 3: 'minor', 4: 'unit'}[int(lvl)],
                    nfd == 'Y', None if sk == '-' else code(sk),
                    k(b), k(p30), k(p35), k(ch5), pct(g5), k(ch10), pct(g10)])
    write('employment_projections_occupation.csv',
          ['anzsco_code', 'occupation', 'anzsco_level', 'level_name', 'nfd', 'skill_level',
           'employment_2025', 'employment_2030', 'employment_2035',
           'change_2025_2030', 'projected_growth_2025_2030_pct', 'change_2025_2035', 'projected_growth_2025_2035_pct'],
          out)

    # ---------- 2. Employment projections by industry ----------
    out = []
    for r in rows(PROJ, 'Table_5 Industry Group', 10):
        if r[0] is None or not isinstance(r[0], (int, float)):
            continue
        lvl, nfd, c, ind = r[0:4]
        b, p30, p35, ch5, g5, ch10, g10 = [num(x) for x in r[4:11]]
        out.append([code(c), ind, int(lvl), {1: 'division', 2: 'subdivision', 3: 'group'}.get(int(lvl)), nfd == 'Y',
                    k(b), k(p30), k(p35), k(ch5), pct(g5), k(ch10), pct(g10)])
    write('employment_projections_industry.csv',
          ['anzsic_code', 'industry', 'anzsic_level', 'level_name', 'nfd',
           'employment_2025', 'employment_2030', 'employment_2035',
           'change_2025_2030', 'projected_growth_2025_2030_pct', 'change_2025_2035', 'projected_growth_2025_2035_pct'],
          out)

    # ---------- 3. Employment projections by state ----------
    out = []
    for r in rows(PROJ, 'Table_4 State & Territory', 10):
        if r[0] is None or num(r[1]) is None:
            continue
        b, p30, p35 = [num(x) for x in r[1:4]]
        ch5, g5, ch10, g10 = [num(x) for x in r[7:11]]
        out.append([r[0], k(b), k(p30), k(p35), k(ch5), pct(g5), k(ch10), pct(g10)])
    write('employment_projections_state.csv',
          ['state', 'employment_2025', 'employment_2030', 'employment_2035',
           'change_2025_2030', 'projected_growth_2025_2030_pct', 'change_2025_2035', 'projected_growth_2025_2035_pct'], out)

    # ---------- 4. Shortage status, 6-digit occupations (2026 OSL) ----------
    STATUS = {'S': 'Shortage', 'NS': 'No shortage', 'R': 'Regional shortage', 'M': 'Metropolitan shortage'}
    osl6 = {}
    out = []
    for r in rows('2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx', '2026 OSL (ANZSCO 2022)', 9):
        if r[0] is None or r[2] is None:
            continue
        c, occ, st, conf, sk, mg = code(r[0]), r[1], str(r[2]).strip(), r[3], code(r[4]), code(r[5])
        osl6[c] = st
        out.append([c, occ, st, STATUS.get(st, st),
                    st == 'S', st in ('S', 'R'), st in ('S', 'M'), conf, sk, mg])
    write('shortage_status_occupation.csv',
          ['anzsco_code', 'occupation', 'shortage_rating', 'shortage_status',
           'national_shortage', 'regional_shortage', 'metro_shortage', 'confidence', 'skill_level', 'major_group'], out)

    # ---------- 5. Shortage status, 4-digit unit groups (2026 OSL) ----------
    out = []
    for r in rows('2026_unit_group_shortage_list_-_4_digit_anzsco.xlsx', '2026 Unit group Shortage List', 9):
        if r[0] is None or r[2] is None:
            continue
        st = str(r[2]).strip()
        out.append([code(r[0]), r[1], st, STATUS.get(st, st), st == 'S', st in ('S', 'R'), st in ('S', 'M'),
                    r[3], code(r[4]), code(r[5])])
    write('shortage_status_unit_group.csv',
          ['anzsco_code', 'occupation', 'shortage_rating', 'shortage_status',
           'national_shortage', 'regional_shortage', 'metro_shortage', 'shortage_driver', 'skill_level', 'major_group'], out)

    # ---------- 6. Occupation profile (JSA Occupation data, Feb 2026) ----------
    OD = 'ANZSCO Occupation data - February 2026.xlsx'
    prof = {}
    for r in rows(OD, 'Table_1', 8):
        if r[0] is None:
            continue
        c = code(r[0])
        prof[c] = {'anzsco_code': c, 'occupation': r[1], 'employed': num(r[2]), 'part_time_share_pct': num(r[3]),
                   'female_share_pct': num(r[4]), 'median_weekly_earnings': num(r[5]), 'median_age': num(r[6]),
                   'annual_employment_growth': num(r[7])}
    for r in rows(OD, 'Table_4', 8):
        c = code(r[0])
        if c in prof:
            prof[c].update({'full_time_share_pct': num(r[2]), 'avg_full_time_hours': num(r[3]),
                            'median_full_time_weekly_earnings': num(r[4]), 'median_full_time_hourly_earnings': num(r[5])})
    ST = ['NSW', 'VIC', 'QLD', 'SA', 'WA', 'TAS', 'NT', 'ACT']
    for r in rows(OD, 'Table_6', 8):
        c = code(r[0])
        if c in prof:
            prof[c].update({f'share_{s.lower()}_pct': num(v) for s, v in zip(ST, r[2:10])})
    ED = ['postgrad', 'bachelor', 'diploma', 'cert_iii_iv', 'year12', 'year11', 'year10_below']
    for r in rows(OD, 'Table_8', 8):
        c = code(r[0])
        if c in prof:
            prof[c].update({f'edu_{e}_pct': num(v) for e, v in zip(ED, r[2:9])})
    cols = ['anzsco_code', 'occupation', 'employed', 'annual_employment_growth', 'part_time_share_pct', 'female_share_pct',
            'median_age', 'median_weekly_earnings', 'full_time_share_pct', 'avg_full_time_hours',
            'median_full_time_weekly_earnings', 'median_full_time_hourly_earnings'] + \
           [f'share_{s.lower()}_pct' for s in ST] + [f'edu_{e}_pct' for e in ED]
    write('occupation_profile.csv', cols + ['anzsco_level'],
          [[p.get(c) for c in cols] + [len(p['anzsco_code'])] for p in prof.values()])

    # ---------- 7. Industry overview (JSA Industry data, Feb 2026) ----------
    out = []
    for r in rows('industry_data_-_february_2026.xlsx', 'Table_1', 8):
        if r[0] is None or num(r[1]) is None:
            continue
        out.append([r[0], num(r[1]), num(r[2]), num(r[3]), num(r[4]), num(r[5]), num(r[6])])
    write('industry_overview.csv', ['industry', 'employed', 'female_share_pct', 'part_time_share_pct',
                                    'median_weekly_earnings', 'workforce_share_pct', 'median_age'], out)

    # ---------- 8. Current employment by occupation x state (ABS LFS EQ08) ----------
    def lfs(fname, dimcol, valcols):
        agg = defaultdict(float)  # (quarter, state, dim) -> persons '000
        for r in rows(fname, 'Data 1', 5):
            if r[0] is None:
                continue
            q = r[0].date() if hasattr(r[0], 'date') else r[0]
            agg[(q, r[2], r[dimcol])] += sum(num(r[c]) or 0 for c in valcols)
        qs = sorted({q for q, _, _ in agg})
        last4 = qs[-4:]
        keys = {(s, d) for _, s, d in agg}
        return agg, qs[-1], last4, keys


    agg, lastq, last4, keys = lfs('EQ08.xlsx', 3, [4])
    out = []
    for s, d in sorted(keys, key=lambda x: (str(x[1]), str(x[0]))):
        latest = agg.get((lastq, s, d), 0)
        avg4 = sum(agg.get((q, s, d), 0) for q in last4) / 4
        m = re.match(r'(\d+)\s+(.*)', str(d))
        out.append([m.group(1) if m else None, m.group(2) if m else d, s, lastq.isoformat(), k(latest), k(avg4)])
    # national totals
    nat = defaultdict(lambda: [0, 0])
    for row in out:
        nat[(row[0], row[1])][0] += row[4]
        nat[(row[0], row[1])][1] += row[5]
    out += [[c, o, 'Australia', lastq.isoformat(), v[0], v[1]] for (c, o), v in nat.items()]
    write('employment_current_occupation_state.csv',
          ['anzsco_code', 'occupation', 'state', 'latest_quarter', 'employed_latest_quarter', 'employed_4qtr_avg'], out)
    print('EQ08 quarters used:', [q.isoformat() for q in last4])

    # ---------- 9. Current employment by industry group x state (ABS LFS EQ06) ----------
    agg, lastq, last4, keys = lfs('EQ06.xlsx', 3, [4, 5])
    out = []
    for s, d in sorted(keys, key=lambda x: (str(x[1]), str(x[0]))):
        latest = agg.get((lastq, s, d), 0)
        avg4 = sum(agg.get((q, s, d), 0) for q in last4) / 4
        m = re.match(r'(\d+)\s+(.*)', str(d))
        out.append([m.group(1) if m else None, m.group(2) if m else d, s, lastq.isoformat(), k(latest), k(avg4)])
    nat = defaultdict(lambda: [0, 0])
    for row in out:
        nat[(row[0], row[1])][0] += row[4]
        nat[(row[0], row[1])][1] += row[5]
    out += [[c, o, 'Australia', lastq.isoformat(), v[0], v[1]] for (c, o), v in nat.items()]
    write('employment_current_industry_state.csv',
          ['anzsic_code', 'industry', 'state', 'latest_quarter', 'employed_latest_quarter', 'employed_4qtr_avg'], out)

    # ---------- 10. Home Affairs skilled occupation lists ----------
    d = json.load(open(f"{R}/homeaffairs_skilled_occupation_list_combined_2026-11-25.json", encoding='utf-8'))
    VISAS = [('482_core', '482 - Skills in Demand'), ('186_direct', '186 - Employer Nomination'),
             ('494_employer', '494 - Skilled Employer Sponsored Regional'), ('189', '189 - Skilled Independent'),
             ('190', '190 - Skilled Nominated'), ('491_state', '491 - Skilled Work Regional (provisional) visa (subclass 491) State'),
             ('491_family', '491 - Skilled Work Regional (provisional) visa (subclass 491) Family'),
             ('485', '485 - Temporary Graduate'), ('407', '407 - Training')]


    def strip(h):
        return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()


    out = []
    for x in d:
        t = html.unescape(re.sub(r'<[^>]+>', ' ', x['anzscocode'])).replace('\u200b', '')
        codes = re.findall(r'ANZSCO (\d{4})\s*[-\u2013].{0,60}?\b(\d{6})\b', t)
        c13 = next((c for v, c in codes if v == '2013'), None)
        c22 = next((c for v, c in codes if v == '2022'), None)
        lists = x['list'].replace('RSMS ROL', 'RSMS_ROL').split(';')
        visas = [v.strip() for v in x['visas'].split(';') if v.strip()]
        auth = re.findall(r"addDynamicQuery\(\"[0-9a-f]+\"\);'>([^<]+)</a>", x['assessauth'])
        cav = re.findall(r'<li>(.*?)</li>', x['visacaveats'], flags=re.S)
        out.append([c22 or c13, x['occupation'], c22, c13,
                    ';'.join(lists), 'MLTSSL' in lists, 'STSOL' in lists, 'ROL' in lists, 'CSOL' in lists, 'RSMS_ROL' in lists] +
                   [any(v.startswith(p) for v in visas) for _, p in VISAS] +
                   [';'.join(sorted(set(a.strip() for a in auth))), ' | '.join(strip(c) for c in cav),
                    osl6.get(c22 or c13)])
    write('visa_occupation_lists.csv',
          ['anzsco_code', 'occupation', 'anzsco_2022_code', 'anzsco_2013_code', 'lists', 'on_mltssl', 'on_stsol', 'on_rol', 'on_csol', 'on_rsms_rol'] +
          [f'visa_{n}' for n, _ in VISAS] + ['assessing_authority', 'visa_caveats', 'osl_2026_rating'], out)

    if report_txt:   # needs pdftotext -layout of the Home Affairs temporary resident (skilled) report
        # ---------- 11/12. Temporary resident (skilled) report, 31 Dec 2025 (PDF text) ----------
        txt = open(report_txt, encoding='utf-8').read().splitlines()
        N = lambda s: None if s is None else (2 if s.strip() == '<5' else int(s.replace(',', '')))  # '<5' -> 2 (midpoint), flagged
        STATES = {'2': 'ACT', '3': 'NSW', '4': 'NT', '5': 'QLD', '6': 'SA', '7': 'TAS', '8': 'VIC', '9': 'WA', '1': 'Australia'}
        rowre = re.compile(r'^(\d{6}|Specified in LA|Other Occupations?)\s*(.*?)\s{2,}(<5|[\d,]+)\s+(<5|[\d,]+)\s+(-?[\d.]+%)\s+(-?[\d.]+%)\s*$')
        out = []
        for i, line in enumerate(txt):
            m = re.match(r'^([1-9])\.(18|03) Top 15 nominated occupations for primary applications granted', line)
            if not m:
                continue
            st = STATES[m.group(1)]
            for l2 in txt[i + 1:i + 40]:
                if l2.strip().startswith('Total'):
                    break
                mm = rowre.match(l2.strip())
                if mm:
                    c = mm.group(1) if mm.group(1).isdigit() else None
                    occ = mm.group(2).strip() if c else mm.group(1)
                    a, b = mm.group(3), mm.group(4)
                    out.append([st, c, occ, N(a), N(b), '<5' in (a, b), mm.group(5).rstrip('%'), mm.group(6).rstrip('%'),
                                'Home Affairs BR0008 Temporary resident (skilled) report, 31 Dec 2025, table ' + f"{m.group(1)}.{m.group(2)}"])
        write('visa_482_grants_by_occupation.csv',
              ['state', 'anzsco_code', 'occupation', 'grants_2024_25_jul_dec', 'grants_2025_26_jul_dec', 'suppressed_lt5',
               'pct_change', 'pct_of_state_total', 'source'], out)

        out = []
        for i, line in enumerate(txt):
            if line.startswith('1.05 Top 15 Citizenship countries'):
                buf = ''
                for l2 in txt[i + 1:i + 40]:
                    if l2.strip().startswith('Total'):
                        break
                    mm = re.match(r'^(.*?)\s{2,}([\d,]+)\s+([\d.]+)%\s+([\d,]+)\s+([\d.]+)%\s+([\d,]+)\s+([\d.]+)%\s*$', l2.strip())
                    if mm:
                        buf = mm
                        out.append([mm.group(1), N(mm.group(2)), mm.group(3), N(mm.group(4)), N(mm.group(6)), mm.group(7)])
                    elif out and l2.strip() and not re.search(r'\d', l2) and len(l2.strip()) < 15:
                        out[-1][0] += ' ' + l2.strip()   # wrapped country name e.g. "China ... (excl SARs)"
                break
        write('visa_482_grants_by_citizenship.csv',
              ['citizenship', 'primary_grants', 'primary_pct', 'secondary_grants', 'total_grants', 'total_pct'], out)
    else:
        print('  skipped visa_482_grants_by_occupation/by_citizenship: no PDF text (install poppler-utils)')

def osl2025_listings_dewr(R2, R1, O, AAPL_TXT):
    """R2: raw folder (unused; kept for the call signature); R1: flat folder; O: staging folder; AAPL_TXT: text of the DEWR PDF or None."""
    def write(name, header, data):
        with open(f"{O}/{name}", 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(header); w.writerows(data)
        print(f"{name}: {len(data)} rows")


    def code(v):
        if v is None: return None
        if isinstance(v, float) and v.is_integer(): v = int(v)
        return str(v).strip()


    def sheet_rows(path, sheet, start):
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        yield from wb[sheet].iter_rows(min_row=start, values_only=True)


    def clean(s):
        return re.sub(r'\s+', ' ', html.unescape(s or '')).strip()


    SPONSOR = re.compile(r'\b(visa sponsor\w*|sponsorship|sponsor(ed)? visa|482|TSS|494|186|PALM|labour agreement|DAMA|work visa)\b', re.I)
    AGENCY = re.compile(r'recruit|staffing|labour hire|labor hire|personnel|workforce solutions|employment services|talent', re.I)
    STATES = {'NSW', 'VIC', 'QLD', 'SA', 'WA', 'TAS', 'NT', 'ACT'}

    # ---------- 2026 OSL lookups (for joins) ----------
    osl26_anz, osl26_osca, title2anz = {}, {}, {}
    for r in sheet_rows(f"{R1}/2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx", '2026 OSL (ANZSCO 2022)', 9):
        if r[0] is None or r[2] is None: continue
        osl26_anz[code(r[0])] = str(r[2]).strip()
        title2anz[re.sub(r'\W+', ' ', str(r[1]).lower()).strip()] = code(r[0])
    for r in sheet_rows(f"{R1}/2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx", '2026 OSL (OSCA 2024)', 9):
        if r[0] is None or r[2] is None: continue
        osl26_osca[code(r[0])] = (str(r[2]).strip(), r[3])
    ug26 = {}
    for r in sheet_rows(f"{R1}/2026_unit_group_shortage_list_-_4_digit_anzsco.xlsx", '2026 Unit group Shortage List', 9):
        if r[0] is not None and r[2] is not None: ug26[code(r[0])] = str(r[2]).strip()

    # ---------- 1/2. 2025 OSL with state & territory ratings ----------
    ST = ['NSW', 'VIC', 'QLD', 'SA', 'WA', 'TAS', 'NT', 'ACT']
    J = R1  # files are found by name in the flat folder
    for fname, sheet, look, outname in [
            ('2025 Occupation Shortage List - 6 digit ANZSCO and OSCA.xlsx', '2025 OSL (ANZSCO 2022)', osl26_anz, 'shortage_status_occupation_2025_by_state.csv'),
            ('2025 Unit Group Shortage List - 4 digit ANZSCO.xlsx', '2025 Unit group Shortage List', ug26, 'shortage_status_unit_group_2025_by_state.csv')]:
        out = []
        for r in sheet_rows(f"{J}/{fname}", sheet, 9):
            if r[0] is None or r[2] is None: continue
            c, nat = code(r[0]), str(r[2]).strip()
            st = [str(v).strip() if v is not None else None for v in r[3:11]]
            n26 = look.get(c)
            out.append([c, r[1], nat] + st +
                       [';'.join(s for s, v in zip(ST, st) if v == 'S'),
                        ';'.join(s for s, v in zip(ST, st) if v in ('S', 'R')),
                        code(r[11]), code(r[12]), n26,
                        None if n26 is None else (nat != n26)])
        write(outname, ['anzsco_code', 'occupation', 'national_2025'] + [f'{s.lower()}_2025' for s in ST] +
              ['states_in_shortage_2025', 'states_in_regional_or_full_shortage_2025', 'skill_level', 'major_group',
               'national_2026', 'rating_changed_2025_to_2026'], out)

    # ---------- 3. Workforce Australia listings ----------
    # Ad text is used only for the sponsorship flag and is not written out: it holds recruiters' names, emails and phone numbers.
    wa_rows, counts = [], []
    for f in sorted(glob.glob(f"{R1}/workforce_australia_vacancies_*.json")):
        d = json.load(open(f, encoding='utf-8'))
        sector = d['sector']
        for q in d['queries']:
            kw, total, seen = q['keyword'], None, 0
            for p in q['pages']:
                resp = p.get('response') or {}
                total = resp.get('totalCount', total)
                for it in resp.get('results', []):
                    x = it['result']; seen += 1
                    occ = x.get('occupation') or {}
                    loc = (x.get('location') or {}).get('label') or ''
                    desc = clean(x.get('description'))
                    lab = lambda k: (x.get(k) or {}).get('label')
                    wa_rows.append([sector, kw, x.get('vacancyId'), clean(x.get('title')), clean(x.get('employerName')),
                                    occ.get('code'), occ.get('label'), x.get('state'), loc,
                                    'Regional' if 'Regional' in loc else ('Metro' if loc else None),
                                    x.get('suburb'), x.get('postCode'), x.get('positionsAvailable'),
                                    lab('tenure'), lab('workType'), lab('salary'), lab('industry'), lab('site'),
                                    (x.get('creationDate') or '')[:10], (x.get('expiryDate') or '')[:10],
                                    bool(SPONSOR.search(desc)), bool(AGENCY.search(x.get('employerName') or ''))])
            counts.append(['workforce_australia', sector, kw, total, seen, d.get('source'), d.get('retrieved', '')[:10]])
    write('vacancies_workforce_australia_listings.csv',
          ['sector', 'keyword', 'vacancy_id', 'title', 'employer', 'anzsco_code', 'occupation', 'state', 'location_region',
           'regional_or_metro', 'suburb', 'postcode', 'positions_available', 'tenure', 'work_type', 'salary_label',
           'wa_industry', 'listing_site', 'created', 'expires', 'mentions_visa_or_sponsorship', 'employer_name_suggests_agency'], wa_rows)

    # ---------- 4. SEEK listings ----------
    sk_rows = []
    for f in sorted(glob.glob(f"{R1}/seek_search_results_*.json")):
        d = json.load(open(f, encoding='utf-8'))
        sector = re.search(r'seek_search_results_(.+)_\d{4}-\d\d-\d\d', f).group(1)
        for p in d['pages']:
            h = p['html']; kw = p['keyword']
            i = h.find('window.SEEK_REDUX_DATA = ')
            if i < 0:
                counts.append(['seek', sector, kw, None, 0, p['url'], '2026-11-25']); continue
            obj, _ = json.JSONDecoder().raw_decode(h[i + 25:])
            res = obj['results']['results']
            total = int(res['summary']['displayTotalCount'].replace(',', ''))
            for j in res['jobs']:
                loc = (j.get('locations') or [{}])[0]
                hier = [x['contextualName'] for x in loc.get('seoHierarchy', [])]
                st = (hier[-1].split()[-1] if hier else None)
                cl = (j.get('classifications') or [{}])[0]
                text = ' '.join([j.get('teaser') or '', ' '.join(j.get('bulletPoints') or []), j.get('title') or ''])
                adv = (j.get('advertiser') or {}).get('description')
                sk_rows.append([sector, kw, j.get('id'), clean(j.get('title')), clean(j.get('companyName') or adv), clean(adv),
                                loc.get('label'), st if st in STATES else None, hier[1] if len(hier) > 1 else None,
                                j.get('salaryLabel'), ';'.join(j.get('workTypes') or []), (j.get('listingDate') or '')[:10],
                                (cl.get('classification') or {}).get('description'), (cl.get('subclassification') or {}).get('description'),
                                j.get('roleId'), j.get('displayType'), bool(SPONSOR.search(text)),
                                bool(AGENCY.search((j.get('companyName') or '') + ' ' + (adv or ''))),
                                f"https://au.seek.com/job/{j.get('id')}"])
            counts.append(['seek', sector, kw, total, len(res['jobs']), p['url'], '2026-11-25'])
    write('vacancies_seek_listings.csv',
          ['sector', 'keyword', 'job_id', 'title', 'company', 'advertiser', 'location', 'state', 'region', 'salary_label',
           'work_type', 'listing_date', 'classification', 'subclassification', 'seek_role_id', 'display_type',
           'mentions_visa_or_sponsorship', 'company_name_suggests_agency', 'url'], sk_rows)

    # ---------- 5. current_vacancies (keyword-level live counts) ----------
    modal = defaultdict(Counter)
    for r in wa_rows:
        if r[5]: modal[(r[0], r[1])][(r[5], r[6])] += 1
    out = []
    for src, sector, kw, total, seen, url, date in counts:
        m = modal.get((sector, kw))
        (c, o), n = m.most_common(1)[0] if m else ((None, None), 0)
        out.append([kw, sector, c, o, round(n / sum(m.values()), 2) if m else None, total, seen, src, url, date])
    write('current_vacancies.csv',
          ['occupation_keyword', 'sector', 'anzsco_code_modal', 'anzsco_title_modal', 'modal_code_share',
           'current_vacancies', 'listings_captured', 'source', 'source_url', 'retrieved'], out)

    # ---------- 6. Employers seen in listings ----------
    emp = defaultdict(lambda: {'wa': set(), 'seek': set(), 'sectors': set(), 'states': set(), 'occ': set(), 'kw': set(),
                               'sponsor': False, 'agency': False, 'pos': 0, 'regional': 0})
    norm = lambda s: re.sub(r'\b(pty|ltd|limited|the|p\/l|inc)\b|[^\w]', ' ', (s or '').lower()).split()
    for r in wa_rows:
        if not r[4]: continue
        e = emp[' '.join(norm(r[4]))]; e.setdefault('name', r[4])
        e['wa'].add(r[2]); e['sectors'].add(r[0]); e['kw'].add(r[1]); e['pos'] += r[12] or 0
        if r[7]: e['states'].add(r[7])
        if r[6]: e['occ'].add(f"{r[5]} {r[6]}")
        if r[9] == 'Regional': e['regional'] += 1
        e['sponsor'] |= r[20]; e['agency'] |= r[21]
    for r in sk_rows:
        if not r[4] or r[4].lower() == 'private advertiser': continue
        e = emp[' '.join(norm(r[4]))]; e.setdefault('name', r[4])
        e['seek'].add(r[2]); e['sectors'].add(r[0]); e['kw'].add(r[1])
        if r[7]: e['states'].add(r[7])
        e['sponsor'] |= r[16]; e['agency'] |= r[17]
    out = [[e['name'], len(e['wa']), len(e['seek']), len(e['wa']) + len(e['seek']), e['pos'], e['regional'],
            ';'.join(sorted(e['sectors'])), ';'.join(sorted(e['states'])), ';'.join(sorted(e['kw'])), ';'.join(sorted(e['occ'])),
            e['sponsor'], e['agency']] for e in emp.values()]
    out.sort(key=lambda r: -r[3])
    write('employers_from_listings.csv',
          ['employer', 'listings_workforce_australia', 'listings_seek', 'listings_total', 'positions_workforce_australia',
           'regional_listings_workforce_australia', 'sectors', 'states', 'keywords', 'anzsco_occupations',
           'any_listing_mentions_visa_or_sponsorship', 'name_suggests_agency'], out)

    if AAPL_TXT:   # needs pdftotext -layout of the DEWR Australian Apprenticeships Priority List
        # ---------- 7/8. Australian Apprenticeships Priority List (DEWR, 1 Apr 2026) ----------
        lines = open(AAPL_TXT, encoding='utf-8').read().splitlines()
        TGA = re.compile(r'\b([A-Z]{3}\d{5})\b')
        cols, recs, cur = None, [], None
        for ln in lines:
            if re.match(r'\s*OSCA\s+OCCUPATION', ln):
                cols = {k: ln.index(k) for k in ('OCCUPATION', 'NEA', 'HCA', 'TGA CODE')}; continue
            if cols is None or 'Priority List from' in ln or ln.strip().startswith('Notes'):
                if ln.strip().startswith('Notes'): break
                continue
            m = TGA.search(ln)
            pre = ln[:m.start()] if m else ln
            mo = re.match(r'\s*(\d{6})\s+', pre)
            occ_part = pre[cols['OCCUPATION'] - 2:cols['NEA'] - 2].strip() if len(pre) > cols['OCCUPATION'] - 2 else ''
            if mo:
                occ_part = re.sub(r'^\s*\d{6}\s*', '', pre[:cols['NEA'] - 2]).strip()
                flags = pre[cols['NEA'] - 3:]
                nea = 'E' in flags[:(cols['HCA'] - cols['NEA'])]
                hca = 'E' in flags[(cols['HCA'] - cols['NEA']):]
                cur = {'osca': mo.group(1), 'occ': occ_part, 'nea': nea, 'hca': hca, 'quals': []}
                recs.append(cur)
            elif cur and occ_part and not re.fullmatch(r'E?\s*E?', occ_part):
                cur['occ'] += ' ' + occ_part
            if m and cur:
                cur['quals'].append((m.group(1), ln[m.end():].strip()))
        long, short = [], []
        for r in recs:
            st, conf = osl26_osca.get(r['osca'], (None, None))
            anz = title2anz.get(re.sub(r'\W+', ' ', r['occ'].lower()).strip())
            for t, q in r['quals']:
                long.append([r['osca'], r['occ'], anz, r['nea'], r['hca'], t, q])
            levels = Counter(re.match(r'(Certificate [IV]+|Advanced Diploma|Diploma|Graduate \w+|Associate Degree)', q).group(1)
                             if re.match(r'(Certificate [IV]+|Advanced Diploma|Diploma|Graduate \w+|Associate Degree)', q) else 'Other'
                             for _, q in r['quals'])
            short.append([r['osca'], r['occ'], anz, r['nea'], r['hca'], len(r['quals']),
                          ';'.join(sorted(levels)), ';'.join(t for t, _ in r['quals']), st, conf])
        write('apprenticeship_priority_qualifications.csv',
              ['osca_code', 'occupation', 'anzsco_code_title_match', 'new_energy_apprenticeship', 'housing_construction_apprenticeship',
               'tga_code', 'qualification'], long)
        write('apprenticeship_priority_occupations.csv',
              ['osca_code', 'occupation', 'anzsco_code_title_match', 'new_energy_apprenticeship', 'housing_construction_apprenticeship',
               'n_qualifications', 'qualification_levels', 'tga_codes', 'osl_2026_rating', 'osl_2026_confidence'], short)
    else:
        print('  skipped apprenticeship_priority_occupations/qualifications: no PDF text (install poppler-utils)')

def ivi_profiles_anzsco(R1, R3, O):
    """R1, R3: flat folder of raw files; O: staging folder."""
    def write(name, header, data):
        with open(f"{O}/{name}", 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(header); w.writerows(data)
        print(f"{name}: {len(data)} rows")


    def num(v):
        if v is None: return None
        if isinstance(v, (int, float)): return v
        s = str(v).strip().replace(',', '')
        try: return float(s)
        except ValueError: return None


    def code(v):
        if v is None: return None
        if isinstance(v, float) and v.is_integer(): v = int(v)
        return str(v).strip()


    def ws(path, sheet):
        return openpyxl.load_workbook(path, read_only=True, data_only=True)[sheet]


    def r1(v, dp=1):
        return None if v is None else round(v, dp)


    def pchg(a, b):
        return None if a in (None, 0) or b is None else round((b / a - 1) * 100, 1)


    IVI = f"{R3}/internet_vacancies_"
    ST_NAMES = {'AUST': 'Australia', 'NSW': 'NSW', 'VIC': 'VIC', 'QLD': 'QLD', 'SA': 'SA', 'WA': 'WA', 'TAS': 'TAS', 'NT': 'NT', 'ACT': 'ACT'}


    def ivi_table(path, sheet, key_cols, first_date_col):
        """returns header dates, list of (keys, {date: value})"""
        it = ws(path, sheet).iter_rows(values_only=True)
        hdr = next(it)
        dates = [h.date() if isinstance(h, dt.datetime) else None for h in hdr[first_date_col:]]
        out = []
        for r in it:
            if r[0] is None: continue
            vals = {d: num(v) for d, v in zip(dates, r[first_date_col:]) if d}
            out.append(([r[i] for i in key_cols], vals))
        return dates, out


    def snapshot(vals, last):
        yago = last.replace(year=last.year - 1)
        y5 = last.replace(year=last.year - 5)
        m3 = (last.replace(day=1) - dt.timedelta(days=80)).replace(day=1)
        a, b, c, d = vals.get(last), vals.get(yago), vals.get(y5), vals.get(m3)
        return [r1(a), r1(d), pchg(d, a), r1(b), pchg(b, a), r1(c), pchg(c, a)]


    SNAP_H = ['vacancies_latest', 'vacancies_3m_ago', 'change_3m_pct', 'vacancies_12m_ago', 'change_12m_pct',
              'vacancies_5y_ago', 'change_5y_pct']

    # ---------- 1/2. IVI 4-digit occupation x state (3-month moving average) ----------
    dates, rows = ivi_table(IVI + 'anzsco4_occupations_states_and_territories_-_october_2026.xlsx',
                            '4 digit 3 month average', [0, 1, 2], 3)
    last = max(d for d in dates if d)
    snap, ts = [], []
    for (c, t, s), vals in rows:
        c = code(c)
        supp = c == '.'
        snap.append([None if supp else c, t, ST_NAMES.get(s, s), last.isoformat(), supp] + snapshot(vals, last) +
                    ['JSA Internet Vacancy Index, 4-digit ANZSCO x state, 3-month moving average, Oct 2026'])
        if not supp:
            for d, v in vals.items():
                if d >= dt.date(2019, 1, 1) and v is not None:
                    ts.append([c, t, ST_NAMES.get(s, s), d.isoformat(), r1(v)])
    write('ivi_occupation_state_latest.csv',
          ['anzsco_code', 'occupation', 'state', 'month', 'suppressed'] + SNAP_H + ['source'], snap)
    write('ivi_occupation_state_timeseries.csv', ['anzsco_code', 'occupation', 'state', 'month', 'vacancies_3mma'], ts)

    # current_vacancies in the requested shape (national + state, 4-digit)
    write('current_vacancies_ivi.csv', ['anzsco_code', 'occupation', 'state', 'current_vacancies', 'month', 'source'],
          [[r[0], r[1], r[2], r[5], r[3], 'JSA IVI Oct 2026 (3-month avg)'] for r in snap if not r[4]])

    # ---------- 3/4. IVI 4-digit x JSA remoteness, Northern Australia ----------
    p = IVI + 'anzsco4_occupations_jsa_remoteness_and_northern_australia_classification_-_october_2026.xlsx'
    out, ts = [], []
    for sheet in ('JSA Remoteness', 'JSA Northern Australia'):
        dates, rows = ivi_table(p, sheet, [0, 1, 2, 3], 4)
        lastr = max(d for d in dates if d)
        for (lvl, c, t, geo), vals in rows:
            c = code(c)
            if c == '.': continue
            out.append([c, t, int(num(lvl)), sheet.replace('JSA ', ''), geo, lastr.isoformat()] + snapshot(vals, lastr))
            for d, v in vals.items():
                if v is not None: ts.append([c, t, int(num(lvl)), geo, d.isoformat(), v])
    write('ivi_occupation_remoteness_latest.csv',
          ['anzsco_code', 'occupation', 'anzsco_level', 'classification', 'area', 'month'] + SNAP_H, out)
    write('ivi_occupation_remoteness_timeseries.csv',
          ['anzsco_code', 'occupation', 'anzsco_level', 'area', 'month', 'vacancies_3mma'], ts)
    conc = [[code(r[0]), r[1], r[2], r[3]] for r in ws(p, 'Concordance').iter_rows(min_row=2, values_only=True) if r[0] is not None]
    write('ivi_sa4_remoteness_concordance.csv', ['sa4_code', 'sa4_name', 'jsa_remoteness', 'northern_australia_proxy'], conc)

    # ---------- 5. IVI 2-digit occupation x state (trend + seasonally adjusted) ----------
    p = IVI + 'anzsco2_occupations_states_and_territories_-_october_2026.xlsx'
    out = []
    for sheet in ('Trend', 'Seasonally Adjusted'):
        dates, rows = ivi_table(p, sheet, [0, 1, 2, 3], 4)
        l2 = max(d for d in dates if d)
        for (lvl, c, t, s), vals in rows:
            out.append([sheet.lower().replace(' ', '_'), code(c), t, int(num(lvl)), ST_NAMES.get(s, s), l2.isoformat()] + snapshot(vals, l2))
    write('ivi_occupation2_state_latest.csv', ['series', 'anzsco_code', 'occupation', 'anzsco_level', 'state', 'month'] + SNAP_H, out)

    # ---------- 6. IVI skill level x state ----------
    p = IVI + 'anzsco_skill_level_states_and_territories_-_october_2026.xlsx'
    out = []
    for sheet in ('Trend', 'Seasonally Adjusted'):
        dates, rows = ivi_table(p, sheet, [0, 1, 2, 3], 4)
        l2 = max(d for d in dates if d)
        for (lvl, t, s, sk), vals in rows:
            out.append([sheet.lower().replace(' ', '_'), ST_NAMES.get(s, s), int(num(sk)) or 'All', t, l2.isoformat()] + snapshot(vals, l2))
    write('ivi_skill_level_state_latest.csv', ['series', 'state', 'skill_level', 'title', 'month'] + SNAP_H, out)

    # ---------- 7. Your Career occupation profile pages ----------
    d = json.load(open(f"{R3}/your_career_occupation_profiles_2026-11-25.json", encoding='utf-8'))


    def between(t, a, b):
        m = re.search(re.escape(a) + r'\s*\n(.*?)\n\s*' + re.escape(b), t, re.S)
        return m.group(1).strip() if m else None


    def lines_between(t, a, b):
        s = between(t, a, b)
        return [x.strip() for x in s.splitlines() if x.strip()] if s else []


    def glance(t, label):
        m = re.search(r'\n([^\n]+)\n' + re.escape(label) + r'\n', t.split('at a glance', 1)[-1])
        return m.group(1).strip() if m else None


    out = []
    for rec in d['records']:
        t = rec['page_text']
        name = rec['title'].replace(' | Your Career', '').strip()
        sal = re.search(r'Average salary\s*\n\s*\$([\d,\.]+) per week', t)
        vac = re.search(r'View ([\d,]+) vacancies', t)
        aka = re.search(r'Also known as:\s*(.*?)\.\s*\n', t)
        pathway = re.search(r'\n([^\n]+) is the most common pathway from', t)
        out.append([rec['code'], name, rec['url'],
                    num(sal.group(1)) if sal else None,
                    re.sub(r'^(trending_\w+|attach_money)\s*', '', between(t, 'Future demand', 'Job type') or '').strip() or None,
                    (between(t, 'Job type', 'Learn more about job types') or '').rstrip('. ').strip() or None,
                    (between(t, 'Skill level', 'Learn more about skill level') or '').rstrip('. ').strip() or None,
                    ';'.join(lines_between(t, 'Primary industries', 'Current vacancies')),
                    num(vac.group(1)) if vac else None,
                    aka.group(1).replace(', or ', '; ').replace(', ', '; ') if aka else None,
                    num((glance(t, 'Employed People') or '').replace(',', '')),
                    num((glance(t, 'Full-time share') or '').rstrip('%')),
                    num((glance(t, 'Female share') or '').rstrip('%')),
                    num(glance(t, 'Median age')),
                    ';'.join(lines_between(t, 'Interests', 'Considerations')),
                    ';'.join(lines_between(t, 'Considerations', f'{name} at a glance')),
                    ' | '.join(lines_between(t, 'Day-to-day', 'Interests')),
                    pathway.group(1).strip() if pathway else None,
                    rec['retrieved'][:10]])
    write('your_career_profiles.csv',
          ['anzsco_code', 'occupation', 'url', 'avg_weekly_salary', 'future_demand', 'job_type', 'skill_level_label',
           'primary_industries', 'workforce_australia_vacancies', 'also_known_as', 'employed', 'full_time_share_pct',
           'female_share_pct', 'median_age', 'interests', 'considerations', 'day_to_day_tasks', 'most_common_pathway',
           'retrieved'], out)

    # ---------- 8/9. ABS LFS EQ07a (age x occupation sub-major), EQ09 (industry x occupation major) ----------
    def lfs(fname, dims, vals):
        agg = defaultdict(lambda: [0.0, 0.0])
        for r in ws(f"{R1}/{fname}", 'Data 1').iter_rows(min_row=5, values_only=True):
            if r[0] is None: continue
            q = r[0].date()
            k = (q,) + tuple(r[i] for i in dims)
            agg[k][0] += num(r[vals[0]]) or 0
            agg[k][1] += num(r[vals[1]]) or 0
        qs = sorted({k[0] for k in agg}); last4 = qs[-4:]
        keys = {k[1:] for k in agg}
        out = []
        for k in sorted(keys, key=str):
            ft = sum(agg[(q,) + k][0] for q in last4) / 4
            pt = sum(agg[(q,) + k][1] for q in last4) / 4
            out.append(list(k) + [qs[-1].isoformat(), round(ft * 1000), round(pt * 1000), round((ft + pt) * 1000),
                                  round(pt / (ft + pt) * 100, 1) if ft + pt else None])
        return out


    H = ['latest_quarter', 'employed_full_time_4qtr_avg', 'employed_part_time_4qtr_avg', 'employed_total_4qtr_avg', 'part_time_share_pct']
    write('employment_age_by_occupation_submajor.csv', ['age_group', 'occupation_submajor'] + H, lfs('EQ07a.xlsx', [2, 3], [4, 5]))
    write('employment_industry_by_occupation_major.csv', ['industry_division', 'occupation_major'] + H, lfs('EQ09.xlsx', [2, 3], [4, 5]))

    # ---------- 10. ANZSCO 2022 structure (6-digit with full hierarchy) ----------
    out, cur = [], {}
    for r in ws(f"{R1}/anzsco 2022 structure 062023.xlsx", 'Table 5').iter_rows(min_row=11, values_only=True):
        for lvl in range(5):
            if r[lvl] is not None and code(r[lvl]).isdigit():
                cur[lvl] = (code(r[lvl]), r[lvl + 1])
                for j in range(lvl + 1, 5): cur.pop(j, None)
                if lvl == 4:
                    out.append([cur[4][0], cur[4][1], code(r[6]), cur[3][0], cur[3][1], cur[2][0], cur[2][1],
                                cur[1][0], cur[1][1], cur[0][0], cur[0][1]])
                break
    write('anzsco_2022_structure.csv',
          ['anzsco_code', 'occupation', 'skill_level', 'unit_group_code', 'unit_group', 'minor_group_code', 'minor_group',
           'submajor_group_code', 'submajor_group', 'major_group_code', 'major_group'], out)

    # ---------- 11. ANZSCO 2022 title index (alternative titles, specialisations) ----------
    out = [[code(r[0]), r[1], r[2]] for r in ws(f"{R1}/anzsco 2022 index of principal titles, alternative titles and specialisations 062023.xlsx",
                                                 'Table 2').iter_rows(min_row=7, values_only=True) if r[0] is not None and code(r[0]).isdigit()]
    write('anzsco_2022_title_index.csv', ['anzsco_code', 'title', 'title_type'], out)

    # ---------- 12/13. JSA OSL key findings + OSD report: all figure/table sheets, tidy long ----------
    for fname, outname in [('2026 OSL Key Findings Report Downloadable Figures and Tables.xlsx', 'osl_2026_key_findings_tables.csv'),
                           ('2026_osd_report_downloadable_figures_and_tables.xlsx', 'osd_2026_report_tables.csv')]:
        wb = openpyxl.load_workbook(f"{R1}/{fname}", read_only=True, data_only=True)
        out = []
        for sh in wb.sheetnames:
            if sh in ('Contents', 'Data dictionary'): continue
            rows = [r for r in wb[sh].iter_rows(values_only=True)]
            title = next((str(v) for r in rows for v in r if isinstance(v, str) and re.match(r'\s*(Figure|Table|List)', v)), sh)
            # header = first row after title with >=2 strings; data rows after
            hi = next((i for i, r in enumerate(rows) if sum(v is not None for v in r) >= 2 and isinstance(next(v for v in r if v is not None), str)
                       and not any(isinstance(v, str) and v.strip().startswith(('Figure', 'Table', 'List', 'Back to')) for v in r)), None)
            if hi is None: continue
            hdr = rows[hi]
            first = next(i for i, v in enumerate(hdr) if v is not None)
            lastlabel = None
            for r in rows[hi + 1:]:
                if all(v is None for v in r): continue
                if isinstance(r[first], str) and r[first].strip().lower().startswith(('source', 'note')): break
                label = r[first] if r[first] is not None else lastlabel
                lastlabel = label
                for j in range(first + 1, len(r)):
                    if r[j] is None or j >= len(hdr): continue
                    col = hdr[j]
                    col = col.date().isoformat() if isinstance(col, dt.datetime) else (str(col).replace('\n', ' ').strip() if col is not None else f'col{j}')
                    out.append([sh, title.strip(), str(label).strip(), col, r[j] if not isinstance(r[j], dt.datetime) else r[j].date().isoformat()])
        write(outname, ['sheet', 'title', 'row_label', 'column', 'value'], out)

def bp0019(D, O):
    """D: unzipped BP0019 xlsx folder. Writes every pivot-cache record, then keeps Indonesia and four peers."""
    OUT = f"{O}/bp0019_all.csv"
    ns = {"m": "http://schemas.openxmlformats.org/spreadsheetml/2006/main"}
    defn = ET.parse(f"{D}/xl/pivotCache/pivotCacheDefinition1.xml").getroot()
    fields = []
    for cf in defn.find("m:cacheFields", ns):
        name = cf.get("name")
        items = []
        si = cf.find("m:sharedItems", ns)
        if si is not None:
            for it in si:
                items.append(it.get("v"))
        fields.append((name, items))
    names = [f[0] for f in fields]
    with open(OUT, "w", newline="") as fo:
        w = csv.writer(fo); w.writerow(names)
        for ev, el in ET.iterparse(f"{D}/xl/pivotCache/pivotCacheRecords1.xml", events=("end",)):
            if el.tag.endswith("}r"):
                row = []
                for i, c in enumerate(el):
                    tag = c.tag.split("}")[1]
                    if tag == "x":
                        row.append(fields[i][1][int(c.get("v"))])
                    elif tag == "m":
                        row.append("")
                    else:
                        row.append(c.get("v"))
                w.writerow(row)
                el.clear()
    d = pd.read_csv(OUT)
    d[d['Citizenship Country'].isin(BP0019_COUNTRIES)].to_csv(f"{O}/bp0019_indonesia_and_peers.csv", index=False)
    os.remove(OUT)


def country_profile(R, O):
    """Home Affairs "Country profile - Indonesia" (saved page) -> table, period, row, column, value.

    Tables: 1 permanent places by category; 2 temporary visa grants by category; 3 top occupations
    (columns: temporary skilled, skill stream; rank 1-10 within each year); 4 state shares (%)."""
    from html.parser import HTMLParser

    class Tables(HTMLParser):
        def __init__(self):
            super().__init__(); self.tables, self.row, self.cell = [], None, None
        def handle_starttag(self, t, a):
            if t == "table": self.tables.append([])
            elif t == "tr": self.row = []
            elif t in ("td", "th") and self.row is not None: self.cell = ""
        def handle_endtag(self, t):
            if t in ("td", "th") and self.cell is not None:
                self.row.append(re.sub(r"[\s\u200b]+", " ", self.cell).strip()); self.cell = None
            elif t == "tr" and self.row is not None:
                self.tables[-1].append(self.row); self.row = None
        def handle_data(self, d):
            if self.cell is not None: self.cell += d

    p = Tables(); p.feed(Path(R, "country_profile_indonesia.html").read_text(encoding="utf-8", errors="replace"))
    t1, t2, t3, t4 = p.tables[:4]
    num = lambda v: "" if v in ("n/a", "") else int(v.replace(",", ""))
    clean = lambda v: re.sub(r" \d$", "", v)            # drop footnote markers ("Visitor 1")
    out = []
    for name, t in (("1 permanent places", t1), ("2 temporary visa grants", t2)):
        years = t[0][1:]
        for r in t[1:]:
            out += [[name, y, clean(r[0]), "grants", num(v)] for y, v in zip(years, r[1:])]
    year, rank = None, 0
    for r in t3[1:]:
        if len(r) == 5: year, r, rank = r[0], r[1:], 0
        rank += 1
        out.append(["3 top occupations", year, r[0], f"temporary skilled (rank {rank})", num(r[1])])
        out.append(["3 top occupations", year, r[2], f"skill stream (rank {rank})", num(r[3])])
    states, block = t4[0][1:], None
    for r in t4[1:]:
        if len(r) == 1: block = r[0]; continue
        out += [["4 state shares (%)", block, r[0], st, num(v)] for st, v in zip(states, r[1:])]
    assert len(t2) == 7 and len(t3) == 41 and sum(1 for r in out if r[0].startswith("4")) == 48, "page layout changed"
    with open(f"{O}/country_profile_indonesia.csv", "w", newline="") as fo:
        w = csv.writer(fo); w.writerow(["table", "period", "row", "column", "value"]); w.writerows(out)


def job_listings(O):
    """Stack the two listing files into one table with shared column names."""
    s = pd.read_csv(f"{O}/vacancies_seek_listings.csv", dtype=str, keep_default_na=False)
    w = pd.read_csv(f"{O}/vacancies_workforce_australia_listings.csv", dtype=str, keep_default_na=False)
    s = s.rename(columns={"job_id": "listing_id", "company": "employer", "company_name_suggests_agency": "employer_name_suggests_agency"}).assign(source="SEEK")
    w = w.rename(columns={"vacancy_id": "listing_id", "created": "listing_date", "location_region": "region"}).assign(source="Workforce Australia")
    cols = ["source", "sector", "keyword", "listing_id", "title", "employer", "advertiser", "anzsco_code", "occupation", "state",
            "region", "location", "regional_or_metro", "suburb", "postcode", "positions_available", "tenure", "work_type",
            "salary_label", "classification", "subclassification", "wa_industry", "listing_site", "listing_date", "expires",
            "seek_role_id", "display_type", "mentions_visa_or_sponsorship", "employer_name_suggests_agency", "url"]
    pd.concat([w, s], ignore_index=True)[cols].to_csv(f"{O}/job_listings.csv", index=False)


def route(O, data):
    for f in sorted(os.listdir(O)):
        if f == "job_listings.csv":
            dest = data / "market" / f
        elif f not in ROUTE:
            print("  not routed (left out):", f); continue
        elif ROUTE[f] is None:
            continue
        else:
            dest = data / ROUTE[f] if ROUTE[f].endswith(".csv") else data / ROUTE[f] / f
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f"{O}/{f}", dest)
        print("  wrote", dest.relative_to(data.parent))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--raw", default=ROOT / "raw-data", type=Path,
                    help="folder holding the raw downloads, any layout (default: raw-data/ at the repository root)")
    ap.add_argument("--out", default=ROOT, type=Path, help="folder that holds data/ (default: the repository)")
    ap.add_argument("--bp0019", type=Path, help="unzipped BP0019 xlsx folder (optional)")
    a = ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        flat, O = Path(tmp) / "flat", Path(tmp) / "out"
        flat.mkdir(); O.mkdir()
        names = Counter()
        if not a.raw.is_dir():
            sys.exit(f"No raw folder at {a.raw}. Download the files listed in docs/SOURCES.md into it (any layout), "
                     "or point --raw at the folder that holds them.")
        for p in a.raw.rglob("*"):
            if p.is_file() and not p.name.startswith(".") and p.name not in names:
                names[p.name] += 1
                (flat / p.name).symlink_to(p.resolve())
            elif p.is_file() and p.name in names:
                print(f"  note: {p.name} appears more than once under {a.raw}; using the first copy")
        print("JSA / ABS / Home Affairs")
        jsa_abs_home_affairs(str(flat), str(O), pdf_text(flat / "VISAtemp-res-skilled-report-31-dec-2025.pdf", tmp))
        print("2025 OSL, listings, DEWR")
        osl2025_listings_dewr(str(a.raw), str(flat), str(O), pdf_text(flat / "australian_apprenticeships_priority_list_1_april_2026.pdf", tmp))
        job_listings(O)
        print("IVI, Your Career, ANZSCO")
        ivi_profiles_anzsco(str(flat), str(flat), str(O))
        print("Home Affairs country profile (Indonesia)")
        country_profile(str(flat), str(O))
        if a.bp0019:
            bp0019(str(a.bp0019), str(O))
        route(O, a.out / "data")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError as e:
        sys.exit(f"Missing raw file: {Path(e.filename or '?').name}\n"
                 "Search docs/SOURCES.md for that file name to find its download link, save it anywhere in raw-data/, "
                 "and run again.")
