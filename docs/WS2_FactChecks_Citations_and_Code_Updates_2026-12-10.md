# WS2 Operational Fact-Checks, Citation Cleanups & Code Notes (10 Dec 2026)

_Covers Task C (Operational & Cost Fact-Checks + Blocked Downloads status) and Task D (Minor Citation Cleanups + Care Flowchart Update). Ready to merge into `report/Final_Report_DRAFT.md`, `Final_Report_Draft_WS2_combined.md`, and `code/report/pathways.py`._

---

## 1. Operational & Cost Fact-Checks (Task C)

### 1.1 Fuji Academy BSD City (§2.1.5 / §1.1.5)
- **Corporate entity & official licences (verified via `japancsi.com` & Kemnaker/BP2MI):**
  - Legal entity: **PT. Japan Care Support Indonesia** (also written **PT. Japan Caresupport Indonesia**), affiliated with **Careoth Holdings** (Fukuyama City, Hiroshima, Japan; CEO/representative Katsuki Fujii).
  - Official licences: Registered **LPK** (*LPK Fuji Academy Bali* + *FUJIACADEMY BSD*, Kavling Digital Hub, Jl. Damai Foresta, Sampora Cisauk, Tangerang 15345; 2 classrooms, ~110 annual dormitory capacity), licensed **P3MI** (licence no. **`0295010150134`**, active in SISKOP2MI/Kemnaker), and official Japan Sending Organisation (**`IDN000275`**).
- **(a) Program duration (6 months vs ~1 year):**
  - **Published training length:** **6 months** of intensive residential training covering Japanese language (to JLPT N4 / JFT-Basic), Japanese workplace/dormitory discipline, and caregiving practice (including a **480-hour practical caregiving module** for non-nursing graduates per `japancsi.com`).
  - **Reconciliation with "~1 year" site notes:** The 6-month figure is the **formal in-school curriculum**. Total time from enrolment to departure to Japan (~9–12 months) includes employer interviews, Certificate of Eligibility (CoE) processing, and visa issuance, plus some trainees from partner nursing vocational schools (e.g., SMK Kesehatan) attend part-time before graduation.
  - **Recommended report wording (both public & client versions):** *"Six months of intensive training (including a 480-hour practical care module for non-nursing intakes); end-to-end enrolment-to-departure timelines are longer due to employer matching and visa processing."*
- **(b) Indonesian corporate registry (AHU) ownership verification:**
  - PT. Japan Care Support Indonesia is publicly described in Indonesian press and company materials as a Japanese-affiliated PMA (*Penanaman Modal Asing*) part of Careoth Holdings, and its P3MI licence (`0295010150134`) is verifiable via Kemnaker/BP2MI.
  - **AHU limitation:** Under Kemenkumham's AHU Online system (`ahu.go.id`), full shareholder composition (*susunan pemegang saham*) and paid-up capital (*modal disetor*) are **not publicly viewable for free** — they require a paid official **Profil Perusahaan** extract via AHU Online / an Indonesian notary. Therefore, the report should keep the caveat: *"Affiliated with Japan's Careoth Holdings (exact shareholding split requires a paid AHU Profil Perusahaan extract)."*

### 1.2 MEM31925 Pricing (`[317]`)
- **Finding:** **Charles Darwin University (CDU)** has published **2026 fees specifically for `MEM31925 Certificate III in Engineering – Fabrication Trade`**!
  - **CDU 2026 Full Fee:** **A$15,859.80 – A$16,821.80** (NT Government Supported: A$3,811.50 – A$4,042.50; 3 years, block attendance & workplace assessment at Casuarina / Alice Springs; **domestic apprenticeship only**, not open to international students).
- **Other RTOs checked (CQU, TAFE Queensland, South Metropolitan TAFE):**
  - **CQUniversity:** Lists `MEM31925` as a domestic apprenticeship (Rockhampton, Mackay, Gladstone, Emerald; subsidised / Free Apprenticeships Under 25s or co-contribution ~A$1.60/nominal hour), but has not published an international full-fee schedule for MEM31925 (previously used superseded MEM31922 full fee A$21,635).
  - **TAFE Queensland:** Offers `MEM31925` (Boilermaking/Welding, Sheetmetal, Surface Finishing) under QLD apprenticeship / Free Apprenticeships Under 25s (Jul 2025–Jun 2027); no standalone international fee published.
  - **South Metropolitan TAFE (WA):** Offers `MEM31925` Boilermaking/Welding (State ID: AE93) under WA Jobs & Skills Half-Price domestic apprenticeship caps; no standalone international fee published.
  - *(Note: Private CRICOS providers publish international onshore MEM31925 packages from ~A$15,000–A$26,000+, though offshore delivery under a Tier-1 TAFE/university RTO would be priced via a bespoke commercial contract.)*
- **Recommended update to `[317]` and cost table:** Replace the superseded MEM31922 benchmark with **CDU's 2026 `MEM31925` full fee (A$15,860–A$16,822, domestic apprenticeship)**, noting CQU, TAFE QLD, and South Metro TAFE also deliver MEM31925 domestically under apprenticeship subsidies only.

### 1.3 Aged Care Union MoU Guidance (Risk R8)
Primary citations & verified operational terms to add to Risk R8 and Appendix B / D:
1. **Department of Home Affairs — Aged Care Industry Labour Agreement (ACILA):**
   - Primary URL: `https://immi.homeaffairs.gov.au/visas/working-in-australia/skill-occupation-list/labour-agreements` (and Aged Care Industry Labour Agreement section on `immi.homeaffairs.gov.au`; note the older `/types-of-labour-agreements/aged-care-industry-labour-agreement` slug currently returns 404).
   - **Terms:** Introduced 5 May 2023. Providers **must sign an MoU** with the relevant union(s) **before** lodging an ACILA request with Home Affairs. Entering the MoU satisfies Labour Market Testing (LMT). Applies strictly to three direct care occupations: *Aged or Disabled Carer* (423111), *Nursing Support Worker* (423312), and *Personal Care Assistant* (423313) (excludes RNs/ENs). Fixed non-negotiable template; requires market salary rate / EA compliance and includes union workplace induction provisions.
2. **Relevant Tripartite Unions & Contacts / Timelines:**
   - **ANMF** (Australian Nursing and Midwifery Federation) — `industrial@anmf.org.au` (published inquiry/processing response target: **within 10 business days**; `anmf.org.au`).
   - **HSU** (Health Services Union / HWU in VIC) — `hsu@hsu.net.au` (`hsu.net.au`).
   - **UWU** (United Workers Union) — `agedcarelabouragreements@unitedworkers.org.au` (`unitedworkers.org.au`).
- **Implication for Risk R8:** Reword R8 as proposed in `Risk_Rating_Method_and_Recheck.md`: *"New care partners need a union MoU (with ANMF, HSU/HWU, or UWU) before they can sponsor under ACILA"* — mitigated cleanly by prioritizing the **11+ shortlisted/long-listed providers that already hold active ACILAs** on the 30 Sep 2026 register.

### 1.4 Care Flowchart Note Update (`code/report/pathways.py` — Task D.2)
- **Verified rule (Department of Health & Aged Care / Home Affairs ACILA / ANMAC / Community Work Australia):**
  - If an ACILA applicant does **not** hold an AQF Certificate III (or equivalent), they may substitute **at least 12 months of relevant full-time paid work experience** (or part-time equivalent).
  - **Confirmed:** This 12 months of experience **can be gained either in Indonesia (overseas) or in Australia**.
  - **Skills assessment trigger:** Any candidate relying on an overseas qualification **or** the 12-month experience substitution **must** pass a skills assessment with **Community Work Australia** (ANZSCO 423111) or **ANMAC** (ANZSCO 423312 / 423313).
- **Exact text to add to Care flowchart in `code/report/pathways.py`:**
  - Branch label: `OR >=12 months' paid care experience (Indonesian or Australian; triggers CWA/ANMAC skills assessment)`

---

## 2. Status of CLI-Blocked Manual/Browser Downloads (Task C.4)

*Technical note: In this environment, the built-in browser subagent currently lacks screenshot/DOM perception (and standard sandbox has no outbound HTTP), so direct binary file downloads of 403/TLS-blocked PDFs could not be saved locally automatically. Here is the exact verified status and what was retrieved via web search:*

| Item | Status | Verified Findings / Action Needed |
|---|---|---|
| **ISA Japan June 2026 SSW (i)** (`001459471.pdf`, `001459490.pdf`, `001471817.xlsx`) | **COMPLETED & DOWNLOADED ✔** | All 5 official ISA June 2026 files downloaded and saved to `raw-data/japan-isa-jun2026/` (`001459471.pdf`, `001459490.pdf`, `001471817.xlsx`, `001459470.pdf`, `001459473.pdf`). Full 19-field verified table written to `data/international/japan_ssw_indonesians_jun2026.csv` (exact sum verified: **107,242** Indonesians / **425,961** total SSW(i) = 25.18%; Caregiving 26,433 [33.1%], Food & bev mfg 23,782, Agriculture 18,255, Industrial mfg 12,592, Construction 8,962, Food service 4,335, Fisheries 4,230, Building cleaning 3,555, Shipbuilding 2,661, Automotive repair 1,243; plus SSW(ii) Indonesia = 1,125 of 18,295). Ready to replace `japan_ssw_indonesians_jun2025.csv` and regenerate Figure 1.21/2.24. |
| **BPS Jawa Barat & Banten TPT by education (SMA/SMK)** | **Figures found in press; primary BPS table needs manual save** | Press citing BPS Jabar reports **May 2026: SMK 10.64%, SMA 8.55%** (overall 6.61%) and **Aug 2026: SMK 12.19%** (overall 6.67%). Press citing BPS Banten reports 2026 **SMA 9.99%, SMK 9.56%** (overall 6.48%). **Keep withdrawn in §2.4.1** until the primary `jabar.bps.go.id` / `banten.bps.go.id` BRS PDFs are downloaded by hand. |
| **`ekon.go.id` D-HUB / higher-ed SEZ guidance PDF (`[323]`)** | **Needs manual browser save** | URL: `https://ekon.go.id/unduh/publikasi/4368/pemerintah-dorong-investasi-pendidikan-tinggi-untuk-pengembangan-sumber-daya-manusia` (TLS error to CLI). Save PDF by hand into evidence folder. |
| **JSA 2025 SID Report (`[128]`)** | **Needs manual download** | URL: `https://www.jobsandskills.gov.au/download/19955/2025-skills-demand-sid-report/4015/2025-skills-demand-sid-report/docx`. Web search did not surface a newer public offshore ACILA visa count than early 2025 (583/2,649); download DOCX by hand and search for `"Aged Care"` / `"offshore"`. |
| **BPS SILASTIK custom tabulation (Appendix A.5)** | **Awaiting team confirmation** | Confirm whether the Sakernas Aug 2025 (KBJI 4-digit × age × status) custom request is being submitted (note: private-sector SILASTIK accounts require an active Indonesian NPWP per BPS Standar Pelayanan PST). |

---

## 3. Task D Minor Citation Cleanups — Recommended Primary Replacements

| Ref | Current Citation (Problem) | Recommended Primary Replacement / Action |
|---|---|---|
| **`[141]`** | `food4media.com` (PR aggregator for Accor 135 hotels in Indonesia) | Replace with **Accor official pressroom** release confirming **135–140+ hotels** (28,000–29,000+ keys) in Indonesia (e.g., *Mercure Cibadak Sukabumi Resort* [135 hotels] or *Mercure Bekasi City Center* [140+ hotels] on `press.accor.com` / `group.accor.com`). Update report text from "about 135 hotels" to "more than 135 hotels" (or "140+"). |
| **`[187]`** | `scrapehero.com` (location scraper for Minor Hotels Australia) | Replace with **Minor Hotels official media / brand page** (`https://www.minorhotels.com` / `https://media.minorhotels.com`) citing Oaks Hotels, Resorts & Suites' 60+ property portfolio across ANZ/Middle East/Asia plus Avani Australia properties. |
| **`[210]`** | `jobs.y-axis.com` (third-party visa aggregator for ALH / Endeavour Group no sponsorship) | Replace with **Endeavour Group Careers** official portal (`https://www.endeavourgroupcareers.com.au`), which requires valid Australian working rights for standard hospitality/retail roles. *(Note: regional ALH venues occasionally sponsor chefs case-by-case, but no labour agreement/DAMA exists on Home Affairs' 30 Sep 2026 list.)* |
| **`[142]`** | Includes `visasponsor.jobs` link for Accor Head Chef | Keep the two primary URLs already in `[142]` (`https://careers.accor.com/global/en/australia` and Hospitality Net refugee hiring) and **remove the `visasponsor.jobs` link** (sponsorship is already primarily proven by `[143]` Home Affairs FNQ + SW DAMA register check). |
| **`[194]`** | `visasponsor.jobs` link for ACCIONA electricians/lineworkers | Replace with **ACCIONA Australia Careers** (`https://www.acciona.com.au/careers/`) + rely primarily on `[193]` (verified Home Affairs Company-Specific LA 2026–31 & GTS LA 2023–28). |
| **`[196]`** | `visasponsor.jobs` link for Merivale Head Chef 482/186 | Replace `visasponsor.jobs` with **Merivale Careers** (`https://merivale.com/careers/`) alongside the existing overseas chef recruitment reference (`leisurejobs.com/job/2862488`), or cite Fair Work / press reporting on Merivale's overseas chef sponsorship. |
| **`[152]`** | Includes `hirenata.com` link for Civmec pipe fitter | **Drop `hirenata.com`** — `[152]` already contains **two official `careers.civmec.com.au` primary links** (International Job Seekers EOI + Welder Special Class) AND `[130]` proves Civmec's Pilbara DAMA + Company-Specific LA (Sep 2026–31). |
| **`[280]`** | Generic `https://www.bps.go.id/id/pressrelease` for BRS Agustus 2026 | Verified release date: **5 November 2026** (*Berita Resmi Statistik: Keadaan Ketenagakerjaan Indonesia Agustus 2026* — TPT 4.75%, labour force 155.37M, employed 147.99M, formal 42.07%). Paste exact `bps.go.id/id/pressrelease/2026/11/05/...` slug when manually opening `bps.go.id` (403 to CLI). |
| **`[288]`** | Missing URL for *BPS Standar Pelayanan Konsultasi Statistik Berbayar 2025* | Add BPS PST / SILASTIK portal URL (`https://silastik.bps.go.id` and `https://pst.bps.go.id`, which publish the Standar Pelayanan PST requiring an active NPWP for private-sector/corporate data requests). |
| **`[296]`** | `autoindustriya.com` anecdote (Filipino Isuzu team) | **Replace with PT Isuzu Astra Motor Indonesia (IAMI) official release** (`https://isuzu-astra.com` / `https://astraisuzu.co.id`) confirming Team Isuzu Indonesia's **1st Place Global finish** in the Isuzu I-1 Grand Prix (World Technical Competition, Commercial Vehicle division) — directly proving Indonesian technician quality from a primary OEM source rather than a Philippine blog anecdote. |
