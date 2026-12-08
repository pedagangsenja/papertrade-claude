# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-07):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 150 · GAGAL 79 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-08 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-07; 229 kaedah; 36 hari beli langsung (rejim ON 1, OFF 35). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-30 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = +0.045 (p = 0.501). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **64.2** | 78 | 76 | 61 | 95 | BELUM CUKUP | 28 | 93/54 | +0.58 | 37 | +7.91 | +1.13 | 3.1 | +0.97 | +2.69 | 1.56 |
| 2 | `N202X36` RSI2<10 dalam trend naik x X36 | **60.7** | 96 | 88 | 50 | 70 | BELUM CUKUP | 13 | 130/26 | +2.12 | 17 | +1.84 | +0.74 | 1.4 | +0.55 | – | – |
| 3 | `M48` Cooper 1-2-3-4 | **58.5** | 68 | 64 | 56 | 83 | BELUM CUKUP | 26 | 95/35 | +0.15 | 37 | +11.08 | +1.93 | 2.2 | +0.59 | -0.49 | 1.07 |
| 4 | `M74` Lulus Baharu Trend Template Mi | **58.4** | 64 | 68 | 57 | 63 | BELUM CUKUP | 36 | 133/92 | -0.55 | 37 | +5.40 | +0.73 | 3.1 | +0.17 | +0.18 | 0.23 |
| 5 | `M151` Outside Bar Failure | **58.2** | 60 | 76 | 56 | 59 | BELUM CUKUP | 32 | 175/98 | -0.64 | 37 | +6.98 | +1.74 | 1.4 | +0.09 | -0.18 | 0.14 |
| 6 | `N204X36` Undur RSI2, gap 2%, RSI silang | **57.8** | 96 | 91 | 48 | 70 | BELUM CUKUP | 8 | 19/3 | +2.29 | 12 | +6.61 | +2.62 | 1.1 | +1.30 | – | – |
| 7 | `M25` VWAP Wave (proksi harian) | **57.8** | 59 | 68 | 60 | 67 | BELUM CUKUP | 32 | 251/208 | -0.80 | 37 | +6.74 | +0.84 | 3.9 | +0.45 | +1.34 | 1.96 |
| 8 | `M70` Pecahan Hari Dalam | **56.0** | 63 | 63 | 55 | 51 | BELUM CUKUP | 36 | 628/543 | -0.61 | 37 | +1.87 | +0.32 | 2.5 | -0.16 | -1.13 | -0.32 |
| 9 | `M23` Breitstein Kapitulasi + Kesina | **55.9** | 65 | 58 | 62 | 46 | BELUM CUKUP | 30 | 145/116 | -0.46 | 37 | +0.76 | +0.11 | 3.3 | +0.83 | +0.23 | 2.44 |
| 10 | `M46` Jurang Naik Boleh Beli (Buyabl | **54.3** | 56 | 71 | 50 | 65 | BELUM CUKUP | 17 | 43/29 | -1.08 | 37 | +4.19 | +0.85 | 1.6 | +0.17 | +0.53 | 0.25 |
| 11 | `M133` Bull Hook (Crabel) | **54.2** | 56 | 59 | 60 | 60 | BELUM CUKUP | 21 | 64/55 | -0.74 | 37 | +2.12 | +0.35 | 3.1 | +0.89 | +3.20 | 5.55 |
| 12 | `M158` Doubly Adaptive Profit Targets | **53.7** | 64 | 48 | 60 | 46 | BELUM CUKUP | 33 | 434/250 | -0.38 | 37 | +2.71 | +0.25 | 4.5 | +0.48 | +1.45 | 0.87 |
| 13 | `M10` EMA3 + CCI + MACD | **53.2** | 50 | 61 | 55 | 58 | BELUM CUKUP | 30 | 170/89 | -1.35 | 37 | +11.90 | +1.81 | 2.5 | +0.03 | +0.24 | 0.07 |
| 14 | `M104` High Tight Flag / Power Play | **52.6** | 91 | 95 | 49 | 85 | BELUM CUKUP | 2 | 2/0 | +18.74 | 22 | +4.04 | +10.00 | 0.1 | +2.48 | – | 8.88 |
| 15 | `M145` Yum-Yum Continuation | **52.4** | 46 | 63 | 55 | 57 | BELUM CUKUP | 29 | 327/117 | -1.31 | 37 | +4.17 | +1.08 | 1.6 | +0.00 | +0.62 | 0.00 |
| 16 | `M51` O'Neil Cawan & Pemegang | **52.2** | 100 | 77 | 44 | 85 | BELUM CUKUP | 2 | 3/1 | +5.81 | 27 | +1.49 | +0.91 | 0.6 | +1.56 | – | 5.26 |
| 17 | `M93` Bollinger Kaedah II: %b + MFI | **52.0** | 61 | 49 | 58 | 35 | BELUM CUKUP | 32 | 302/137 | -0.41 | 37 | +4.21 | +0.44 | 4.1 | +0.28 | +1.84 | 0.33 |
| 18 | `M35` Pocket Pivot Morales & Kacher | **51.8** | 66 | 48 | 56 | 27 | BELUM CUKUP | 34 | 435/361 | -0.38 | 37 | -0.40 | -0.04 | 5.7 | +0.08 | +0.65 | 0.32 |
| 19 | `M137` Livermore System | **51.6** | 45 | 57 | 56 | 61 | BELUM CUKUP | 33 | 211/108 | -1.45 | 37 | +3.58 | +0.61 | 2.3 | +0.06 | +0.77 | 0.09 |
| 20 | `M117` Landry Pullback (high 2 bulan) | **51.5** | 69 | 39 | 58 | 39 | BELUM CUKUP | 26 | 176/51 | +0.28 | 37 | -1.44 | -0.12 | 6.3 | +0.65 | +1.95 | 0.57 |
| 21 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.2** | 86 | 90 | 51 | 85 | BELUM CUKUP | 1 | 1/0 | +16.66 | 6 | +1.43 | +2.53 | 0.3 | +3.43 | – | 7.34 |
| 22 | `M132` Ascending Scallop (Bulkowski) | **50.8** | 43 | 62 | 54 | 51 | BELUM CUKUP | 25 | 107/57 | -1.64 | 37 | +6.79 | +0.88 | 3.3 | +0.11 | -0.49 | 0.58 |
| 23 | `M12` Parabolic SAR | **50.7** | 42 | 63 | 52 | 52 | BELUM CUKUP | 36 | 626/365 | -1.78 | 37 | +5.13 | +0.78 | 2.9 | -0.47 | -0.76 | -0.88 |
| 24 | `M118` Expansion Pivot (Cooper) | **50.5** | 45 | 50 | 55 | 73 | BELUM CUKUP | 27 | 120/59 | -1.47 | 37 | +2.58 | +0.31 | 4.2 | +0.17 | +1.41 | 0.47 |
| 25 | `N68X36` Bullish engulfing + EMA21 → ke | **50.5** | 47 | 52 | 49 | 70 | BELUM CUKUP | 22 | 219/80 | -1.23 | 24 | +3.73 | +0.42 | 4.1 | -0.32 | – | – |
| 26 | `M33` Supertrend + SMA10 | **50.3** | 36 | 60 | 56 | 72 | BELUM CUKUP | 30 | 246/135 | -2.12 | 37 | +7.84 | +1.08 | 2.8 | +0.12 | +0.50 | 0.50 |
| 27 | `M131` Ross Hook (Joe Ross) | **50.2** | 55 | 51 | 57 | 25 | BELUM CUKUP | 32 | 302/174 | -0.98 | 37 | +1.77 | +0.20 | 4.3 | +0.14 | +0.57 | 0.27 |
| 28 | `M54` IBD Power Trend | **50.2** | 45 | 53 | 53 | 54 | BELUM CUKUP | 30 | 255/150 | -1.59 | 37 | +5.03 | +0.48 | 5.3 | -0.27 | +0.05 | -0.46 |
| 29 | `M138` 直升机空中加油 (Helikopter isi minyak | **50.0** | 64 | 69 | 30 | 28 | BELUM CUKUP | 6 | 6/0 | -0.24 | 30 | +0.63 | +0.28 | 0.8 | -0.17 | – | -0.30 |
| 30 | `M45` High 52 Minggu (George & Hwang | **49.5** | 44 | 44 | 36 | 85 | BELUM CUKUP | 2 | 6/1 | -1.37 | 26 | -0.82 | -0.38 | 0.9 | +0.67 | – | 1.44 |
| 31 | `M07` Qullamaggie Breakout | **49.4** | 36 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 37 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 32 | `M100` Bulkowski Segi Empat & Segi Ti | **49.3** | 58 | 48 | 52 | 24 | BELUM CUKUP | 22 | 74/47 | -0.49 | 37 | -0.44 | -0.05 | 3.8 | +0.05 | +0.88 | 0.19 |
| 33 | `N37X17` Gap and go → keluar bila adx14 | **49.3** | 46 | 48 | 46 | 70 | BELUM CUKUP | 20 | 125/61 | -1.29 | 24 | +4.38 | +0.51 | 3.4 | -0.48 | – | – |
| 34 | `M84` Jarak purata bergerak MAD 21/2 | **49.1** | 45 | 31 | 42 | 55 | BELUM CUKUP | 2 | 111/50 | -1.10 | 26 | -0.96 | -0.11 | 6.4 | -0.01 | – | -0.02 |
| 35 | `M124` 'Last' Stochastic Technique (C | **48.8** | 38 | 56 | 53 | 53 | BELUM CUKUP | 35 | 580/374 | -2.10 | 37 | +4.81 | +0.55 | 3.7 | -0.35 | -0.49 | -0.77 |
| 36 | `M37` Weinstein Peringkat 2 | **48.8** | 57 | 60 | 33 | 15 | BELUM CUKUP | 5 | 11/1 | -0.39 | 31 | -0.07 | -0.01 | 1.6 | -0.04 | – | -0.06 |
| 37 | `M142` Pecahan volum dari dasar (底部放量 | **48.7** | 61 | 33 | 47 | 57 | BELUM CUKUP | 20 | 61/16 | +0.03 | 35 | -0.61 | -0.07 | 3.8 | +0.19 | +2.31 | 0.27 |
| 38 | `M27` Price Action 4 Tiang | **48.7** | 44 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/530 | -1.30 | 37 | -4.16 | -0.81 | 3.6 | -0.23 | – | -0.69 |
| 39 | `M56` Gray & Vogel Momentum Lancar ( | **48.7** | 19 | 29 | 26 | 15 | BELUM CUKUP | 1 | 5/1 | -3.64 | 6 | -2.84 | -0.43 | 3.6 | -0.39 | – | -2.10 |
| 40 | `N124X15` Episodic pivot gap 8-10% → eko | **48.6** | 72 | 32 | 34 | 70 | BELUM CUKUP | 16 | 63/0 | +0.76 | 24 | -0.54 | -0.04 | 5.6 | -0.15 | – | – |
| 41 | `N42X14` Lonjakan volum 2x → keluar bil | **48.5** | 54 | 35 | 49 | 70 | BELUM CUKUP | 22 | 269/122 | -0.66 | 24 | +0.67 | +0.05 | 5.8 | -0.38 | – | – |
| 42 | `N64X17` Episodic pivot → keluar bila a | **48.2** | 48 | 40 | 43 | 70 | BELUM CUKUP | 16 | 75/28 | -0.89 | 24 | +0.09 | +0.01 | 3.3 | -0.40 | – | – |
| 43 | `M39` Radge Pecahan Bollinger 100 ha | **48.1** | 34 | 60 | 53 | 54 | BELUM CUKUP | 31 | 272/78 | -2.42 | 37 | +7.40 | +1.13 | 2.3 | -0.21 | -0.41 | -0.35 |
| 44 | `M129` Wick Play | **48.0** | 41 | 53 | 46 | 38 | BELUM CUKUP | 14 | 34/16 | -1.72 | 37 | +3.75 | +0.66 | 2.5 | -0.05 | – | -0.13 |
| 45 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.8** | 27 | 18 | 42 | 19 | BELUM CUKUP | 2 | 73/49 | -2.20 | 36 | -8.85 | -0.79 | 9.1 | +0.06 | – | 0.14 |
| 46 | `M30` BB Free Bar + Himpitan 50/2.5 | **47.6** | 49 | 38 | 57 | 37 | BELUM CUKUP | 27 | 240/136 | -1.15 | 37 | +2.66 | +0.24 | 5.8 | +0.27 | +0.35 | 0.44 |
| 47 | `M77` Undercut & Rally pada Purata B | **47.5** | 55 | 46 | 49 | 19 | BELUM CUKUP | 27 | 74/56 | -0.92 | 37 | -1.98 | -0.24 | 3.7 | -0.49 | +1.08 | -0.50 |
| 48 | `M41` FW Penyatuan Mingguan | **47.3** | 50 | 30 | 45 | 38 | BELUM CUKUP | 8 | 80/15 | -0.56 | 36 | -3.45 | -0.29 | 6.2 | +0.37 | +2.06 | 0.50 |
| 49 | `N51X16` BB squeeze + Supertrend → kelu | **47.2** | 55 | 47 | 34 | 30 | BELUM CUKUP | 16 | 30/5 | -0.42 | 24 | -1.19 | -0.14 | 4.3 | -0.81 | – | – |
| 50 | `M96` Momo India: Ranking Sharpe 3/6 | **47.0** | 17 | 15 | 20 | 15 | BELUM CUKUP | 2 | 13/6 | -4.83 | 26 | -7.21 | -0.88 | 7.3 | -1.82 | – | -8.00 |
| 51 | `N65X36` Gap 4% + volum + hampir 52w →  | **46.9** | 49 | 31 | 37 | 70 | BELUM CUKUP | 11 | 42/6 | -0.69 | 24 | -0.90 | -0.12 | 3.2 | -0.42 | – | – |
| 52 | `M80` Radge Saluran Purata Bergerak  | **46.7** | 53 | 32 | 58 | 32 | BELUM CUKUP | 32 | 370/139 | -0.67 | 37 | -2.51 | -0.23 | 6.0 | +0.32 | +1.54 | 0.38 |
| 53 | `N37X36` Gap and go → keluar selepas DU | **46.5** | 36 | 43 | 44 | 70 | BELUM CUKUP | 20 | 122/56 | -1.82 | 24 | +2.97 | +0.39 | 3.3 | -0.65 | – | – |
| 54 | `N64X14` Episodic pivot → keluar bila r | **46.4** | 39 | 38 | 43 | 70 | BELUM CUKUP | 16 | 74/27 | -1.46 | 24 | +0.05 | +0.01 | 3.0 | -0.43 | – | – |
| 55 | `M94` Pecutan Momentum (Chen, Yu & W | **46.4** | 8 | 7 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -6.23 | 26 | -14.31 | -0.66 | 12.4 | -0.56 | – | -1.65 |
| 56 | `N65X14` Gap 4% + volum + hampir 52w →  | **46.3** | 39 | 35 | 38 | 70 | BELUM CUKUP | 11 | 42/13 | -1.69 | 24 | +0.84 | +0.10 | 3.4 | -0.59 | – | – |
| 57 | `M21` Marius 3 Persediaan (Pecahan+J | **46.3** | 41 | 51 | 42 | 15 | BELUM CUKUP | 11 | 16/9 | -1.48 | 29 | -0.93 | -0.29 | 2.0 | -0.02 | – | -0.02 |
| 58 | `N64X36` Episodic pivot → keluar selepa | **45.7** | 40 | 34 | 42 | 61 | BELUM CUKUP | 16 | 74/21 | -1.18 | 24 | -0.76 | -0.09 | 3.6 | -0.41 | – | – |
| 59 | `M38` Darvas Kotak | **45.4** | 35 | 24 | 39 | 39 | BELUM CUKUP | 7 | 35/3 | -1.61 | 36 | -2.83 | -0.24 | 7.6 | +0.26 | – | 0.79 |
| 60 | `N68X16` Bullish engulfing + EMA21 → ke | **45.2** | 43 | 36 | 49 | 30 | BELUM CUKUP | 22 | 220/112 | -1.17 | 24 | -0.53 | -0.04 | 6.4 | -0.43 | – | – |
| 61 | `M87` IBD Tapak Menaik | **45.1** | 38 | 36 | 42 | 15 | BELUM CUKUP | 10 | 13/9 | -2.82 | 37 | -2.66 | -0.34 | 4.8 | -0.10 | – | -0.23 |
| 62 | `M128` Inventory Retracement Bar (IRB | **45.0** | 51 | 37 | 54 | 16 | BELUM CUKUP | 33 | 248/183 | -1.01 | 37 | -1.47 | -0.13 | 7.2 | -0.20 | +0.37 | -0.74 |
| 63 | `N51X36` BB squeeze + Supertrend → kelu | **45.0** | 45 | 39 | 34 | 30 | BELUM CUKUP | 16 | 31/8 | -0.84 | 24 | -2.56 | -0.30 | 4.8 | -1.00 | – | – |
| 64 | `M130` 多方炮 (dua lilin hijau mengapit  | **45.0** | 42 | 29 | 42 | 21 | BELUM CUKUP | 10 | 16/5 | -1.18 | 35 | -0.80 | -0.08 | 4.7 | +0.23 | – | 0.19 |
| 65 | `M157` Consolidation Pivot Breakout ( | **45.0** | 34 | 40 | 33 | 15 | BELUM CUKUP | 8 | 10/4 | -1.76 | 34 | -1.44 | -0.42 | 1.9 | -0.63 | – | -1.03 |
| 66 | `M153` Range Leader | **44.7** | 52 | 37 | 51 | 17 | BELUM CUKUP | 36 | 2012/1736 | -0.63 | 37 | -3.00 | -0.23 | 8.7 | -0.63 | +0.65 | -3.46 |
| 67 | `M149` 3-Step Pullback | **44.6** | 43 | 41 | 56 | 16 | BELUM CUKUP | 33 | 290/122 | -1.43 | 37 | +1.88 | +0.16 | 6.4 | +0.08 | -0.13 | 0.05 |
| 68 | `M120` Reversal New Highs | **44.6** | 45 | 35 | 45 | 15 | BELUM CUKUP | 15 | 24/14 | -1.57 | 37 | -3.00 | -0.46 | 3.9 | -0.17 | – | -0.74 |
| 69 | `M64` O'Neil Tiga Minggu Ketat | **44.6** | 24 | 22 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.59 | 37 | -3.51 | -0.75 | 3.5 | -1.21 | – | -10.75 |
| 70 | `M115` Bow Tie (Landry) | **44.4** | 37 | 34 | 48 | 14 | BELUM CUKUP | 12 | 37/31 | -2.39 | 37 | -4.41 | -0.46 | 6.1 | -0.01 | -0.26 | -0.05 |
| 71 | `M89` Chande 65sma-3cc | **44.3** | 40 | 48 | 53 | 14 | BELUM CUKUP | 32 | 247/162 | -2.39 | 37 | +4.65 | +0.42 | 6.3 | -0.35 | -0.38 | -0.92 |
| 72 | `N50X14` Mampat + pecah volum 1.5x → ke | **44.2** | 45 | 33 | 40 | 30 | BELUM CUKUP | 19 | 63/21 | -0.54 | 24 | -5.20 | -0.37 | 7.2 | -0.74 | – | – |
| 73 | `M15` Break & Retest + Henti ATR | **44.1** | 50 | 30 | 56 | 23 | BELUM CUKUP | 35 | 409/323 | -0.72 | 37 | -7.04 | -0.46 | 8.3 | +0.03 | +1.52 | 0.07 |
| 74 | `M127` Slingshot Bullish | **44.1** | 41 | 38 | 51 | 19 | BELUM CUKUP | 24 | 122/101 | -1.63 | 37 | -5.13 | -0.53 | 5.6 | -0.46 | +0.98 | -0.50 |
| 75 | `M68` Kell Base n' Break | **44.0** | 38 | 50 | 49 | 11 | BELUM CUKUP | 23 | 72/24 | -1.88 | 37 | +1.93 | +0.24 | 3.0 | -0.01 | -1.09 | -0.06 |
| 76 | `N64X16` Episodic pivot → keluar bila s | **44.0** | 30 | 34 | 42 | 62 | BELUM CUKUP | 16 | 75/26 | -1.78 | 24 | -1.21 | -0.15 | 3.0 | -0.50 | – | – |
| 77 | `N40X16` OBV tinggi baharu + MA50 → kel | **43.8** | 45 | 27 | 52 | 30 | BELUM CUKUP | 23 | 168/83 | -0.70 | 24 | -5.16 | -0.32 | 8.3 | -0.00 | – | – |
| 78 | `M121` High 2 bull flag (Brooks) | **43.4** | 26 | 32 | 29 | 15 | BELUM CUKUP | 8 | 12/3 | -2.10 | 33 | -1.84 | -0.24 | 4.8 | -0.96 | – | -8.40 |
| 79 | `M36` Turtle 55/20 | **43.0** | 41 | 37 | 54 | 16 | BELUM CUKUP | 33 | 393/242 | -1.85 | 37 | +0.25 | +0.02 | 7.7 | -0.15 | +0.21 | -0.28 |
| 80 | `M105` Supertrend tulen | **43.0** | 37 | 41 | 55 | 15 | BELUM CUKUP | 32 | 474/247 | -2.18 | 37 | +2.47 | +0.20 | 6.1 | -0.10 | +0.00 | -0.25 |
| 81 | `M150` Trend Bar Failure (Brooks) | **42.9** | 40 | 36 | 51 | 19 | BELUM CUKUP | 30 | 146/110 | -1.39 | 37 | -5.28 | -0.54 | 5.2 | -0.55 | +1.11 | -1.73 |
| 82 | `N42X36` Lonjakan volum 2x → keluar sel | **42.9** | 40 | 30 | 45 | 30 | BELUM CUKUP | 23 | 307/204 | -1.07 | 24 | -4.42 | -0.42 | 5.8 | -0.84 | – | – |
| 83 | `M04` BB Squeeze Breakout | **42.8** | 36 | 33 | 56 | 24 | BELUM CUKUP | 28 | 169/95 | -2.07 | 37 | +0.76 | +0.07 | 5.3 | +0.19 | -0.19 | 0.26 |
| 84 | `M32` Momentum Burst | **42.8** | 44 | 28 | 53 | 19 | BELUM CUKUP | 24 | 85/54 | -1.30 | 37 | -5.15 | -0.36 | 9.0 | +0.02 | +0.74 | 0.04 |
| 85 | `M67` Rayner Teo: Ujian Ketiga pada  | **42.8** | 44 | 39 | 47 | 9 | BELUM CUKUP | 24 | 45/28 | -1.61 | 37 | -1.17 | -0.10 | 7.4 | -0.40 | -1.54 | -1.34 |
| 86 | `N66X36` 52w tinggi + pengesahan 1% → k | **42.8** | 30 | 25 | 38 | 70 | BELUM CUKUP | 15 | 54/8 | -1.70 | 23 | -2.95 | -0.35 | 3.9 | -0.46 | – | – |
| 87 | `M99` Three Line Break | **42.7** | 39 | 41 | 52 | 14 | BELUM CUKUP | 34 | 280/158 | -1.86 | 37 | +2.25 | +0.18 | 5.8 | -0.47 | -0.29 | -1.45 |
| 88 | `M111` Sistem Volatiliti Wilder | **42.5** | 37 | 42 | 54 | 13 | BELUM CUKUP | 34 | 381/187 | -2.14 | 37 | +1.67 | +0.16 | 5.3 | -0.15 | -0.61 | -0.35 |
| 89 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **42.4** | 43 | 25 | 31 | 30 | BELUM CUKUP | 15 | 150/0 | -0.92 | 24 | -4.01 | -0.52 | 4.6 | -0.49 | – | – |
| 90 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **42.2** | 31 | 38 | 38 | 18 | BELUM CUKUP | 17 | 31/17 | -1.72 | 36 | -2.23 | -0.42 | 2.4 | -0.84 | – | -5.42 |
| 91 | `M34` Carter TTM Squeeze | **42.1** | 43 | 31 | 52 | 15 | BELUM CUKUP | 30 | 134/73 | -1.65 | 37 | -2.03 | -0.16 | 6.9 | -0.22 | -0.11 | -0.48 |
| 92 | `N36X14` Pocket pivot → keluar bila rsi | **42.1** | 29 | 30 | 44 | 68 | BELUM CUKUP | 23 | 326/138 | -2.36 | 24 | -2.10 | -0.21 | 4.9 | -0.95 | – | – |
| 93 | `N33X14` Donchian20 + penapis MA200 → k | **42.0** | 30 | 31 | 46 | 30 | BELUM CUKUP | 19 | 177/77 | -3.17 | 24 | -3.18 | -0.52 | 3.6 | -0.62 | – | – |
| 94 | `M135` 3rd Watch | **41.8** | 23 | 20 | 36 | 15 | BELUM CUKUP | 9 | 15/7 | -7.23 | 37 | -4.29 | -0.51 | 4.8 | -0.76 | – | -3.84 |
| 95 | `M136` Short/Intermediate-term Low (L | **41.7** | 35 | 40 | 51 | 17 | BELUM CUKUP | 36 | 1196/588 | -2.54 | 37 | -1.63 | -0.16 | 4.5 | -0.63 | +0.45 | -0.35 |
| 96 | `N37X16` Gap and go → keluar bila super | **41.6** | 29 | 31 | 45 | 30 | BELUM CUKUP | 20 | 121/63 | -2.14 | 24 | -1.29 | -0.18 | 3.8 | -0.63 | – | – |
| 97 | `N37X14` Gap and go → keluar bila rsi14 | **41.6** | 29 | 28 | 46 | 39 | BELUM CUKUP | 19 | 120/58 | -2.07 | 24 | -2.24 | -0.17 | 5.8 | -0.48 | – | – |
| 98 | `M05` MACD Divergence + Pengesahan | **41.5** | 33 | 34 | 40 | 21 | BELUM CUKUP | 21 | 48/21 | -3.50 | 37 | -3.42 | -0.43 | 3.4 | -1.03 | -1.47 | -1.42 |
| 99 | `N124X36` Episodic pivot gap 8-10% → kel | **41.5** | 29 | 26 | 41 | 30 | BELUM CUKUP | 16 | 65/31 | -1.83 | 24 | -5.55 | -0.47 | 6.0 | -0.75 | – | – |
| 100 | `M44` Tapak Rata IBD | **41.5** | 24 | 34 | 31 | 15 | BELUM CUKUP | 12 | 14/8 | -3.82 | 37 | -5.46 | -0.88 | 4.1 | -1.44 | – | -20.36 |
| 101 | `N22X36` BB pecah atas + RSI → keluar s | **41.4** | 27 | 32 | 50 | 30 | BELUM CUKUP | 22 | 206/96 | -2.70 | 24 | -4.40 | -0.38 | 5.7 | -0.29 | – | – |
| 102 | `M144` Screw Bar | **41.4** | 15 | 26 | 35 | 15 | BELUM CUKUP | 9 | 31/27 | -5.08 | 35 | -8.68 | -0.96 | 4.3 | -1.10 | – | -1.24 |
| 103 | `N36X16` Pocket pivot → keluar bila sup | **41.2** | 29 | 33 | 45 | 30 | BELUM CUKUP | 23 | 335/211 | -1.92 | 24 | -2.84 | -0.26 | 4.9 | -0.91 | – | – |
| 104 | `M116` 2/20 EMA Breakout (Landry) | **41.0** | 42 | 30 | 52 | 14 | BELUM CUKUP | 36 | 801/627 | -1.06 | 37 | -3.37 | -0.25 | 9.0 | -0.47 | -0.18 | -1.82 |
| 105 | `M49` Ichimoku (Tutup Atas Awan + Te | **41.0** | 38 | 36 | 50 | 13 | BELUM CUKUP | 36 | 442/293 | -1.89 | 37 | -3.75 | -0.33 | 4.9 | -0.75 | -0.62 | -0.95 |
| 106 | `M126` Hidden Smash Day (beli, Larry  | **41.0** | 28 | 28 | 37 | 15 | BELUM CUKUP | 14 | 22/12 | -3.16 | 36 | -6.05 | -0.73 | 5.7 | -0.77 | – | -0.79 |
| 107 | `M55` Guppy GMMA | **40.9** | 41 | 30 | 51 | 13 | BELUM CUKUP | 33 | 368/224 | -1.42 | 37 | -4.83 | -0.42 | 6.5 | -0.51 | -0.51 | -1.09 |
| 108 | `M152` Spike & Ledge | **40.8** | 34 | 38 | 44 | 15 | BELUM CUKUP | 29 | 87/16 | -2.57 | 37 | -0.41 | -0.03 | 5.6 | -0.53 | +0.07 | -1.23 |
| 109 | `M88` O'Neil Shakeout +3 | **40.8** | 34 | 34 | 48 | 16 | BELUM CUKUP | 28 | 140/92 | -4.05 | 37 | -2.86 | -0.18 | 9.2 | -0.79 | +0.26 | -1.15 |
| 110 | `N48X36` Inside day pecah → keluar sele | **40.8** | 35 | 24 | 45 | 30 | BELUM CUKUP | 23 | 534/397 | -0.62 | 24 | -10.56 | -1.00 | 6.2 | -0.91 | – | – |
| 111 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **40.7** | 42 | 27 | 53 | 16 | BELUM CUKUP | 36 | 1431/1352 | -0.23 | 37 | -9.63 | -0.79 | 7.8 | -0.36 | +0.20 | -1.98 |
| 112 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **40.6** | 32 | 39 | 49 | 13 | BELUM CUKUP | 32 | 164/71 | -3.36 | 37 | +1.21 | +0.11 | 5.5 | -0.68 | -0.44 | -2.06 |
| 113 | `M26` Garis Trend Undur 3 Sentuhan + | **40.6** | 39 | 28 | 49 | 16 | BELUM CUKUP | 29 | 115/81 | -0.90 | 37 | -7.61 | -0.75 | 5.7 | -0.59 | +0.17 | -0.72 |
| 114 | `N33X36` Donchian20 + penapis MA200 → k | **40.6** | 26 | 26 | 44 | 30 | BELUM CUKUP | 18 | 137/57 | -3.17 | 24 | -4.76 | -0.55 | 4.5 | -0.65 | – | – |
| 115 | `M107` Golden Cross SMA50/200 | **40.4** | 29 | 36 | 46 | 17 | BELUM CUKUP | 26 | 58/16 | -1.97 | 37 | -2.20 | -0.21 | 4.7 | -0.27 | +0.62 | -0.35 |
| 116 | `M50` Elder Triple Screen | **40.3** | 40 | 28 | 52 | 16 | BELUM CUKUP | 36 | 771/577 | -1.35 | 37 | -8.78 | -0.63 | 8.0 | -0.48 | +0.19 | -0.72 |
| 117 | `N40X36` OBV tinggi baharu + MA50 → kel | **40.2** | 36 | 19 | 50 | 30 | BELUM CUKUP | 23 | 136/42 | -1.02 | 24 | -9.09 | -0.62 | 9.7 | +0.01 | – | – |
| 118 | `M125` 2-Bar Breakout | **40.1** | 37 | 34 | 49 | 12 | BELUM CUKUP | 36 | 1510/731 | -3.32 | 37 | -0.16 | -0.01 | 6.6 | -0.83 | -0.66 | -0.43 |
| 119 | `M29` EMA3 + RSI75 + Stokastik | **39.9** | 40 | 29 | 44 | 8 | BELUM CUKUP | 24 | 75/51 | -1.30 | 37 | -7.28 | -0.53 | 9.2 | -0.94 | -1.98 | -3.52 |
| 120 | `M57` Landry Trend Knockout (TKO) | **39.7** | 38 | 31 | 48 | 12 | BELUM CUKUP | 35 | 230/168 | -1.85 | 37 | -5.30 | -0.61 | 4.8 | -0.93 | -0.86 | -2.18 |
| 121 | `N42X16` Lonjakan volum 2x → keluar bil | **39.6** | 32 | 21 | 45 | 30 | BELUM CUKUP | 23 | 314/216 | -1.23 | 24 | -7.63 | -0.71 | 6.7 | -0.87 | – | – |
| 122 | `M11` NR7 Breakout + Volume | **39.5** | 39 | 25 | 50 | 15 | BELUM CUKUP | 32 | 166/125 | -0.76 | 37 | -9.46 | -0.55 | 10.7 | -0.67 | -0.05 | -0.59 |
| 123 | `M134` First Kiss After Daylight (Lan | **39.5** | 32 | 28 | 51 | 14 | BELUM CUKUP | 27 | 80/44 | -2.25 | 37 | -6.17 | -0.55 | 6.6 | -0.14 | -0.22 | -0.14 |
| 124 | `N57X36` ADX bangkit daripada <20 → kel | **39.4** | 26 | 22 | 41 | 30 | BELUM CUKUP | 19 | 87/31 | -4.29 | 24 | -3.47 | -0.42 | 4.5 | -0.76 | – | – |
| 125 | `M155` Market Cycle Strategy | **39.3** | 34 | 31 | 49 | 14 | BELUM CUKUP | 36 | 1075/718 | -3.52 | 37 | -1.93 | -0.16 | 6.2 | -0.80 | -0.24 | -2.14 |
| 126 | `M95` Nisbah Kebaharuan High 52 Ming | **39.2** | 33 | 25 | 52 | 15 | BELUM CUKUP | 28 | 152/89 | -1.62 | 37 | -8.38 | -0.67 | 8.0 | -0.28 | +0.02 | -0.51 |
| 127 | `N50X17` Mampat + pecah volum 1.5x → ke | **39.2** | 28 | 21 | 38 | 30 | BELUM CUKUP | 19 | 62/14 | -1.24 | 24 | -9.26 | -0.58 | 8.8 | -0.83 | – | – |
| 128 | `M119` 180 Bullish (Cooper) | **39.1** | 33 | 25 | 51 | 18 | BELUM CUKUP | 30 | 239/130 | -1.45 | 37 | -9.97 | -0.78 | 7.0 | -0.54 | +0.74 | -1.27 |
| 129 | `M82` Arthur Hill Rotasi Sasaran 10% | **39.0** | 43 | 20 | 53 | 18 | BELUM CUKUP | 36 | 651/353 | -1.32 | 37 | -0.06 | -0.00 | 12.0 | -0.31 | +0.66 | -1.07 |
| 130 | `M06` Minervini VCP Breakout | **39.0** | 32 | 33 | 48 | 10 | BELUM CUKUP | 30 | 104/64 | -2.89 | 37 | -3.34 | -0.36 | 5.4 | -0.66 | -1.36 | -1.48 |
| 131 | `M31` Band Walk (BB 20/2) | **38.3** | 38 | 17 | 56 | 18 | BELUM CUKUP | 31 | 434/252 | -1.42 | 37 | -4.73 | -0.29 | 10.0 | +0.01 | +0.82 | 0.01 |
| 132 | `M66` IBD Undur Pertama ke Purata 50 | **37.8** | 35 | 24 | 50 | 13 | BELUM CUKUP | 35 | 403/259 | -1.60 | 37 | -7.08 | -0.54 | 8.8 | -0.65 | -0.50 | -1.30 |
| 133 | `N22X14` BB pecah atas + RSI → keluar b | **37.7** | 21 | 21 | 46 | 30 | BELUM CUKUP | 22 | 230/93 | -3.58 | 24 | -8.23 | -0.68 | 7.1 | -0.70 | – | – |
| 134 | `N22X16` BB pecah atas + RSI → keluar b | **37.7** | 22 | 19 | 48 | 30 | BELUM CUKUP | 21 | 211/104 | -3.71 | 24 | -6.73 | -0.64 | 6.7 | -0.47 | – | – |
| 135 | `M91` Stochastic Pop (Bernstein/Stec | **37.7** | 32 | 17 | 50 | 9 | BELUM CUKUP | 21 | 44/36 | -3.66 | 37 | -3.22 | -0.20 | 9.7 | -0.05 | -1.65 | -0.17 |
| 136 | `M140` 猎豹出击 (Serangan Cheetah) | **37.5** | 25 | 21 | 40 | 14 | BELUM CUKUP | 20 | 52/32 | -3.18 | 37 | -8.65 | -0.86 | 6.2 | -1.18 | -0.31 | -1.12 |
| 137 | `M101` Bulkowski: Tiga lembah menaik | **37.4** | 28 | 15 | 52 | 25 | BELUM CUKUP | 23 | 55/29 | -1.93 | 37 | -9.00 | -0.60 | 10.4 | +0.21 | -0.87 | 0.44 |
| 138 | `M59` Anjakan Julat RSI | **37.3** | 25 | 21 | 44 | 3 | BELUM CUKUP | 17 | 40/24 | -5.69 | 37 | -4.31 | -0.41 | 6.3 | -0.53 | -3.13 | -1.51 |
| 139 | `N57X16` ADX bangkit daripada <20 → kel | **37.2** | 22 | 16 | 42 | 30 | BELUM CUKUP | 20 | 88/44 | -4.62 | 24 | -5.64 | -0.63 | 5.6 | -0.78 | – | – |
| 140 | `M79` Radge: 20% Flipper | **37.0** | 29 | 27 | 46 | 13 | BELUM CUKUP | 35 | 612/268 | -4.47 | 37 | -4.09 | -0.26 | 8.5 | -1.19 | -0.53 | -2.27 |
| 141 | `M01` Bollinger Band + RSI | **37.0** | 43 | 12 | 48 | 17 | BELUM CUKUP | 28 | 143/60 | -0.41 | 37 | -9.91 | -0.59 | 8.2 | -0.64 | +0.47 | -2.12 |
| 142 | `M141` First Thrust (Landry) | **36.8** | 12 | 5 | 35 | 15 | BELUM CUKUP | 11 | 40/20 | -5.80 | 37 | -13.71 | -0.73 | 10.5 | -1.31 | – | -4.00 |
| 143 | `M154` HOLP (High of Low Period) | **36.7** | 25 | 25 | 46 | 11 | BELUM CUKUP | 28 | 167/60 | -2.18 | 37 | -6.12 | -0.40 | 8.8 | -0.90 | -0.95 | -3.11 |
| 144 | `M122` Moving Momentum (ChartSchool) | **36.1** | 28 | 27 | 43 | 12 | BELUM CUKUP | 35 | 236/97 | -2.48 | 37 | -6.41 | -0.38 | 8.5 | -1.48 | -0.87 | -4.30 |
| 145 | `N39X36` NR7 kemudian pecah → keluar se | **34.4** | 13 | 4 | 34 | 30 | BELUM CUKUP | 14 | 61/13 | -3.48 | 23 | -12.54 | -0.83 | 10.4 | -1.16 | – | – |
| 146 | `M161` EMA 10/21 + Supertrend (10,3) | **34.3** | 27 | 15 | 53 | 18 | BELUM CUKUP | 36 | 647/440 | -1.21 | 37 | -16.11 | -0.73 | 13.8 | -0.30 | +0.67 | -0.60 |
| 147 | `M81` Bensdorp Long Trend High Momen | **34.1** | 4 | 7 | 45 | 16 | BELUM CUKUP | 13 | 431/234 | -5.13 | 37 | -21.22 | -0.80 | 18.2 | -0.90 | +0.38 | -2.37 |
| 148 | `M147` Improved Three-Bar Pullback | **32.4** | 13 | 14 | 40 | 11 | BELUM CUKUP | 23 | 140/65 | -5.20 | 37 | -14.39 | -0.68 | 12.0 | -1.52 | -1.10 | -1.27 |
| 149 | `M90` Pring KST | **31.3** | 14 | 18 | 47 | 11 | BELUM CUKUP | 33 | 135/77 | -2.95 | 37 | -14.40 | -0.72 | 14.3 | -0.94 | -1.17 | -2.89 |
| 150 | `M160` Measured Move Up | **30.0**⌈ | 52 | 68 | 62 | 85 | GAGAL | 33 | 212/160 | -0.97 | 37 | +3.96 | +0.69 | 2.4 | +0.71 | -0.00 | 3.64 |
| 151 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 76 | 49 | 48 | 46 | GAGAL | 22 | 427/264 | +1.38 | 24 | -2.42 | -0.26 | 4.5 | -0.47 | – | – |
| 152 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 50 | 66 | 50 | 70 | GAGAL | 23 | 353/228 | -0.88 | 24 | +9.39 | +1.12 | 3.3 | -0.22 | – | – |
| 153 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 53 | 70 | 45 | 53 | GAGAL | 36 | 2961/2511 | -0.90 | 37 | +6.50 | +1.06 | 3.2 | -1.26 | -0.51 | -6.52 |
| 154 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 46 | 65 | 49 | 70 | GAGAL | 22 | 187/85 | -1.40 | 24 | +3.23 | +0.72 | 1.6 | -0.28 | – | – |
| 155 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 63 | 47 | 47 | 42 | GAGAL | 23 | 669/472 | +0.11 | 24 | -1.06 | -0.08 | 5.6 | -0.58 | – | – |
| 156 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 39 | 66 | 49 | 54 | GAGAL | 36 | 1303/889 | -2.19 | 37 | +12.78 | +1.93 | 2.2 | -0.80 | -0.30 | -1.93 |
| 157 | `M102` Stockbee SLTB | **30.0**⌈ | 57 | 46 | 54 | 22 | GAGAL | 35 | 526/393 | -1.02 | 37 | +0.44 | +0.04 | 6.1 | -0.25 | +0.00 | -0.50 |
| 158 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 46 | 48 | 43 | 70 | GAGAL | 23 | 1011/877 | -0.72 | 24 | -2.24 | -0.26 | 3.4 | -1.08 | – | – |
| 159 | `M08` SMA20 + SMA200 | **30.0**⌈ | 50 | 37 | 54 | 58 | GAGAL | 34 | 331/265 | -0.93 | 37 | -3.93 | -0.73 | 3.3 | -0.22 | +0.70 | -0.45 |
| 160 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 38 | 49 | 44 | 70 | GAGAL | 23 | 313/185 | -1.86 | 24 | +4.08 | +0.44 | 3.8 | -1.00 | – | – |
| 161 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 37 | 44 | 45 | 70 | GAGAL | 23 | 385/179 | -1.70 | 24 | +0.21 | +0.03 | 3.3 | -0.88 | – | – |
| 162 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 33 | 50 | 46 | 70 | GAGAL | 21 | 169/51 | -2.44 | 24 | +0.81 | +0.17 | 2.2 | -0.46 | – | – |
| 163 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **30.0**⌈ | 37 | 49 | 39 | 70 | GAGAL | 11 | 25/3 | -1.36 | 17 | +0.52 | +0.05 | 4.3 | +0.02 | – | – |
| 164 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 47 | 36 | 52 | 30 | GAGAL | 22 | 181/85 | -0.92 | 24 | -3.66 | -0.37 | 5.0 | +0.10 | – | – |
| 165 | `M18` EMA9/21 Pullback | **30.0**⌈ | 52 | 34 | 56 | 20 | GAGAL | 36 | 634/519 | -0.53 | 37 | -8.81 | -0.90 | 5.2 | -0.03 | +1.33 | -0.09 |
| 166 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 44 | 32 | 43 | 70 | GAGAL | 19 | 311/90 | -0.51 | 24 | -4.86 | -0.44 | 6.7 | -0.93 | – | – |
| 167 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 53 | 37 | 50 | 15 | GAGAL | 31 | 181/165 | -0.52 | 37 | -5.88 | -0.58 | 6.3 | -0.63 | -0.10 | -4.28 |
| 168 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 37 | 40 | 41 | 70 | GAGAL | 15 | 50/9 | -1.34 | 17 | -2.23 | -0.30 | 3.6 | -0.22 | – | – |
| 169 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 34 | 40 | 45 | 60 | GAGAL | 23 | 367/154 | -1.69 | 24 | -1.19 | -0.16 | 3.2 | -0.84 | – | – |
| 170 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 43 | 38 | 46 | 30 | GAGAL | 23 | 939/809 | -0.52 | 24 | -7.48 | -0.54 | 5.8 | -0.73 | – | – |
| 171 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 32 | 42 | 46 | 61 | GAGAL | 20 | 155/55 | -2.41 | 24 | -0.69 | -0.09 | 3.1 | -0.50 | – | – |
| 172 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 50 | 32 | 40 | 37 | GAGAL | 21 | 334/17 | -0.26 | 24 | -5.79 | -0.43 | 7.9 | -0.71 | – | – |
| 173 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 35 | 38 | 46 | 50 | GAGAL | 23 | 539/398 | -1.35 | 24 | -2.81 | -0.27 | 5.1 | -0.77 | – | – |
| 174 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 57 | 31 | 36 | 30 | GAGAL | 23 | 181/4 | +0.15 | 24 | -5.21 | -0.57 | 5.7 | -0.73 | – | – |
| 175 | `N42X17` Lonjakan volum 2x → keluar bil | **30.0**⌈ | 46 | 26 | 49 | 46 | GAGAL | 22 | 289/139 | -0.63 | 24 | -4.49 | -0.30 | 8.0 | -0.41 | – | – |
| 176 | `N113X16` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 46 | 30 | 45 | 30 | GAGAL | 23 | 868/727 | -0.22 | 24 | -7.82 | -0.55 | 9.5 | -0.83 | – | – |
| 177 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 31 | 40 | 48 | 40 | GAGAL | 23 | 224/93 | -2.03 | 24 | -0.56 | -0.09 | 2.9 | -0.52 | – | – |
| 178 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 36 | 39 | 45 | 30 | GAGAL | 22 | 503/325 | -1.61 | 24 | -3.25 | -0.38 | 4.7 | -0.83 | – | – |
| 179 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 37 | 38 | 43 | 30 | GAGAL | 23 | 812/654 | -1.10 | 24 | -3.74 | -0.41 | 4.1 | -1.09 | – | – |
| 180 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 44 | 30 | 45 | 30 | GAGAL | 23 | 812/642 | -0.43 | 24 | -7.78 | -0.58 | 8.8 | -0.89 | – | – |
| 181 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 36 | 40 | 41 | 30 | GAGAL | 23 | 1049/776 | -1.36 | 24 | -3.75 | -0.39 | 4.7 | -1.28 | – | – |
| 182 | `M106` DMI Wilder | **30.0**⌈ | 38 | 41 | 50 | 13 | GAGAL | 32 | 205/152 | -1.81 | 37 | -2.27 | -0.30 | 3.4 | -0.67 | -0.58 | -1.50 |
| 183 | `N42X15` Lonjakan volum 2x → ekori Chan | **30.0**⌈ | 43 | 29 | 32 | 70 | GAGAL | 22 | 243/0 | -1.09 | 24 | -3.01 | -0.22 | 6.6 | -0.46 | – | – |
| 184 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 43 | 32 | 48 | 12 | GAGAL | 36 | 801/662 | -1.02 | 37 | -7.43 | -0.67 | 5.9 | -0.93 | -0.82 | -5.00 |
| 185 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 28 | 34 | 46 | 46 | GAGAL | 20 | 140/42 | -2.05 | 24 | -2.74 | -0.25 | 5.3 | -0.28 | – | – |
| 186 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 34 | 33 | 42 | 30 | GAGAL | 23 | 1752/1466 | -1.05 | 24 | -7.29 | -0.53 | 7.0 | -1.20 | – | – |
| 187 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 34 | 33 | 42 | 30 | GAGAL | 23 | 1270/1041 | -1.13 | 24 | -6.71 | -0.57 | 6.2 | -1.19 | – | – |
| 188 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 49 | 23 | 38 | 30 | GAGAL | 21 | 227/6 | -0.09 | 24 | -7.72 | -0.66 | 6.4 | -0.56 | – | – |
| 189 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 34 | 30 | 46 | 30 | GAGAL | 23 | 303/179 | -1.22 | 24 | -5.83 | -0.60 | 5.1 | -0.73 | – | – |
| 190 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 29 | 31 | 48 | 35 | GAGAL | 23 | 252/153 | -2.11 | 24 | -4.19 | -0.44 | 4.2 | -0.56 | – | – |
| 191 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 28 | 31 | 44 | 34 | GAGAL | 23 | 440/309 | -1.70 | 24 | -5.74 | -0.44 | 7.1 | -0.96 | – | – |
| 192 | `M92` CCI-50 | **30.0**⌈ | 34 | 29 | 50 | 16 | GAGAL | 36 | 804/607 | -1.47 | 37 | -7.24 | -0.54 | 7.4 | -0.74 | +0.35 | -1.36 |
| 193 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 27 | 33 | 44 | 30 | GAGAL | 23 | 421/209 | -2.01 | 24 | -5.23 | -0.45 | 6.3 | -0.97 | – | – |
| 194 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 47 | 23 | 31 | 30 | GAGAL | 21 | 220/0 | -0.22 | 24 | -7.72 | -0.66 | 6.4 | -0.56 | – | – |
| 195 | `M14` Walking with the Whales | **30.0**⌈ | 41 | 22 | 51 | 15 | GAGAL | 36 | 1305/1012 | -0.94 | 37 | -12.47 | -0.76 | 10.2 | -0.55 | +0.12 | -0.83 |
| 196 | `M02` MACD + SMA200 | **30.0**⌈ | 36 | 28 | 46 | 14 | GAGAL | 36 | 244/153 | -2.56 | 37 | -0.13 | -0.01 | 8.9 | -1.13 | -0.14 | -6.14 |
| 197 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 28 | 30 | 46 | 30 | GAGAL | 22 | 242/118 | -2.29 | 24 | -3.66 | -0.31 | 5.8 | -0.70 | – | – |
| 198 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 40 | 22 | 50 | 16 | GAGAL | 35 | 338/305 | -0.98 | 37 | -8.14 | -0.56 | 9.5 | -0.64 | +0.32 | -1.65 |
| 199 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 38 | 24 | 36 | 30 | GAGAL | 21 | 253/4 | -0.83 | 24 | -6.74 | -0.58 | 7.0 | -0.61 | – | – |
| 200 | `N33X16` Donchian20 + penapis MA200 → k | **30.0**⌈ | 29 | 28 | 44 | 30 | GAGAL | 18 | 149/62 | -3.98 | 24 | -3.07 | -0.43 | 3.7 | -0.69 | – | – |
| 201 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 25 | 25 | 42 | 70 | GAGAL | 19 | 231/74 | -3.60 | 24 | -3.75 | -0.41 | 5.1 | -0.95 | – | – |
| 202 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 25 | 34 | 39 | 30 | GAGAL | 23 | 80/33 | -2.03 | 24 | -4.84 | -0.59 | 4.3 | -1.11 | – | – |
| 203 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 25 | 27 | 42 | 50 | GAGAL | 22 | 366/164 | -2.57 | 24 | -5.98 | -0.41 | 9.3 | -1.24 | – | – |
| 204 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 26 | 25 | 47 | 30 | GAGAL | 23 | 213/77 | -2.26 | 24 | -4.63 | -0.58 | 4.8 | -0.50 | – | – |
| 205 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 24 | 29 | 46 | 30 | GAGAL | 21 | 182/83 | -3.07 | 24 | -4.54 | -0.47 | 4.2 | -0.68 | – | – |
| 206 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 30 | 26 | 49 | 14 | GAGAL | 36 | 729/522 | -1.46 | 37 | -6.82 | -0.46 | 7.8 | -0.81 | -0.18 | -3.04 |
| 207 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 24 | 29 | 44 | 30 | GAGAL | 22 | 282/127 | -3.00 | 24 | -5.47 | -0.59 | 4.4 | -0.91 | – | – |
| 208 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 24 | 26 | 46 | 30 | GAGAL | 23 | 366/149 | -1.94 | 24 | -5.67 | -0.35 | 7.4 | -0.77 | – | – |
| 209 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 25 | 26 | 44 | 30 | GAGAL | 23 | 614/437 | -1.72 | 24 | -7.00 | -0.70 | 5.9 | -0.94 | – | – |
| 210 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 26 | 25 | 43 | 30 | GAGAL | 22 | 171/65 | -2.68 | 24 | -4.66 | -0.37 | 6.4 | -0.85 | – | – |
| 211 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 39 | 21 | 29 | 30 | GAGAL | 21 | 302/0 | -0.68 | 24 | -9.11 | -0.58 | 10.3 | -0.79 | – | – |
| 212 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 25 | 28 | 39 | 30 | GAGAL | 19 | 74/17 | -2.55 | 24 | -2.26 | -0.36 | 3.2 | -0.77 | – | – |
| 213 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 25 | 26 | 41 | 32 | GAGAL | 19 | 132/32 | -3.47 | 24 | -3.05 | -0.31 | 4.5 | -0.75 | – | – |
| 214 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 23 | 24 | 46 | 30 | GAGAL | 21 | 158/55 | -2.71 | 24 | -6.88 | -0.64 | 7.1 | -0.42 | – | – |
| 215 | `M148` Natural Number Method | **30.0**⌈ | 25 | 31 | 45 | 10 | GAGAL | 35 | 298/249 | -2.63 | 37 | -8.43 | -0.57 | 6.6 | -1.30 | -1.45 | -4.65 |
| 216 | `N06X36` Golden cross MA50/MA200 → kelu | **30.0**⌈ | 24 | 27 | 35 | 30 | GAGAL | 20 | 53/8 | -1.77 | 24 | -5.95 | -0.79 | 4.0 | -1.00 | – | – |
| 217 | `M47` Holy Grail Raschke | **30.0**⌈ | 30 | 24 | 38 | 14 | GAGAL | 24 | 70/56 | -1.39 | 37 | -8.68 | -0.69 | 7.9 | -1.65 | -0.40 | -11.98 |
| 218 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 22 | 21 | 45 | 30 | GAGAL | 21 | 184/64 | -3.48 | 24 | -6.36 | -0.69 | 4.9 | -0.66 | – | – |
| 219 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 24 | 23 | 48 | 13 | GAGAL | 34 | 657/408 | -3.48 | 37 | -7.01 | -0.47 | 8.0 | -0.98 | -0.52 | -11.57 |
| 220 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 21 | 22 | 41 | 30 | GAGAL | 23 | 218/34 | -2.67 | 24 | -6.68 | -0.55 | 5.9 | -0.85 | – | – |
| 221 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 24 | 22 | 25 | 62 | GAGAL | 10 | 58/0 | -2.33 | 24 | -3.61 | -0.32 | 6.0 | -0.98 | – | – |
| 222 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 21 | 21 | 38 | 30 | GAGAL | 18 | 63/14 | -2.97 | 24 | -3.98 | -0.57 | 3.8 | -0.76 | – | – |
| 223 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 18 | 20 | 42 | 30 | GAGAL | 23 | 557/379 | -1.94 | 24 | -9.15 | -0.77 | 7.4 | -1.25 | – | – |
| 224 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 20 | 22 | 45 | 9 | GAGAL | 28 | 104/93 | -2.45 | 37 | -10.10 | -0.69 | 8.9 | -1.12 | -1.63 | -4.05 |
| 225 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 21 | 22 | 36 | 11 | GAGAL | 34 | 330/284 | -1.54 | 37 | -15.35 | -0.90 | 11.1 | -2.27 | -1.11 | -3.99 |
| 226 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 17 | 16 | 45 | 30 | GAGAL | 23 | 335/190 | -2.13 | 24 | -10.57 | -0.76 | 9.2 | -0.87 | – | – |
| 227 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 16 | 13 | 43 | 30 | GAGAL | 22 | 331/178 | -2.26 | 24 | -12.13 | -0.83 | 10.4 | -1.03 | – | – |
| 228 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 12 | 14 | 42 | 30 | GAGAL | 21 | 275/109 | -3.19 | 24 | -13.67 | -0.70 | 12.4 | -1.16 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.6** | 0 | 8 | 30 | 6 | BELUM CUKUP | 20 | 56/38 | -5.20 | 37 | -20.29 | -1.00 | 13.6 | -2.41 | -2.30 | -10.85 |

## Metrik dan sauh (0 · 50 · 100)

| Metrik | Berat | Apa | Sauh | Pakar |
|---|---|---|---|---|
| A1 | 20 | Jangkaan % setiap posisi, ditanda-ke-pasaran, kos ditolak | (-2.0, 0.0, 2.0) | Tharp, Minervini, Radge |
| A2 | 10 | Lebihan mata lorong T4 L1 (potongan LANGSUNG) lawan SPUS, tingkap sama | (-10.0, 0.0, 10.0) | Penanda aras SPUS (repo) |
| A3 | 5 | Payoff untung purata ÷ rugi purata | (0.5, 1.0, 2.0) | Minervini 2:1 |
| B1 | 12 | Pulangan ÷ |MDD| lorong T4 L1 (MAR) | (-1.0, 0.0, 1.0) | Schwager, Radge, Faith |
| B2 | 6 | Ulcer Index ekuiti T4 L1 (%) — kecil lebih baik | (10.0, 5.0, 0.0) | Martin |
| B3 | 6 | CVaR10: purata 10% posisi terburuk (%) | (-24.0, -16.0, -8.0) | Ekor kiri |
| B4 | 6 | tanpa5: jangkaan tanpa 5% posisi terbaik | (-2.0, 0.0, 2.0) | Davey (buang pemenang terbesar) |
| C1 | 12 | t Newey-West buku harian ÷ sauh t (≥ 2.0, dideflasi N ujian) | 0 → 50, sauh → 100 | Carver, Harvey-Liu, López de Prado |
| C2 | 8 | ½ log-skala hari beli (penuh 60) + ½ log-skala posisi ditutup (penuh 100) | – | Tharp 100 dagangan, Radge |
| C3 | 5 | min(hari beli ON, OFF) ÷ 10 | – | Clenow; rejim QQQ (repo) |
| D1 | 4 | K-ratio: t cerun log-ekuiti T4 ÷ √n | (-0.2, 0.0, 0.2) | Kestner |
| D2 | 3 | Lift masuk (lulus BH-FDR → 100/0; selain itu ±4 mata) | – | Plasebo gate (repo) |
| D3 | 3 | Kecekapan jalan-ke-depan: purata harian hadapan ÷ backtest | (0.0, 0.5, 1.0) | Pardo ≥ 50%, Davey |

Metrik tiada data = 50 (neutral). Kadar menang, median, rugi purata dan rugi terbesar sengaja TIDAK dimasukkan (pengiraan dua kali; pelajaran laporan KPI lama). Jangan ubah berat atau sauh selepas melihat data: dikunci oleh ujian unit dan memerlukan pradaftar bertarikh baharu.

