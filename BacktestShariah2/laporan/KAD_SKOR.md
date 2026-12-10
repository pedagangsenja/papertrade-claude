# Kad skor keputusan (satu jawapan)

Dijana 2026-12-10 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-05-03 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 37; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-09

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (39 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **70,277 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 38 hari beli (rejim ON 1, OFF 37); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-09.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 100 |
| BELUM CUKUP | 129 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 141 hari beli langsung (ada 38) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 37). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-05-03 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 39); ~2027-04-09. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 66 / 59 | 22 (1/21) | -0.82 | -1.07 | +0.327 [-0.501, +1.154] | +3.07 | 38 | 1.19 | -2.00 | 1 | 39 | -0.09 vs -9.54 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 58 | 29 (1/28) | +0.63 | +0.14 | +0.157 [-0.164, +0.478] | +2.80 | 40 | 1.78 | -0.83 | 6 | 39 | +5.45 vs -9.54 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 66 / 18 | 21 (0/21) | -0.12 | -0.32 | +0.034 [-0.391, +0.459] | +2.32 | 53 | 0.86 | -1.64 | 0 | 37 | -2.37 vs -8.81 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 80 / 16 | 8 (0/8) | -0.37 | -0.62 | +0.067 [-0.267, +0.400] | +2.06 | 50 | 0.90 | -1.84 | 0 | 38 | -5.85 vs -9.05 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 182 / 52 | 28 (1/27) | +0.09 | -0.07 | +0.079 [-0.190, +0.347] | +1.82 | 43 | 1.34 | -1.86 | 1 | 39 | -4.07 vs -9.54 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 317 / 142 | 34 (1/33) | -0.47 | -0.77 | +0.038 [-0.261, +0.337] | +1.73 | 44 | 1.14 | -2.22 | 4 | 39 | +0.45 vs -9.54 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 429 / 350 | 37 (1/36) | -0.47 | -0.62 | +0.032 [-0.306, +0.370] | +1.55 | 34 | 1.65 | -2.08 | 6 | 39 | -6.40 vs -9.54 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 406 / 142 | 34 (1/33) | -0.26 | -0.53 | +0.063 [-0.252, +0.377] | +1.54 | 48 | 1.03 | -1.90 | 0 | 39 | -3.26 vs -9.54 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 447 / 263 | 35 (1/34) | -0.44 | -0.58 | +0.077 [-0.264, +0.418] | +1.48 | 36 | 1.59 | -2.03 | 4 | 39 | +0.37 vs -9.54 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 270 / 219 | 34 (1/33) | -0.88 | -1.25 | +0.065 [-0.305, +0.436] | +1.34 | 26 | 1.91 | -2.09 | 38 | 39 | +1.13 vs -9.54 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 125 / 62 | 29 (1/28) | -1.11 | -1.25 | +0.041 [-0.268, +0.350] | +1.29 | 38 | 1.17 | -2.62 | 1 | 39 | -0.81 vs -9.54 |
| `M18` EMA9/21 Pullback | GAGAL | 659 / 572 | 38 (1/37) | -0.45 | -0.81 | +0.003 [-0.289, +0.296] | +1.25 | 26 | 2.27 | -1.52 | 140 | 39 | -10.00 vs -9.54 |
| `M127` Slingshot Bullish | BELUM CUKUP | 125 / 102 | 25 (1/24) | -1.83 | -2.32 | -0.105 [-0.432, +0.223] | +0.96 | 15 | 2.25 | -2.75 | 30 | 39 | -7.96 vs -9.54 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 148 / 122 | 31 (1/30) | -1.54 | -1.67 | -0.093 [-0.358, +0.173] | +0.86 | 27 | 1.36 | -2.45 | 1 | 39 | -8.79 vs -9.54 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 446 / 271 | 33 (1/32) | -1.37 | -1.37 | +0.001 [-0.303, +0.306] | +0.81 | 41 | 1.08 | -2.99 | 0 | 39 | -4.85 vs -9.54 |
| `M137` Livermore System | BELUM CUKUP | 217 / 116 | 35 (1/34) | -1.62 | -2.00 | -0.001 [-0.329, +0.327] | +0.76 | 35 | 1.20 | -2.97 | 4 | 39 | +1.80 vs -9.54 |
| `M32` Momentum Burst | BELUM CUKUP | 87 / 56 | 25 (1/24) | -1.28 | -1.75 | +0.006 [-0.506, +0.518] | +0.74 | 29 | 1.71 | -3.16 | 12 | 39 | -5.85 vs -9.54 |
| `M82` Arthur Hill Rotasi Sasaran 1 | BELUM CUKUP | 670 / 360 | 38 (1/37) | -1.30 | -1.30 | -0.050 [-0.370, +0.271] | +0.67 | 47 | 0.86 | -2.51 | 0 | 39 | -2.14 vs -9.54 |
| `M107` Golden Cross SMA50/200 | BELUM CUKUP | 58 / 17 | 26 (1/25) | -2.29 | -2.63 | -0.058 [-0.409, +0.293] | +0.62 | 40 | 0.70 | -3.12 | 0 | 39 | -4.27 vs -9.54 |
| `M145` Yum-Yum Continuation | BELUM CUKUP | 334 / 123 | 30 (1/29) | -1.44 | -1.76 | -0.006 [-0.315, +0.303] | +0.62 | 44 | 0.93 | -2.96 | 0 | 39 | +2.26 vs -9.54 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

