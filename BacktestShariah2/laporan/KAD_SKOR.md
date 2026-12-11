# Kad skor keputusan (satu jawapan)

Dijana 2026-12-11 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-26 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 38; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (39 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **72,938 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 39 hari beli (rejim ON 1, OFF 38); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-10.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 100 |
| BELUM CUKUP | 129 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 136 hari beli langsung (ada 39) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 38). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-26 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 39); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 70 / 61 | 23 (1/22) | -1.13 | -1.37 | +0.261 [-0.576, +1.097] | +2.95 | 33 | 1.31 | -2.25 | 1 | 39 | -1.62 vs -9.54 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 95 / 61 | 29 (1/28) | -0.50 | -1.00 | +0.085 [-0.275, +0.445] | +2.70 | 34 | 1.69 | -1.84 | 6 | 39 | +5.47 vs -9.54 |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur  | BELUM CUKUP | 33 / 22 | 18 (0/18) | -2.92 | -3.06 | -0.348 [-0.905, +0.210] | +2.54 | 39 | 0.62 | -4.04 | 0 | 38 | -3.20 vs -9.05 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 67 / 19 | 22 (0/22) | -2.23 | -2.43 | -0.042 [-0.499, +0.416] | +2.32 | 40 | 0.83 | -3.82 | 0 | 37 | -2.99 vs -8.81 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 80 / 16 | 8 (0/8) | -2.51 | -2.76 | -0.004 [-0.369, +0.362] | +2.06 | 38 | 0.85 | -3.98 | 0 | 38 | -5.85 vs -9.05 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 192 / 53 | 29 (1/28) | -1.83 | -1.99 | +0.012 [-0.299, +0.324] | +1.82 | 29 | 1.49 | -3.65 | 1 | 39 | -4.27 vs -9.54 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 324 / 145 | 35 (1/34) | -2.10 | -2.40 | -0.034 [-0.374, +0.307] | +1.76 | 31 | 1.33 | -3.86 | 4 | 39 | +0.45 vs -9.54 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 413 / 146 | 35 (1/34) | -2.51 | -2.78 | -0.023 [-0.374, +0.329] | +1.54 | 30 | 1.22 | -4.13 | 0 | 39 | -3.26 vs -9.54 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 460 / 353 | 38 (1/37) | -1.30 | -1.43 | -0.056 [-0.433, +0.322] | +1.52 | 27 | 1.75 | -2.78 | 6 | 39 | -6.43 vs -9.54 |
| `M18` EMA9/21 Pullback | GAGAL | 683 / 607 | 39 (1/38) | -0.88 | -1.25 | -0.063 [-0.383, +0.257] | +1.45 | 21 | 2.37 | -1.92 | 159 | 39 | -10.00 vs -9.54 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 454 / 266 | 36 (1/35) | -1.57 | -1.71 | +0.011 [-0.357, +0.379] | +1.41 | 28 | 1.64 | -3.06 | 4 | 39 | -0.28 vs -9.54 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 273 / 234 | 35 (1/34) | -1.36 | -1.75 | +0.002 [-0.403, +0.406] | +1.24 | 22 | 1.98 | -2.55 | 41 | 39 | +1.50 vs -9.54 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 126 / 66 | 30 (1/29) | -2.86 | -3.02 | -0.045 [-0.412, +0.323] | +1.01 | 25 | 1.27 | -4.26 | 1 | 39 | -1.43 vs -9.54 |
| `M127` Slingshot Bullish | BELUM CUKUP | 126 / 107 | 26 (1/25) | -2.36 | -2.89 | -0.172 [-0.534, +0.189] | +0.96 | 13 | 1.80 | -3.16 | 31 | 39 | -8.04 vs -9.54 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 158 / 127 | 32 (1/31) | -2.03 | -2.16 | -0.155 [-0.462, +0.152] | +0.86 | 22 | 1.43 | -2.88 | 1 | 39 | -8.92 vs -9.54 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 447 / 280 | 34 (1/33) | -2.40 | -2.40 | -0.061 [-0.393, +0.271] | +0.81 | 35 | 1.07 | -3.95 | 0 | 39 | -5.06 vs -9.54 |
| `M137` Livermore System | BELUM CUKUP | 219 / 122 | 36 (1/35) | -2.84 | -3.23 | -0.064 [-0.423, +0.295] | +0.78 | 27 | 1.24 | -4.11 | 4 | 39 | +1.76 vs -9.54 |
| `M08` SMA20 + SMA200 | GAGAL | 370 / 315 | 37 (1/36) | -1.47 | -1.78 | -0.113 [-0.500, +0.274] | +0.67 | 25 | 1.52 | -2.52 | 41 | 39 | -5.01 vs -9.54 |
| `M161` EMA 10/21 + Supertrend (10,3 | BELUM CUKUP | 688 / 470 | 39 (1/38) | -2.09 | -2.18 | -0.112 [-0.440, +0.217] | +0.65 | 29 | 1.33 | -3.66 | 3 | 39 | -8.23 vs -9.54 |
| `M82` Arthur Hill Rotasi Sasaran 1 | BELUM CUKUP | 673 / 365 | 39 (1/38) | -2.55 | -2.55 | -0.119 [-0.460, +0.222] | +0.63 | 38 | 0.98 | -3.81 | 0 | 39 | -2.18 vs -9.54 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

