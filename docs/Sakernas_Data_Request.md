# Data request: Sakernas microdata / custom tabulation (for LLV)

**Purpose:** count how many Indonesians under 30 already have experience in the Talent Hub's target trades. Public BPS tables can't do this, because they never cross detailed occupation with age. The published book *Keadaan Pekerja di Indonesia* only covers wage earners, gives averages rather than counts, and uses about 9 broad occupation groups.

| Item | What to ask for |
|---|---|
| Dataset | *Data mikro Sakernas (Survei Angkatan Kerja Nasional)*, BPS. Preferred round: *Sakernas Agustus 2025*; otherwise *Februari 2026* |
| Where | BPS **SILASTIK** (silastik.bps.go.id) → *Layanan Data Mikro*. Alternative: *permintaan tabulasi khusus* (custom tabulation) via *Konsultasi Statistik*, where BPS runs the table itself |
| Population | *Penduduk usia 15 tahun ke atas yang bekerja* (employed persons aged 15+) |
| Core cross-tab | *Jabatan pekerjaan utama KBJI 2014 (4 digit)* × *kelompok umur* (15–19, 20–24, 25–29, 30–34, 35+) × *status pekerjaan utama* × *provinsi* |
| Extra, if available | *Pendidikan tertinggi yang ditamatkan* (SMA and SMK separate); *lapangan usaha utama (KBLI 2020)*; *jenis kelamin*; *lama bekerja di pekerjaan utama*; *pelatihan bersertifikat*; *upah/gaji bersih sebulan* |
| Output | Weighted counts (*angka tertimbang*) with relative standard errors (*RSE*) |
| Cost | About Rp 12 million (A$1,100) for microdata; custom tabulation usually cheaper |
| Check first | That the file carries occupation at **4 digits**; if not, ask BPS to run the 4-digit table internally |

**Occupation codes (KBJI 2014 = ISCO-08 at 4 digits; confirm against BPS's KBJI 2014 list):**

| Occupation | Code(s) | Indonesian terms |
|---|---|---|
| Personal Care Workers, Aged Carers | 5321, 5322 | *pekerja perawatan pribadi, pengasuh lansia* |
| Cooks / Chef | 5120 / 3434 | *juru masak, koki* |
| Motor Mechanics | 7231 | *mekanik kendaraan bermotor, montir* |
| Metal Fitters and Machinists | 7233, 7223 | *mekanik mesin industri, operator mesin perkakas* |
| Welders and Fabricators | 7212, 7214 | *tukang las, juru las, pembuat konstruksi logam* |
| Carpenters and Joiners | 7115 | *tukang kayu* |
| Painters | 7131 | *tukang cat bangunan* |

**Draft request (Indonesian):**

> Kami memohon tabulasi khusus (atau data mikro) Sakernas Agustus 2025: jumlah penduduk usia 15 tahun ke atas yang bekerja menurut jabatan pekerjaan utama KBJI 2014 4 digit (kode 5321, 5322, 5120, 3434, 7231, 7233, 7223, 7212, 7214, 7115, 7131), kelompok umur (15–19, 20–24, 25–29, 30–34, 35+), status pekerjaan utama, pendidikan tertinggi yang ditamatkan (SMA/SMK dipisah), dan provinsi, beserta lama bekerja di pekerjaan utama jika tersedia. Angka tertimbang beserta RSE.

*English:* We request a custom tabulation (or microdata) of Sakernas August 2025: employed persons aged 15+ by main-job occupation (KBJI 2014, 4 digits, codes above), age group, employment status, highest education (SMA and SMK separate) and province, plus years in the main job if available. Weighted counts with relative standard errors.
