# Kad skor keputusan (satu jawapan)

Dijana 2026-12-05 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-27 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 34; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (35 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **65,007 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 35 hari beli (rejim ON 1, OFF 34); 36,141 posisi isian bina semula dan 181 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-04.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 50 |
| BELUM CUKUP | 179 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 137 hari beli langsung (ada 35) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 34). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-27 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 35); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 63 / 55 | 20 (1/19) | -0.49 | -0.75 | +0.438 [-0.432, +1.307] | +3.20 | 38 | 1.35 | -1.72 | 1 | 35 | +3.44 vs -6.81 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 92 / 54 | 27 (1/26) | +1.20 | +0.72 | +0.203 [-0.137, +0.543] | +2.69 | 40 | 2.03 | -0.25 | 5 | 35 | +8.74 vs -6.81 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 58 / 16 | 19 (0/19) | +1.20 | +0.97 | +0.086 [-0.373, +0.545] | +2.32 | 59 | 0.91 | -0.38 | 0 | 33 | +2.04 vs -6.05 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 70 / 15 | 7 (0/7) | +1.03 | +0.78 | +0.116 [-0.242, +0.474] | +1.99 | 59 | 0.90 | -0.56 | 0 | 34 | -1.93 vs -6.30 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 171 / 50 | 25 (1/24) | +1.18 | +1.02 | +0.125 [-0.165, +0.415] | +1.95 | 51 | 1.29 | -0.83 | 1 | 35 | -1.87 vs -6.81 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 288 / 136 | 31 (1/30) | +0.57 | +0.25 | +0.090 [-0.228, +0.409] | +1.87 | 44 | 1.40 | -1.67 | 4 | 35 | +4.23 vs -6.81 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 337 / 137 | 31 (1/30) | +0.12 | -0.20 | +0.086 [-0.256, +0.428] | +1.55 | 45 | 1.26 | -1.44 | 0 | 35 | -1.31 vs -6.81 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 401 / 314 | 34 (1/33) | -0.35 | -0.50 | +0.050 [-0.314, +0.415] | +1.52 | 33 | 1.82 | -1.87 | 6 | 35 | -4.75 vs -6.81 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 427 / 247 | 32 (1/31) | +0.12 | -0.02 | +0.119 [-0.248, +0.485] | +1.45 | 41 | 1.51 | -1.55 | 4 | 35 | +1.93 vs -6.81 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 116 / 56 | 26 (1/25) | +0.02 | -0.13 | +0.103 [-0.212, +0.417] | +1.41 | 38 | 1.64 | -1.60 | 1 | 35 | +4.28 vs -6.81 |
| `M18` EMA9/21 Pullback | GAGAL | 629 / 497 | 35 (1/34) | -0.29 | -0.61 | +0.026 [-0.292, +0.344] | +1.35 | 29 | 2.10 | -1.29 | 129 | 35 | -4.07 vs -6.81 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 244 / 197 | 31 (1/30) | -0.50 | -0.87 | +0.129 [-0.260, +0.517] | +1.31 | 31 | 1.83 | -1.77 | 33 | 35 | +6.76 vs -6.81 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 71 / 55 | 26 (1/25) | -0.18 | -0.63 | -0.017 [-0.413, +0.378] | +1.24 | 28 | 2.40 | -1.80 | 12 | 35 | -1.36 vs -6.81 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 134 / 109 | 29 (1/28) | -1.14 | -1.26 | -0.038 [-0.312, +0.235] | +1.11 | 33 | 1.26 | -1.99 | 1 | 35 | -4.47 vs -6.81 |
| `M127` Slingshot Bullish | BELUM CUKUP | 118 / 98 | 23 (1/22) | -1.60 | -2.11 | -0.069 [-0.422, +0.285] | +0.98 | 16 | 2.55 | -2.56 | 27 | 35 | -4.77 vs -6.81 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 73 / 47 | 21 (1/20) | -0.34 | -0.59 | +0.020 [-0.326, +0.367] | +0.87 | 45 | 1.10 | -1.10 | 0 | 35 | +0.26 vs -6.81 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 429 / 240 | 30 (1/29) | -0.72 | -0.72 | +0.043 [-0.287, +0.373] | +0.82 | 43 | 1.14 | -2.44 | 0 | 35 | -2.28 vs -6.81 |
| `M137` Livermore System | BELUM CUKUP | 211 / 108 | 33 (1/32) | -0.83 | -1.19 | +0.045 [-0.308, +0.398] | +0.77 | 42 | 1.13 | -2.34 | 4 | 35 | +6.49 vs -6.81 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 223 / 124 | 29 (1/28) | -0.47 | -0.95 | -0.028 [-0.353, +0.296] | +0.76 | 37 | 1.48 | -1.82 | 14 | 35 | -2.31 vs -6.81 |
| `M32` Momentum Burst | BELUM CUKUP | 84 / 53 | 23 (1/22) | -0.66 | -1.15 | +0.052 [-0.497, +0.602] | +0.74 | 30 | 1.98 | -2.73 | 12 | 35 | -3.01 vs -6.81 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

