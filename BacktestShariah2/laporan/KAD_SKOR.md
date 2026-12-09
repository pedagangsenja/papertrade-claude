# Kad skor keputusan (satu jawapan)

Dijana 2026-12-09 oleh `standard/kad_skor.py` (Actions `analisis.yml`). Gate: `standard/SPEC_KAD_SKOR.md` (pradaftar 2026-11-06; pindaan 2026-11-07). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Tiada kaedah lulus. Kematangan paling awal ~2027-05-05 dan ≥ 10 hari beli dalam setiap rejim (kini ON 1, OFF 36; bergantung pasaran); portfolio lawan SPUS pada MDD -10% ~2027-04-12

**Tindakan hari ini:** JANGAN guna wang sebenar: tiada kaedah TERBUKTI. Papertrade C dan Lejar terus mengumpul data. Rejim OFF sejak 2026-10-16 (37 sesi): saham momentum paling terjejas dalam fasa ini; data hari ini dikira dalam baldi OFF.

Penyebut: **68,597 posisi LANGSUNG** Lejar Penuh lorong 1 merentas 229 kaedah, 37 hari beli (rejim ON 1, OFF 36); 36,141 posisi isian bina semula dan 193 posisi dengan data harga dikuarantin tidak dikira (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). Harga pada tutup 2026-12-08.

| Status | Bilangan |
|---|---|
| NEGATIF | 0 |
| GAGAL | 81 |
| BELUM CUKUP | 148 |
| CALON | 0 |
| TERBUKTI | 0 |

## Bila keputusan boleh dibuat

- **G1 kematangan:** ≥ 143 hari beli langsung (ada 37) **dan** ≥ 10 dalam rejim ON (ada 1) **dan** ≥ 10 dalam rejim OFF (ada 36). Rejim ON = QQQ > SMA50 dan SMA10 > SMA20. Paling awal ~2027-05-05 jika rejim ON muncul cukup lama; jika pasaran kekal OFF, G1 menunggu.
- **G6 portfolio:** 126 sesi lorong T4 (paling lama 37); ~2027-04-12. Dibanding dengan SPUS **pada MDD -10%** (toleransi anda), bukan pada MDD SPUS penuh.

## 20 kaedah teratas ikut lift masuk (calon, BUKAN pangkat sehingga status berubah)

| Kaedah | Status | Posisi / tutup | Hari beli (ON/OFF) | Jangkaan % | Jika henti tergelincir % | Buku harian % [95%] | Lift masuk | Menang % | Payoff | tanpa5 | Hari-0 | T4 sesi | T4 pada MDD -10% vs SPUS |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | BELUM CUKUP | 64 / 59 | 21 (1/20) | -0.66 | -0.92 | +0.380 [-0.454, +1.214] | +3.07 | 41 | 1.13 | -1.87 | 1 | 37 | +1.96 vs -8.05 |
| `M146` 3-Bar Momentum Pattern | BELUM CUKUP | 93 / 55 | 28 (1/27) | +0.81 | +0.33 | +0.171 [-0.156, +0.498] | +2.69 | 41 | 1.80 | -0.70 | 5 | 37 | +7.90 vs -8.05 |
| `M142` Pecahan volum dari dasar (底部 | BELUM CUKUP | 66 / 17 | 21 (0/21) | +0.13 | -0.07 | +0.044 [-0.391, +0.479] | +2.31 | 53 | 0.91 | -1.37 | 0 | 35 | -0.61 vs -7.30 |
| `M41` FW Penyatuan Mingguan | BELUM CUKUP | 80 / 16 | 8 (0/8) | -0.34 | -0.59 | +0.069 [-0.274, +0.412] | +2.06 | 50 | 0.91 | -1.74 | 0 | 36 | -2.93 vs -7.55 |
| `M117` Landry Pullback (high 2 bula | BELUM CUKUP | 177 / 52 | 27 (1/26) | +0.31 | +0.15 | +0.088 [-0.185, +0.362] | +1.86 | 38 | 1.77 | -1.77 | 1 | 37 | -1.22 vs -8.05 |
| `M93` Bollinger Kaedah II: %b + MF | BELUM CUKUP | 312 / 141 | 33 (1/32) | -0.50 | -0.81 | +0.037 [-0.270, +0.345] | +1.84 | 41 | 1.29 | -2.35 | 4 | 37 | +4.21 vs -8.05 |
| `M80` Radge Saluran Purata Bergera | BELUM CUKUP | 394 / 142 | 33 (1/32) | -0.71 | -0.99 | +0.048 [-0.277, +0.372] | +1.54 | 41 | 1.20 | -2.33 | 0 | 37 | -2.30 vs -8.05 |
| `M15` Break & Retest + Henti ATR | BELUM CUKUP | 412 / 341 | 36 (1/35) | -0.63 | -0.79 | +0.015 [-0.336, +0.365] | +1.51 | 32 | 1.73 | -2.23 | 6 | 37 | -4.57 vs -8.05 |
| `M158` Doubly Adaptive Profit Targe | BELUM CUKUP | 443 / 254 | 34 (1/33) | -0.43 | -0.56 | +0.081 [-0.270, +0.431] | +1.45 | 35 | 1.68 | -2.10 | 4 | 37 | +3.22 vs -8.05 |
| `M118` Expansion Pivot (Cooper) | BELUM CUKUP | 122 / 61 | 28 (1/27) | -1.24 | -1.39 | +0.037 [-0.283, +0.356] | +1.41 | 36 | 1.25 | -2.87 | 1 | 37 | +2.22 vs -8.05 |
| `M25` VWAP Wave (proksi harian) | BELUM CUKUP | 256 / 213 | 33 (1/32) | -0.75 | -1.11 | +0.089 [-0.284, +0.462] | +1.34 | 26 | 2.07 | -1.99 | 36 | 37 | +6.69 vs -8.05 |
| `M18` EMA9/21 Pullback | GAGAL | 646 / 549 | 37 (1/36) | -0.54 | -0.90 | -0.008 [-0.310, +0.295] | +1.26 | 26 | 2.21 | -1.56 | 135 | 37 | -9.02 vs -8.05 |
| `M77` Undercut & Rally pada Purata | BELUM CUKUP | 75 / 57 | 28 (1/27) | -0.54 | -0.97 | -0.052 [-0.416, +0.313] | +1.09 | 27 | 2.24 | -2.02 | 12 | 37 | -2.33 vs -8.05 |
| `M150` Trend Bar Failure (Brooks) | BELUM CUKUP | 148 / 117 | 31 (1/30) | -1.38 | -1.51 | -0.074 [-0.340, +0.193] | +1.07 | 28 | 1.39 | -2.27 | 1 | 37 | -5.67 vs -8.05 |
| `M127` Slingshot Bullish | BELUM CUKUP | 122 / 101 | 24 (1/23) | -1.69 | -2.19 | -0.085 [-0.417, +0.248] | +0.98 | 17 | 2.17 | -2.65 | 29 | 37 | -5.38 vs -8.05 |
| `M100` Bulkowski Segi Empat & Segi  | BELUM CUKUP | 74 / 47 | 22 (1/21) | -0.56 | -0.80 | +0.003 [-0.322, +0.328] | +0.88 | 47 | 0.95 | -1.27 | 0 | 37 | -0.43 vs -8.05 |
| `M31` Band Walk (BB 20/2) | BELUM CUKUP | 435 / 262 | 32 (1/31) | -1.48 | -1.48 | -0.003 [-0.317, +0.312] | +0.82 | 40 | 1.10 | -3.09 | 0 | 37 | -2.88 vs -8.05 |
| `M137` Livermore System | BELUM CUKUP | 213 / 112 | 34 (1/33) | -1.18 | -1.56 | +0.024 [-0.310, +0.357] | +0.79 | 37 | 1.28 | -2.66 | 4 | 37 | +3.21 vs -8.05 |
| `M119` 180 Bullish (Cooper) | BELUM CUKUP | 242 / 139 | 31 (1/30) | -1.43 | -1.92 | -0.081 [-0.384, +0.223] | +0.74 | 28 | 1.56 | -2.75 | 16 | 37 | -7.76 vs -8.05 |
| `M32` Momentum Burst | BELUM CUKUP | 85 / 56 | 24 (1/23) | -0.88 | -1.37 | +0.035 [-0.487, +0.558] | +0.74 | 29 | 1.88 | -2.90 | 12 | 37 | -3.73 vs -8.05 |

## Cara membaca

- **Satu status sahaja yang bermakna untuk wang sebenar: TERBUKTI.**
- **Lift masuk** = adakah kaedah memilih saham lebih baik daripada saham lain yang Lejar beli pada hari sama dan tahap turun-naik sama, diukur 10 sesi (bebas peraturan keluar). Disahkan plasebo: `laporan/PLASEBO_GATE.md`.
- **Buku harian** = pulangan harian purata jika setiap isyarat kaedah itu diberi modal sama dan keluar ikut peraturannya sendiri. Selang 95% Newey-West mengambil kira bahawa semua posisi bergerak bersama pasaran.
- **Jika henti tergelincir** = jangkaan jika setiap keluar henti intrahari diisi pada titik tengah antara paras henti dan harga rendah hari itu (Lejar mengandaikan isian tepat pada henti; rendah hari itu di bawah henti pada ~95% kes). Maklumat sahaja: anggaran kos realistik pelaksanaan, bukan gate.
- Menang % sentiasa dibaca bersama payoff: `X10` menang 94.1% dengan jangkaan negatif.
- `tanpa5` = jangkaan selepas membuang 5% posisi terbaik. Negatif bermaksud kelebihan hidup dalam ekor kanan.
- Jangan ubah ambang gate selepas melihat data. Ia dikunci oleh ujian unit.

