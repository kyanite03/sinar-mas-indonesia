# Sources

1. [Raw downloads](#1-raw-downloads): where every dataset in `data/` comes from
2. [References](#2-references): sources cited in the methodology, the reports and the requirement tables (numbers are cited as "reference N")
3. [Employer mapping and case studies](#3-employer-mapping-and-case-studies): evidence behind `data/outputs/employers/` and the pathway case studies

## 1. Raw downloads

The raw files are **not published**, but every one can be downloaded again from the links below.

**To rebuild the Australian data:**

1. Download the files into a `raw-data/` folder at the repository root. Git ignores this folder, so nothing in it is committed.
2. Run `python3 code/data_pipeline/extract.py`.

Folder layout doesn't matter: `extract.py` finds each file by name, so a single flat folder works. The folder names below only group the sources. If a file is missing, the script names it; search this page for that name to find its link.

The files were downloaded on 25 Nov 2026 (AEDT) and saved exactly as published (unmodified files, or verbatim API and page captures).

### jobs_skills_australia/
| Folder | File | Source |
|---|---|---|
| occupation_shortage_list_2026 | 2026 OSL (6-digit ANZSCO & OSCA), Unit Group list (4-digit), Key Findings report + figures/tables, OSD report + figures/tables, methodology | https://www.jobsandskills.gov.au/data/occupation-shortage |
| occupation_shortage_list_2025 | 2025 OSL 6-digit and 4-digit lists (prior year) | jobsandskills.gov.au/sites/default/files/2025-10/ |
| internet_vacancy_index_oct2026 | IVI October 2026: ANZSCO4 occupations × states/territories; ANZSCO4 × JSA remoteness/Northern Australia; ANZSCO2 × states; skill level × states (monthly series from 2006; sheets incl. 3-month average; ANZSCO version not stated in data sheet — check Notes tab) | https://www.jobsandskills.gov.au/data/internet-vacancy-index |
| employment_projections | Employment projections May 2025–May 2035 (.xlsx) + summary (.pdf) | https://www.jobsandskills.gov.au/data/employment-projections |

### abs/
| Folder | File | Source |
|---|---|---|
| labour_force_detailed_mar2026 | EQ06 (industry group × state), EQ07a (age × occupation sub-major), EQ08 (occupation unit group × sex × state), EQ09 (industry × occupation major group) | https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia-detailed/latest-release (labelled March 2026 on site) |
| anzsco_2022 | ANZSCO 2022 structure, index of titles, correspondence (incl. ISCO-08) | https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022 |

### your_career/
| Folder | File | Source |
|---|---|---|
| profile_datasets | ANZSCO Occupation data Feb 2026; Industry data Feb 2026 (the JSA datasets behind Your Career profiles) | https://www.jobsandskills.gov.au/data/occupation-and-industry-profiles |
| profile_pages | Rendered page text of Your Career occupation profiles for priority-sector occupations (JSON, one record per occupation: code, url, title, page_text) | https://www.yourcareer.gov.au/occupations/{code}/{slug} |

### seek/
Raw HTML of SEEK search results page 1 per keyword, bundled per sector (JSON: keyword, url, status, html). ~32 listings per page.
Keywords — aged care: aged care worker, personal care worker, disability support worker, assistant in nursing · construction: carpenter, bricklayer, construction labourer, concreter, plumber, electrician · agriculture: farm hand, fruit picker, horticulture worker, livestock farm worker · manufacturing: process worker, factory hand, welder, machine operator · meat: meat processing, boner slicer, abattoir, meat packer · hospitality: kitchen hand, chef, cook, housekeeper.

### workforce_australia/
Raw JSON from Workforce Australia's public vacancy API (`/api/v1/global/vacancies/?searchText=…&pageNumber=…`), pages 1–3 per keyword, same keywords as SEEK, bundled per sector.

### dewr/
Australian Apprenticeships Priority List (1 April 2026, v5.2) and factsheet.
Note: DEWR's Skills Priority List no longer exists under that name; it moved to JSA and became the Occupation Shortage List (see jobs_skills_australia/).

### home_affairs/
Temporary resident (skilled) report, 31 Dec 2025 (BR0008; PDF): https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-31-dec-2025.PDF. Its 482 grant tables (1.03, 1.05, x.18) feed `visa_482_grants_by_occupation.csv` and `visa_482_grants_by_citizenship.csv`.

BP0014 Temporary Resident (Skilled) visas granted, pivot table to 30 Sep 2026 (data.gov.au, dataset "Temporary Work (skilled) visa program"): https://data.gov.au/data/dataset/visa-temporary-work-skilled. Extracted by `code/data_pipeline/acquisition/extract_bp0014.py` into `data/australia/home-affairs/bp0014_482_grants_by_unit_group.csv` (primary 482 grants for H1 2025–26, FY 2025–26, offshore, Indonesia, and FY 2024–25 across all 305 unit groups) and now used as the complete grant input to `code/data_pipeline/analysis/05_jobs_visa_funnel.py`.

Combined skilled occupation list (CSOL / MLTSSL / STSOL / ROL, visa subclasses, caveats, assessing authority) — 714 records, captured verbatim from the JSON embedded in https://immi.homeaffairs.gov.au/visas/working-in-australia/skill-occupation-list (fields still contain HTML markup).

Country profile – Indonesia (page last updated 12 Oct 2026; saved 9 Dec 2026 as `country_profile_indonesia.html`): https://www.homeaffairs.gov.au/research-and-statistics/statistics/country-profiles/profiles/indonesia. Its four tables (permanent places, temporary visa grants, top occupations, state shares) feed `australia/home-affairs/country_profile_indonesia.csv` and figures 00a–00c.

### Other Australian sources (not rebuilt by `code/data_pipeline/extract.py`)
| Data file | Source |
|---|---|
| `australia/home-affairs/bp0019_indonesia_and_peers.csv` | Home Affairs BP0019, temporary visa holders in Australia, quarterly to 30 Sep 2026 (data.gov.au): https://www.data.gov.au/data/dataset/temporary-entrants-visa-holders. Parsed from the workbook's pivot cache by `code/data_pipeline/extract.py --bp0019`, keeping Indonesia, India, the Philippines, Vietnam and Nepal. Only the latest release stays online; all 17,792 rows match the 31 October 2026 release (checked 8 Dec 2026), which adds an October snapshot |
| `australia/abs/census2021_occupation_by_birthplace.csv` | ABS Census 2021 TableBuilder: employed persons by occupation (OCCP) and country of birth (BPLP) |
| `australia/requirements/*.csv` | Assessing authorities and regulators (Trades Recognition Australia, Home Affairs, ANMAC, Community Work Australia, ACECQA, VETASSESS). `english_requirements.csv` cites a URL in each row. `skills_assessment_requirements_sourced.csv` gives per-row sources for the skills-assessment table (references 75–80 below). |
| `international/japan_ssw_indonesians_jun2025.csv` | Immigration Services Agency of Japan, SSW (i) holders by nationality and field, end of June 2025, table 1: https://www.jfa.maff.go.jp/j/kikaku/attach/pdf/tokuteikyogikai-42.pdf (checked 8 Dec 2026) |
| `international/palm_workers_by_sector_mar2026.csv` | PALM scheme data report, March 2026 quarter, p. 4: https://www.palmscheme.gov.au/palm-scheme-data (checked 8 Dec 2026) |
| `market/rto_provider_evidence.csv`, `market/rto_offshore_sites.csv` | The RTO report's references, cited by number and URL in each row's `source` column |
| `market/stream_c_course_duration.csv` | Course pages named in each row's `source` column. URLs are in `stream_c_course_duration_sourced.csv` (references 81–90 below) |
| `australia/abs/abs_census2021_income_work_data_summary.xlsx` | ABS, Census of Population and Housing: Income and work data summary, 2021, Table 11: https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/income-and-work-census/2021 (accessed 8 Dec 2026) |
| `australia/home-affairs/labour_agreements_current_2026-09-30.json` | Department of Home Affairs, List of current labour agreements (current at 30 Sep 2026), the dataset behind the page: https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/labour-agreements/list-of-current-labour-agreements (accessed 8 Dec 2026) |
| `australia/home-affairs/salary_thresholds_2026.csv` | Extracted by `code/data_pipeline/acquisition/extract_external_sources.py` from `raw-data/australia/external-review/home_affairs_salary_requirements.html` (accessed 10 Dec 2026): official CSIT/TSMIT (AUD 79,423 for 1 Jul 2026 – 30 Jun 2027) and SSIT (AUD 146,576): https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/sponsoring-workers/nominating-a-position/salary-requirements |
| `australia/home-affairs/processing_priorities_md121_md122.csv` | Extracted by `code/data_pipeline/acquisition/extract_external_sources.py` from `raw-data/australia/external-review/home_affairs_processing_priorities.html` (accessed 10 Dec 2026): Ministerial Directions 121 and 122 priority tiers (effective 19 Sep 2026): https://immi.homeaffairs.gov.au/Visa-subsite/Pages/Processing-times/skilled-visa-processing-priorities.aspx |
| `australia/requirements/tra_pause_and_iacepa_sde.csv` | Extracted by `code/data_pipeline/acquisition/extract_external_sources.py` from `raw-data/australia/external-review/tra_pause_notice_node466.html` (reopened 30 Mar 2026) and `dfat_iacepa_sde_pilot.html` (12-month duration, 400/500 caps, 7 eligible sectors; aged care excluded) |
| `reference/jsc_and_corporate_sources_2026.csv` | Extracted by `code/data_pipeline/acquisition/extract_external_sources.py` from `raw-data/australia/external-review/` (accessed 10 Dec 2026): BuildSkills Australia 2026–27 Workforce Plan, Manufacturing Industry Skills Alliance 2026 National Manufacturing Workforce Plan, HumanAbility, Service and Creative Skills Australia (SaCSA), and Civmec Limited FY26 Annual Report PDF |

### Indonesia
The Indonesian files (`data/indonesia/` 00–13) were cleaned from these downloads, pulled 2 December 2026. The cleaning was done in a workbook, not by a script; `docs/DATA_MAP.md` lists what was changed.
| Source | Used for | Link |
|---|---|---|
| BPS Statistics Indonesia, Sakernas tables (website) | files 01–10 | https://www.bps.go.id/id/statistics-table?subject=520 (each raw file header has its own table URL) |
| BPS WebAPI, static tables 1904, 1907, 1909 and dynamic variables (national `0000`, plus provincial `3600` Banten var 1003/1011, `3200` Jawa Barat var 988, `3100` DKI Jakarta var 1282) | files 01, 03, 04 (2008–2024 history), trend series, and `14_unemployment_by_education_bsd_provinces.csv` (`code/data_pipeline/acquisition/bps_provincial_fetch.py`) | https://webapi.bps.go.id (key in gitignored `.env`; `code/data_pipeline/acquisition/bps_api_check.py`, `code/data_pipeline/acquisition/bps_provincial_fetch.py`) |
| Kemnaker Satudata: BNSP-certified workers, Q1–Q3 2026; BP2MI migrant worker placements 2024 | files 11, 13 | https://satudata.kemnaker.go.id/data/kumpulan-data/2409 |
| Pusdatin KemenP2MI/BP2MI, Laporan Publikasi Data PMI Januari s.d. Desember 2024 (PDF, occupation table) | `placements_by_occupation_2024.csv` (accessed 8 Dec 2026) | https://jabar.bp2mi.go.id/statpenempatan/file/data_08-01-2025_Laporan_Publikasi_Data_PMI_Januari_s_d__Desember_2024.pdf |
| Kementerian PU, Portal Data PU: registered construction workers (TKK) and certificates (SKK) | file 12 | https://data.pu.go.id |
| Province boundaries (34 provinces, BIG/Dukcapil) | `indonesia-prov.geojson`, map | https://github.com/ans-4175/peta-indonesia-geojson |

## 2. References

All sources were accessed 25–26 November 2026. The figures used are as published on those dates.

### Australian Government: visas, labour agreements and statistics

1. Department of Home Affairs — Designated area migration agreements (list of 13 DAMAs). https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/sponsoring-workers/nominating-a-position/labour-agreements/designated-area-migration-agreements
2. Department of Home Affairs — List of current labour agreements. https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/labour-agreements/list-of-current-labour-agreements
3. Department of Home Affairs — Company-specific labour agreements. https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/labour-agreements/types-of-labour-agreements/company-specific-labour-agreements
4. Department of Home Affairs — Temporary resident (skilled) report, 30 June 2025. https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-30-jun-2025.PDF
5. Department of Home Affairs — FOI DA25/03/00106, subclass 186 grants by stream. https://www.homeaffairs.gov.au/foi/files/2025/da-250300106-document-released.PDF
6. Migration (IMMI 18/039: Mandatory Skills Assessment—Subclass 482 Visa) Instrument 2018 (compilation 7 Dec 2024). https://www.legislation.gov.au/F2018L00294/2024-12-07/2024-12-07/text/original/epub/OEBPS/document_1/document_1.html
7. Migration (LIN 19/050: Specification of Occupations—Subclass 407 Visa) Instrument 2019. https://legislation.gov.au/F2019L00277/2024-12-14/2024-12-14/text/original/pdf

### Jobs and Skills Australia

8. JSA — 2025 Skills in Demand (SID) Report (May 2026). https://www.jobsandskills.gov.au/download/19955/2025-skills-demand-sid-report/4015/2025-skills-demand-sid-report/docx
9. JSA — Apprenticeships: a missing pathway for international students? (May 2024). https://www.jobsandskills.gov.au/sites/default/files/2024-09/2._apprenticeships_-_a_missing_pathway_for_international_students_draft_0.pdf
10. JSA — Occupation profile 7212 Earthmoving Plant Operators. https://jobsandskills.gov.au/data/occupation-and-industry-profiles/occupations/7212-earthmoving-plant-operators
11. JSA — Occupation profile 7331 Truck Drivers. https://jobsandskills.gov.au/data/occupation-and-industry-profiles/occupations/7331-truck-drivers
12. JSA — Occupation profile 4231 Aged and Disabled Carers. https://jobsandskills.gov.au/data/occupation-and-industry-profiles/occupations/4231-aged-and-disabled-carers
13. JSA — Internet Vacancy Index. https://www.jobsandskills.gov.au/data/internet-vacancy-index
14. JSA — 2021 Skills Priority List findings: Machinery Operators and Drivers. https://www.jobsandskills.gov.au/sites/default/files/2021-12/7%20Machinery%20Operators%20and%20Drivers.pdf

### DAMA occupation lists (one per regional agreement)

15. Northern Territory DAMA — occupation list (via Work Visa Lawyers). https://www.workvisalawyers.com.au/services/labour-agreements/designated-area-migration-agreement-dama/nt-dama/occupation-list/
16. NT DTBAR — New DAMA signed (NT DAMA III, 1,500 nominations per year). https://dtbar.nt.gov.au/news/2025/new-designated-area-migration-agreement-signed
17. NT DTBAR — Qualifications, experience and age requirements. https://dtbar.nt.gov.au/workforce-population/northern-territory-designated-area-migration-agreement/qualifications-experience-age-requirements-overseas-workers
18. Far North Queensland DAMA — Occupation & Concessions List v7.7 (23 Jul 2026). https://www.cairnschamber.com.au/wp-content/uploads/2026/07/FNQ-DAMA-Occupation-and-Concessions-List-20260723v7.7-4.pdf
19. Townsville North Queensland DAMA — Occupation list (June 2025). https://s3-ap-southeast-2.amazonaws.com/os-data-2/townsvilleenterprise-com-au/documents/townsville_north_queensland_occupation_list_june2025.pdf
20. Pilbara DAMA — Occupation & Concession List (Dec 2024). https://www.rdapilbara.org.au/_files/ugd/8d4a4e_0fbeb37956644ab8b5370749c80e20a3.pdf
21. RDA Pilbara — Employer eligibility (no FIFO/DIDO). https://rdapilbara.org.au/employer-eligibility
22. RDA Pilbara — CEO update April 2024 (endorsement counts). https://www.rdapilbara.org.au/post/from-the-rda-pilbara-ceo-april-2024
23. RDA — Pilbara DAMA case study (endorsements to July 2025). https://www.rda.gov.au/case-study/rda-pilbara-designated-area-migration-agreement-dama
24. South West DAMA — Occupation List (Shire of Dardanup). https://www.dardanup.wa.gov.au/Profiles/dardanup/Assets/ClientData/DAMA_Docs/DAMA_Occupation_List_details_2025.pdf
25. Shire of Harvey — South West DAMA not renewed beyond Dec 2026. https://www.harvey.wa.gov.au/build-and-develop/destination-harvey-region/south-west-dama
26. Goldfields DAMA — Occupations & Concessions (Jan 2025). https://ckb.wa.gov.au/Profiles/ckb/Assets/ClientData/Documents/DAMA/DAMA_Occupations_Concessions_-_Updated_Jan_2025.docx
27. Kimberley DAMA — Occupation List v6.1 (24 Oct 2025). https://www.ekcci.com.au/wp-content/uploads/2025/10/Kimberley-DAMA-Occupation-List-public-version-v6.1.pdf
28. Orana DAMA — Occupation and Concession List (April 2024). https://3014583.fs1.hubspotusercontent-ap1.net/hubfs/3014583/DAMA/2024%20Updated%20DAMA%20Occupation%20&%20Concession%20List.pdf
29. Orana DAMA — RDA Orana occupations page. https://www.rdaorana.org.au/migration/dama/dama-occupations-list/
30. Goulburn Valley DAMA — Approved Occupation List 2025. https://www.gvdama.com.au/wp-content/uploads/2025/04/GV-DAMA-Approved-Occupation-List-2025.pdf
31. Great South Coast DAMA — Approved Occupations. https://gscdama.warrnambool.vic.gov.au/approved-occupations
32. Great South Coast DAMA — extension and annual cap of 100. https://gscdama.warrnambool.vic.gov.au/great-south-coast-dama-extended-year
33. South Australian DAMAs — occupation lists summary (Asia Pacific Group, Nov 2026). https://asiapacificgroup.com/?p=11188
34. WA DAMA — occupation list by Perth and regional WA (Migration Dreamz). https://migrationdreamz.com.au/?p=5476
35. WA DAMA — concessions and Goldfields extension (Migratio). https://migratio.com.au/blog/western-australia-dama
36. VETASSESS — Pilbara DAMA skills assessment brochure. https://www.vetassess.com.au/sites/default/files/2023-11/DAMA_Pilbara_Brochure.pdf

### Employers holding labour agreements (mirror of the Home Affairs list)

37. One U labour agreement register — e.g. Burgess Earthmoving (Orana DAMA). https://www.oneuedu.com/en-US/labour-agreements/burgess-earthmoving-pty-ltd-835
38. Corps Earthmoving (Pilbara DAMA). https://www.oneuedu.com/en-US/labour-agreements/corps-earthmoving-pty-ltd-1172
39. Dolan Civil (NT). https://www.oneuedu.com/en-US/labour-agreements/dolan-civil-pty-ltd-1431
40. Busselton Civil (South West DAMA). https://www.oneuedu.com/en-US/labour-agreements/busselton-civil-pty-ltd-844
41. ETS Earthworks (WA DAMA). https://www.oneuedu.com/en-US/labour-agreements/ets-earthworks-pty-ltd-1615
42. Visa Lounge — mining, DAMA and labour agreements (TNQ list, CSOL status). https://visalounge.com.au/mining-dama-labour-agreements-visa-pathways-for-regional-employers/

### Aged care

43. The Weekly SOURCE — 583 overseas workers granted visas under aged care industry labour agreements (citing Home Affairs). https://www.theweeklysource.com.au/government-policy/only-583-overseas-workers-granted-visas-under-aged-care-industry-labour-agreements

### Apprenticeships and training (NCVER, industry)

44. NCVER — Apprentice and trainee completion rates 2025. https://ncver.edu.au/research-and-statistics/publications/all-publications/apprentice-and-trainee-completion-rates-2025
45. NCVER — Apprentices and trainees 2025: December quarter. https://ncver.edu.au/research-and-statistics/publications/all-publications/apprentices-and-trainees-2025-december-quarter
46. Master Builders Australia — construction apprenticeships at a 5-year low. https://masterbuilders.com.au/construction-apprenticeships-sink-to-5-year-low/
47. HIA — Best grade for trades (Feb 2026). https://hia.com.au/our-industry/housing/in-focus/2026/02/best-grade-for-trades
48. DEWR — More apprentices to build Australia's future. https://ministers.dewr.gov.au/giles/more-apprentices-build-australias-future
49. TAFE SA — Certificate III in Civil Construction Plant Operations (nominal hours). https://www.tafesa.edu.au/xml/course/aw/aw_TP01289.aspx
50. Immersive Technologies — green operator simulator training (Barrick, 6 to 3 months). https://www.immersivetechnologies.com/solutions/Green-Operator-Training.htm
51. E&MJ — simulator training (Northern Star, 23% onboarding reduction). https://www.e-mj.com/departments/operating-strategies/simulator-training-helps-miners-improve-efficiency-amid-persistent-cost-pressures/

### Licensing

52. SafeWork NSW — High risk work licences. https://www.safework.nsw.gov.au/licences-and-registrations/licences/high-risk-work-licences
53. WorkSafe WA — High risk work licensing classes and prerequisites. https://www.wa.gov.au/government/multi-step-guides/high-risk-work-licensing
54. Jobs and Skills WA — Scaffolder (12-month traineeship). https://www.jobsandskills.wa.gov.au/jobswa/occupations/scaffolder
55. ACT AVETARS — Certificate III in Scaffolding (24 months full-time). https://www.avetars.act.gov.au/qualifications/CPC30920-CQS
56. Trades Recognition Australia — Electrician (General and Special Class) pathway. https://tradesrecognitionaustralia.gov.au/node/117
57. TRA — Offshore Skills Assessment Program eligibility (excludes 485 and TSS applicants). https://www.tradesrecognitionaustralia.gov.au/node/126
58. WA Building and Energy — electrician's licence for overseas OTSR holders. https://www.commerce.wa.gov.au/publications/electricians-licence-application-overseas-otsr

### Occupation screening: datasets (section 4 of METHODOLOGY)

Raw files were downloaded on 25 November 2026. Section 1 above lists each file and its folder. The Internet Vacancy Index (October 2026 release) is #13 above.

59. JSA — Occupation Shortage List 2026: 6-digit and unit group lists, Key Findings report and Occupation Shortage Drivers report (with downloadable figures and tables). https://www.jobsandskills.gov.au/data/occupation-shortage
60. JSA — Occupation Shortage List 2025 (national and state/territory ratings; previous release on the same page). https://www.jobsandskills.gov.au/data/occupation-shortage
61. JSA — Employment projections, May 2025 to May 2035. https://www.jobsandskills.gov.au/data/employment-projections
62. JSA — Occupation and industry profiles data: ANZSCO Occupation data and Industry data, February 2026. https://www.jobsandskills.gov.au/data/occupation-and-industry-profiles
63. Your Career — occupation profile pages for 36 priority-sector occupations (salary, future demand). https://www.yourcareer.gov.au/occupations
64. ABS — Labour Force, Australia, Detailed: EQ06, EQ07a, EQ08, EQ09 (data to February 2026). https://www.abs.gov.au/statistics/labour/employment-and-unemployment/labour-force-australia-detailed/latest-release
65. ABS — ANZSCO 2022: structure, index of principal and alternative titles, correspondence tables. https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022
66. Department of Home Affairs — Skilled occupation list (CSOL, MLTSSL, STSOL, ROL; visa subclasses, caveats, assessing authorities), captured 25 Nov 2026. https://immi.homeaffairs.gov.au/visas/working-in-australia/skill-occupation-list
67. Department of Home Affairs — Temporary resident (skilled) report (BR0008), 31 December 2025: 482 grants by occupation (tables 1.18, x.03) and citizenship (table 1.05). https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-31-dec-2025.pdf
68. Department of Home Affairs — Temporary resident (skilled) report, 31 December 2025: summary of key statistics. https://www.homeaffairs.gov.au/research-and-stats/files/temp-res-skilled-report-summary-31-dec-2025.pdf
69. DEWR — Australian Apprenticeships Priority List, from 1 April 2026 (v5.2). https://www.dewr.gov.au/it/download/17559/australian-apprenticeships-priority-list-1-april-2026/42585/australian-apprenticeships-priority-list-1-april-2026/pdf
70. DEWR — Australian Apprenticeships Priority List factsheet (updated 22 December 2025). https://www.dewr.gov.au/download/13750/australian-apprenticeships-priority-list-factsheet/41876/australian-apprenticeships-priority-list-factsheet/pdf
71. SEEK — job search results, page 1 for each of 26 keywords (captured 25 Nov 2026). https://www.seek.com.au
72. Workforce Australia — public vacancy API, pages 1–3 for each of 26 keywords (captured 25 Nov 2026). https://www.workforceaustralia.gov.au/api/v1/global/vacancies/
73. Hall & Wilcox — Higher migration salary thresholds and visa fees from 1 July 2026 (Core Skills Income Threshold AUD 79,423). https://hallandwilcox.com.au/news/higher-migration-salary-thresholds-and-visa-fees-from-1-july-2026-what-employers-need-to-know/
74. Mondaq — What's changing from 1 July 2026: higher salary thresholds, visa charges and government fees (confirms AUD 79,423). https://www.mondaq.com/australia/work-visas/1813718/whats-changing-from-1-july-2026-higher-salary-thresholds-visa-charges-and-government-fees

Note on #73–74: some early-2026 announcements gave AUD 79,499. The figure confirmed after 1 July 2026 is AUD 79,423, which is the one used.

#### Added 8 December 2026 (accessed that day)
Skills assessment (`skills_assessment_requirements.csv` and `_sourced`):
75. Trades Recognition Australia — Migration Skills Assessment applicant guidelines (July 2026; fee AUD 795, about 120 days). https://www.tradesrecognitionaustralia.gov.au/download/169/migration-skills-assessment-program-guidelines/519/migration-skills-assessment-applicant-guidelines/pdf
76. Trades Recognition Australia — Offshore Skills Assessment Program applicant guidelines (July 2026; Pathway 1 up to AUD 5,320, Pathway 2 AUD 2,020). https://www.tradesrecognitionaustralia.gov.au/download/170/offshore-skills-assessment-program-guidelines/647/offshore-skills-assessment-applicant-guidelines/pdf
77. Community Work Australia — Skills assessment fees and charges (AUD 595). https://www.communitywork.org.au/skills-assessment/skills-assessment-fees-charges
78. Community Work Australia — Processing times (ACILA stream 4–6 weeks; DAMA 6–8; general 10–12; updated 22 Nov 2025). https://www.communitywork.org.au/skills-assessment/processing-times
79. ANMAC — Direct Care skills assessment. https://www.anmac.org.au/skilled-migrants/apply/direct-care-skills-assessment
80. ACECQA — Apply for a migration skills assessment. https://www.acecqa.gov.au/qualifications-0/apply-migration-skills-assessment

Route C course durations (`stream_c_course_duration.csv` and `_sourced`):
81. IA-CEPA Katalis — UNE, Binawan and Living Well aged care program, 120 hours practical placement (press release, 7 Aug 2024). https://iacepa-katalis.org/id/siaran-pers/mewujudkan-profesionalisasi-tenaga-kerja-perawat-lansia
82. The Weekly SOURCE — training Indonesian nurses as aged care workers (six-month program). https://www.theweeklysource.com.au/new-initiative-seeks-to-train-indonesian-nurses-to-work-as-aged-care-workers-in-australia/
83. TAFE SA — SIT30821 Certificate III in Commercial Cookery, international (2027; 52 weeks, 200 hours placement). https://www.tafesa.edu.au/xml/course/in/in_2027TP01392.aspx
84. TAFE SA — Automotive pathways for international students (12 months; 4 weeks placement per qualification). https://www.tafesa.edu.au/docs/default-source/international-files/automotive-pathways-for-international-students.pdf?sfvrsn=b58d8914_5
85. TAFE SA — CPC30220 Certificate III in Carpentry, international (2027; 104 weeks, 400 hours placement). https://www.tafesa.edu.au/xml/course/in/in_2027TP01284.aspx
86. Lead College — MEM31922 Certificate III in Engineering – Fabrication Trade (CRICOS 112571M; 94 weeks). https://leadcollege.edu.au/wp-content/uploads/2023/05/MEM31922-Certificate-III-in-Engineering-Fabrication-Trade.pdf
87. Superior Training Centre — Capability statement 2026 (MEM31922, 94 weeks). https://www.stc.nsw.edu.au/wp-content/uploads/Capability-Statement-2026.pdf
88. training.gov.au — MEM31925 Certificate III in Engineering – Fabrication Trade (supersedes MEM31922, 4 Sep 2025). https://training.gov.au/Training/Details/MEM31925
89. Baxter Institute — CPC30620 Certificate III in Painting and Decorating (CRICOS 119322E; 92 weeks). https://baxter.vic.edu.au/international/courses/construction-courses
90. Charles Darwin University — MEM30219 Certificate III in Engineering – Mechanical Trade (apprenticeship or trade recognition only). https://www.cdu.edu.au/study/course/mem30219-certificate-iii-engineering-mechanical-trade-mem30219

### Supplementary data

The tables in `data/australia/requirements/` draw on Trades Recognition Australia, Home Affairs, ANMAC, Community Work Australia, ACECQA, VETASSESS and the state work health and safety regulators. Source URLs are recorded in the CSVs where applicable.

## 3. Employer mapping and case studies

Research date: 25–26 November 2026. Script: `code/data_pipeline/analysis/04_employers.py`. Employer evidence is hand-coded inside the script from the sources below. Re-running it rebuilds the CSVs in `data/outputs/employers/`.

**Source of record:** Department of Home Affairs, "List of current labour agreements" (current at 30 Sep 2026), https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/labour-agreements/list-of-current-labour-agreements. Every employer in table A was checked against it on 8 Dec 2026; the full dataset is saved as `data/australia/home-affairs/labour_agreements_current_2026-09-30.json`. Where agreement types or dates differ, the official list prevails. The oneuedu.com entries below are a third-party mirror and are kept only as the original research trail. Agreements change, so recheck the official list before outreach.

### A. Labour agreement register entries (oneuedu.com)
Base URL: https://www.oneuedu.com/en-US/labour-agreements/

The last column gives each employer's agreements on the official list (current at 30 Sep 2026).

| # | Employer | Slug(s) on the mirror | Official list (30 Sep 2026) |
|---|---|---|---|
| A1 | Accor ANZ | accor-australia-and-new-zealand-hospitality-pty-limited-96; accor-australia-and-new-zealand-hospitality-pty-ltd-97 | FNQ DAMA 2024–29; South West DAMA 2024–29 |
| A2 | Minor Hotels / Oaks | oaks-hotels-and-resorts-limited-3515; minor-hotels-australasia-limited-3208 | Oaks: NT DAMA 2024–29; Minor Hotels: East Kimberley DAMA 2026–31 |
| A3 | Voyages | voyages-indigenous-tourism-australia-pty-ltd-5220 | NT DAMA 2024–29 (Voyages Indigenous Tourism Australia); NT DAMA 2026–31 (Voyages Tourism Australia) |
| A4 | Queensland Venue Co (AVC) | queensland-venue-co.-pty-ltd-3903 | FNQ DAMA 2022–27 |
| A5 | Hungry Jack's (screened out) | hungry-jacks-pty-ltd-2258 to -2262 | 5 DAMAs: FNQ, Pilbara, South West, NT, Goldfields |
| A6 | Programmed Skilled Workforce | programmed-skilled-workforce-pty-ltd-3837 | Industry – On-Hire 2025–30 |
| A7 | Corps Earthmoving | corps-earthmoving-pty-ltd-1172 | Pilbara DAMA 2023–28 |
| A8 | Dolan Civil | dolan-civil-pty-ltd-1431; -1432 | NT DAMA 2023–28; NT DAMA 2026–31 |
| A9 | BMD Urban | bmd-urban-702 | NT DAMA 2024–29 |
| A10 | Burgess Earthmoving | burgess-earthmoving-pty-ltd-835 | Orana DAMA 2025–30 |
| A11 | ACCIONA Construction | acciona-construction-australia-pty-ltd-8039 | Company Specific 2026–31; GTS – Established business 2023–28 |
| A12 | Fulton Hogan | fulton-hogan-australia-management-pty-ltd-1800 | Skilled Refugee Pilot 2024–29 |
| A13 | ARRCS | australian-regional-and-remote-community-services-limited-455; -454; -5495; -6503 | Industry – Aged Care 2026–31; NT DAMA 2022–27 (no SA Regional DAMA on the official list) |
| A14 | Curtin Heritage Living | curtin-heritage-living-inc-1223 | Industry – Aged Care 2023–28 |
| A15 | Alice Springs Casino Ops (not shortlisted) | alice-springs-casino-operations-pty-ltd-202 | NT DAMA to Feb 2027 |
| A16 | BaptistCare NSW and ACT | baptistcare-nsw-and-act-544 | Industry – Aged Care 2024–29 |
| A17 | Little Company of Mary Health Care (Calvary) | little-company-of-mary-health-care-limited-2877 | Industry – Aged Care 2024–29; Skilled Refugee Pilot 2026–31 |
| A18 | Civmec Construction & Engineering | – (not on the mirror at the time) | Company Specific 2026–31; Pilbara DAMA 2026–31 |
| A19 | General Excavators (NT) | – | NT DAMA 2024–29 |

### B. Employer recruitment evidence
1. Programmed – Meeting Wollongong's Workforce Needs (27 Nov 2025). https://programmed.com.au/meeting-wollongongs-workforce-needs
2. Civmec – International Job Seekers for Civil Trades EOI. https://careers.civmec.com.au/job/BHP-Civil-International-Job-Seekers-for-Civil-Trades-in-Australia-EOI-WA/1358315266
3. Civmec – Welder Special Class. https://careers.civmec.com.au/job/Perth-Welder-Special-Class-WA/1362368766/
4. Civmec pipe fitter (482 sponsorship considered). https://hirenata.com/jobs/3ab199f5-14f6-41c2-ac60-ba77969bfcb0
5. Accor careers Australia. https://careers.accor.com/global/en/australia
6. Accor Head Chef, Pullman Palm Cove (sponsorship available). https://visasponsor.jobs/api/jobs/e5172e0c65f741b1a9cfc3c21e980881/Head-Chef
7. Accor and Community Corporate refugee hiring. https://www.hospitalitynet.org/news/4127775.html
8. Accor – largest international operator in Indonesia (135 hotels). https://food4media.com/showPRPreview/100115743
9. Voyages chef ads (Yulara). https://www.voyages.com.au/careers/new-positions-available
10. PALM – 163 Fijian workers at Ayers Rock Resort. https://www.palmscheme.gov.au/node/305
11. Journey Beyond acquisition of Voyages (Mar 2026). https://travelweekly.com.au/category/first-nations/
12. Australian Venue Co – International Chefs & Managers program. https://www.ausvenueco.com.au/career-program/international-chefs-managers-live-work-in-australia/
13. Merivale Head Chef, The Whale (482/186). https://visasponsor.jobs/api/jobs/1724c077f4b84ca28653c70c8d66c9af/Head-Chef-The-Whale
14. Merivale overseas chef campaign (2021). https://www.leisurejobs.com/job/2862488/calling-all-chefs-opportunities-in-australia/
15. Sodexo local sponsorship EOIs. https://jobs.smartrecruiters.com/Sodexo/744000057083426 ; https://jobs.smartrecruiters.com/Sodexo/744000059522443
16. Minor Hotels – Bali properties. https://media.minorhotels.com/237850-anantara-hotels-resorts-to-introduce-modern-luxury-to-bali-s-seseh-beach
17. Minor Hotels AU locations (60, Jan 2025). https://www.scrapehero.com/location-reports/Minor%20Hotels-Australia
18. CORPS jobs (Karratha). https://employmenthero.com/jobs/organisations/the-corps-group/
19. ACCIONA electricians campaign (UK). https://visasponsor.jobs/api/jobs/78403b9ecc8b4c1fa20b34d77d8fb83a/Electricians-and-Transmission-Power-Lineworkers-Make-the-Move-to-Australia
20. Austal welder ads (monthly cycles). https://careers.austal.com/job-details/query/Welder/in/Australia/9758719/
21. Austal Philippines careers. https://www.careers-page.com/austal-philippines
22. BMD Group about (2,300+ staff). https://www.bmdgroup.global/about
23. WorkPac – overseas applicants need existing work rights. https://www.workpac.com/articles/are-you-looking-for-a-job-and-based-overseas-learn-about-the-requirements-to-apply-for-jobs-in-australia/
24. ALH / Endeavour chef listings (no sponsorship). https://jobs.y-axis.com/jobs/head-chef-hinterland-hotel-motel-endeavour-group-careers
25. Marriott chef ads (full work rights). https://careers.marriott.com/apprentice-chef-culinary-academy/job/E2C859714FA089FB6F384345FF251944

### C. Care / Talent Connect / ARRCS
26. The Weekly SOURCE – Talent Connect launch (Binawan, UNE Cert III, 120 hrs, Katalis $153,500). https://www.theweeklysource.com.au/new-initiative-seeks-to-train-indonesian-nurses-to-work-as-aged-care-workers-in-australia/
27. The Weekly SOURCE – ARRCS returns to Indonesia (20 Aug 2026). https://www.theweeklysource.com.au/arccs-returns-to-indonesia-to-recruit-talent-connects-second-registered-nurse-cohort/
28. Territory Q – Caring hands from across the sea (ARRCS PALM). https://territoryq.com.au/caring-hands-from-across-the-sea/
29. PALM – ARRCS profile. https://www.palmscheme.gov.au/node/287
30. Home Affairs – First aged care labour agreement (Curtin Heritage, up to 570 workers). https://minister.homeaffairs.gov.au/AndrewGiles/Pages/first-aged-care-labour-agreement-signed.aspx
31. The Weekly SOURCE – 12 months on, ACILAs. https://theweeklysource.com.au/government-policy/one-year-later-how-are-aged-care-industry-labour-agreements-going?amp=1
32. ACILA settings (English, skills assessment). https://www.australianmigrationlawyers.com.au/labour-agreements/health-and-disability-labour-agreement ; https://anmac.org.au/node/3461 ; https://visaenvoy.com/labour-agreements/aged-care/

### D. Assessment, English and source-country rules
33. Migration (IMMI 18/039) Mandatory Skills Assessment instrument. https://www.legislation.gov.au/F2018L00294/2024-12-07/2024-12-07/text/original/epub/OEBPS/document_1/document_1.html
34. WIDEN – 482 mandatory skills assessment list. https://www.widen.com.au/482-mandatory-skills-assessment/
35. EF EPI 2025 – Indonesia (#80, 471). https://www.ef.com/assetscdn/cefcom-epi-site/fact-sheets/2025/ef-epi-fact-sheet-indonesia-english.pdf
36. EF EPI 2025 – Philippines (#28, 569). https://www.ef.com/assetscdn/WIBIwq6RdJvcD9bc8RMd/cefcom-epi-site/fact-sheets/2025/ef-epi-fact-sheet-philippines-english.pdf
37. Indonesia Law 18/2017 / Permen P2MI 2/2025 (P3MI licensing). https://www.peraturan.go.id/files2/permen-p2mi-no-2-tahun-2025_terjemah.pdf
38. IA-CEPA Skills Development Exchange pilot MoU (400 / 500 places). https://dfat.gov.au/trade/agreements/in-force/iacepa/iacepa-text/trade-and-investment/memorandum-understanding-indonesia-australia-skills-development-exchange-pilot

### E. Scale figures
39. Hungry Jack's – 480+ restaurants, 19,000 staff. https://app.hungryjacks.com.au/about-hj-s
40. Programmed – 20,476 employees (2025). https://www.ibisworld.com/australia/company/persol-australia-holdings-pty-ltd/448503/
41. Civmec Limited – Annual Report FY26 (2,849 direct FY25; 4,000+ direct/contract FY26; Luerssen Australia / Civmec Defence Industries acquisition Jul 2025). https://www.civmec.com.au/wp-content/uploads/2026/09/Civmec-Annual-Report-FY26.pdf

### F. Care employers in the pathway diagrams
42. BaptistCare – modern slavery statement (Filipino and Indonesian staff). https://modernslaveryregister.gov.au/statements/ZwOUx7KcS7DKbAs/pdf/
43. BaptistCare – Meet Rosy, care service employee. https://baptistcare.org.au/careers/meet-the-team/meet-rosy-care-service-employee/
44. Calvary – International recruitment. https://careers.calvarycare.org.au/international-recruitment

### G. Motor mechanics (pathway diagram 21)
45. training.gov.au. AUR30620 Certificate III in Light Vehicle Mechanical Technology. https://training.gov.au/Training/Details/AUR30620
46. training.gov.au. AURETH101 Depower and reinitialise battery electric vehicles. https://training.gov.au/Training/Details/AURETH101
47. Trucksales. "Hino continues international tech search" (11 May 2022). https://www.trucksales.com.au/editorial/details/hino-continues-international-tech-search-135523/
48. Hino Australia. "Hino addresses industry skills shortage". https://www.hino.com.au/news/hino-addresses-industry-skills-shortage
49. Trucksales. "Scania looks overseas for techs" (23 March 2022). https://www.trucksales.com.au/editorial/details/scania-looks-overseas-for-techs-134794/
50. Komatsu Australia. Workshop and field service positions, visa sponsorship (job advertisement, aggregator copy). https://www.jobstralia.com/detail/8/c1124e139399337665460989d496e6cf
51. Minister for Home Affairs. Ministerial Directions 121 and 122 (processing priorities, from 19 September 2026). https://immi.homeaffairs.gov.au/Visa-subsite/Pages/Processing-times/skilled-visa-processing-priorities.aspx
