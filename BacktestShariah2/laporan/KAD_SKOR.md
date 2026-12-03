# Kad skor keputusan (satu jawapan)

Dijana 2026-12-03 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-09 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 32; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (33 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **60,038 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 33 hari beli (rejim ON 1, OFF 32); 36,141 posisi isian bina semula dan 181 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-02.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 9 |
| BELUM CUKUP | 220 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 125 hari beli langsung (ada 33) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 32). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-09 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 33); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 61 / 52 | 19 (1/18) | -0.31 | -0.58 | +0.495 [-0.426, +1.416] | +3.27 | 39 | 1.37 | -1.68 | 1 | 33 | +4.30 vs -5.56 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 88 / 52 | 25 (1/24) | +0.74 | +0.28 | +0.184 [-0.180, +0.547] | +2.68 | 39 | 1.93 | -0.72 | 4 | 33 | +6.16 vs -5.56 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 58 / 14 | 19 (0/19) | +1.01 | +0.79 | +0.083 [-0.407, +0.574] | +2.50 | 60 | 0.82 | -0.69 | 0 | 31 | +2.85 vs -4.78 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 166 / 48 | 23 (1/22) | +0.48 | +0.33 | +0.103 [-0.201, +0.407] | +2.04 | 49 | 1.19 | -1.50 | 1 | 33 | -4.58 vs -5.56 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 70 / 15 | 7 (0/7) | +0.50 | +0.25 | +0.103 [-0.277, +0.483] | +1.99 | 54 | 0.95 | -1.12 | 0 | 32 | -3.17 vs -5.04 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 280 / 131 | 29 (1/28) | +0.12 | -0.20 | +0.072 [-0.265, +0.408] | +1.88 | 44 | 1.31 | -1.90 | 4 | 33 | +2.71 vs -5.56 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 317 / 133 | 29 (1/28) | -0.33 | -0.66 | +0.071 [-0.291, +0.432] | +1.58 | 47 | 1.04 | -1.92 | 0 | 33 | -0.88 vs -5.56 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 355 / 305 | 32 (1/31) | -0.38 | -0.56 | +0.046 [-0.337, +0.429] | +1.54 | 34 | 1.67 | -1.85 | 6 | 33 | -5.06 vs -5.56 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 422 / 240 | 30 (1/29) | -0.13 | -0.27 | +0.110 [-0.279, +0.500] | +1.43 | 38 | 1.55 | -1.79 | 4 | 33 | +2.24 vs -5.56 |
| `M18` EMA9/21 Pullback | GAGAL | 578 / 476 | 33 (1/32) | -0.40 | -0.74 | +0.014 [-0.321, +0.350] | +1.42 | 29 | 2.05 | -1.36 | 127 | 33 | -3.86 vs -5.56 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 112 / 50 | 24 (1/23) | -0.28 | -0.41 | +0.093 [-0.241, +0.428] | +1.41 | 42 | 1.28 | -1.70 | 1 | 33 | +4.88 vs -5.56 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 126 / 101 | 27 (1/26) | -1.23 | -1.37 | -0.044 [-0.334, +0.246] | +1.32 | 33 | 1.22 | -2.15 | 1 | 33 | -4.68 vs -5.56 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 225 / 187 | 29 (1/28) | -0.68 | -1.06 | +0.116 [-0.296, +0.528] | +1.32 | 30 | 1.79 | -1.96 | 31 | 33 | +5.56 vs -5.56 |
| `M127` Slingshot Bullish | BELUM CUKUP | 116 / 95 | 22 (1/21) | -1.68 | -2.18 | -0.084 [-0.459, +0.291] | +1.03 | 16 | 2.48 | -2.62 | 26 | 33 | -5.61 vs -5.56 |
| `M32` Momentum Burst | BELUM CUKUP | 80 / 51 | 21 (1/20) | -0.78 | -1.30 | +0.049 [-0.535, +0.633] | +1.01 | 32 | 1.68 | -2.62 | 12 | 33 | -1.77 vs -5.56 |
| `M137` Livermore System | BELUM CUKUP | 201 / 104 | 31 (1/30) | -1.20 | -1.58 | +0.030 [-0.344, +0.403] | +0.93 | 40 | 1.14 | -2.80 | 4 | 33 | +7.23 vs -5.56 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 71 / 45 | 20 (1/19) | -0.52 | -0.77 | +0.007 [-0.359, +0.373] | +0.90 | 42 | 1.17 | -1.27 | 0 | 33 | +0.26 vs -5.56 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 207 / 117 | 27 (1/26) | -1.09 | -1.59 | -0.066 [-0.397, +0.266] | +0.87 | 34 | 1.31 | -2.35 | 11 | 33 | -4.89 vs -5.56 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 67 / 53 | 24 (1/23) | -0.98 | -1.45 | -0.110 [-0.504, +0.285] | +0.86 | 25 | 1.99 | -2.32 | 12 | 33 | -3.68 vs -5.56 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 415 / 220 | 28 (1/27) | -1.25 | -1.25 | +0.017 [-0.330, +0.364] | +0.81 | 41 | 1.09 | -2.86 | 0 | 33 | -2.62 vs -5.56 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

