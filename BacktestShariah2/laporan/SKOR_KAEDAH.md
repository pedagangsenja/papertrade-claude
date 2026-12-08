# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-07):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 158 · GAGAL 71 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-08 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-07; 229 kaedah; 36 hari beli langsung (rejim ON 1, OFF 35). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-30 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = +0.086 (p = 0.198). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **64.2** | 78 | 76 | 61 | 95 | BELUM CUKUP | 28 | 93/54 | +0.58 | 36 | +7.40 | +1.05 | 3.2 | +0.97 | +2.69 | 1.56 |
| 2 | `N202X36` RSI2<10 dalam trend naik x X36 | **61.1** | 96 | 92 | 50 | 70 | BELUM CUKUP | 13 | 130/26 | +2.12 | 16 | +2.22 | +0.90 | 1.3 | +0.55 | – | – |
| 3 | `M48` Cooper 1-2-3-4 | **58.5** | 68 | 64 | 56 | 83 | BELUM CUKUP | 26 | 95/35 | +0.15 | 36 | +10.48 | +1.83 | 2.2 | +0.59 | -0.49 | 1.07 |
| 4 | `M151` Outside Bar Failure | **58.2** | 60 | 76 | 56 | 59 | BELUM CUKUP | 32 | 175/98 | -0.64 | 36 | +6.83 | +1.71 | 1.4 | +0.09 | -0.18 | 0.14 |
| 5 | `M74` Lulus Baharu Trend Template Mi | **57.8** | 64 | 64 | 57 | 63 | BELUM CUKUP | 36 | 133/92 | -0.55 | 36 | +4.26 | +0.58 | 3.1 | +0.17 | +0.18 | 0.23 |
| 6 | `N204X36` Undur RSI2, gap 2%, RSI silang | **57.6** | 94 | 91 | 48 | 70 | BELUM CUKUP | 8 | 19/3 | +2.29 | 11 | +4.90 | +1.94 | 1.1 | +1.30 | – | – |
| 7 | `M25` VWAP Wave (proksi harian) | **57.1** | 59 | 65 | 60 | 63 | BELUM CUKUP | 32 | 251/208 | -0.80 | 36 | +5.56 | +0.70 | 4.0 | +0.45 | +1.34 | 1.96 |
| 8 | `M70` Pecahan Hari Dalam | **56.5** | 63 | 65 | 55 | 51 | BELUM CUKUP | 36 | 628/543 | -0.61 | 36 | +2.54 | +0.44 | 2.4 | -0.16 | -1.13 | -0.32 |
| 9 | `M23` Breitstein Kapitulasi + Kesina | **55.9** | 65 | 57 | 62 | 46 | BELUM CUKUP | 30 | 145/116 | -0.46 | 36 | +0.74 | +0.11 | 3.4 | +0.83 | +0.23 | 2.44 |
| 10 | `M46` Jurang Naik Boleh Beli (Buyabl | **54.7** | 56 | 74 | 50 | 65 | BELUM CUKUP | 17 | 43/29 | -1.08 | 36 | +5.00 | +1.01 | 1.6 | +0.17 | +0.53 | 0.25 |
| 11 | `M133` Bull Hook (Crabel) | **54.2** | 56 | 58 | 60 | 64 | BELUM CUKUP | 21 | 64/55 | -0.74 | 36 | +1.66 | +0.27 | 3.1 | +0.89 | +3.20 | 5.55 |
| 12 | `M10` EMA3 + CCI + MACD | **53.2** | 50 | 61 | 55 | 58 | BELUM CUKUP | 30 | 170/89 | -1.35 | 36 | +11.61 | +1.76 | 2.5 | +0.03 | +0.24 | 0.07 |
| 13 | `M158` Doubly Adaptive Profit Targets | **53.2** | 64 | 46 | 60 | 46 | BELUM CUKUP | 33 | 434/250 | -0.38 | 36 | +1.70 | +0.16 | 4.5 | +0.48 | +1.45 | 0.87 |
| 14 | `M104` High Tight Flag / Power Play | **52.6** | 90 | 95 | 49 | 85 | BELUM CUKUP | 2 | 2/0 | +18.74 | 21 | +3.79 | +10.00 | 0.1 | +2.48 | – | 8.88 |
| 15 | `M145` Yum-Yum Continuation | **52.4** | 46 | 63 | 55 | 57 | BELUM CUKUP | 29 | 327/117 | -1.31 | 36 | +4.68 | +1.21 | 1.5 | +0.00 | +0.62 | 0.00 |
| 16 | `M51` O'Neil Cawan & Pemegang | **52.2** | 100 | 79 | 44 | 85 | BELUM CUKUP | 2 | 3/1 | +5.81 | 26 | +1.78 | +1.09 | 0.6 | +1.56 | – | 5.26 |
| 17 | `M137` Livermore System | **52.2** | 45 | 60 | 56 | 61 | BELUM CUKUP | 33 | 211/108 | -1.45 | 36 | +4.62 | +0.78 | 2.3 | +0.06 | +0.77 | 0.09 |
| 18 | `M35` Pocket Pivot Morales & Kacher | **51.8** | 66 | 48 | 56 | 27 | BELUM CUKUP | 34 | 435/361 | -0.38 | 36 | -0.29 | -0.03 | 5.7 | +0.08 | +0.65 | 0.32 |
| 19 | `M93` Bollinger Kaedah II: %b + MFI | **51.5** | 61 | 48 | 58 | 32 | BELUM CUKUP | 32 | 302/137 | -0.41 | 36 | +3.96 | +0.42 | 4.2 | +0.28 | +1.84 | 0.33 |
| 20 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.2** | 86 | 90 | 51 | 85 | BELUM CUKUP | 1 | 1/0 | +16.66 | 5 | +1.69 | +5.34 | 0.2 | +3.43 | – | 7.34 |
| 21 | `M117` Landry Pullback (high 2 bulan) | **50.7** | 67 | 37 | 58 | 39 | BELUM CUKUP | 26 | 176/51 | +0.28 | 36 | -2.79 | -0.24 | 6.3 | +0.65 | +1.95 | 0.57 |
| 22 | `M118` Expansion Pivot (Cooper) | **50.6** | 45 | 50 | 55 | 74 | BELUM CUKUP | 27 | 120/59 | -1.47 | 36 | +2.53 | +0.30 | 4.1 | +0.17 | +1.41 | 0.47 |
| 23 | `M33` Supertrend + SMA10 | **50.3** | 36 | 60 | 56 | 72 | BELUM CUKUP | 30 | 246/135 | -2.12 | 36 | +7.37 | +1.01 | 2.8 | +0.12 | +0.50 | 0.50 |
| 24 | `N68X36` Bullish engulfing + EMA21 → ke | **50.0** | 47 | 50 | 49 | 68 | BELUM CUKUP | 22 | 219/80 | -1.23 | 23 | +2.54 | +0.28 | 4.2 | -0.32 | – | – |
| 25 | `M12` Parabolic SAR | **50.0** | 42 | 58 | 52 | 52 | BELUM CUKUP | 36 | 626/365 | -1.78 | 36 | +3.55 | +0.54 | 3.0 | -0.47 | -0.76 | -0.88 |
| 26 | `M131` Ross Hook (Joe Ross) | **49.9** | 55 | 50 | 57 | 25 | BELUM CUKUP | 32 | 302/174 | -0.98 | 36 | +1.18 | +0.13 | 4.3 | +0.14 | +0.57 | 0.27 |
| 27 | `M100` Bulkowski Segi Empat & Segi Ti | **49.7** | 58 | 50 | 52 | 24 | BELUM CUKUP | 22 | 74/47 | -0.49 | 36 | +0.52 | +0.06 | 3.7 | +0.05 | +0.88 | 0.19 |
| 28 | `M54` IBD Power Trend | **49.7** | 45 | 52 | 53 | 50 | BELUM CUKUP | 30 | 255/150 | -1.59 | 36 | +4.35 | +0.42 | 5.4 | -0.27 | +0.05 | -0.46 |
| 29 | `M132` Ascending Scallop (Bulkowski) | **49.6** | 43 | 57 | 54 | 41 | BELUM CUKUP | 25 | 107/57 | -1.64 | 36 | +5.27 | +0.69 | 3.4 | +0.11 | -0.49 | 0.58 |
| 30 | `M45` High 52 Minggu (George & Hwang | **49.5** | 44 | 45 | 36 | 85 | BELUM CUKUP | 2 | 6/1 | -1.37 | 25 | -0.72 | -0.35 | 0.9 | +0.67 | – | 1.44 |
| 31 | `M07` Qullamaggie Breakout | **49.4** | 36 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 36 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 32 | `M138` 直升机空中加油 (Helikopter isi minyak | **49.1** | 64 | 63 | 30 | 16 | BELUM CUKUP | 6 | 6/0 | -0.24 | 29 | -0.03 | -0.01 | 0.9 | -0.17 | – | -0.30 |
| 33 | `N37X17` Gap and go → keluar bila adx14 | **48.9** | 46 | 45 | 46 | 70 | BELUM CUKUP | 20 | 125/61 | -1.29 | 23 | +3.25 | +0.38 | 3.5 | -0.48 | – | – |
| 34 | `N124X15` Episodic pivot gap 8-10% → eko | **48.8** | 73 | 33 | 34 | 69 | BELUM CUKUP | 16 | 63/0 | +0.76 | 23 | +0.23 | +0.02 | 5.7 | -0.15 | – | – |
| 35 | `M37` Weinstein Peringkat 2 | **48.8** | 57 | 59 | 33 | 15 | BELUM CUKUP | 5 | 11/1 | -0.39 | 30 | -0.22 | -0.04 | 1.6 | -0.04 | – | -0.06 |
| 36 | `M56` Gray & Vogel Momentum Lancar ( | **48.8** | 20 | 33 | 26 | 20 | BELUM CUKUP | 1 | 5/1 | -3.64 | 5 | -1.74 | -0.31 | 2.5 | -0.39 | – | -2.10 |
| 37 | `M124` 'Last' Stochastic Technique (C | **48.7** | 38 | 55 | 53 | 53 | BELUM CUKUP | 35 | 580/374 | -2.10 | 36 | +4.57 | +0.52 | 3.7 | -0.35 | -0.49 | -0.77 |
| 38 | `N42X14` Lonjakan volum 2x → keluar bil | **48.7** | 54 | 35 | 49 | 70 | BELUM CUKUP | 22 | 269/122 | -0.66 | 23 | +1.11 | +0.09 | 5.9 | -0.38 | – | – |
| 39 | `M27` Price Action 4 Tiang | **48.7** | 44 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/530 | -1.30 | 36 | -4.16 | -0.81 | 3.5 | -0.23 | – | -0.69 |
| 40 | `M84` Jarak purata bergerak MAD 21/2 | **48.7** | 41 | 24 | 42 | 45 | BELUM CUKUP | 2 | 111/50 | -1.10 | 25 | -3.91 | -0.44 | 6.6 | -0.01 | – | -0.02 |
| 41 | `M142` Pecahan volum dari dasar (底部放量 | **48.6** | 60 | 32 | 47 | 63 | BELUM CUKUP | 20 | 61/16 | +0.03 | 34 | -1.20 | -0.15 | 3.7 | +0.19 | +2.31 | 0.27 |
| 42 | `N64X17` Episodic pivot → keluar bila a | **48.5** | 48 | 42 | 43 | 70 | BELUM CUKUP | 16 | 75/28 | -0.89 | 23 | +0.65 | +0.08 | 3.4 | -0.40 | – | – |
| 43 | `M39` Radge Pecahan Bollinger 100 ha | **48.0** | 34 | 59 | 53 | 54 | BELUM CUKUP | 31 | 272/78 | -2.42 | 36 | +6.28 | +0.96 | 2.4 | -0.21 | -0.41 | -0.35 |
| 44 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.8** | 27 | 18 | 42 | 19 | BELUM CUKUP | 2 | 73/49 | -2.20 | 35 | -8.85 | -0.79 | 9.0 | +0.06 | – | 0.14 |
| 45 | `M129` Wick Play | **47.6** | 41 | 50 | 46 | 36 | BELUM CUKUP | 14 | 34/16 | -1.72 | 36 | +2.81 | +0.49 | 2.5 | -0.05 | – | -0.13 |
| 46 | `M30` BB Free Bar + Himpitan 50/2.5 | **47.2** | 49 | 37 | 57 | 34 | BELUM CUKUP | 27 | 240/136 | -1.15 | 36 | +2.08 | +0.19 | 5.8 | +0.27 | +0.35 | 0.44 |
| 47 | `N65X36` Gap 4% + volum + hampir 52w →  | **47.1** | 49 | 32 | 37 | 70 | BELUM CUKUP | 11 | 42/6 | -0.69 | 23 | -0.38 | -0.05 | 3.3 | -0.42 | – | – |
| 48 | `M41` FW Penyatuan Mingguan | **47.1** | 48 | 29 | 45 | 38 | BELUM CUKUP | 8 | 80/15 | -0.56 | 35 | -4.31 | -0.37 | 6.2 | +0.37 | +2.06 | 0.50 |
| 49 | `M96` Momo India: Ranking Sharpe 3/6 | **47.1** | 18 | 17 | 20 | 15 | BELUM CUKUP | 2 | 13/6 | -4.83 | 25 | -6.29 | -0.77 | 7.3 | -1.82 | – | -8.00 |
| 50 | `M80` Radge Saluran Purata Bergerak  | **47.0** | 53 | 33 | 58 | 32 | BELUM CUKUP | 32 | 370/139 | -0.67 | 36 | -2.09 | -0.19 | 6.0 | +0.32 | +1.54 | 0.38 |
| 51 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **46.8** | 34 | 45 | 39 | 70 | BELUM CUKUP | 11 | 25/3 | -1.36 | 16 | -1.45 | -0.14 | 4.5 | +0.02 | – | – |
| 52 | `M77` Undercut & Rally pada Purata B | **46.6** | 53 | 43 | 49 | 19 | BELUM CUKUP | 27 | 74/56 | -0.92 | 36 | -3.36 | -0.41 | 3.6 | -0.49 | +1.08 | -0.50 |
| 53 | `N51X16` BB squeeze + Supertrend → kelu | **46.5** | 53 | 43 | 34 | 30 | BELUM CUKUP | 16 | 30/5 | -0.42 | 23 | -2.49 | -0.30 | 4.4 | -0.81 | – | – |
| 54 | `N64X14` Episodic pivot → keluar bila r | **46.5** | 39 | 38 | 43 | 70 | BELUM CUKUP | 16 | 74/27 | -1.46 | 23 | +0.16 | +0.02 | 3.1 | -0.43 | – | – |
| 55 | `M94` Pecutan Momentum (Chen, Yu & W | **46.4** | 8 | 7 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -6.23 | 25 | -14.10 | -0.65 | 12.3 | -0.56 | – | -1.65 |
| 56 | `N37X36` Gap and go → keluar selepas DU | **46.0** | 36 | 40 | 44 | 70 | BELUM CUKUP | 20 | 122/56 | -1.82 | 23 | +1.71 | +0.22 | 3.4 | -0.65 | – | – |
| 57 | `N64X36` Episodic pivot → keluar selepa | **45.8** | 41 | 34 | 42 | 60 | BELUM CUKUP | 16 | 74/21 | -1.18 | 23 | -0.48 | -0.06 | 3.7 | -0.41 | – | – |
| 58 | `N65X14` Gap 4% + volum + hampir 52w →  | **45.8** | 37 | 32 | 38 | 68 | BELUM CUKUP | 11 | 42/13 | -1.69 | 23 | -0.19 | -0.02 | 3.5 | -0.59 | – | – |
| 59 | `N68X16` Bullish engulfing + EMA21 → ke | **45.3** | 44 | 37 | 49 | 30 | BELUM CUKUP | 22 | 220/112 | -1.17 | 23 | -0.27 | -0.02 | 6.5 | -0.43 | – | – |
| 60 | `M21` Marius 3 Persediaan (Pecahan+J | **45.3** | 39 | 42 | 42 | 15 | BELUM CUKUP | 11 | 16/9 | -1.48 | 28 | -2.22 | -0.70 | 2.0 | -0.02 | – | -0.02 |
| 61 | `M38` Darvas Kotak | **45.0** | 33 | 22 | 39 | 39 | BELUM CUKUP | 7 | 35/3 | -1.61 | 35 | -3.91 | -0.34 | 7.6 | +0.26 | – | 0.79 |
| 62 | `M157` Consolidation Pivot Breakout ( | **44.9** | 34 | 39 | 33 | 15 | BELUM CUKUP | 8 | 10/4 | -1.76 | 33 | -1.64 | -0.48 | 1.9 | -0.63 | – | -1.03 |
| 63 | `N51X36` BB squeeze + Supertrend → kelu | **44.7** | 45 | 38 | 34 | 30 | BELUM CUKUP | 16 | 31/8 | -0.84 | 23 | -3.06 | -0.36 | 4.9 | -1.00 | – | – |
| 64 | `M87` IBD Tapak Menaik | **44.7** | 37 | 34 | 42 | 15 | BELUM CUKUP | 10 | 13/9 | -2.82 | 36 | -3.60 | -0.46 | 4.8 | -0.10 | – | -0.23 |
| 65 | `M130` 多方炮 (dua lilin hijau mengapit  | **44.7** | 41 | 28 | 42 | 21 | BELUM CUKUP | 10 | 16/5 | -1.18 | 34 | -1.49 | -0.15 | 4.8 | +0.23 | – | 0.19 |
| 66 | `M120` Reversal New Highs | **44.6** | 45 | 36 | 45 | 15 | BELUM CUKUP | 15 | 24/14 | -1.57 | 36 | -2.88 | -0.44 | 3.9 | -0.17 | – | -0.74 |
| 67 | `M64` O'Neil Tiga Minggu Ketat | **44.5** | 24 | 21 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.59 | 36 | -3.82 | -0.81 | 3.5 | -1.21 | – | -10.75 |
| 68 | `M115` Bow Tie (Landry) | **44.4** | 37 | 34 | 48 | 14 | BELUM CUKUP | 12 | 37/31 | -2.39 | 36 | -4.43 | -0.46 | 6.1 | -0.01 | -0.26 | -0.05 |
| 69 | `M128` Inventory Retracement Bar (IRB | **44.2** | 49 | 35 | 54 | 16 | BELUM CUKUP | 33 | 248/183 | -1.01 | 36 | -2.72 | -0.25 | 7.3 | -0.20 | +0.37 | -0.74 |
| 70 | `N64X16` Episodic pivot → keluar bila s | **44.1** | 31 | 35 | 42 | 60 | BELUM CUKUP | 16 | 75/26 | -1.78 | 23 | -0.87 | -0.11 | 3.0 | -0.50 | – | – |
| 71 | `M149` 3-Step Pullback | **44.0** | 43 | 38 | 56 | 16 | BELUM CUKUP | 33 | 290/122 | -1.43 | 36 | +0.09 | +0.01 | 6.5 | +0.08 | -0.13 | 0.05 |
| 72 | `N50X14` Mampat + pecah volum 1.5x → ke | **44.0** | 44 | 32 | 40 | 30 | BELUM CUKUP | 19 | 63/21 | -0.54 | 23 | -5.66 | -0.40 | 7.3 | -0.74 | – | – |
| 73 | `M15` Break & Retest + Henti ATR | **43.9** | 49 | 30 | 56 | 23 | BELUM CUKUP | 35 | 409/323 | -0.72 | 36 | -7.39 | -0.48 | 8.2 | +0.03 | +1.52 | 0.07 |
| 74 | `M127` Slingshot Bullish | **43.9** | 41 | 37 | 51 | 19 | BELUM CUKUP | 24 | 122/101 | -1.63 | 36 | -5.44 | -0.56 | 5.5 | -0.46 | +0.98 | -0.50 |
| 75 | `M68` Kell Base n' Break | **43.9** | 38 | 49 | 49 | 11 | BELUM CUKUP | 23 | 72/24 | -1.88 | 36 | +1.76 | +0.22 | 3.1 | -0.01 | -1.09 | -0.06 |
| 76 | `N42X17` Lonjakan volum 2x → keluar bil | **43.9** | 45 | 25 | 49 | 41 | BELUM CUKUP | 22 | 289/139 | -0.63 | 23 | -4.65 | -0.31 | 8.1 | -0.41 | – | – |
| 77 | `M89` Chande 65sma-3cc | **43.5** | 40 | 43 | 53 | 14 | BELUM CUKUP | 32 | 247/162 | -2.39 | 36 | +2.04 | +0.19 | 6.3 | -0.35 | -0.38 | -0.92 |
| 78 | `M153` Range Leader | **43.4** | 49 | 34 | 51 | 17 | BELUM CUKUP | 36 | 2012/1736 | -0.63 | 36 | -5.11 | -0.39 | 8.6 | -0.63 | +0.65 | -3.46 |
| 79 | `N113X16` 80-20 bar (sisi beli) → keluar | **43.4** | 45 | 28 | 45 | 30 | BELUM CUKUP | 23 | 868/727 | -0.22 | 23 | -8.59 | -0.60 | 9.5 | -0.83 | – | – |
| 80 | `N66X36` 52w tinggi + pengesahan 1% → k | **43.3** | 32 | 27 | 38 | 70 | BELUM CUKUP | 15 | 54/8 | -1.70 | 22 | -1.98 | -0.24 | 3.9 | -0.46 | – | – |
| 81 | `M121` High 2 bull flag (Brooks) | **43.2** | 25 | 30 | 29 | 15 | BELUM CUKUP | 8 | 12/3 | -2.10 | 32 | -2.48 | -0.32 | 4.8 | -0.96 | – | -8.40 |
| 82 | `M36` Turtle 55/20 | **43.0** | 41 | 37 | 54 | 16 | BELUM CUKUP | 33 | 393/242 | -1.85 | 36 | +0.32 | +0.02 | 7.7 | -0.15 | +0.21 | -0.28 |
| 83 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **42.9** | 32 | 39 | 38 | 24 | BELUM CUKUP | 17 | 31/17 | -1.72 | 35 | -1.87 | -0.35 | 2.3 | -0.84 | – | -5.42 |
| 84 | `M04` BB Squeeze Breakout | **42.7** | 36 | 33 | 56 | 24 | BELUM CUKUP | 28 | 169/95 | -2.07 | 36 | +0.70 | +0.06 | 5.3 | +0.19 | -0.19 | 0.26 |
| 85 | `N40X16` OBV tinggi baharu + MA50 → kel | **42.7** | 42 | 24 | 52 | 30 | BELUM CUKUP | 23 | 168/83 | -0.70 | 23 | -7.27 | -0.45 | 8.4 | -0.00 | – | – |
| 86 | `N42X36` Lonjakan volum 2x → keluar sel | **42.5** | 39 | 29 | 45 | 30 | BELUM CUKUP | 23 | 307/204 | -1.07 | 23 | -4.95 | -0.47 | 5.8 | -0.84 | – | – |
| 87 | `M05` MACD Divergence + Pengesahan | **42.5** | 34 | 35 | 40 | 31 | BELUM CUKUP | 21 | 48/21 | -3.50 | 36 | -2.98 | -0.40 | 3.2 | -1.03 | -1.47 | -1.42 |
| 88 | `M105` Supertrend tulen | **42.4** | 37 | 38 | 55 | 15 | BELUM CUKUP | 32 | 474/247 | -2.18 | 36 | +0.53 | +0.04 | 6.1 | -0.10 | +0.00 | -0.25 |
| 89 | `M49` Ichimoku (Tutup Atas Awan + Te | **42.3** | 41 | 40 | 50 | 13 | BELUM CUKUP | 36 | 442/293 | -1.89 | 36 | -1.71 | -0.15 | 4.8 | -0.75 | -0.62 | -0.95 |
| 90 | `M32` Momentum Burst | **42.3** | 43 | 26 | 53 | 19 | BELUM CUKUP | 24 | 85/54 | -1.30 | 36 | -6.12 | -0.43 | 8.9 | +0.02 | +0.74 | 0.04 |
| 91 | `M106` DMI Wilder | **42.2** | 38 | 41 | 50 | 13 | BELUM CUKUP | 32 | 205/152 | -1.81 | 36 | -2.28 | -0.30 | 3.4 | -0.67 | -0.58 | -1.50 |
| 92 | `M111` Sistem Volatiliti Wilder | **42.1** | 37 | 40 | 54 | 13 | BELUM CUKUP | 34 | 381/187 | -2.14 | 36 | +0.37 | +0.03 | 5.3 | -0.15 | -0.61 | -0.35 |
| 93 | `M150` Trend Bar Failure (Brooks) | **42.1** | 38 | 34 | 51 | 19 | BELUM CUKUP | 30 | 146/110 | -1.39 | 36 | -6.49 | -0.67 | 5.2 | -0.55 | +1.11 | -1.73 |
| 94 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **42.1** | 42 | 24 | 31 | 30 | BELUM CUKUP | 15 | 150/0 | -0.92 | 23 | -4.56 | -0.59 | 4.6 | -0.49 | – | – |
| 95 | `M99` Three Line Break | **42.0** | 39 | 37 | 52 | 14 | BELUM CUKUP | 34 | 280/158 | -1.86 | 36 | +0.04 | +0.00 | 5.9 | -0.47 | -0.29 | -1.45 |
| 96 | `N48X36` Inside day pecah → keluar sele | **42.0** | 39 | 26 | 45 | 34 | BELUM CUKUP | 23 | 534/397 | -0.62 | 23 | -8.08 | -0.93 | 5.9 | -0.91 | – | – |
| 97 | `N33X14` Donchian20 + penapis MA200 → k | **42.0** | 30 | 31 | 46 | 30 | BELUM CUKUP | 19 | 177/77 | -3.17 | 23 | -3.07 | -0.50 | 3.6 | -0.62 | – | – |
| 98 | `M135` 3rd Watch | **42.0** | 24 | 22 | 36 | 15 | BELUM CUKUP | 9 | 15/7 | -7.23 | 36 | -3.77 | -0.44 | 4.8 | -0.76 | – | -3.84 |
| 99 | `M67` Rayner Teo: Ujian Ketiga pada  | **41.7** | 40 | 35 | 47 | 9 | BELUM CUKUP | 24 | 45/28 | -1.61 | 36 | -3.33 | -0.28 | 7.5 | -0.40 | -1.54 | -1.34 |
| 100 | `N22X36` BB pecah atas + RSI → keluar s | **41.7** | 28 | 33 | 50 | 30 | BELUM CUKUP | 22 | 206/96 | -2.70 | 23 | -3.81 | -0.33 | 5.6 | -0.29 | – | – |
| 101 | `M144` Screw Bar | **41.6** | 16 | 28 | 35 | 15 | BELUM CUKUP | 9 | 31/27 | -5.08 | 34 | -7.99 | -0.91 | 4.1 | -1.10 | – | -1.24 |
| 102 | `N36X14` Pocket pivot → keluar bila rsi | **41.5** | 28 | 28 | 44 | 62 | BELUM CUKUP | 23 | 326/138 | -2.36 | 23 | -2.74 | -0.27 | 5.0 | -0.95 | – | – |
| 103 | `M44` Tapak Rata IBD | **41.5** | 25 | 34 | 31 | 15 | BELUM CUKUP | 12 | 14/8 | -3.82 | 36 | -5.17 | -0.88 | 4.1 | -1.44 | – | -20.36 |
| 104 | `N36X16` Pocket pivot → keluar bila sup | **41.4** | 29 | 33 | 45 | 30 | BELUM CUKUP | 23 | 335/211 | -1.92 | 23 | -2.57 | -0.23 | 4.8 | -0.91 | – | – |
| 105 | `M136` Short/Intermediate-term Low (L | **41.3** | 34 | 39 | 51 | 17 | BELUM CUKUP | 36 | 1196/588 | -2.54 | 36 | -2.27 | -0.22 | 4.6 | -0.63 | +0.45 | -0.35 |
| 106 | `M34` Carter TTM Squeeze | **41.2** | 40 | 29 | 52 | 15 | BELUM CUKUP | 30 | 134/73 | -1.65 | 36 | -3.45 | -0.27 | 6.8 | -0.22 | -0.11 | -0.48 |
| 107 | `N37X14` Gap and go → keluar bila rsi14 | **41.2** | 28 | 27 | 46 | 35 | BELUM CUKUP | 19 | 120/58 | -2.07 | 23 | -2.56 | -0.19 | 5.8 | -0.48 | – | – |
| 108 | `N124X36` Episodic pivot gap 8-10% → kel | **41.2** | 28 | 26 | 41 | 30 | BELUM CUKUP | 16 | 65/31 | -1.83 | 23 | -6.03 | -0.51 | 6.0 | -0.75 | – | – |
| 109 | `N33X16` Donchian20 + penapis MA200 → k | **41.1** | 28 | 27 | 44 | 30 | BELUM CUKUP | 18 | 149/62 | -3.98 | 23 | -3.38 | -0.47 | 3.7 | -0.69 | – | – |
| 110 | `M126` Hidden Smash Day (beli, Larry  | **40.8** | 27 | 27 | 37 | 15 | BELUM CUKUP | 14 | 22/12 | -3.16 | 35 | -6.45 | -0.78 | 5.6 | -0.77 | – | -0.79 |
| 111 | `M88` O'Neil Shakeout +3 | **40.7** | 34 | 33 | 48 | 16 | BELUM CUKUP | 28 | 140/92 | -4.05 | 36 | -3.27 | -0.21 | 9.1 | -0.79 | +0.26 | -1.15 |
| 112 | `M116` 2/20 EMA Breakout (Landry) | **40.6** | 41 | 29 | 52 | 14 | BELUM CUKUP | 36 | 801/627 | -1.06 | 36 | -4.04 | -0.30 | 8.9 | -0.47 | -0.18 | -1.82 |
| 113 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **40.6** | 42 | 27 | 53 | 16 | BELUM CUKUP | 36 | 1431/1352 | -0.23 | 36 | -9.79 | -0.80 | 7.7 | -0.36 | +0.20 | -1.98 |
| 114 | `M134` First Kiss After Daylight (Lan | **40.6** | 35 | 31 | 51 | 14 | BELUM CUKUP | 27 | 80/44 | -2.25 | 36 | -4.55 | -0.41 | 6.5 | -0.14 | -0.22 | -0.14 |
| 115 | `N37X16` Gap and go → keluar bila super | **40.6** | 27 | 27 | 45 | 30 | BELUM CUKUP | 20 | 121/63 | -2.14 | 23 | -2.54 | -0.36 | 3.8 | -0.63 | – | – |
| 116 | `M152` Spike & Ledge | **40.5** | 33 | 37 | 44 | 15 | BELUM CUKUP | 29 | 87/16 | -2.57 | 36 | -0.83 | -0.07 | 5.6 | -0.53 | +0.07 | -1.23 |
| 117 | `M26` Garis Trend Undur 3 Sentuhan + | **40.5** | 38 | 28 | 49 | 16 | BELUM CUKUP | 29 | 115/81 | -0.90 | 36 | -7.79 | -0.76 | 5.6 | -0.59 | +0.17 | -0.72 |
| 118 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **40.4** | 32 | 38 | 49 | 13 | BELUM CUKUP | 32 | 164/71 | -3.36 | 36 | +0.41 | +0.04 | 5.5 | -0.68 | -0.44 | -2.06 |
| 119 | `M107` Golden Cross SMA50/200 | **40.4** | 29 | 37 | 46 | 17 | BELUM CUKUP | 26 | 58/16 | -1.97 | 36 | -2.13 | -0.20 | 4.7 | -0.27 | +0.62 | -0.35 |
| 120 | `N33X36` Donchian20 + penapis MA200 → k | **40.4** | 26 | 25 | 44 | 30 | BELUM CUKUP | 18 | 137/57 | -3.17 | 23 | -5.07 | -0.59 | 4.5 | -0.65 | – | – |
| 121 | `M50` Elder Triple Screen | **40.2** | 40 | 28 | 52 | 16 | BELUM CUKUP | 36 | 771/577 | -1.35 | 36 | -8.83 | -0.64 | 8.0 | -0.48 | +0.19 | -0.72 |
| 122 | `N50X17` Mampat + pecah volum 1.5x → ke | **40.1** | 30 | 24 | 38 | 30 | BELUM CUKUP | 19 | 62/14 | -1.24 | 23 | -7.44 | -0.46 | 8.7 | -0.83 | – | – |
| 123 | `M55` Guppy GMMA | **40.0** | 39 | 28 | 51 | 13 | BELUM CUKUP | 33 | 368/224 | -1.42 | 36 | -6.16 | -0.54 | 6.6 | -0.51 | -0.51 | -1.09 |
| 124 | `N57X36` ADX bangkit daripada <20 → kel | **39.9** | 27 | 24 | 41 | 30 | BELUM CUKUP | 19 | 87/31 | -4.29 | 23 | -2.76 | -0.33 | 4.5 | -0.76 | – | – |
| 125 | `N06X36` Golden cross MA50/MA200 → kelu | **39.7** | 25 | 30 | 35 | 30 | BELUM CUKUP | 20 | 53/8 | -1.77 | 23 | -4.97 | -0.66 | 3.9 | -1.00 | – | – |
| 126 | `M29` EMA3 + RSI75 + Stokastik | **39.4** | 38 | 27 | 44 | 8 | BELUM CUKUP | 24 | 75/51 | -1.30 | 36 | -8.35 | -0.60 | 9.2 | -0.94 | -1.98 | -3.52 |
| 127 | `M125` 2-Bar Breakout | **39.3** | 35 | 32 | 49 | 12 | BELUM CUKUP | 36 | 1510/731 | -3.32 | 36 | -1.74 | -0.12 | 6.7 | -0.83 | -0.66 | -0.43 |
| 128 | `M57` Landry Trend Knockout (TKO) | **39.3** | 37 | 30 | 48 | 12 | BELUM CUKUP | 35 | 230/168 | -1.85 | 36 | -5.75 | -0.66 | 4.8 | -0.93 | -0.86 | -2.18 |
| 129 | `N42X16` Lonjakan volum 2x → keluar bil | **39.3** | 31 | 20 | 45 | 30 | BELUM CUKUP | 23 | 314/216 | -1.23 | 23 | -8.02 | -0.75 | 6.7 | -0.87 | – | – |
| 130 | `M95` Nisbah Kebaharuan High 52 Ming | **39.2** | 33 | 25 | 52 | 15 | BELUM CUKUP | 28 | 152/89 | -1.62 | 36 | -8.31 | -0.66 | 7.9 | -0.28 | +0.02 | -0.51 |
| 131 | `N40X36` OBV tinggi baharu + MA50 → kel | **39.2** | 33 | 17 | 50 | 30 | BELUM CUKUP | 23 | 136/42 | -1.02 | 23 | -10.68 | -0.73 | 9.6 | +0.01 | – | – |
| 132 | `M06` Minervini VCP Breakout | **39.0** | 32 | 33 | 48 | 10 | BELUM CUKUP | 30 | 104/64 | -2.89 | 36 | -3.40 | -0.37 | 5.4 | -0.66 | -1.36 | -1.48 |
| 133 | `M119` 180 Bullish (Cooper) | **39.0** | 33 | 25 | 51 | 18 | BELUM CUKUP | 30 | 239/130 | -1.45 | 36 | -10.36 | -0.81 | 6.7 | -0.54 | +0.74 | -1.27 |
| 134 | `M11` NR7 Breakout + Volume | **38.9** | 37 | 24 | 50 | 15 | BELUM CUKUP | 32 | 166/125 | -0.76 | 36 | -10.55 | -0.61 | 10.6 | -0.67 | -0.05 | -0.59 |
| 135 | `M92` CCI-50 | **38.6** | 32 | 28 | 50 | 16 | BELUM CUKUP | 36 | 804/607 | -1.47 | 36 | -7.92 | -0.59 | 7.2 | -0.74 | +0.35 | -1.36 |
| 136 | `M155` Market Cycle Strategy | **38.3** | 32 | 29 | 49 | 14 | BELUM CUKUP | 36 | 1075/718 | -3.52 | 36 | -3.37 | -0.27 | 6.2 | -0.80 | -0.24 | -2.14 |
| 137 | `M47` Holy Grail Raschke | **38.2** | 31 | 26 | 38 | 14 | BELUM CUKUP | 24 | 70/56 | -1.39 | 36 | -7.55 | -0.60 | 7.8 | -1.65 | -0.40 | -11.98 |
| 138 | `N57X16` ADX bangkit daripada <20 → kel | **38.1** | 24 | 19 | 42 | 30 | BELUM CUKUP | 20 | 88/44 | -4.62 | 23 | -4.57 | -0.51 | 5.5 | -0.78 | – | – |
| 139 | `M82` Arthur Hill Rotasi Sasaran 10% | **37.9** | 40 | 18 | 53 | 18 | BELUM CUKUP | 36 | 651/353 | -1.32 | 36 | -2.13 | -0.11 | 12.0 | -0.31 | +0.66 | -1.07 |
| 140 | `M66` IBD Undur Pertama ke Purata 50 | **37.6** | 34 | 23 | 50 | 13 | BELUM CUKUP | 35 | 403/259 | -1.60 | 36 | -7.38 | -0.56 | 8.8 | -0.65 | -0.50 | -1.30 |
| 141 | `N22X14` BB pecah atas + RSI → keluar b | **37.6** | 21 | 21 | 46 | 30 | BELUM CUKUP | 22 | 230/93 | -3.58 | 23 | -8.33 | -0.69 | 7.0 | -0.70 | – | – |
| 142 | `M91` Stochastic Pop (Bernstein/Stec | **37.6** | 32 | 17 | 50 | 9 | BELUM CUKUP | 21 | 44/36 | -3.66 | 36 | -3.43 | -0.21 | 9.5 | -0.05 | -1.65 | -0.17 |
| 143 | `M140` 猎豹出击 (Serangan Cheetah) | **37.6** | 25 | 21 | 40 | 14 | BELUM CUKUP | 20 | 52/32 | -3.18 | 36 | -8.50 | -0.85 | 6.0 | -1.18 | -0.31 | -1.12 |
| 144 | `M31` Band Walk (BB 20/2) | **37.3** | 36 | 15 | 56 | 18 | BELUM CUKUP | 31 | 434/252 | -1.42 | 36 | -6.35 | -0.39 | 9.9 | +0.01 | +0.82 | 0.01 |
| 145 | `N22X16` BB pecah atas + RSI → keluar b | **37.3** | 20 | 18 | 48 | 30 | BELUM CUKUP | 21 | 211/104 | -3.71 | 23 | -7.31 | -0.69 | 6.7 | -0.47 | – | – |
| 146 | `M101` Bulkowski: Tiga lembah menaik | **37.1** | 27 | 14 | 52 | 25 | BELUM CUKUP | 23 | 55/29 | -1.93 | 36 | -9.45 | -0.63 | 10.3 | +0.21 | -0.87 | 0.44 |
| 147 | `M141` First Thrust (Landry) | **36.6** | 12 | 5 | 35 | 15 | BELUM CUKUP | 11 | 40/20 | -5.80 | 36 | -13.99 | -0.75 | 10.4 | -1.31 | – | -4.00 |
| 148 | `M79` Radge: 20% Flipper | **36.4** | 28 | 26 | 46 | 13 | BELUM CUKUP | 35 | 612/268 | -4.47 | 36 | -4.95 | -0.31 | 8.5 | -1.19 | -0.53 | -2.27 |
| 149 | `M01` Bollinger Band + RSI | **36.3** | 41 | 11 | 48 | 17 | BELUM CUKUP | 28 | 143/60 | -0.41 | 36 | -11.07 | -0.66 | 8.1 | -0.64 | +0.47 | -2.12 |
| 150 | `M59` Anjakan Julat RSI | **36.3** | 22 | 17 | 44 | 3 | BELUM CUKUP | 17 | 40/24 | -5.69 | 36 | -6.25 | -0.60 | 6.2 | -0.53 | -3.13 | -1.51 |
| 151 | `M154` HOLP (High of Low Period) | **35.4** | 22 | 22 | 46 | 11 | BELUM CUKUP | 28 | 167/60 | -2.18 | 36 | -8.29 | -0.54 | 8.8 | -0.90 | -0.95 | -3.11 |
| 152 | `M122` Moving Momentum (ChartSchool) | **34.7** | 25 | 24 | 43 | 12 | BELUM CUKUP | 35 | 236/97 | -2.48 | 36 | -8.80 | -0.52 | 8.6 | -1.48 | -0.87 | -4.30 |
| 153 | `M81` Bensdorp Long Trend High Momen | **34.1** | 4 | 7 | 45 | 16 | BELUM CUKUP | 13 | 431/234 | -5.13 | 36 | -21.43 | -0.81 | 18.1 | -0.90 | +0.38 | -2.37 |
| 154 | `N39X36` NR7 kemudian pecah → keluar se | **34.0** | 12 | 3 | 34 | 30 | BELUM CUKUP | 14 | 61/13 | -3.48 | 22 | -13.02 | -0.86 | 10.3 | -1.16 | – | – |
| 155 | `M161` EMA 10/21 + Supertrend (10,3) | **33.8** | 26 | 14 | 53 | 18 | BELUM CUKUP | 36 | 647/440 | -1.21 | 36 | -16.85 | -0.76 | 13.6 | -0.30 | +0.67 | -0.60 |
| 156 | `M147` Improved Three-Bar Pullback | **31.6** | 11 | 13 | 40 | 11 | BELUM CUKUP | 23 | 140/65 | -5.20 | 36 | -15.74 | -0.74 | 11.8 | -1.52 | -1.10 | -1.27 |
| 157 | `M90` Pring KST | **30.7** | 13 | 17 | 47 | 11 | BELUM CUKUP | 33 | 135/77 | -2.95 | 36 | -15.19 | -0.76 | 14.3 | -0.94 | -1.17 | -2.89 |
| 158 | `M160` Measured Move Up | **30.0**⌈ | 52 | 68 | 62 | 85 | GAGAL | 33 | 212/160 | -0.97 | 36 | +3.89 | +0.68 | 2.4 | +0.71 | -0.00 | 3.64 |
| 159 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 50 | 66 | 50 | 70 | GAGAL | 23 | 353/228 | -0.88 | 23 | +8.28 | +0.99 | 3.3 | -0.22 | – | – |
| 160 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 53 | 70 | 45 | 53 | GAGAL | 36 | 2961/2511 | -0.90 | 36 | +6.28 | +1.02 | 3.2 | -1.26 | -0.51 | -6.52 |
| 161 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 74 | 48 | 48 | 41 | GAGAL | 22 | 427/264 | +1.38 | 23 | -3.30 | -0.35 | 4.6 | -0.47 | – | – |
| 162 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 46 | 61 | 49 | 70 | GAGAL | 22 | 187/85 | -1.40 | 23 | +2.43 | +0.54 | 1.6 | -0.28 | – | – |
| 163 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 62 | 46 | 47 | 40 | GAGAL | 23 | 669/472 | +0.11 | 23 | -1.57 | -0.12 | 5.6 | -0.58 | – | – |
| 164 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 39 | 66 | 49 | 54 | GAGAL | 36 | 1303/889 | -2.19 | 36 | +11.27 | +1.70 | 2.2 | -0.80 | -0.30 | -1.93 |
| 165 | `M08` SMA20 + SMA200 | **30.0**⌈ | 52 | 41 | 54 | 58 | GAGAL | 34 | 331/265 | -0.93 | 36 | -2.66 | -0.50 | 3.3 | -0.22 | +0.70 | -0.45 |
| 166 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 46 | 49 | 43 | 70 | GAGAL | 23 | 1011/877 | -0.72 | 23 | -2.01 | -0.23 | 3.4 | -1.08 | – | – |
| 167 | `M102` Stockbee SLTB | **30.0**⌈ | 57 | 46 | 54 | 20 | GAGAL | 35 | 526/393 | -1.02 | 36 | +0.40 | +0.03 | 6.2 | -0.25 | +0.00 | -0.50 |
| 168 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 38 | 47 | 44 | 70 | GAGAL | 23 | 313/185 | -1.86 | 23 | +2.99 | +0.32 | 3.9 | -1.00 | – | – |
| 169 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 40 | 46 | 41 | 70 | GAGAL | 15 | 50/9 | -1.34 | 16 | -0.08 | -0.01 | 3.4 | -0.22 | – | – |
| 170 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 32 | 48 | 46 | 70 | GAGAL | 21 | 169/51 | -2.44 | 23 | +0.37 | +0.08 | 2.2 | -0.46 | – | – |
| 171 | `M18` EMA9/21 Pullback | **30.0**⌈ | 52 | 35 | 56 | 20 | GAGAL | 36 | 634/519 | -0.53 | 36 | -8.48 | -0.87 | 5.1 | -0.03 | +1.33 | -0.09 |
| 172 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 36 | 42 | 45 | 69 | GAGAL | 23 | 385/179 | -1.70 | 23 | -0.60 | -0.08 | 3.4 | -0.88 | – | – |
| 173 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 46 | 35 | 52 | 30 | GAGAL | 22 | 181/85 | -0.92 | 23 | -4.21 | -0.43 | 4.9 | +0.10 | – | – |
| 174 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 43 | 32 | 43 | 68 | GAGAL | 19 | 311/90 | -0.51 | 23 | -5.16 | -0.47 | 6.8 | -0.93 | – | – |
| 175 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 44 | 39 | 46 | 30 | GAGAL | 23 | 939/809 | -0.52 | 23 | -6.94 | -0.51 | 5.8 | -0.73 | – | – |
| 176 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 52 | 36 | 50 | 15 | GAGAL | 31 | 181/165 | -0.52 | 36 | -6.14 | -0.61 | 6.3 | -0.63 | -0.10 | -4.28 |
| 177 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 34 | 40 | 45 | 58 | GAGAL | 23 | 367/154 | -1.69 | 23 | -1.14 | -0.16 | 3.3 | -0.84 | – | – |
| 178 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 32 | 42 | 46 | 57 | GAGAL | 20 | 155/55 | -2.41 | 23 | -0.65 | -0.09 | 3.1 | -0.50 | – | – |
| 179 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 56 | 30 | 36 | 30 | GAGAL | 23 | 181/4 | +0.15 | 23 | -5.64 | -0.62 | 5.7 | -0.73 | – | – |
| 180 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 49 | 31 | 40 | 32 | GAGAL | 21 | 334/17 | -0.26 | 23 | -6.60 | -0.49 | 8.0 | -0.71 | – | – |
| 181 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 34 | 36 | 46 | 45 | GAGAL | 23 | 539/398 | -1.35 | 23 | -3.36 | -0.32 | 5.1 | -0.77 | – | – |
| 182 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 37 | 38 | 43 | 30 | GAGAL | 23 | 812/654 | -1.10 | 23 | -3.71 | -0.40 | 4.1 | -1.09 | – | – |
| 183 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 30 | 39 | 48 | 37 | GAGAL | 23 | 224/93 | -2.03 | 23 | -0.93 | -0.15 | 2.9 | -0.52 | – | – |
| 184 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 43 | 30 | 45 | 30 | GAGAL | 23 | 812/642 | -0.43 | 23 | -8.17 | -0.61 | 8.8 | -0.89 | – | – |
| 185 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 34 | 37 | 45 | 30 | GAGAL | 22 | 503/325 | -1.61 | 23 | -4.16 | -0.48 | 4.8 | -0.83 | – | – |
| 186 | `N42X15` Lonjakan volum 2x → ekori Chan | **30.0**⌈ | 42 | 28 | 32 | 70 | GAGAL | 22 | 243/0 | -1.09 | 23 | -3.64 | -0.27 | 6.6 | -0.46 | – | – |
| 187 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 43 | 33 | 48 | 12 | GAGAL | 36 | 801/662 | -1.02 | 36 | -7.22 | -0.65 | 5.7 | -0.93 | -0.82 | -5.00 |
| 188 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 28 | 34 | 46 | 46 | GAGAL | 20 | 140/42 | -2.05 | 23 | -2.45 | -0.23 | 5.4 | -0.28 | – | – |
| 189 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 33 | 36 | 41 | 30 | GAGAL | 23 | 1049/776 | -1.36 | 23 | -5.79 | -0.61 | 4.7 | -1.28 | – | – |
| 190 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 34 | 34 | 42 | 30 | GAGAL | 23 | 1752/1466 | -1.05 | 23 | -7.19 | -0.53 | 7.0 | -1.20 | – | – |
| 191 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 34 | 29 | 46 | 30 | GAGAL | 23 | 303/179 | -1.22 | 23 | -6.33 | -0.65 | 5.0 | -0.73 | – | – |
| 192 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 48 | 22 | 38 | 30 | GAGAL | 21 | 227/6 | -0.09 | 23 | -8.51 | -0.73 | 6.3 | -0.56 | – | – |
| 193 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 29 | 31 | 48 | 36 | GAGAL | 23 | 252/153 | -2.11 | 23 | -4.25 | -0.44 | 4.2 | -0.56 | – | – |
| 194 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 32 | 31 | 42 | 30 | GAGAL | 23 | 1270/1041 | -1.13 | 23 | -7.99 | -0.68 | 6.1 | -1.19 | – | – |
| 195 | `M14` Walking with the Whales | **30.0**⌈ | 42 | 23 | 51 | 15 | GAGAL | 36 | 1305/1012 | -0.94 | 36 | -11.70 | -0.71 | 10.1 | -0.55 | +0.12 | -0.83 |
| 196 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 28 | 34 | 44 | 30 | GAGAL | 23 | 421/209 | -2.01 | 23 | -4.79 | -0.41 | 6.3 | -0.97 | – | – |
| 197 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 41 | 23 | 50 | 16 | GAGAL | 35 | 338/305 | -0.98 | 36 | -7.38 | -0.51 | 9.3 | -0.64 | +0.32 | -1.65 |
| 198 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 26 | 32 | 46 | 30 | GAGAL | 21 | 182/83 | -3.07 | 23 | -3.10 | -0.32 | 4.2 | -0.68 | – | – |
| 199 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 26 | 32 | 44 | 30 | GAGAL | 22 | 282/127 | -3.00 | 23 | -4.14 | -0.44 | 4.3 | -0.91 | – | – |
| 200 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 46 | 22 | 31 | 30 | GAGAL | 21 | 220/0 | -0.22 | 23 | -8.51 | -0.73 | 6.3 | -0.56 | – | – |
| 201 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 26 | 29 | 46 | 30 | GAGAL | 22 | 242/118 | -2.29 | 23 | -4.41 | -0.38 | 5.8 | -0.70 | – | – |
| 202 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 27 | 27 | 47 | 30 | GAGAL | 23 | 213/77 | -2.26 | 23 | -4.00 | -0.50 | 4.8 | -0.50 | – | – |
| 203 | `M02` MACD + SMA200 | **30.0**⌈ | 34 | 26 | 46 | 14 | GAGAL | 36 | 244/153 | -2.56 | 36 | -1.63 | -0.10 | 8.8 | -1.13 | -0.14 | -6.14 |
| 204 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 26 | 30 | 44 | 30 | GAGAL | 23 | 440/309 | -1.70 | 23 | -6.97 | -0.53 | 7.2 | -0.96 | – | – |
| 205 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 25 | 34 | 39 | 30 | GAGAL | 23 | 80/33 | -2.03 | 23 | -5.02 | -0.61 | 4.3 | -1.11 | – | – |
| 206 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 26 | 28 | 44 | 30 | GAGAL | 23 | 614/437 | -1.72 | 23 | -6.19 | -0.62 | 5.7 | -0.94 | – | – |
| 207 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 24 | 24 | 42 | 70 | GAGAL | 19 | 231/74 | -3.60 | 23 | -4.32 | -0.47 | 5.2 | -0.95 | – | – |
| 208 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 36 | 22 | 36 | 30 | GAGAL | 21 | 253/4 | -0.83 | 23 | -8.12 | -0.70 | 7.0 | -0.61 | – | – |
| 209 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 25 | 29 | 39 | 30 | GAGAL | 19 | 74/17 | -2.55 | 23 | -1.88 | -0.30 | 3.2 | -0.77 | – | – |
| 210 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 24 | 26 | 46 | 30 | GAGAL | 23 | 366/149 | -1.94 | 23 | -5.83 | -0.36 | 7.5 | -0.77 | – | – |
| 211 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 25 | 26 | 41 | 30 | GAGAL | 19 | 132/32 | -3.47 | 23 | -2.99 | -0.30 | 4.5 | -0.75 | – | – |
| 212 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 28 | 25 | 49 | 14 | GAGAL | 36 | 729/522 | -1.46 | 36 | -8.26 | -0.56 | 7.8 | -0.81 | -0.18 | -3.04 |
| 213 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 38 | 20 | 29 | 30 | GAGAL | 21 | 302/0 | -0.68 | 23 | -9.73 | -0.62 | 10.4 | -0.79 | – | – |
| 214 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 22 | 24 | 42 | 42 | GAGAL | 22 | 366/164 | -2.57 | 23 | -7.85 | -0.54 | 9.5 | -1.24 | – | – |
| 215 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 24 | 23 | 43 | 30 | GAGAL | 22 | 171/65 | -2.68 | 23 | -5.82 | -0.46 | 6.4 | -0.85 | – | – |
| 216 | `M148` Natural Number Method | **30.0**⌈ | 24 | 31 | 45 | 10 | GAGAL | 35 | 298/249 | -2.63 | 36 | -8.75 | -0.59 | 6.2 | -1.30 | -1.45 | -4.65 |
| 217 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 23 | 22 | 45 | 30 | GAGAL | 21 | 184/64 | -3.48 | 23 | -6.10 | -0.66 | 4.8 | -0.66 | – | – |
| 218 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 22 | 23 | 41 | 33 | GAGAL | 23 | 218/34 | -2.67 | 23 | -6.03 | -0.49 | 5.9 | -0.85 | – | – |
| 219 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 24 | 24 | 48 | 13 | GAGAL | 34 | 657/408 | -3.48 | 36 | -7.03 | -0.47 | 7.9 | -0.98 | -0.52 | -11.57 |
| 220 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 21 | 21 | 46 | 30 | GAGAL | 21 | 158/55 | -2.71 | 23 | -8.26 | -0.76 | 7.0 | -0.42 | – | – |
| 221 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 21 | 22 | 38 | 30 | GAGAL | 18 | 63/14 | -2.97 | 23 | -3.75 | -0.54 | 3.8 | -0.76 | – | – |
| 222 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 24 | 22 | 25 | 58 | GAGAL | 10 | 58/0 | -2.33 | 23 | -3.54 | -0.31 | 6.1 | -0.98 | – | – |
| 223 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 19 | 22 | 42 | 30 | GAGAL | 23 | 557/379 | -1.94 | 23 | -8.18 | -0.69 | 7.4 | -1.25 | – | – |
| 224 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 20 | 22 | 36 | 11 | GAGAL | 34 | 330/284 | -1.54 | 36 | -15.64 | -0.91 | 11.0 | -2.27 | -1.11 | -3.99 |
| 225 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 19 | 21 | 45 | 9 | GAGAL | 28 | 104/93 | -2.45 | 36 | -10.68 | -0.72 | 8.8 | -1.12 | -1.63 | -4.05 |
| 226 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 16 | 15 | 45 | 30 | GAGAL | 23 | 335/190 | -2.13 | 23 | -11.36 | -0.82 | 9.2 | -0.87 | – | – |
| 227 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 16 | 13 | 43 | 30 | GAGAL | 22 | 331/178 | -2.26 | 23 | -12.23 | -0.84 | 10.3 | -1.03 | – | – |
| 228 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 11 | 13 | 42 | 30 | GAGAL | 21 | 275/109 | -3.19 | 23 | -14.44 | -0.74 | 12.3 | -1.16 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.6** | 0 | 8 | 30 | 6 | BELUM CUKUP | 20 | 56/38 | -5.20 | 36 | -19.99 | -1.00 | 13.3 | -2.41 | -2.30 | -10.85 |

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

