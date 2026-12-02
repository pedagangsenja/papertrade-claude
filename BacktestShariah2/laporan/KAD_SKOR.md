# Kad skor keputusan (satu jawapan)

Dijana 2026-12-02 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-07 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 31; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (32 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **57,449 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 32 hari beli (rejim ON 1, OFF 31); 36,193 posisi isian bina semula dan 181 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-01.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 9 |
| BELUM CUKUP | 220 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 123 hari beli langsung (ada 32) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 31). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-07 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 32); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 57 / 47 | 18 (1/17) | -0.44 | -0.73 | +0.497 [-0.453, +1.448] | +3.26 | 39 | 1.35 | -1.56 | 1 | 32 | +4.17 vs -5.29 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 85 / 50 | 24 (1/23) | +0.66 | +0.21 | +0.183 [-0.193, +0.558] | +2.68 | 40 | 1.78 | -0.83 | 4 | 32 | +4.79 vs -5.29 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 167 / 46 | 23 (1/22) | +0.03 | -0.11 | +0.087 [-0.224, +0.398] | +2.04 | 44 | 1.27 | -1.88 | 1 | 32 | -5.27 vs -5.29 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 70 / 14 | 7 (0/7) | -0.14 | -0.39 | +0.081 [-0.310, +0.473] | +1.98 | 53 | 0.86 | -1.66 | 0 | 31 | -4.05 vs -4.76 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 279 / 130 | 28 (1/27) | -0.22 | -0.53 | +0.056 [-0.290, +0.402] | +1.87 | 42 | 1.32 | -2.21 | 4 | 32 | +0.86 vs -5.29 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 316 / 132 | 28 (1/27) | -0.67 | -1.00 | +0.056 [-0.314, +0.426] | +1.66 | 45 | 1.06 | -2.25 | 0 | 32 | -0.31 vs -5.29 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 348 / 304 | 31 (1/30) | -0.52 | -0.70 | +0.023 [-0.366, +0.412] | +1.58 | 33 | 1.69 | -2.02 | 6 | 32 | -5.41 vs -5.29 |
| `M18` EMA9/21 Pullback | GAGAL | 556 / 463 | 32 (1/31) | -0.50 | -0.85 | +0.004 [-0.340, +0.347] | +1.46 | 28 | 1.99 | -1.47 | 124 | 32 | -4.36 vs -5.29 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 418 / 233 | 29 (1/28) | -0.32 | -0.47 | +0.101 [-0.300, +0.503] | +1.43 | 38 | 1.51 | -1.92 | 3 | 32 | +1.88 vs -5.29 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 111 / 48 | 23 (1/22) | -0.46 | -0.59 | +0.087 [-0.257, +0.431] | +1.40 | 39 | 1.39 | -1.95 | 1 | 32 | +5.64 vs -5.29 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 123 / 99 | 26 (1/25) | -1.28 | -1.41 | -0.048 [-0.347, +0.252] | +1.32 | 32 | 1.21 | -2.22 | 0 | 32 | -5.62 vs -5.29 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 215 / 182 | 28 (1/27) | -0.82 | -1.22 | +0.103 [-0.322, +0.527] | +1.29 | 29 | 1.77 | -2.10 | 31 | 32 | +5.49 vs -5.29 |
| `M127` Slingshot Bullish | BELUM CUKUP | 115 / 94 | 21 (1/20) | -1.71 | -2.21 | -0.088 [-0.474, +0.297] | +1.04 | 17 | 2.18 | -2.63 | 26 | 32 | -5.67 vs -5.29 |
| `M32` Momentum Burst | BELUM CUKUP | 77 / 51 | 20 (1/19) | -1.08 | -1.62 | +0.029 [-0.573, +0.632] | +1.01 | 30 | 1.76 | -2.95 | 12 | 32 | -2.52 vs -5.29 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 71 / 45 | 20 (1/19) | -0.82 | -1.07 | -0.018 [-0.394, +0.357] | +0.93 | 42 | 1.07 | -1.57 | 0 | 32 | -0.22 vs -5.29 |
| `M137` Livermore System | BELUM CUKUP | 198 / 102 | 30 (1/29) | -1.54 | -1.92 | +0.012 [-0.371, +0.395] | +0.93 | 38 | 1.13 | -2.93 | 4 | 32 | +5.71 vs -5.29 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 65 / 50 | 23 (1/22) | -0.82 | -1.21 | -0.092 [-0.499, +0.315] | +0.86 | 26 | 2.05 | -2.23 | 12 | 32 | -3.28 vs -5.29 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 208 / 116 | 27 (1/26) | -1.43 | -1.89 | -0.090 [-0.425, +0.246] | +0.85 | 32 | 1.28 | -2.62 | 12 | 32 | -5.38 vs -5.29 |
| `M08` SMA20 + SMA200 | GAGAL | 315 / 225 | 30 (1/29) | -0.87 | -1.18 | -0.025 [-0.438, +0.389] | +0.84 | 31 | 1.53 | -2.02 | 26 | 32 | -0.06 vs -5.29 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 408 / 215 | 27 (1/26) | -1.45 | -1.45 | +0.006 [-0.350, +0.363] | +0.83 | 42 | 1.02 | -3.05 | 0 | 32 | -2.98 vs -5.29 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

