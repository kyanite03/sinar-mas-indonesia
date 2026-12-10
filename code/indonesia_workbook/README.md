# Indonesian data sets — LLV Talent Hub, Workstream 2

Pulled 2 Dec 2026. BPS_01–18 were copied from bps.go.id; BPS_19–26 were pulled through the BPS WebAPI (`bps_api_check.py`). The `raw/` CSVs keep the source's Indonesian number format: `1.234.567` = 1,234,567 and `23,34` = 23.34. BPS_19–26 use plain integers (no separators) and a decimal comma for rates. `Indonesia_labour_data_compiled.xlsx` has every table converted to plain numbers, plus an **Index** sheet and a **Summary** sheet of Pool A figures that are formulas linked to the data.

## Headline (August 2025, BPS Sakernas)
- **5.03 million unemployed aged 15–29.** That is 67% of Indonesia's 7.46 million unemployed. The unemployment rate for ages 15–29 is 12.4%.
- **15.8 million aged 15–29 in a NEET-style pool:** unemployed, or outside the labour force and not in school.
- Graduates of general senior high (SMA) and vocational senior high (SMK) make up 56.5% of all unemployed. **Estimate: about 2.8 million unemployed high-school graduates aged under 30.** This assumes young unemployed people have the same education mix as all ages, so it is probably an underestimate. An exact figure needs Sakernas microdata.

## Files
| File | What it is | Pool |
|---|---|---|
| BPS_01 | Unemployed by education (count), Feb/Aug 2025 | A |
| BPS_02 | Unemployed by age group, has/hasn't worked before, Feb/Aug 2025 | A |
| BPS_03 / BPS_04 | Unemployment rate by age / by education, 2025 | A |
| BPS_05 | Unemployment rate by province, Feb/Aug 2026 (for the map) | A |
| BPS_06 | Youth NEET rate (15–24) by province, 2025 (for the map) | A |
| BPS_07 / 08 / 09 | Labour force, not in labour force, population 15+ by age, 2025 | A |
| BPS_10 | Employed by occupation (1-digit KBJI code) × education, Feb 2026 | B |
| BPS_11 | Labour force and unemployed by province, Feb 2026 (two BPS errors flagged and corrected) | A |
| BPS_12 / 13 | Informal share of non-farm employment by age / by education, 2025 | B |
| BPS_14 / 15 | Underemployment rate by age / by education, 2025 | A/B |
| BPS_16 | Employed by sector (17 sectors) × education, 2025 | B |
| BPS_17 | Employed by employment status × education, 2025 | B |
| BPS_18 | Formal employment share by province, 2025 | B |
| BPS_19 | Population 15+ by age group × activity (working, unemployed, in school, housekeeping, other), Feb/Aug 2008–2024 | A |
| BPS_20 | Population 15+ by highest education × activity, Feb/Aug 2008–2024 | A |
| BPS_21 | Population 15+ by province × activity, Feb/Aug 2008–2024 | A |
| BPS_22 | Youth (15–24) NEET rate by education, 2020–2025 | A |
| BPS_23 | Unemployed by age group, has/hasn't worked before, Feb/Aug 2021–2025 (trend for BPS_02) | A |
| BPS_24 | Unemployment rate by age group, 2018–2025 (trend for BPS_03) | A |
| BPS_25 | Unemployment rate by province, Feb/Aug 2018–2026 (trend for BPS_05) | A |
| BPS_26 | Youth NEET rate (15–24) by province, 2018–2025 (trend for BPS_06) | A |
| KEMNAKER_01 | BNSP-certified workers by province, Q1–Q3 2026 | B proxy |
| KEMNAKER_02 | Migrant worker (PMI) placements 2024 by scheme, destination country, origin province | Benchmark |
| PU_01 | Construction workers registered/certified with PU/LPJK (TKK, SKK) by province, 2025 | B proxy |

## Data quality notes
- **BPS_11:** BPS's published unemployed counts for Kalimantan Utara (153,492) and Papua Selatan (116,682) don't reconcile with labour force minus employed. The corrected values are 15,349 and 11,668.
- **Not included:** BPS's province × sector employment table (Feb 2026). Its provincial rows don't add to their totals on the BPS site.
- **BPS "type-3" tables:** these won't load on bps.go.id, but the WebAPI serves them as static tables 1904, 1909 and 1907 (BPS_19–21). Their rows add to their totals for every period, and the 2024 unemployed counts match the dynamic tables (vars 2401 and 674) exactly.
- **BPS_19:** Sekolah for ages 50–54 in Aug 2024 is "NA" in the source. It's left blank; the implied value is 45. 2011–2013 and 2018–2020 figures are BPS backcasts with revised weights, so watch for level breaks in trend charts.
- **Trend files (BPS_23–26):** values for the periods already in BPS_02/03/05/06 match exactly (194 values checked). The API only has var 2401 (unemployed by age) from 2021; for earlier years use the Pengangguran column of BPS_19.
- **Missing:** no public BPS table, on the website or the WebAPI, crosses age × education × activity or age × occupation (headcounts). The only age × occupation tables give average wages (vars 582/2470), not headcounts. The 2.8 million under-30 high-school-graduate figure therefore stays an estimate; an exact figure needs Sakernas microdata. BPS_22 (youth NEET rate by education: SMA 25.0%, SMK 24.3% in 2025) is the closest public cross.
- **Proxy limits:** Kemnaker certified-worker figures are provisional. The PU figures count registered or certified workers, not total construction employment (BPS puts that at about 9.5 million).

## What the BPS WebAPI provides
- **Has, and the website doesn't:** the type-3 static tables (BPS_19–21) with full 2008–2024 history.
- **Has:** every dynamic Tenaga Kerja table (48 variables; API subject 6, not the website's 520), with history from 2016–2021 depending on the table.
- **Doesn't have:** any age × education or age × occupation headcount, and nothing finer than the website for Pool B.
- **Request format:** dynamic-table data needs a year: `.../model/data/lang/ind/domain/0000/var/<id>/th/<year−1900>/`. Static tables come from `/v1/api/view/domain/0000/model/statictable/lang/ind/id/<id>/`. The key is read from `BPS_KEY` and never written to disk.

## Sources
- BPS table directory, Tenaga Kerja (labour): https://www.bps.go.id/id/statistics-table?subject=520 (each file header has its own table URL)
- Kemnaker Satudata: https://satudata.kemnaker.go.id/data/kumpulan-data/2409
- Portal Data PU: https://data.pu.go.id ("Tenaga Kerja Konstruksi" and "Sertifikat Kompetensi Kerja (SKK) Konstruksi")
