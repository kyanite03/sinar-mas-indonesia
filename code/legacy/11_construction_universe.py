"""Australian construction occupation universe + Talent Hub ranking (Workstream 2, Kai).

Builds data/processed/construction_occupation_universe.csv (41 occupations) and
data/processed/construction_talent_hub_ranking.csv.
Shortage ratings: JSA 2026 Occupation Shortage List (Oct 2026). Earnings: Your Career (unit-group figures).
Visa lists: LIN 24/089 (482 CSOL), LIN 24/093 (186), LIN 19/219 (494). CSIT 2026-27 = $79,423.
Values transcribed on 25-26 Nov 2026. Standard library only.
"""
import csv, os
OUTDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'processed')
os.makedirs(OUTDIR, exist_ok=True)

ABS = 'https://www.abs.gov.au/statistics/classifications/anzsco-australian-and-new-zealand-standard-classification-occupations/2022/browse-classification/'
S = dict(
    OSL='https://www.jobsandskills.gov.au/sites/default/files/2026-10/2026_occupation_shortage_list_-_6_digit_anzsco_and_osca.xlsx',
    CSOL='https://www.legislation.gov.au/F2024L01620/latest/text',
    CSOL186='https://www.legislation.gov.au/F2024L01618/latest/text',
    L494='https://www.legislation.gov.au/F2019L01403/latest/text',
    CSIT='https://immi.homeaffairs.gov.au/visas/employing-and-sponsoring-someone/sponsoring-workers/nominating-a-position/salary-requirements',
    OSAP='https://www.tradesrecognitionaustralia.gov.au/osap-nominated-occupations-countries-and-sars',
    MSA='https://www.tradesrecognitionaustralia.gov.au/node/27',
    MSAFAQ='https://www.tradesrecognitionaustralia.gov.au/node/46',
    TRALIC='https://www.tradesrecognitionaustralia.gov.au/licensing',
    WHITE='https://www.safeworkaustralia.gov.au/safety-topic/industry-and-business/construction/working-construction-site',
    WHITEQLD='https://www.worksafe.qld.gov.au/safety-and-prevention/hazards/workplace-hazards/construction/general-construction-induction',
    HRW='https://www.safeworkaustralia.gov.au/safety-topic/managing-health-and-safety/licences',
    HRWCLASS='https://safeworkaustralia.gov.au/safety-topic/managing-health-and-safety/licences/high-risk-work-licence-classes',
    HRWNSW='https://www.safework.nsw.gov.au/licences-and-registrations/licences/high-risk-work-licences',
    HRWASSESS='https://www.safework.nsw.gov.au/licences-and-registrations/high-risk-work-licence-assessor-accreditation',
    HRWNT='https://worksafe.nt.gov.au/forms-and-resources/bulletins/high-risk-work-licence',
    TCNSW='https://www.safework.nsw.gov.au/licences-and-registrations/licences/traffic-controller-training',
    TCQLD='https://www.tmr.qld.gov.au/business-industry/Accreditations/Traffic-Controller-Accreditation-Scheme.aspx',
    PLANTLIC='https://www.worksafe.tas.gov.au/topics/licensing-permits-and-registration/high-risk-licensing/when-a-high-risk-work-licence-is-not-required',
)
YC_SLUG = {'331212': 'carpenter', '331211': 'carpenter-and-joiner', '331213': 'joiner', '394111': 'cabinetmaker', '331111': 'bricklayer',
           '331112': 'stonemason', '821211': 'concreter', '333411': 'wall-and-floor-tiler', '332211': 'painting-trades-worker', '333311': 'roof-tiler',
           '333211': 'fibrous-plasterer', '333212': 'solid-plasterer', '322311': 'metal-fabricator', '322313': 'welder-first-class',
           '821714': 'structural-steel-erector', '821713': 'steel-fixer', '334111': 'plumber-general', '341111': 'electrician-general',
           '821111': 'builders-labourer', '821511': 'paving-and-surfacing-labourer', '821112': 'drainage-sewerage-and-stormwater-labourer',
           '721214': 'excavator-operator', '721213': 'bulldozer-operator', '721216': 'loader-operator', '721215': 'grader-operator',
           '721212': 'backhoe-operator', '721915': 'road-roller-operator', '721211': 'earthmoving-plant-operator-general', '733111': 'truck-driver-general',
           '721999': 'mobile-plant-operators-nec', '899923': 'road-traffic-controller', '821911': 'crane-chaser', '712111': 'crane-hoist-or-lift-operator',
           '821711': 'construction-rigger', '821712': 'scaffolder'}
YC = lambda c: f'https://www.yourcareer.gov.au/occupations/{c}/{YC_SLUG[c]}'
CSIT_WK = 79423 / 52  # 1527.37


def sal(code_yc, wk, emp):
    if wk is None:
        return f'Not published on Your Career (earnings suppressed); employed approx. {emp}'
    flag = 'above' if wk >= CSIT_WK else 'BELOW'
    return (f'${wk:,}/week (approx. ${wk*52:,}/yr), Your Career unit-group figure; employed approx. {emp}. '
            f'{flag} the 2026-27 Core Skills Income Threshold ($79,423 = $1,527/wk)')


def osl(r, conf):
    m = {'S': 'Shortage (national)', 'NS': 'No shortage (national)', 'R': 'Regional shortage'}
    return f'2026 JSA OSL: {m[r]} - confidence: {conf}'


NOTRATED = '2026 JSA OSL: not rated (OSL covers ANZSCO skill levels 1-4; this is skill level 5)'

TRADE_MIG = ('ON CSOL (482 Core Skills item {item}; 186 Direct Entry){x}. Skills assessor: TRA. '
             'Indonesia is not on the TRA OSAP country list for this trade, so permanent visas (186/494) use the TRA Migration Skills Assessment, which requires a relevant formal qualification. '
             '482: TRA assessment not mandatory for Indonesian passport holders.')
NO_CSOL = ('NOT on CSOL and not on the 494 MLTSSL/ROL, so no standard 482 Core Skills / 186 Direct Entry / 494 route. '
           'Only via a labour agreement or DAMA (not assessed here). No listed skills assessor.')

T_WC = 'White Card (general construction induction) required for construction work; recognised Australia-wide; Qld requires face-to-face training with an Australian RTO.'
T_HRW = ('High risk work licence required (must be 18+). Assessment must be by a state-accredited assessor via an Australian RTO (e.g. NSW assessments only by SafeWork NSW accredited assessors in NSW; NT requires residence). ')

rows = []  # occupation, anzsco, group, shortage, salary, minreq, licences, migration, feasibility, sources


def add(occ, code, grp, shortage, salary, minreq, lic, mig, feas, src):
    rows.append([occ, code, grp, shortage, salary, minreq, lic, mig, feas, '; '.join(src)])


Q3 = 'ANZSCO skill level 3: AQF Certificate III incl. at least 2 years on-the-job training, or Certificate IV'
Q4 = 'ANZSCO skill level 4: AQF Certificate II or III, or at least 1 year relevant experience'
Q5 = 'ANZSCO skill level 5: AQF Certificate I or compulsory secondary education; short on-the-job training may suffice'
STD = lambda grp, code: [f'anzsco: {ABS+grp}', f'shortage: {S["OSL"]}', f'salary: {YC(code)}', f'csit: {S["CSIT"]}']
TRADESRC = [f'csol: {S["CSOL"]}', f'csol186: {S["CSOL186"]}', f'494: {S["L494"]}', f'osap_countries: {S["OSAP"]}', f'msa: {S["MSA"]}', f'msa_qualification: {S["MSAFAQ"]}', f'white_card: {S["WHITE"]}', f'white_card_qld: {S["WHITEQLD"]}']
HRWSRC = [f'hrw: {S["HRW"]}', f'hrw_classes: {S["HRWCLASS"]}', f'hrw_nsw: {S["HRWNSW"]}', f'hrw_assessor: {S["HRWASSESS"]}', f'hrw_nt: {S["HRWNT"]}']
NOCSOLSRC = [f'csol: {S["CSOL"]}', f'494: {S["L494"]}', f'white_card: {S["WHITE"]}']

FE_TRADE_H = ('HIGH (assessment): non-licensed trade, Cert III content is workshop/yard-replicable; Australian RTO-delivered qualification in Indonesia would satisfy the TRA MSA formal-qualification requirement; on-site experience (1 yr for 482, 3 yrs for 186/494) still needed. '
              'White Card done on arrival. Offshore delivery depends on an Australian RTO partner with the qualification on scope.')

# ---------------- Trades
add('Carpenter', '331212', 'Trades', osl('S', 'Clear'), sal('331212', 1787, '104,900'), Q3,
    T_WC + ' ANZSCO: registration or licensing may be required (state-based).', TRADE_MIG.format(item=355, x='; 494 MLTSSL'), FE_TRADE_H,
    STD('3/33/331/3312', '331212') + TRADESRC)
add('Carpenter and Joiner', '331211', 'Trades', osl('S', 'Clear'), sal('331211', 1787, '142,200'), Q3,
    T_WC + ' ANZSCO: registration or licensing may be required (state-based).', TRADE_MIG.format(item=354, x='; 494 MLTSSL'), FE_TRADE_H,
    STD('3/33/331/3312', '331211') + TRADESRC)
add('Joiner', '331213', 'Trades', osl('S', 'Clear'), sal('331213', 1787, '4,300'), Q3,
    'Mostly workshop-based. ' + T_WC + ' (if working on site). ANZSCO: registration or licensing may be required.', TRADE_MIG.format(item=356, x='; 494 MLTSSL'),
    'HIGH (assessment): workshop trade, most replicable offshore. Small occupation (4,300 employed), so pair with Carpenter and Joiner.',
    STD('3/33/331/3312', '331213') + TRADESRC)
add('Cabinet Maker', '394112 (Your Career uses 2013 code 394111)', 'Trades', osl('S', 'On-balance'), sal('394111', 1216, '33,100'), Q3,
    'Workshop/manufacturing; no occupational licence noted.', TRADE_MIG.format(item=403, x='; 494 MLTSSL (as 394111 Cabinetmaker)'),
    'MEDIUM (assessment): highly trainable offshore, but median earnings well below CSIT, so employers must pay above market median to sponsor; mostly manufacturing, not construction sites.',
    STD('3/39/394/3941', '394111') + TRADESRC)
add('Bricklayer', '331111', 'Trades', osl('S', 'Clear'), sal('331111', 1597, '16,700'), Q3 + '; 3 yrs experience may substitute',
    T_WC + ' ANZSCO: registration or licensing may be required.', TRADE_MIG.format(item=352, x='; 494 MLTSSL'), FE_TRADE_H,
    STD('3/33/331/3311', '331111') + TRADESRC)
add('Stonemason', '331112', 'Trades', osl('S', 'Clear'), sal('331112', 1597, '4,800'), Q3,
    T_WC, TRADE_MIG.format(item=353, x='; 494 MLTSSL'),
    'MEDIUM (assessment): trainable offshore but small, niche occupation (4,800 employed).',
    STD('3/33/331/3311', '331112') + TRADESRC)
add('Concrete Finisher (ANZSCO: Concreter)', '821211', 'Trades', NOTRATED, sal('821211', 1855, '37,200'), Q5,
    T_WC, NO_CSOL,
    'MEDIUM-LOW (assessment): easy to train offshore and well paid, but no standard visa pathway.',
    STD('8/82/821/8212', '821211') + NOCSOLSRC)
add('Wall and Floor Tiler', '333411', 'Trades', osl('S', 'Clear'), sal('333411', None, '21,700'), Q3,
    T_WC + ' ANZSCO: registration or licensing may be required.', TRADE_MIG.format(item=363, x='; 494 MLTSSL'), FE_TRADE_H + ' Earnings data suppressed, so check salary against CSIT.',
    STD('3/33/333/3334', '333411') + TRADESRC)
add('Painter (Painting Trades Worker)', '332211', 'Trades', osl('S', 'Clear'), sal('332211', 1400, '51,000'), Q3,
    T_WC + ' ANZSCO: registration or licensing may be required.', TRADE_MIG.format(item=358, x='; 494 MLTSSL'),
    'MEDIUM (assessment): very trainable offshore and large occupation, but median earnings below CSIT, so sponsorship requires above-median pay.',
    STD('3/33/332/3322', '332211') + TRADESRC)
add('Roof Tiler', '333311', 'Trades', osl('S', 'On-balance'), sal('333311', None, '9,400'), Q3,
    T_WC + ' Work at heights.', TRADE_MIG.format(item=362, x='; 494 Regional Occupation List'),
    'MEDIUM (assessment): trainable, but smaller occupation and shortage rating only on-balance.',
    STD('3/33/333/3333', '333311') + TRADESRC)
add('Plasterer (Wall and Ceiling)', '333211', 'Trades', osl('S', 'Clear'), sal('333211', None, '18,200'), Q3,
    T_WC, TRADE_MIG.format(item=360, x='; 494 MLTSSL (as Fibrous plasterer)'), FE_TRADE_H + ' Earnings data suppressed.',
    STD('3/33/333/3332', '333211') + TRADESRC)
add('Renderer (Solid Plaster)', '333212', 'Trades', osl('S', 'Clear'), sal('333212', None, '4,600'), Q3,
    T_WC, TRADE_MIG.format(item=361, x='; 494 MLTSSL (as Solid plasterer)'),
    'MEDIUM (assessment): trainable but small occupation.', STD('3/33/333/3332', '333212') + TRADESRC)
add('Metal Fabricator', '322311', 'Trades', osl('S', 'Clear'), sal('322311', 1755, '42,600'), Q3 + '; 3 yrs experience may substitute',
    'No registration or licensing noted in ANZSCO. White Card if working on construction sites.', TRADE_MIG.format(item=332, x='; 494 MLTSSL'),
    'HIGH (assessment): workshop trade; welding/fabrication training is standardised and replicable offshore; serves construction, mining and manufacturing.',
    STD('3/32/322/3223', '322311') + TRADESRC)
add('Welder (First Class)', '322313', 'Trades', osl('S', 'Clear'), sal('322313', 1755, '19,900'), Q3,
    'No occupational licence noted; employers often require welding certification to Australian standards. White Card if on site.', TRADE_MIG.format(item=334, x='; 494 MLTSSL'),
    'HIGH (assessment): same as Metal Fabricator.', STD('3/32/322/3223', '322313') + TRADESRC)
add('Structural Steel Trades Worker (ANZSCO: Structural Steel Erector)', '821714', 'Trades', osl('NS', 'On-balance'), sal('821714', 3120, '380'), Q4,
    T_WC + ' Often needs rigging/dogging HRW licences on site.', NO_CSOL,
    'LOW (assessment): no shortage, no standard visa pathway, HRW licences must be obtained in Australia. Metal Fabricator/Welder are the migratable equivalents.',
    STD('8/82/821/8217', '821714') + NOCSOLSRC)
add('Steel Fixer', '821713', 'Trades', osl('S', 'Clear'), sal('821713', 3120, '4,000'), Q4,
    T_WC, NO_CSOL,
    'MEDIUM-LOW (assessment): in shortage and trainable offshore, but no standard visa pathway.',
    STD('8/82/821/8217', '821713') + NOCSOLSRC)
add('Plumber (General)', '334116 (Your Career/494 use 334111)', 'Trades', osl('S', 'Clear'), sal('334111', 2000, '53,400'), Q3,
    'Registration or licensing IS required (state plumbing licence). Overseas-trained plumbers generally get a provisional licence then complete Australian gap training. ' + T_WC,
    'ON CSOL (482 item 368; 186). Skills assessor: TRA. TRA OSAP is COMPULSORY for permanent migration for applicants from all countries (MSA excludes plumbers); OSAP Pathway 1 up to AUD 5,320.',
    'MEDIUM (assessment): strong shortage and pay, but licensing, OSAP practical assessment and state gap training add cost and time. Offshore training must align to an Australian Cert III to use the cheaper OSAP Pathway 2.',
    STD('3/33/334/3341', '334111') + [f'csol: {S["CSOL"]}', f'osap: {S["OSAP"]}', f'msa_exclusion: {S["MSA"]}', f'licensing: {S["TRALIC"]}', f'white_card: {S["WHITE"]}'])
add('Electrician (General)', '341111', 'Trades', osl('S', 'Clear'), sal('341111', 2204, '128,300'), Q3,
    'State electrical licence required; overseas-trained electricians generally need provisional licence plus gap training. ' + T_WC,
    'ON CSOL (482 item 370; 186; 494 MLTSSL). Skills assessor: TRA. TRA OSAP COMPULSORY for permanent migration for all countries (MSA excludes electricians).',
    'MEDIUM (assessment): largest, best-paid trade in shortage, but most heavily licensed; same OSAP/gap-training constraints as plumbing.',
    STD('3/34/341/3411', '341111') + [f'csol: {S["CSOL"]}', f'osap: {S["OSAP"]}', f'msa_exclusion: {S["MSA"]}', f'licensing: {S["TRALIC"]}', f'white_card: {S["WHITE"]}'])
add('Drainer (licensed plumbing trade)', '334113', 'Trades', osl('S', 'Clear'), 'Not retrieved separately (plumbing unit group)', Q3,
    'Plumbing/drainage licence required (state). ' + T_WC, TRADE_MIG.format(item=365, x=''),
    'MEDIUM (assessment): shortage + CSOL, but licensed and small.', [f'anzsco: {ABS}3/33/334/3341', f'shortage: {S["OSL"]}'] + TRADESRC + [f'licensing: {S["TRALIC"]}'])

# ---------------- Civil
add('Civil Construction Worker (ANZSCO: Builder\'s Labourer, alt. title Construction Worker / Earthmoving Labourer 821113)', '821111 / 821113', 'Civil Construction', NOTRATED,
    sal('821111', 1634, '42,300 (+2,000 earthmoving labourers)'), Q5, T_WC, NO_CSOL,
    'LOW: easy to train offshore but no visa pathway and no shortage rating.', STD('8/82/821/8211', '821111') + NOCSOLSRC)
add('Road Construction Worker (ANZSCO: Paving and Surfacing Labourer)', '821511', 'Civil Construction', NOTRATED, sal('821511', 1456, '7,900'), Q5, T_WC, NO_CSOL,
    'LOW: no visa pathway; below CSIT.', STD('8/82/821/8215', '821511') + NOCSOLSRC)
add('Pipe Layer (no separate ANZSCO title; nearest: Drainage, Sewerage and Stormwater Labourer)', '821112', 'Civil Construction', NOTRATED, sal('821112', 1634, '3,300'), Q5, T_WC, NO_CSOL,
    'LOW: no visa pathway. Licensed pipe work belongs to Drainer/Plumber.', STD('8/82/821/8211', '821112') + NOCSOLSRC)
add('Drainage Worker (ANZSCO: Drainage, Sewerage and Stormwater Labourer)', '821112', 'Civil Construction', NOTRATED, sal('821112', 1634, '3,300'), Q5, T_WC, NO_CSOL,
    'LOW: no visa pathway. See Drainer (334113) for the migratable licensed trade.', STD('8/82/821/8211', '821112') + NOCSOLSRC)
add('Asphalt Worker (ANZSCO: Paving and Surfacing Labourer; machine operators = Paving Plant Operator 721913)', '821511 / 721913', 'Civil Construction',
    NOTRATED + '; Paving Plant Operator 721913: No shortage (On-balance)', sal('821511', 1456, '7,900 (+250 paving plant operators at $1,627/wk)'), Q5,
    T_WC + ' Paving Plant Operator: ANZSCO says registration or licensing required.', NO_CSOL,
    'LOW: no visa pathway, no shortage.', STD('8/82/821/8215', '821511') + [f'anzsco_paving_plant: {ABS}7/72/721/7219'] + NOCSOLSRC)

# ---------------- Plant operators
PLANT_LIC = ('No HRW licence class for earthmoving plant (unless used as a crane or fitted with a boom EWP of 11m or more). ANZSCO: registration or licensing is required; '
             'in practice, a statement of attainment in the relevant civil plant unit plus employer verification of competency. ' + T_WC)
PLANT_FE = ('MEDIUM (assessment): skills highly trainable offshore (equipment + simulators), well paid, in shortage; but NOT on CSOL, so migration depends on labour agreements/DAMAs.')
for occ, code, r, conf, emp in [('Excavator Operator', '721214', 'S', 'On-balance', '10,600'), ('Dozer Operator (ANZSCO: Bulldozer Operator)', '721213', 'S', 'Clear', '1,500'),
                                ('Loader Operator', '721216', 'S', 'On-balance', '5,100'), ('Grader Operator', '721215', 'S', 'Clear', '2,100')]:
    add(occ, code, 'Plant Operators', osl(r, conf), sal(code, 1944, emp), Q4, PLANT_LIC, NO_CSOL, PLANT_FE,
        STD('7/72/721/7212', code) + [f'plant_licence: {S["PLANTLIC"]}'] + NOCSOLSRC)
add('Backhoe Operator', '721212', 'Plant Operators', osl('NS', 'On-balance'), sal('721212', 1944, '430'), Q4, PLANT_LIC, NO_CSOL,
    'LOW: no shortage, tiny occupation, no visa pathway.', STD('7/72/721/7212', '721212') + [f'plant_licence: {S["PLANTLIC"]}'] + NOCSOLSRC)
add('Roller Operator (ANZSCO: Road Roller Operator)', '721915', 'Plant Operators', osl('NS', 'On-balance'), sal('721915', 1627, '640'), Q4,
    'ANZSCO: registration or licensing required. ' + T_WC, NO_CSOL, 'LOW: no shortage, small, no visa pathway.',
    STD('7/72/721/7219', '721915') + NOCSOLSRC)
add('Dump Truck Operator (no separate ANZSCO title; nearest: Earthmoving Plant Operator (General); on-road tippers = Truck Driver (General) 733111)', '721211 / 733111', 'Plant Operators',
    osl('S', 'On-balance') + ' (721211); Truck Driver (General) 733111: Shortage (Clear)', sal('721211', 1944, '3,700 (Truck Driver (General): $1,780/wk, 148,400 employed)'), Q4,
    PLANT_LIC + ' On-road trucks need a state heavy vehicle licence.', NO_CSOL,
    'MEDIUM-LOW (assessment): trainable, but no visa pathway; on-road driving requires Australian heavy vehicle licensing.',
    STD('7/72/721/7212', '721211') + [f'salary_truck: {YC("733111")}'] + NOCSOLSRC)
add('Telehandler Operator (no ANZSCO title; nearest: Mobile Plant Operators nec)', '721999', 'Plant Operators', osl('NS', 'On-balance'), sal('721999', 1627, '1,400'), Q4,
    'Boom-type EWP HRW licence (WP) needed when fitted with a personnel box with controls and boom length 11m or more. ' + T_HRW + T_WC, NO_CSOL,
    'LOW: an equipment ticket rather than an occupation; no visa pathway.', STD('7/72/721/7219', '721999') + HRWSRC + NOCSOLSRC)

# ---------------- Site support
TC_LIC = ('State traffic control card/accreditation required, e.g. NSW: SafeWork NSW Traffic Control Work Training card, training and assessment only by a SafeWork NSW approved provider; Qld: TMR accreditation via approved course, renewed every 3 years. ')
add('Traffic Controller (ANZSCO: Road Traffic Controller)', '899923', 'Site Support', NOTRATED, sal('899923', 1480, '16,100'), Q5, TC_LIC + T_WC, NO_CSOL,
    'LOW: state-specific cards must be obtained in Australia; low pay; no visa pathway.', STD('8/89/899/8999', '899923') + [f'tc_nsw: {S["TCNSW"]}', f'tc_qld: {S["TCQLD"]}'] + NOCSOLSRC)
add('Traffic Management Worker (implement traffic control plans; mapped to Road Traffic Controller)', '899923', 'Site Support', NOTRATED, sal('899923', 1480, '16,100'), Q5,
    TC_LIC + 'NSW separates Traffic Controller, Implement Traffic Control Plans and Prepare Work Zone TMP roles.', NO_CSOL,
    'LOW: same as Traffic Controller.', STD('8/89/899/8999', '899923') + [f'tc_nsw: {S["TCNSW"]}', f'tc_qld: {S["TCQLD"]}'] + NOCSOLSRC)
add('Construction Labourer (ANZSCO: Builder\'s Labourer)', '821111', 'Site Support', NOTRATED, sal('821111', 1634, '42,300'), Q5, T_WC, NO_CSOL,
    'LOW: no shortage rating, no visa pathway; lowest value-add from training.', STD('8/82/821/8211', '821111') + NOCSOLSRC)
add('Spotter (no ANZSCO title; usually performed by labourers)', 'n/a (nearest 821111)', 'Site Support', NOTRATED, sal('821111', 1634, 'n/a'), Q5, T_WC, NO_CSOL,
    'LOW: a site task rather than an occupation.', STD('8/82/821/8211', '821111') + NOCSOLSRC)
add('Dogman (ANZSCO: Crane Chaser, specialisation Dogman/woman)', '821911', 'Site Support', osl('NS', 'On-balance'), sal('821911', 1720, '830'), Q4,
    'Dogging HRW licence (DG). ' + T_HRW + T_WC, NO_CSOL, 'LOW: HRW licence must be assessed in Australia; no shortage; no visa pathway.',
    STD('8/82/821/8219', '821911') + HRWSRC + NOCSOLSRC)

# ---------------- High-risk work
add('Crane Operator (ANZSCO: Crane, Hoist or Lift Operator)', '712111', 'High-Risk Work', osl('NS', 'Clear'), sal('712111', 3031, '16,900'), Q4,
    'Crane HRW licence class matching the crane (e.g. CN, C2, C6, C1, C0, CT). ' + T_HRW + T_WC, NO_CSOL,
    'LOW: high pay but no shortage, no visa pathway, and licences must be assessed in Australia.', STD('7/71/712/7121', '712111') + HRWSRC + NOCSOLSRC)
add('Rigger (ANZSCO: Construction Rigger)', '821711', 'High-Risk Work', osl('NS', 'Clear'), sal('821711', 3120, '7,400'), Q4,
    'Dogging (DG) then Basic/Intermediate/Advanced Rigging (RB/RI/RA) HRW licences. ' + T_HRW + T_WC, NO_CSOL,
    'LOW: no shortage, no visa pathway, Australian HRW assessment.', STD('8/82/821/8217', '821711') + HRWSRC + NOCSOLSRC)
add('Scaffolder', '821712', 'High-Risk Work', osl('S', 'Clear'), sal('821712', 3120, '8,300'), Q4,
    'Scaffolding HRW licence (SB/SI/SA). ' + T_HRW + T_WC, NO_CSOL,
    'MEDIUM-LOW (assessment): in shortage and very well paid; theory can be taught offshore, but HRW assessment must be done in Australia and there is no standard visa pathway.',
    STD('8/82/821/8217', '821712') + HRWSRC + NOCSOLSRC)
add('EWP Operator (no ANZSCO title; nearest: Mobile Plant Operators nec)', 'n/a (nearest 721999)', 'High-Risk Work', osl('NS', 'On-balance') + ' (721999)', sal('721999', 1627, 'n/a'), Q4,
    'Boom-type EWP HRW licence (WP) required where boom length is 11m or more. ' + T_HRW + T_WC, NO_CSOL,
    'LOW: a ticket rather than an occupation; no visa pathway.', STD('7/72/721/7219', '721999') + HRWSRC + NOCSOLSRC)

hdr = ['occupation', 'anzsco', 'occupation_group', 'shortage_status', 'salary', 'minimum_requirements', 'licences', 'migration_pathway', 'academy_feasibility', 'source']
with open(os.path.join(OUTDIR,'construction_occupation_universe.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow(hdr)
    w.writerows(rows)

# ---------------- Ranking
rank = [
    ('high_potential_talent_hub', 'Carpenter / Carpenter and Joiner (331212 / 331211)', 'All gates pass: on CSOL; JSA shortage (Clear); largest trade pool (247,100 combined); pays above CSIT ($1,787/wk); no licence to work as an employee; Indonesia uses TRA MSA (needs formal qualification, which the academy provides). Anchor program.'),
    ('high_potential_talent_hub', 'Bricklayer (331111)', 'On CSOL; shortage (Clear); above CSIT ($1,597/wk); unlicensed; housing-construction priority; standard Cert III content replicable offshore.'),
    ('high_potential_talent_hub', 'Wall and Floor Tiler (333411)', 'On CSOL; shortage (Clear); 21,700 employed; unlicensed; workshop-trainable. Caveat: earnings not published, so confirm market pay vs CSIT.'),
    ('high_potential_talent_hub', 'Plasterer (Wall and Ceiling) (333211)', 'On CSOL; shortage (Clear); 18,200 employed; unlicensed; finishing trade needed in housing pipeline. Caveat: earnings not published.'),
    ('high_potential_talent_hub', 'Metal Fabricator (322311)', 'On CSOL; shortage (Clear); 42,600 employed; above CSIT ($1,755/wk); no licence; workshop training most standardisable; demand also from mining/manufacturing, which diversifies employer base.'),
    ('high_potential_talent_hub', 'Welder (First Class) (322313)', 'As Metal Fabricator; can share facilities and curriculum.'),
    ('high_potential_talent_hub', 'Joiner (331213)', 'On CSOL, shortage (Clear), above CSIT, workshop-based. Small on its own (4,300), so bundle with carpentry.'),
    ('medium_potential_talent_hub', 'Electrician (General) (341111)', 'Biggest, best-paid shortage trade ($2,204/wk; 128,300 employed) on CSOL, but OSAP is compulsory for all countries, plus state licensing and gap training in Australia. High value, longer and costlier pipeline: phase 2.'),
    ('medium_potential_talent_hub', 'Plumber (General) (334116)', 'Shortage, CSOL, $2,000/wk; same licensing/OSAP constraints as Electrician. Phase 2.'),
    ('medium_potential_talent_hub', 'Painter (332211)', 'On CSOL, shortage, large (51,000), very trainable, but median $1,400/wk is BELOW the $1,527/wk CSIT, so employers must pay above market median to sponsor.'),
    ('medium_potential_talent_hub', 'Cabinet Maker (394112)', 'On CSOL and trainable, but median $1,216/wk is well below CSIT; more manufacturing than site work.'),
    ('medium_potential_talent_hub', 'Stonemason (331112) / Renderer (333212) / Roof Tiler (333311) / Drainer (334113)', 'On CSOL and in shortage, but small occupations (under 10,000 each) or licensed (Drainer) or only on-balance shortage (Roof Tiler). Add as electives, not core streams.'),
    ('medium_potential_talent_hub', 'Excavator / Dozer / Loader / Grader Operators (7212xx)', 'In shortage, $1,944/wk, very trainable offshore, but NOT on CSOL, so viable only if employers hold labour agreements or are in DAMA regions. Conditional on Part 1 (pathways) findings.'),
    ('medium_potential_talent_hub', 'Scaffolder (821712) / Steel Fixer (821713)', 'In shortage and well paid ($3,120/wk unit-group figure), but not on CSOL and (Scaffolder) HRW licence must be assessed in Australia. Conditional on labour agreements/DAMAs.'),
    ('low_potential_talent_hub', 'Concreter, Builder\'s/Civil/Construction Labourer, Paving & Surfacing (road/asphalt), Drainage labourer/Pipe layer, Spotter', 'Skill level 5: not rated by OSL, not on CSOL/494 lists, minimal training value-add; only route is labour agreements/DAMAs.'),
    ('low_potential_talent_hub', 'Traffic Controller / Traffic Management Worker', 'Low pay ($1,480/wk), no visa pathway, and state cards must be issued through state-approved providers in Australia.'),
    ('low_potential_talent_hub', 'Crane Operator, Rigger, Dogman, EWP Operator, Telehandler Operator, Structural Steel Erector', 'High-risk-work licences must be assessed by state-accredited assessors in Australia; mostly no shortage; none on CSOL. Better as add-on tickets for trades workers after arrival.'),
    ('low_potential_talent_hub', 'Backhoe Operator, Road Roller Operator, Dump Truck Operator', 'No shortage (backhoe, roller) or no distinct occupation (dump truck); no visa pathway.'),
]
with open(os.path.join(OUTDIR,'construction_talent_hub_ranking.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, quoting=csv.QUOTE_ALL)
    w.writerow(['tier', 'occupation', 'justification'])
    w.writerows(rank)
print(len(rows), len(rank))
