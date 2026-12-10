"""Section 2 - Eligibility and requirements by occupation (Workstream 2, Kai).

Builds data/processed/occupation_requirements.csv for 10 priority occupations.
Values were transcribed from government sources (Home Affairs, legislation.gov.au, ABS ANZSCO 2022,
TRA, health.gov.au, Safe Work Australia) on 25 Nov 2026; every field carries its source URL.
Standard library only.
"""
import csv, os
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'processed')
os.makedirs(OUTDIR, exist_ok=True)
ABS='https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022/browse-classification/'
U=dict(
 CSOL482='https://www.legislation.gov.au/F2024L01620/latest/text',
 CSOL186='https://www.legislation.gov.au/F2024L01618/latest/text',
 L494='https://www.legislation.gov.au/F2019L01403/latest/text',
 V482='https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/skills-in-demand-visa-subclass-482/core-skills-stream',
 V186='https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/employer-nomination-scheme-186/direct-entry-stream',
 V494='https://immi.homeaffairs.gov.au/visas/getting-a-visa/visa-listing/skilled-employer-sponsored-regional-494/employer-sponsored-stream',
 ENG482='https://www.legislation.gov.au/F2025L01066/asmade/text',
 COMP='https://immi.homeaffairs.gov.au/help-support/meeting-our-requirements/english-language/competent-english',
 MAND482='https://www.legislation.gov.au/F2018L00294/latest/text',
 OSAPLIST='https://www.tradesrecognitionaustralia.gov.au/osap-nominated-occupations-countries-and-sars',
 OSAP='https://www.tradesrecognitionaustralia.gov.au/programs/offshore-skills-assessment-program-osap',
 MSA='https://www.tradesrecognitionaustralia.gov.au/node/27',
 MSAFAQ='https://www.tradesrecognitionaustralia.gov.au/node/46',
 TRALIC='https://www.tradesrecognitionaustralia.gov.au/licensing',
 WHITE='https://www.safeworkaustralia.gov.au/safety-topic/industry-and-business/construction/working-construction-site',
 AGED='https://www.health.gov.au/topics/aged-care-workforce/screening-requirements',
)
ENG_CSOL=("482 Core Skills (tests from 13 Sep 2025): minimum per component, no overall score - IELTS 5.0 each; PTE Academic L33 R36 W29 S24; TOEFL iBT L8 R8 W9 S14; OET L220 R240 W200 S270; LanguageCert Academic L41 R44 W45 S54; test within 3 years; exemptions apply. "
 "186 Direct Entry and 494 Employer Sponsored: Competent English - IELTS 6 each component; PTE Academic L47 R48 W51 S54; TOEFL iBT L16 R16 W19 S19; OET L290 R310 W290 S330 (tests from 7 Aug 2025).")
EXP_CSOL=("482 Core Skills: at least 1 year in the occupation or a related field, gained within the last 5 years (part-time/casual must equal 12 months full-time). "
 "186 Direct Entry: at least 3 years relevant work experience unless exempt. "
 "494 Employer Sponsored: at least 3 years full-time at the required skill level, generally within the last 5 years; casual work not counted.")
NOT_ON="Not applicable via 482 Core Skills / 186 Direct Entry / 494 Employer Sponsored, because the occupation is not on any of their lists. Access would depend on labour agreement terms (out of scope for this section)."
def src(*pairs): return '; '.join(f'{k}: {U.get(v,v)}' for k,v in pairs)
rows=[]
# Aged care
for occ,code,grp in [('Aged or Disabled Carer','423111','4/42/423/4231'),('Nursing Support Worker','423312','4/42/423/4233')]:
    lic=("No occupational licence identified for the worker. Aged care settings: every aged care worker needs a police certificate (under 3 years old, not recording certain offences) or an NDIS Worker Screening Clearance."
         + (" ANZSCO also notes registration or licensing may be required for this occupation." if code=='423312' else ""))
    rows.append([occ,code,'Skill Level 4 (some roles Skill Level 3)',
     'NOT on CSOL (482 instrument LIN 24/089 Compilation 3, 7 Nov 2025; 186 instrument LIN 24/093 Compilation 4, 28 Mar 2026). Not on 494 MLTSSL or Regional Occupation List (LIN 19/219, as at 14 Dec 2024).',
     'None specified: occupation is not on the CSOL, MLTSSL or ROL, so no assessing authority is listed in these instruments.',
     'ANZSCO indicative: AQF Certificate II or III, or at least 1 year of relevant experience.',
     NOT_ON, lic, NOT_ON,
     src(('anzsco_code/skill_level/qualification',ABS+grp),('csol_status (482)','CSOL482'),('csol_status (186)','CSOL186'),('csol_status (494)','L494'),('licensing','AGED'))])
# Hospitality
cav="Caveats 3 and 4 (meanings as defined in the 482 instrument): occupation does not apply if the position is in mass production in a factory setting (3) or in a limited service restaurant (4)."
rows.append(['Chef','351311','Skill Level 2',
 f'ON CSOL (482 item 386; 186 item 386). {cav} 494: on MLTSSL (item 210).',
 'TRA. 482: mandatory TRA SID assessment applies only to listed passports; Indonesia is not listed, so not mandatory (Home Affairs may still request one). 186 DE / 494: TRA assessment required; Indonesia is not on the OSAP country list, so the TRA Migration Skills Assessment (documentary, needs a relevant formal qualification) applies.',
 'ANZSCO indicative: AQF Associate Degree, Advanced Diploma or Diploma.',
 EXP_CSOL,'No licence or registration noted in ANZSCO for this occupation.',ENG_CSOL,
 src(('anzsco_code/skill_level/qualification',ABS+'3/35/351/3513'),('csol_status (482)','CSOL482'),('csol_status (186)','CSOL186'),('csol_status (494)','L494'),('skills_assessor (482)','MAND482'),('skills_assessor (186/494)','OSAPLIST'),('MSA','MSA'),('MSA qualification','MSAFAQ'),('experience (482)','V482'),('experience (186)','V186'),('experience (494)','V494'),('english (482)','ENG482'),('english (186/494)','COMP'))])
rows.append(['Cook','351411','Skill Level 3',
 f'ON CSOL (482 item 387; 186 item 387). {cav} 494: on Regional Occupation List (item 307), not MLTSSL.',
 'TRA. 482: mandatory TRA SID assessment applies only to listed passports; Indonesia is not listed, so not mandatory (Home Affairs may still request one). 186 DE / 494: TRA assessment required; Indonesia is not on the OSAP country list, so the TRA Migration Skills Assessment (documentary, needs a relevant formal qualification) applies.',
 'ANZSCO indicative: AQF Certificate III including at least 2 years on-the-job training, or AQF Certificate IV.',
 EXP_CSOL,'No licence or registration noted in ANZSCO for this occupation.',ENG_CSOL,
 src(('anzsco_code/skill_level/qualification',ABS+'3/35/351/3514'),('csol_status (482)','CSOL482'),('csol_status (186)','CSOL186'),('csol_status (494)','L494'),('skills_assessor (482)','MAND482'),('skills_assessor (186/494)','OSAPLIST'),('MSA','MSA'),('MSA qualification','MSAFAQ'),('experience (482)','V482'),('experience (186)','V186'),('experience (494)','V494'),('english (482)','ENG482'),('english (186/494)','COMP'))])
# Construction
QT='ANZSCO indicative: AQF Certificate III including at least 2 years on-the-job training, or AQF Certificate IV'
WC='White Card (general construction induction) needed to do construction work; recognised Australia-wide.'
def trade(occ,code,grp,csol,mand482,qual,lic,extra_src=()):
    if mand482:
        sa=('TRA. 482: on the mandatory TRA SID assessment list but only for listed passports; Indonesia is not listed, so not mandatory (Home Affairs may still request one). '
            '186 DE / 494: TRA assessment required; Indonesia is not on the OSAP country list, so the TRA Migration Skills Assessment (documentary, needs a relevant formal qualification) applies.')
    else:
        sa=('TRA. 482: not on the mandatory skills assessment list (Home Affairs may still request one). '
            '186 DE / 494: TRA assessment required; Indonesia is not on the OSAP country list, so the TRA Migration Skills Assessment (documentary, needs a relevant formal qualification) applies.')
    s=[('anzsco_code/skill_level/qualification',ABS+grp),('csol_status (482)','CSOL482'),('csol_status (186)','CSOL186'),('csol_status (494)','L494'),('skills_assessor (482)','MAND482'),('skills_assessor (186/494)','OSAPLIST'),('MSA','MSA'),('MSA qualification','MSAFAQ'),('experience (482)','V482'),('experience (186)','V186'),('experience (494)','V494'),('licensing (White Card)','WHITE'),('licensing (186 must hold state licence if mandatory)','V186')]+list(extra_src)+[('english (482)','ENG482'),('english (186/494)','COMP')]
    rows.append([occ,code,'Skill Level 3',csol,sa,qual,EXP_CSOL,lic,ENG_CSOL,src(*s)])
trade('Carpenter','331212','3/33/331/3312','ON CSOL (482 item 355; 186 item 355), no caveat. 494: on MLTSSL (item 190).',True,
      QT+'; at least 3 years relevant experience may substitute.',WC+' ANZSCO: registration or licensing may be required (state/territory-based).',[('qualification (experience substitute)',ABS+'3/33/331')])
trade('Bricklayer','331111','3/33/331/3311','ON CSOL (482 item 352; 186 item 352), no caveat. 494: on MLTSSL (item 187).',False,
      QT+'; at least 3 years relevant experience may substitute.',WC+' ANZSCO: registration or licensing may be required (state/territory-based).',[('qualification (experience substitute)',ABS+'3/33/331')])
trade('Wall and Floor Tiler','333411','3/33/333/3334','ON CSOL (482 item 363; 186 item 363), no caveat. 494: on MLTSSL (item 196).',False,
      QT+'.',WC+' ANZSCO: registration or licensing may be required (state/territory-based).')
trade('Painting Trades Worker (ANZSCO 2022 title: Painter)','332211','3/33/332/3322','ON CSOL as "Painter" (482 item 358; 186 item 358), no caveat. 494: on MLTSSL as "painting trades worker" (item 192).',False,
      QT+'.',WC+' ANZSCO: registration or licensing may be required (state/territory-based).')
# Plumber
rows.append(['Plumber (General)','334116 (CSOL, ANZSCO 2022); 334111 (494 list, older code)','Skill Level 3',
 'ON CSOL as Plumber (General) 334116 (482 item 368; 186 item 368), no caveat. 494: on MLTSSL as plumber (general) 334111 (item 197).',
 'TRA. 482: not on the mandatory skills assessment list (TRA advises getting Home Affairs advice for 482). 186 DE / 494: TRA Offshore Skills Assessment Program is compulsory for Plumber (General) for permanent migration, applicants from all countries; the Migration Skills Assessment excludes plumbers. OSAP cost up to AUD 5,320 (Pathway 1, no Australian qualification).',
 QT+'; at least 3 years relevant experience may substitute.',
 EXP_CSOL+' OSAP Pathway 1 (no Australian qualification) also needs: licensed trade with formal training 4 years, without formal training 6 years; at least 12 months full-time in the occupation within the 3 years before applying.',
 'Registration or licensing IS required (ANZSCO). State/territory plumbing licence needed; overseas-trained plumbers generally get a provisional licence first and complete Australian gap training. '+WC,
 ENG_CSOL+' OSAP itself has no English test, but technical assessments are conducted in English with no interpreters.',
 src(('anzsco_code/skill_level/qualification/licensing',ABS+'3/33/334/3341'),('csol_status (482)','CSOL482'),('csol_status (186)','CSOL186'),('csol_status (494)','L494'),('skills_assessor (482)','MAND482'),('skills_assessor (OSAP compulsory)','OSAP'),('skills_assessor (all countries)','OSAPLIST'),('MSA excludes plumber','MSA'),('OSAP experience/English','https://www.tradesrecognitionaustralia.gov.au/download/170/offshore-skills-assessment-program-guidelines/872/offshore-skills-assessment-applicant-guidelines/docx'),('experience (482)','V482'),('experience (186)','V186'),('experience (494)','V494'),('licensing','TRALIC'),('licensing (White Card)','WHITE'),('english (482)','ENG482'),('english (186/494)','COMP'))])
trade('Metal Fabricator','322311','3/32/322/3223','ON CSOL (482 item 332; 186 item 332), no caveat. 494: on MLTSSL (item 178).',True,
      QT+'; at least 3 years relevant experience may substitute.','No registration or licensing noted in ANZSCO. White Card needed if doing construction work on site.')
hdr=['occupation','anzsco_code','skill_level','csol_status','skills_assessor','qualification_requirement','experience_requirement','licensing_requirement','english_requirement','source_url']
with open(os.path.join(OUTDIR,'occupation_requirements.csv'),'w',newline='',encoding='utf-8') as f:
    w=csv.writer(f,quoting=csv.QUOTE_ALL); w.writerow(hdr); w.writerows(rows)
print(len(rows))
