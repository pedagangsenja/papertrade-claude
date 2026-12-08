# Kad skor keputusan (satu jawapan)

Dijana 2026-12-08 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-05-03 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 35; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (36 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **67,178 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 36 hari beli (rejim ON 1, OFF 35); 36,141 posisi isian bina semula dan 192 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-07.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 71 |
| BELUM CUKUP | 158 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 141 hari beli langsung (ada 36) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 35). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-05-03 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 36); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 64 / 55 | 21 (1/20) | -0.74 | -0.99 | +0.377 [-0.481, +1.236] | +3.20 | 38 | 1.26 | -1.95 | 1 | 36 | +1.65 vs -7.98 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 93 / 54 | 28 (1/27) | +0.58 | +0.11 | +0.162 [-0.177, +0.500] | +2.69 | 40 | 1.78 | -0.84 | 5 | 36 | +7.40 vs -7.98 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 61 / 16 | 20 (0/20) | +0.03 | -0.18 | +0.042 [-0.407, +0.491] | +2.31 | 54 | 0.86 | -1.74 | 0 | 34 | -1.20 vs -7.24 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 80 / 15 | 8 (0/8) | -0.56 | -0.78 | +0.064 [-0.291, +0.418] | +2.06 | 49 | 0.90 | -1.91 | 0 | 35 | -3.66 vs -7.48 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 176 / 51 | 26 (1/25) | +0.28 | +0.13 | +0.090 [-0.191, +0.371] | +1.95 | 45 | 1.32 | -1.69 | 1 | 36 | -2.36 vs -7.98 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 302 / 137 | 32 (1/31) | -0.41 | -0.72 | +0.043 [-0.271, +0.358] | +1.84 | 41 | 1.31 | -2.30 | 4 | 36 | +3.97 vs -7.98 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 370 / 139 | 32 (1/31) | -0.67 | -0.97 | +0.052 [-0.281, +0.385] | +1.54 | 42 | 1.16 | -2.28 | 0 | 36 | -1.91 vs -7.98 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 409 / 323 | 35 (1/34) | -0.72 | -0.88 | +0.006 [-0.358, +0.369] | +1.52 | 31 | 1.72 | -2.25 | 6 | 36 | -4.80 vs -7.98 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 434 / 250 | 33 (1/32) | -0.38 | -0.52 | +0.086 [-0.273, +0.445] | +1.45 | 35 | 1.69 | -2.00 | 4 | 36 | +1.58 vs -7.98 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 120 / 59 | 27 (1/26) | -1.47 | -1.62 | +0.027 [-0.307, +0.362] | +1.41 | 35 | 1.22 | -2.79 | 1 | 36 | +2.53 vs -7.98 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 251 / 208 | 32 (1/31) | -0.80 | -1.17 | +0.086 [-0.299, +0.470] | +1.34 | 27 | 1.92 | -2.04 | 35 | 36 | +5.56 vs -7.98 |
| `M18` EMA9/21 Pullback | GAGAL | 634 / 519 | 36 (1/35) | -0.53 | -0.88 | -0.005 [-0.316, +0.306] | +1.33 | 26 | 2.17 | -1.52 | 131 | 36 | -8.48 vs -7.98 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 146 / 110 | 30 (1/29) | -1.39 | -1.51 | -0.075 [-0.349, +0.200] | +1.11 | 29 | 1.34 | -2.35 | 1 | 36 | -6.48 vs -7.98 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 74 / 56 | 27 (1/26) | -0.92 | -1.36 | -0.090 [-0.467, +0.286] | +1.08 | 27 | 1.86 | -2.13 | 12 | 36 | -3.36 vs -7.98 |
| `M127` Slingshot Bullish | BELUM CUKUP | 122 / 101 | 24 (1/23) | -1.63 | -2.13 | -0.078 [-0.421, +0.264] | +0.98 | 16 | 2.56 | -2.64 | 29 | 36 | -5.44 vs -7.98 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 74 / 47 | 22 (1/21) | -0.49 | -0.73 | +0.008 [-0.326, +0.343] | +0.88 | 45 | 1.08 | -1.22 | 0 | 36 | +0.52 vs -7.98 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 434 / 252 | 31 (1/30) | -1.42 | -1.42 | +0.001 [-0.321, +0.324] | +0.82 | 40 | 1.09 | -3.02 | 0 | 36 | -3.87 vs -7.98 |
| `M137` Livermore System | BELUM CUKUP | 211 / 108 | 33 (1/32) | -1.45 | -1.82 | +0.011 [-0.333, +0.354] | +0.77 | 36 | 1.22 | -2.91 | 4 | 36 | +4.62 vs -7.98 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 239 / 130 | 30 (1/29) | -1.45 | -1.92 | -0.083 [-0.395, +0.230] | +0.74 | 28 | 1.48 | -2.54 | 16 | 36 | -8.08 vs -7.98 |
| `M32` Momentum Burst | BELUM CUKUP | 85 / 54 | 24 (1/23) | -1.30 | -1.79 | +0.006 [-0.535, +0.548] | +0.74 | 28 | 1.74 | -3.30 | 12 | 36 | -4.29 vs -7.98 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

