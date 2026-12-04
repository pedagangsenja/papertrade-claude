# Kad skor keputusan (satu jawapan)

Dijana 2026-12-04 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-27 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 33; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (34 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **62,352 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 34 hari beli (rejim ON 1, OFF 33); 36,141 posisi isian bina semula dan 181 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-03.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 55 |
| BELUM CUKUP | 174 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 137 hari beli langsung (ada 34) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 33). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-27 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 34); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 61 / 55 | 19 (1/18) | -0.48 | -0.74 | +0.448 [-0.446, +1.343] | +3.27 | 39 | 1.29 | -1.76 | 1 | 34 | +3.36 vs -5.22 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 91 / 52 | 26 (1/25) | +1.03 | +0.59 | +0.199 [-0.152, +0.549] | +2.69 | 43 | 1.76 | -0.39 | 4 | 34 | +7.90 vs -5.22 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 58 / 15 | 19 (0/19) | +0.68 | +0.45 | +0.068 [-0.404, +0.539] | +2.50 | 60 | 0.77 | -0.90 | 0 | 32 | +1.54 vs -4.44 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 70 / 15 | 7 (0/7) | +0.28 | +0.04 | +0.092 [-0.276, +0.460] | +1.99 | 54 | 0.90 | -1.28 | 0 | 33 | -3.41 vs -4.70 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 168 / 50 | 24 (1/23) | +0.38 | +0.21 | +0.096 [-0.198, +0.390] | +1.95 | 46 | 1.30 | -1.61 | 1 | 34 | -3.54 vs -5.22 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 285 / 134 | 30 (1/29) | +0.02 | -0.30 | +0.065 [-0.262, +0.391] | +1.88 | 41 | 1.42 | -2.15 | 4 | 34 | +0.76 vs -5.22 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 319 / 137 | 30 (1/29) | -0.33 | -0.66 | +0.068 [-0.282, +0.418] | +1.58 | 45 | 1.13 | -1.88 | 0 | 34 | -2.24 vs -5.22 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 372 / 310 | 33 (1/32) | -0.19 | -0.36 | +0.071 [-0.309, +0.451] | +1.52 | 36 | 1.66 | -1.68 | 6 | 34 | -5.02 vs -5.22 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 424 / 240 | 31 (1/30) | -0.21 | -0.35 | +0.102 [-0.276, +0.480] | +1.43 | 38 | 1.55 | -1.85 | 4 | 34 | +1.11 vs -5.22 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 113 / 55 | 25 (1/24) | -0.35 | -0.50 | +0.087 [-0.237, +0.410] | +1.41 | 42 | 1.28 | -1.85 | 1 | 34 | +3.55 vs -5.22 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 231 / 193 | 30 (1/29) | -0.54 | -0.93 | +0.130 [-0.271, +0.530] | +1.34 | 29 | 1.93 | -1.83 | 32 | 34 | +6.56 vs -5.22 |
| `M18` EMA9/21 Pullback | GAGAL | 585 / 487 | 34 (1/33) | -0.34 | -0.68 | +0.023 [-0.305, +0.350] | +1.29 | 29 | 2.13 | -1.32 | 128 | 34 | -3.88 vs -5.22 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 68 / 54 | 25 (1/24) | -0.50 | -0.97 | -0.049 [-0.441, +0.342] | +1.18 | 26 | 2.32 | -2.17 | 12 | 34 | -2.78 vs -5.22 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 130 / 105 | 28 (1/27) | -1.37 | -1.51 | -0.066 [-0.352, +0.220] | +1.11 | 31 | 1.25 | -2.27 | 1 | 34 | -4.89 vs -5.22 |
| `M127` Slingshot Bullish | BELUM CUKUP | 118 / 98 | 23 (1/22) | -1.77 | -2.27 | -0.098 [-0.460, +0.265] | +0.98 | 16 | 2.27 | -2.66 | 27 | 34 | -5.38 vs -5.22 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 73 / 47 | 21 (1/20) | -0.60 | -0.84 | -0.000 [-0.354, +0.354] | +0.87 | 42 | 1.14 | -1.36 | 0 | 34 | -0.35 vs -5.22 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 421 / 223 | 29 (1/28) | -1.10 | -1.10 | +0.024 [-0.313, +0.360] | +0.83 | 42 | 1.10 | -2.77 | 0 | 34 | -1.82 vs -5.22 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 216 / 124 | 28 (1/27) | -0.93 | -1.42 | -0.056 [-0.380, +0.268] | +0.82 | 35 | 1.35 | -2.14 | 14 | 34 | -4.21 vs -5.22 |
| `M137` Livermore System | BELUM CUKUP | 203 / 107 | 32 (1/31) | -1.33 | -1.71 | +0.021 [-0.341, +0.383] | +0.77 | 37 | 1.22 | -2.91 | 4 | 34 | +5.53 vs -5.22 |
| `M32` Momentum Burst | BELUM CUKUP | 83 / 52 | 22 (1/21) | -0.71 | -1.21 | +0.051 [-0.515, +0.617] | +0.74 | 33 | 1.71 | -2.84 | 12 | 34 | -2.90 vs -5.22 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

