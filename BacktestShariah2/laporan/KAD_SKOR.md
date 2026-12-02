# Kad skor keputusan (satu jawapan)

Dijana 2026-12-02 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-04-02 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 30; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-09

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (32 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **55,140 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 227 kaedah, 31 hari beli (rejim ON 1, OFF 30); 36,194 posisi isian bina semula dan 161 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-11-30.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 9 |
| BELUM CUKUP | 218 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 120 hari beli langsung (ada 31) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 30). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-04-02 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 32); ~2027-04-09. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 55 / 46 | 17 (1/16) | -0.69 | -0.98 | +0.476 [-0.505, +1.457] | +3.26 | 35 | 1.44 | -1.87 | 1 | 32 | +3.22 vs -5.29 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 84 / 50 | 23 (1/22) | +0.69 | +0.23 | +0.190 [-0.199, +0.579] | +2.69 | 40 | 1.77 | -0.88 | 4 | 32 | +4.79 vs -5.29 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 168 / 45 | 23 (1/22) | -0.18 | -0.32 | +0.082 [-0.241, +0.405] | +2.03 | 39 | 1.47 | -2.01 | 1 | 32 | -5.27 vs -5.29 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 70 / 14 | 7 (0/7) | +0.24 | -0.01 | +0.099 [-0.311, +0.509] | +1.98 | 56 | 0.85 | -1.21 | 0 | 31 | -4.05 vs -4.76 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 277 / 127 | 27 (1/26) | -0.10 | -0.42 | +0.064 [-0.296, +0.424] | +1.86 | 44 | 1.26 | -2.06 | 4 | 32 | +0.88 vs -5.29 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 316 / 131 | 28 (1/27) | -0.70 | -1.03 | +0.056 [-0.327, +0.438] | +1.65 | 46 | 1.02 | -2.24 | 0 | 32 | -0.31 vs -5.29 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 122 / 98 | 25 (1/24) | -1.21 | -1.35 | -0.038 [-0.351, +0.276] | +1.56 | 33 | 1.18 | -2.16 | 0 | 32 | -5.62 vs -5.29 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 346 / 297 | 30 (1/29) | -0.52 | -0.71 | +0.024 [-0.379, +0.426] | +1.51 | 34 | 1.65 | -2.01 | 6 | 32 | -5.37 vs -5.29 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 111 / 47 | 23 (1/22) | -0.49 | -0.62 | +0.088 [-0.268, +0.445] | +1.40 | 38 | 1.42 | -1.91 | 1 | 32 | +5.64 vs -5.29 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 409 / 225 | 28 (1/27) | -0.31 | -0.45 | +0.106 [-0.310, +0.522] | +1.40 | 38 | 1.53 | -1.88 | 3 | 32 | +1.88 vs -5.29 |
| `M18` EMA9/21 Pullback | GAGAL | 550 / 456 | 31 (1/30) | -0.58 | -0.92 | -0.008 [-0.359, +0.343] | +1.40 | 28 | 1.92 | -1.54 | 124 | 32 | -4.75 vs -5.29 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 210 / 175 | 27 (1/26) | -0.81 | -1.22 | +0.112 [-0.330, +0.553] | +1.27 | 28 | 1.85 | -2.10 | 30 | 32 | +5.43 vs -5.29 |
| `M127` Slingshot Bullish | BELUM CUKUP | 115 / 94 | 21 (1/20) | -1.78 | -2.29 | -0.104 [-0.494, +0.286] | +1.06 | 17 | 1.91 | -2.64 | 26 | 32 | -5.67 vs -5.29 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 208 / 113 | 27 (1/26) | -1.30 | -1.76 | -0.084 [-0.434, +0.265] | +0.99 | 33 | 1.27 | -2.50 | 12 | 32 | -5.15 vs -5.29 |
| `M137` Livermore System | BELUM CUKUP | 197 / 102 | 29 (1/28) | -1.47 | -1.86 | +0.017 [-0.381, +0.414] | +0.95 | 37 | 1.20 | -2.81 | 4 | 32 | +5.71 vs -5.29 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 71 / 45 | 20 (1/19) | -0.71 | -0.96 | -0.010 [-0.400, +0.380] | +0.93 | 39 | 1.23 | -1.46 | 0 | 32 | -0.22 vs -5.29 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 64 / 50 | 22 (1/21) | -0.70 | -1.09 | -0.078 [-0.504, +0.349] | +0.91 | 28 | 1.96 | -2.18 | 12 | 32 | -3.24 vs -5.29 |
| `M08` SMA20 + SMA200 | GAGAL | 311 / 222 | 29 (1/28) | -1.01 | -1.33 | -0.038 [-0.459, +0.382] | +0.90 | 31 | 1.46 | -2.11 | 26 | 32 | -0.06 vs -5.29 |
| `M01` Bollinger Band + RSI | BELUM CUKUP | 141 / 34 | 26 (1/25) | -0.43 | -0.43 | -0.225 [-0.941, +0.491] | +0.81 | 49 | 0.95 | -1.87 | 0 | 32 | -5.76 vs -5.29 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 408 / 211 | 27 (1/26) | -1.43 | -1.43 | +0.008 [-0.361, +0.378] | +0.79 | 41 | 1.04 | -2.98 | 0 | 32 | -2.98 vs -5.29 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

