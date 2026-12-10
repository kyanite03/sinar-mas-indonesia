"""Stage 4 (optional) - headline figures for the six priority sectors.
Usage: python 04_headline_figures.py <clean data folder>
Reads only the CSVs produced by stages 1-3 and writes sector_occupation_headlines.csv into the same folder.
This is a derived summary table (joins + simple ratios), not raw data. No network access.

Coding note: the JSA employment projections, Internet Vacancy Index, occupation profile data and ABS EQ08
share one 4-digit coding (ANZSCO 2013-style); the 2025/2026 Occupation Shortage Lists use ANZSCO 2022.
The two differ in 12 unit groups (mostly farm and garden). OSL_CODE below maps those for the occupations used here.
"""
import csv, sys, os
from collections import defaultdict

D = os.path.abspath(sys.argv[1])

# sector -> list of (4-digit code in projections/IVI/LFS, matching OSL 2022 unit-group code)
SECTORS = {
    'Aged care & healthcare support': [('4231', '4231'), ('4233', '4233')],
    'Construction & infrastructure': [('3312', '3312'), ('3311', '3311'), ('3341', '3341'), ('3411', '3411'),
                                      ('8212', '8212'), ('8211', '8211')],
    'Agriculture & horticulture': [('8412', '8422'), ('8415', '8423'), ('8416', '8424')],
    'Manufacturing': [('8399', '8399'), ('3223', '3223'), ('8311', '8311')],
    'Meat processing': [('8312', '8312'), ('8313', '8313')],
    'Hospitality': [('3513', '3513'), ('3514', '3514'), ('8513', '8513'), ('8114', '8114')],
}


def read(name):
    with open(os.path.join(D, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))


def f(x):
    try: return float(x)
    except (TypeError, ValueError): return None


proj = {r['anzsco_code']: r for r in read('employment_projections_occupation.csv')}
ivi = {r['anzsco_code']: r for r in read('ivi_occupation_state_latest.csv') if r['state'] == 'Australia'}
rem = defaultdict(dict)
for r in read('ivi_occupation_remoteness_latest.csv'):
    rem[r['anzsco_code']][r['area']] = f(r['vacancies_latest'])
prof = {r['anzsco_code']: r for r in read('occupation_profile.csv')}
osl26 = {r['anzsco_code']: r for r in read('shortage_status_unit_group.csv')}
osl25 = {r['anzsco_code']: r for r in read('shortage_status_unit_group_2025_by_state.csv')}
osl6 = read('shortage_status_occupation.csv')
visa = read('visa_occupation_lists.csv')
skill = defaultdict(set)
for r in read('anzsco_2022_structure.csv'):
    skill[r['unit_group_code']].add(r['skill_level'])
grants = defaultdict(int)
for r in read('visa_482_grants_by_occupation.csv'):
    if r['state'] == 'Australia' and r['anzsco_code']:
        grants[r['anzsco_code'][:4]] += int(r['grants_2025_26_jul_dec'])

out = []
for sector, occs in SECTORS.items():
    for c, oc in occs:
        p, v, pr, o26, o25 = proj.get(c, {}), ivi.get(c, {}), prof.get(c, {}), osl26.get(oc, {}), osl25.get(oc, {})
        reg, maj = rem[c].get('Regional'), rem[c].get('Major City')
        kids6 = [r for r in osl6 if r['anzsco_code'].startswith(oc)]
        vk = [r for r in visa if (r['anzsco_code'] or '').startswith(oc)]
        out.append([
            sector, c, p.get('occupation') or v.get('occupation'), oc,
            o26.get('shortage_rating') or ('not assessed (skill level 5, outside OSL)' if not kids6 else None),
            o26.get('shortage_driver'), ';'.join(sorted(skill.get(oc, []))),
            sum(r['shortage_rating'] in ('S', 'R', 'M') for r in kids6), len(kids6),
            o25.get('states_in_shortage_2025'), o25.get('states_in_regional_or_full_shortage_2025'),
            p.get('employment_2025'), p.get('projected_growth_2025_2030_pct'), p.get('projected_growth_2025_2035_pct'),
            v.get('vacancies_latest'), v.get('change_12m_pct'), v.get('change_5y_pct'),
            None if not (reg is not None and maj) else round(reg / (reg + maj) * 100, 1),
            pr.get('median_weekly_earnings'), pr.get('median_age'), pr.get('edu_cert_iii_iv_pct'),
            sum(r['on_csol'] == 'True' for r in vk), sum(r['visa_494_employer'] == 'True' for r in vk), len(vk),
            grants.get(c) or None,
        ])

H = ['sector', 'anzsco_code', 'occupation', 'osl_unit_group_code', 'osl_2026_rating', 'osl_2026_shortage_driver', 'anzsco_2022_skill_levels',
     'osl_2026_6digit_in_shortage', 'osl_2026_6digit_total', 'osl_2025_states_in_shortage', 'osl_2025_states_regional_or_full',
     'employment_2025', 'projected_growth_2025_2030_pct', 'projected_growth_2025_2035_pct',
     'ivi_vacancies_oct2026', 'ivi_change_12m_pct', 'ivi_change_5y_pct', 'ivi_regional_share_pct',
     'median_weekly_earnings', 'median_age', 'cert_iii_iv_share_pct',
     'visa_list_6digit_on_csol', 'visa_list_6digit_494_eligible', 'visa_list_6digit_total', 'grants_482_jul_dec_2025_top15']
with open(os.path.join(D, 'sector_occupation_headlines.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.writer(fh); w.writerow(H); w.writerows(out)
print(f'sector_occupation_headlines.csv: {len(out)} rows')
