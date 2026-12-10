import csv, re, glob, os  # rebuilds the workbook from every CSV in raw/
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
HERE=os.path.dirname(os.path.abspath(__file__))
RAW=os.path.join(HERE,"raw")
OUT=os.path.join(HERE,"Indonesia_labour_data_compiled.xlsx")
NUM=re.compile(r'^-?[\d.]+(,\d+)?$')
def parse(v):
    v=v.strip()
    if v in ('-',''): return None
    if NUM.match(v) and not re.match(r'^\d+-\d+$',v):
        x=float(v.replace('.','').replace(',','.'))
        return int(x) if x.is_integer() else x
    return v
F=Font(name="Arial",size=10); B=Font(name="Arial",size=10,bold=True); H=Font(name="Arial",size=12,bold=True)
HF=PatternFill("solid",fgColor="DDE4EE")
wb=Workbook(); idx=wb.active; idx.title="Index"
summ=wb.create_sheet("Summary")
meta=[]; sheets={}
for path in sorted(glob.glob(RAW+"/*.csv")):
    name=os.path.basename(path)[:-4]; code="_".join(name.split("_")[:2])
    lines=open(path,encoding="utf-8").read().splitlines()
    notes=[l[1:].strip() for l in lines if l.startswith("#")]
    rows=list(csv.reader([l for l in lines if not l.startswith("#")]))
    ws=wb.create_sheet(code); sheets[code]=(ws,rows)
    parts=notes[0].split(" | ")
    ws["A1"]=parts[0]; ws["A1"].font=H
    r=2
    for n in notes[1:]+[" | ".join(parts[1:])]:
        ws.cell(r,1,n).font=Font(name="Arial",size=9,italic=True); r+=1
    r+=1; hdr=r
    for i,row in enumerate(rows):
        for j,v in enumerate(row):
            c=ws.cell(r,j+1, v if i==0 else parse(v))
            c.font=B if i==0 else F
            if i==0: c.fill=HF; c.alignment=Alignment(wrap_text=True,vertical="top")
            elif isinstance(c.value,(int,float)):
                c.number_format='#,##0' if isinstance(c.value,int) else '#,##0.00'
        r+=1
    ws.freeze_panes=ws.cell(hdr+1,2)
    ws.column_dimensions["A"].width=48
    for j in range(2,len(rows[0])+1): ws.column_dimensions[get_column_letter(j)].width=16
    ws.row_dimensions[hdr].height=45
    meta.append((code,parts[0],parts[1] if len(parts)>1 else "",parts[2] if len(parts)>2 else "",parts[-1],hdr))
# Index
idx["A1"]="Indonesian labour-market datasets for the LLV Talent Hub (Workstream 2)"; idx["A1"].font=H
idx["A2"]="Pulled 2 Dec 2026 from BPS (Sakernas tables; BPS_19-26 via the BPS WebAPI), Kemnaker Satudata, and Kementerian PU open data. Numbers converted from Indonesian format (1.234,5 -> 1,234.5). Rates are in percent units (23.34 = 23.34%). Blank = '-' in source."; idx["A2"].font=Font(name="Arial",size=9,italic=True)
for j,h in enumerate(["Sheet","Table","Source","Last updated (source)","URL"],1):
    c=idx.cell(4,j,h); c.font=B; c.fill=HF
for i,(code,t,s,u,url,_) in enumerate(meta,5):
    idx.cell(i,1,code).hyperlink=f"#'{code}'!A1"
    idx.cell(i,1).font=Font(name="Arial",size=10,color="0000FF",underline="single")
    for j,v in enumerate([t,s,u,url],2): idx.cell(i,j,v).font=F
for col,w in zip("ABCDE",[12,90,40,22,70]): idx.column_dimensions[col].width=w
# Summary with formulas
M={m[0]:m[5] for m in meta}
def ref(code,label,colname):
    ws,rows=sheets[code]; h=M[code]
    ri=[r[0] for r in rows].index(label); cj=rows[0].index(colname)
    return f"{code}!${get_column_letter(cj+1)}${h+ri}"
s=summ; s["A1"]="Pool A headline figures (August 2025, BPS Sakernas)"; s["A1"].font=H
s["A2"]="All values are formulas linked to the data sheets. Derived/estimated rows are labelled."; s["A2"].font=Font(name="Arial",size=9,italic=True)
A="Agu 2025"
rows=[
("Unemployed aged 15-29", "="+"+".join(ref("BPS_02",g,"Jumlah Pengangguran Agu 2025") for g in ("15-19","20-24","25-29")),'#,##0',"BPS_02"),
("Unemployed, all ages", "="+ref("BPS_02","Total","Jumlah Pengangguran Agu 2025"),'#,##0',"BPS_02"),
("Under-30 share of all unemployed", "=B4/B5",'0.0%',"Derived"),
("Labour force aged 15-29", "="+"+".join(ref("BPS_07",g,"Jumlah AK Agu 2025") for g in ("15-19","20-24","25-29")),'#,##0',"BPS_07"),
("Unemployment rate aged 15-29", "=B4/B7",'0.0%',"Derived"),
("Population aged 15-29", "="+"+".join(ref("BPS_09",g,"Agu 2025") for g in ("15-19","20-24","25-29")),'#,##0',"BPS_09"),
("Aged 15-29 outside labour force and not in school (housekeeping + other)", "="+"+".join(ref("BPS_08",g,c) for g in ("15-19","20-24","25-29") for c in ("Mengurus Rumah Tangga Agu 2025","Lainnya Agu 2025")),'#,##0',"BPS_08"),
("NEET-style pool aged 15-29 (unemployed + inactive not in school)", "=B4+B10",'#,##0',"Derived (approximation; BPS NEET also excludes people in training)"),
("Unemployed with SMA (general senior high) - all ages", "="+ref("BPS_01","SLTA Umum/SMU",A),'#,##0',"BPS_01"),
("Unemployed with SMK (vocational senior high) - all ages", "="+ref("BPS_01","SLTA Kejuruan/SMK",A),'#,##0',"BPS_01"),
("High-school share of all unemployed", "=(B12+B13)/B5",'0.0%',"Derived"),
("ESTIMATE: unemployed high-school graduates aged 15-29", "=B4*B14",'#,##0',"Estimate = under-30 unemployed x all-age high-school share. Assumes young unemployed have the same education mix as all unemployed; likely understates (young cohorts are more educated). Exact figure needs Sakernas microdata."),
("Youth NEET rate 15-24 (BPS official, 2025)", "="+ref("BPS_06","INDONESIA","2025")+"/100",'0.0%',"BPS_06"),
]
for j,h in enumerate(["Measure","Value","Source / method"],1):
    c=s.cell(3,j,h); c.font=B; c.fill=HF
for i,(lab,f,fmt,src) in enumerate(rows,4):
    s.cell(i,1,lab).font=B if lab.startswith("ESTIMATE") else F
    c=s.cell(i,2,f); c.number_format=fmt; c.font=Font(name="Arial",size=10,color="008000")
    s.cell(i,3,src).font=F; s.cell(i,3).alignment=Alignment(wrap_text=True)
s.column_dimensions["A"].width=70; s.column_dimensions["B"].width=16; s.column_dimensions["C"].width=80
s["A20"]="Data quality notes"; s["A20"].font=B
notes=["BPS_11: BPS-published unemployed counts for Kalimantan Utara and Papua Selatan are ~10x too high (do not reconcile with labour force minus employed). Use the corrected column.",
"BPS province-by-sector employment table (Feb 2026) was not included: its provincial rows do not sum to their totals on the BPS site.",
"BPS 'type-3' tables (population 15+ by age / education / province and activity) won't load on bps.go.id but the WebAPI serves them as static tables 1904/1909/1907: now BPS_19-21 (2008-2024).",
"No public BPS table crosses age x education x activity, so the ESTIMATE row stays an estimate. BPS_22 (youth NEET rate by education) is the closest cross.",
"PU_01 counts workers registered/certified in the PU/LPJK system, not total construction employment.",
"KEMNAKER_01 figures are provisional (angka sementara) and count unique certified individuals per quarter."]
for i,n in enumerate(notes,21): s.cell(i,1,"- "+n).font=F
wb.save(OUT); print("saved", len(meta))
