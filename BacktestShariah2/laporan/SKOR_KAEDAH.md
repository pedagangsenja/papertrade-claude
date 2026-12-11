# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-09):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 136 · GAGAL 93 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-11 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-09; 229 kaedah; 38 hari beli langsung (rejim ON 1, OFF 37). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-12-02 lawan pulangan lorong T4 sejak itu, 229 kaedah: Spearman ρ = +0.130 (p = 0.049). Positif dan p < 0.05: skor meramal pangkat.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **63.9** | 79 | 72 | 62 | 96 | BELUM CUKUP | 29 | 95/58 | +0.63 | 39 | +5.45 | +0.78 | 3.2 | +0.99 | +2.80 | 1.52 |
| 2 | `M48` Cooper 1-2-3-4 | **56.9** | 62 | 63 | 56 | 77 | BELUM CUKUP | 27 | 96/39 | -0.28 | 39 | +7.78 | +1.36 | 2.2 | +0.47 | -0.62 | 0.82 |
| 3 | `N204X36` Undur RSI2, gap 2%, RSI silang | **56.7** | 92 | 78 | 52 | 70 | BELUM CUKUP | 8 | 19/5 | +3.15 | 14 | +1.30 | +0.22 | 2.0 | +1.53 | – | – |
| 4 | `M151` Outside Bar Failure | **56.0** | 57 | 67 | 56 | 56 | BELUM CUKUP | 34 | 180/102 | -0.75 | 39 | +2.77 | +0.53 | 1.6 | +0.02 | -0.07 | 0.04 |
| 5 | `M74` Lulus Baharu Trend Template Mi | **55.9** | 61 | 58 | 57 | 59 | BELUM CUKUP | 38 | 137/94 | -0.71 | 39 | +1.82 | +0.25 | 3.1 | +0.10 | +0.11 | 0.13 |
| 6 | `M25` VWAP Wave (proksi harian) | **54.4** | 58 | 54 | 59 | 57 | BELUM CUKUP | 34 | 270/219 | -0.88 | 39 | +1.13 | +0.14 | 4.1 | +0.36 | +1.34 | 1.49 |
| 7 | `M70` Pecahan Hari Dalam | **53.7** | 62 | 54 | 54 | 45 | BELUM CUKUP | 38 | 656/571 | -0.69 | 39 | -0.48 | -0.07 | 2.8 | -0.27 | -1.02 | -0.51 |
| 8 | `M10` EMA3 + CCI + MACD | **53.4** | 50 | 62 | 56 | 58 | BELUM CUKUP | 32 | 178/95 | -1.28 | 39 | +8.25 | +1.25 | 2.5 | +0.03 | +0.21 | 0.08 |
| 9 | `M23` Breitstein Kapitulasi + Kesina | **53.3** | 63 | 47 | 61 | 46 | BELUM CUKUP | 32 | 147/121 | -0.62 | 39 | -2.33 | -0.35 | 3.4 | +0.66 | +0.21 | 1.93 |
| 10 | `M104` High Tight Flag / Power Play | **52.5** | 100 | 83 | 47 | 85 | BELUM CUKUP | 2 | 2/0 | +17.50 | 24 | +3.08 | +3.36 | 0.2 | +2.24 | – | 7.85 |
| 11 | `M133` Bull Hook (Crabel) | **52.4** | 54 | 51 | 59 | 56 | BELUM CUKUP | 22 | 66/59 | -0.82 | 39 | -0.09 | -0.01 | 3.4 | +0.80 | +3.07 | 4.80 |
| 12 | `M158` Doubly Adaptive Profit Targets | **52.3** | 62 | 44 | 60 | 44 | BELUM CUKUP | 35 | 447/263 | -0.44 | 39 | +0.39 | +0.04 | 4.4 | +0.46 | +1.48 | 0.78 |
| 13 | `M46` Jurang Naik Boleh Beli (Buyabl | **52.0** | 51 | 62 | 49 | 57 | BELUM CUKUP | 17 | 43/31 | -1.43 | 39 | +2.12 | +0.43 | 1.7 | +0.01 | +0.40 | 0.02 |
| 14 | `N124X15` Episodic pivot gap 8-10% → eko | **52.0** | 92 | 39 | 35 | 70 | BELUM CUKUP | 17 | 64/0 | +2.19 | 26 | -1.80 | -0.13 | 5.5 | -0.03 | – | – |
| 15 | `M51` O'Neil Cawan & Pemegang | **51.9** | 100 | 71 | 41 | 85 | BELUM CUKUP | 2 | 3/1 | +3.55 | 29 | +0.98 | +0.60 | 0.6 | +1.17 | – | 3.69 |
| 16 | `M138` 直升机空中加油 (Helikopter isi minyak | **51.5** | 96 | 52 | 33 | 41 | BELUM CUKUP | 6 | 6/0 | +1.71 | 32 | -1.65 | -0.60 | 0.9 | +0.20 | – | 0.34 |
| 17 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.0** | 89 | 89 | 39 | 85 | BELUM CUKUP | 1 | 1/0 | +12.55 | 8 | +1.69 | +2.35 | 0.4 | +1.39 | – | 4.10 |
| 18 | `M145` Yum-Yum Continuation | **50.3** | 43 | 55 | 55 | 57 | BELUM CUKUP | 30 | 334/123 | -1.44 | 39 | +2.26 | +0.59 | 1.6 | -0.04 | +0.62 | -0.03 |
| 19 | `N42X14` Lonjakan volum 2x → keluar bil | **50.1** | 61 | 36 | 50 | 70 | BELUM CUKUP | 24 | 279/131 | -0.31 | 26 | -0.17 | -0.01 | 5.6 | -0.31 | – | – |
| 20 | `M33` Supertrend + SMA10 | **50.0** | 38 | 54 | 57 | 76 | BELUM CUKUP | 32 | 254/137 | -1.89 | 39 | +5.05 | +0.69 | 2.9 | +0.17 | +0.50 | 0.65 |
| 21 | `M131` Ross Hook (Joe Ross) | **49.6** | 57 | 46 | 57 | 27 | BELUM CUKUP | 34 | 306/178 | -0.88 | 39 | -0.72 | -0.08 | 4.3 | +0.18 | +0.58 | 0.32 |
| 22 | `M93` Bollinger Kaedah II: %b + MFI | **49.6** | 59 | 40 | 58 | 34 | BELUM CUKUP | 34 | 317/142 | -0.47 | 39 | +0.45 | +0.05 | 4.1 | +0.26 | +1.73 | 0.28 |
| 23 | `M137` Livermore System | **49.6** | 43 | 50 | 56 | 58 | BELUM CUKUP | 35 | 217/116 | -1.62 | 39 | +1.80 | +0.31 | 2.6 | -0.00 | +0.76 | -0.01 |
| 24 | `M45` High 52 Minggu (George & Hwang | **49.6** | 48 | 42 | 37 | 85 | BELUM CUKUP | 2 | 6/1 | -0.90 | 28 | -1.07 | -0.45 | 1.1 | +0.72 | – | 1.43 |
| 25 | `M132` Ascending Scallop (Bulkowski) | **49.5** | 41 | 54 | 54 | 54 | BELUM CUKUP | 26 | 108/59 | -1.72 | 39 | +3.89 | +0.51 | 3.3 | +0.08 | -0.39 | 0.40 |
| 26 | `M118` Expansion Pivot (Cooper) | **49.4** | 50 | 40 | 56 | 63 | BELUM CUKUP | 29 | 125/62 | -1.11 | 39 | -1.64 | -0.14 | 4.8 | +0.27 | +1.29 | 0.71 |
| 27 | `N37X17` Gap and go → keluar bila adx14 | **49.4** | 52 | 41 | 47 | 70 | BELUM CUKUP | 20 | 125/67 | -0.79 | 26 | +1.16 | +0.14 | 3.3 | -0.36 | – | – |
| 28 | `M07` Qullamaggie Breakout | **49.4** | 36 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 39 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 29 | `M35` Pocket Pivot Morales & Kacher | **49.3** | 65 | 45 | 56 | 17 | BELUM CUKUP | 36 | 450/389 | -0.48 | 39 | -1.44 | -0.16 | 5.7 | -0.05 | +0.56 | -0.19 |
| 30 | `M117` Landry Pullback (high 2 bulan) | **49.1** | 64 | 33 | 58 | 37 | BELUM CUKUP | 28 | 182/52 | +0.09 | 39 | -4.81 | -0.41 | 6.3 | +0.59 | +1.82 | 0.50 |
| 31 | `M27` Price Action 4 Tiang | **48.7** | 46 | 31 | 43 | 15 | BELUM CUKUP | 2 | 545/531 | -1.33 | 39 | -4.16 | -0.81 | 3.6 | -0.39 | – | -1.14 |
| 32 | `M56` Gray & Vogel Momentum Lancar ( | **48.7** | 18 | 29 | 27 | 15 | BELUM CUKUP | 1 | 5/1 | -2.72 | 8 | -2.54 | -0.38 | 4.2 | -0.24 | – | -0.86 |
| 33 | `M12` Parabolic SAR | **48.6** | 43 | 50 | 52 | 52 | BELUM CUKUP | 38 | 643/393 | -1.73 | 39 | +0.69 | +0.10 | 3.0 | -0.47 | -0.89 | -0.83 |
| 34 | `M124` 'Last' Stochastic Technique (C | **48.5** | 40 | 50 | 54 | 53 | BELUM CUKUP | 37 | 592/393 | -1.83 | 39 | +2.38 | +0.27 | 3.6 | -0.26 | -0.44 | -0.55 |
| 35 | `M84` Jarak purata bergerak MAD 21/2 | **48.4** | 36 | 19 | 41 | 55 | BELUM CUKUP | 2 | 111/50 | -1.53 | 28 | -6.07 | -0.69 | 6.4 | -0.10 | – | -0.20 |
| 36 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.8** | 29 | 17 | 41 | 15 | BELUM CUKUP | 2 | 73/50 | -2.56 | 38 | -8.85 | -0.79 | 9.2 | -0.10 | – | -0.23 |
| 37 | `M80` Radge Saluran Purata Bergerak  | **47.7** | 59 | 31 | 59 | 35 | BELUM CUKUP | 34 | 406/142 | -0.26 | 39 | -3.57 | -0.33 | 6.1 | +0.40 | +1.54 | 0.46 |
| 38 | `M54` IBD Power Trend | **47.6** | 42 | 45 | 52 | 52 | BELUM CUKUP | 32 | 259/153 | -1.79 | 39 | +0.81 | +0.08 | 5.3 | -0.36 | -0.03 | -0.59 |
| 39 | `M96` Momo India: Ranking Sharpe 3/6 | **47.1** | 20 | 15 | 20 | 15 | BELUM CUKUP | 2 | 13/6 | -5.30 | 28 | -7.15 | -0.92 | 6.9 | -1.74 | – | -7.13 |
| 40 | `N50X14` Mampat + pecah volum 1.5x → ke | **47.0** | 62 | 36 | 42 | 30 | BELUM CUKUP | 20 | 66/24 | +0.39 | 26 | -7.85 | -0.56 | 7.2 | -0.62 | – | – |
| 41 | `M129` Wick Play | **46.9** | 42 | 44 | 46 | 35 | BELUM CUKUP | 15 | 36/16 | -1.71 | 39 | +1.28 | +0.23 | 2.6 | -0.06 | +0.47 | -0.16 |
| 42 | `M30` BB Free Bar + Himpitan 50/2.5 | **46.8** | 49 | 34 | 57 | 37 | BELUM CUKUP | 27 | 240/141 | -1.15 | 39 | +0.51 | +0.05 | 5.8 | +0.27 | +0.37 | 0.42 |
| 43 | `N64X17` Episodic pivot → keluar bila a | **46.8** | 47 | 33 | 44 | 70 | BELUM CUKUP | 17 | 76/33 | -0.80 | 26 | -2.52 | -0.31 | 3.3 | -0.38 | – | – |
| 44 | `M41` FW Penyatuan Mingguan | **46.7** | 50 | 24 | 46 | 38 | BELUM CUKUP | 8 | 80/16 | -0.37 | 38 | -6.89 | -0.59 | 6.3 | +0.40 | +2.06 | 0.52 |
| 45 | `M142` Pecahan volum dari dasar (底部放量 | **46.6** | 59 | 29 | 48 | 41 | BELUM CUKUP | 21 | 66/18 | -0.12 | 37 | -2.68 | -0.31 | 4.1 | +0.16 | +2.32 | 0.22 |
| 46 | `M94` Pecutan Momentum (Chen, Yu & W | **46.6** | 12 | 7 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -5.12 | 28 | -14.31 | -0.66 | 12.4 | -0.48 | – | -1.31 |
| 47 | `M39` Radge Pecahan Bollinger 100 ha | **46.5** | 33 | 50 | 53 | 54 | BELUM CUKUP | 32 | 274/82 | -2.56 | 39 | +3.52 | +0.54 | 2.4 | -0.24 | -0.40 | -0.39 |
| 48 | `M100` Bulkowski Segi Empat & Segi Ti | **46.5** | 53 | 42 | 51 | 17 | BELUM CUKUP | 22 | 74/48 | -0.83 | 39 | -1.93 | -0.24 | 3.9 | -0.11 | +0.52 | -0.38 |
| 49 | `M37` Weinstein Peringkat 2 | **46.2** | 30 | 42 | 31 | 15 | BELUM CUKUP | 5 | 11/1 | -1.66 | 33 | -3.55 | -0.71 | 1.8 | -0.30 | – | -0.38 |
| 50 | `N37X36` Gap and go → keluar selepas DU | **45.7** | 41 | 33 | 45 | 70 | BELUM CUKUP | 21 | 123/58 | -1.48 | 26 | -1.10 | -0.14 | 3.3 | -0.56 | – | – |
| 51 | `N65X36` Gap 4% + volum + hampir 52w →  | **45.5** | 45 | 24 | 37 | 70 | BELUM CUKUP | 11 | 42/6 | -0.78 | 26 | -3.46 | -0.45 | 3.2 | -0.43 | – | – |
| 52 | `N51X16` BB squeeze + Supertrend → kelu | **45.4** | 51 | 37 | 35 | 30 | BELUM CUKUP | 17 | 33/6 | -0.51 | 26 | -4.81 | -0.58 | 4.3 | -0.82 | – | – |
| 53 | `M130` 多方炮 (dua lilin hijau mengapit  | **45.3** | 51 | 24 | 43 | 23 | BELUM CUKUP | 10 | 16/5 | -0.30 | 37 | -3.51 | -0.35 | 4.7 | +0.35 | – | 0.28 |
| 54 | `N68X16` Bullish engulfing + EMA21 → ke | **45.1** | 49 | 31 | 50 | 30 | BELUM CUKUP | 24 | 230/121 | -0.90 | 26 | -2.63 | -0.22 | 6.4 | -0.35 | – | – |
| 55 | `N64X14` Episodic pivot → keluar bila r | **45.1** | 40 | 29 | 44 | 70 | BELUM CUKUP | 17 | 75/28 | -1.27 | 26 | -3.54 | -0.44 | 3.1 | -0.39 | – | – |
| 56 | `N64X36` Episodic pivot → keluar selepa | **44.9** | 45 | 27 | 43 | 54 | BELUM CUKUP | 17 | 75/22 | -0.82 | 26 | -3.61 | -0.41 | 3.7 | -0.35 | – | – |
| 57 | `M77` Undercut & Rally pada Purata B | **44.8** | 53 | 35 | 50 | 17 | BELUM CUKUP | 28 | 75/58 | -0.80 | 39 | -7.15 | -0.77 | 4.0 | -0.44 | +0.53 | -0.42 |
| 58 | `M87` IBD Tapak Menaik | **44.5** | 35 | 32 | 44 | 17 | BELUM CUKUP | 10 | 13/9 | -2.40 | 39 | -4.48 | -0.57 | 4.9 | +0.03 | – | 0.07 |
| 59 | `M64` O'Neil Tiga Minggu Ketat | **44.5** | 25 | 20 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.25 | 39 | -4.91 | -0.87 | 3.6 | -1.15 | – | -9.71 |
| 60 | `M38` Darvas Kotak | **44.4** | 30 | 19 | 39 | 37 | BELUM CUKUP | 7 | 35/3 | -1.67 | 38 | -5.62 | -0.48 | 7.8 | +0.26 | – | 0.72 |
| 61 | `M15` Break & Retest + Henti ATR | **44.2** | 52 | 26 | 58 | 32 | BELUM CUKUP | 37 | 429/350 | -0.47 | 39 | -9.87 | -0.64 | 8.6 | +0.19 | +1.55 | 0.36 |
| 62 | `M157` Consolidation Pivot Breakout ( | **44.2** | 32 | 36 | 33 | 15 | BELUM CUKUP | 9 | 11/5 | -1.99 | 36 | -2.91 | -0.82 | 2.0 | -0.69 | – | -1.06 |
| 63 | `N50X17` Mampat + pecah volum 1.5x → ke | **43.9** | 53 | 26 | 40 | 30 | BELUM CUKUP | 20 | 65/18 | +0.04 | 26 | -10.34 | -0.65 | 8.8 | -0.69 | – | – |
| 64 | `N65X14` Gap 4% + volum + hampir 52w →  | **43.8** | 29 | 25 | 38 | 70 | BELUM CUKUP | 11 | 42/14 | -2.00 | 26 | -3.28 | -0.39 | 3.4 | -0.65 | – | – |
| 65 | `M153` Range Leader | **43.7** | 52 | 33 | 51 | 16 | BELUM CUKUP | 38 | 2050/1880 | -0.58 | 39 | -5.24 | -0.40 | 8.8 | -0.59 | +0.32 | -3.06 |
| 66 | `M128` Inventory Retracement Bar (IRB | **43.6** | 50 | 32 | 54 | 16 | BELUM CUKUP | 35 | 257/201 | -1.01 | 39 | -4.34 | -0.39 | 7.2 | -0.24 | +0.31 | -0.84 |
| 67 | `M149` 3-Step Pullback | **43.5** | 43 | 36 | 56 | 16 | BELUM CUKUP | 33 | 290/126 | -1.51 | 39 | -1.01 | -0.09 | 6.4 | +0.05 | -0.10 | 0.04 |
| 68 | `M28` VWAP Separator + Kiss Pivot | **43.5** | 53 | 32 | 51 | 15 | BELUM CUKUP | 33 | 183/169 | -0.44 | 39 | -8.78 | -0.87 | 6.4 | -0.54 | +0.03 | -3.50 |
| 69 | `M21` Marius 3 Persediaan (Pecahan+J | **43.4** | 30 | 38 | 41 | 15 | BELUM CUKUP | 12 | 17/12 | -2.20 | 31 | -4.61 | -0.83 | 2.4 | -0.21 | – | -0.21 |
| 70 | `M115` Bow Tie (Landry) | **43.2** | 36 | 30 | 46 | 14 | BELUM CUKUP | 13 | 39/31 | -2.65 | 39 | -7.40 | -0.68 | 6.4 | -0.23 | -0.26 | -0.83 |
| 71 | `M120` Reversal New Highs | **43.1** | 41 | 29 | 44 | 15 | BELUM CUKUP | 15 | 24/15 | -1.84 | 39 | -5.39 | -0.75 | 4.1 | -0.28 | – | -1.12 |
| 72 | `M121` High 2 bull flag (Brooks) | **43.0** | 26 | 27 | 29 | 15 | BELUM CUKUP | 8 | 12/3 | -2.34 | 35 | -3.65 | -0.47 | 4.8 | -0.97 | – | -8.08 |
| 73 | `N64X16` Episodic pivot → keluar bila s | **42.7** | 33 | 26 | 43 | 55 | BELUM CUKUP | 17 | 76/27 | -1.56 | 26 | -4.04 | -0.51 | 3.0 | -0.47 | – | – |
| 74 | `M04` BB Squeeze Breakout | **42.5** | 36 | 32 | 57 | 23 | BELUM CUKUP | 29 | 171/99 | -2.02 | 39 | -0.20 | -0.02 | 5.4 | +0.20 | -0.17 | 0.26 |
| 75 | `N36X14` Pocket pivot → keluar bila rsi | **42.4** | 34 | 26 | 46 | 69 | BELUM CUKUP | 25 | 356/154 | -1.67 | 26 | -4.92 | -0.48 | 4.8 | -0.83 | – | – |
| 76 | `M89` Chande 65sma-3cc | **42.3** | 40 | 38 | 53 | 13 | BELUM CUKUP | 34 | 253/164 | -2.27 | 39 | -0.76 | -0.07 | 6.3 | -0.32 | -0.45 | -0.80 |
| 77 | `M68` Kell Base n' Break | **42.2** | 37 | 38 | 49 | 10 | BELUM CUKUP | 23 | 72/27 | -2.23 | 39 | -2.25 | -0.28 | 3.2 | -0.09 | -1.24 | -0.42 |
| 78 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **42.2** | 35 | 36 | 37 | 15 | BELUM CUKUP | 17 | 31/20 | -1.69 | 38 | -2.78 | -0.52 | 2.5 | -0.98 | – | -5.88 |
| 79 | `N124X36` Episodic pivot gap 8-10% → kel | **42.1** | 39 | 23 | 43 | 30 | BELUM CUKUP | 18 | 67/32 | -1.18 | 26 | -7.41 | -0.62 | 6.0 | -0.57 | – | – |
| 80 | `M127` Slingshot Bullish | **41.9** | 37 | 32 | 49 | 19 | BELUM CUKUP | 25 | 125/102 | -1.83 | 39 | -8.35 | -0.80 | 5.8 | -0.65 | +0.96 | -0.66 |
| 81 | `M36` Turtle 55/20 | **41.7** | 39 | 34 | 54 | 16 | BELUM CUKUP | 35 | 398/247 | -1.92 | 39 | -1.60 | -0.11 | 7.7 | -0.19 | +0.18 | -0.34 |
| 82 | `M34` Carter TTM Squeeze | **41.7** | 46 | 28 | 53 | 15 | BELUM CUKUP | 32 | 140/76 | -1.45 | 39 | -4.16 | -0.33 | 7.0 | -0.17 | -0.12 | -0.36 |
| 83 | `N48X36` Inside day pecah → keluar sele | **41.7** | 40 | 26 | 45 | 30 | BELUM CUKUP | 25 | 549/419 | -0.63 | 26 | -9.49 | -0.87 | 6.5 | -0.93 | – | – |
| 84 | `M144` Screw Bar | **41.7** | 18 | 26 | 36 | 15 | BELUM CUKUP | 9 | 31/27 | -4.96 | 37 | -8.88 | -0.96 | 4.7 | -1.00 | – | -1.06 |
| 85 | `M99` Three Line Break | **41.6** | 40 | 34 | 52 | 14 | BELUM CUKUP | 36 | 284/169 | -1.83 | 39 | -1.89 | -0.15 | 5.8 | -0.47 | -0.28 | -1.39 |
| 86 | `M105` Supertrend tulen | **41.6** | 38 | 34 | 55 | 15 | BELUM CUKUP | 34 | 492/257 | -1.93 | 39 | -1.71 | -0.14 | 6.3 | -0.05 | -0.06 | -0.12 |
| 87 | `N37X14` Gap and go → keluar bila rsi14 | **41.5** | 32 | 24 | 47 | 37 | BELUM CUKUP | 20 | 121/59 | -1.66 | 26 | -5.59 | -0.42 | 5.8 | -0.39 | – | – |
| 88 | `M135` 3rd Watch | **41.5** | 24 | 17 | 35 | 15 | BELUM CUKUP | 9 | 15/8 | -8.09 | 39 | -5.74 | -0.68 | 4.9 | -0.90 | – | -4.34 |
| 89 | `M32` Momentum Burst | **41.3** | 43 | 23 | 53 | 19 | BELUM CUKUP | 25 | 87/56 | -1.28 | 39 | -8.35 | -0.59 | 9.2 | +0.02 | +0.74 | 0.04 |
| 90 | `N40X16` OBV tinggi baharu + MA50 → kel | **41.1** | 35 | 24 | 51 | 30 | BELUM CUKUP | 25 | 183/92 | -1.13 | 26 | -7.98 | -0.49 | 8.3 | -0.14 | – | – |
| 91 | `M49` Ichimoku (Tutup Atas Awan + Te | **40.7** | 40 | 33 | 50 | 14 | BELUM CUKUP | 38 | 454/314 | -1.84 | 39 | -4.95 | -0.44 | 5.1 | -0.75 | -0.41 | -0.91 |
| 92 | `M44` Tapak Rata IBD | **40.7** | 21 | 33 | 30 | 15 | BELUM CUKUP | 12 | 14/9 | -4.66 | 39 | -7.72 | -0.92 | 4.4 | -1.66 | – | -23.01 |
| 93 | `M01` Bollinger Band + RSI | **40.6** | 60 | 16 | 50 | 17 | BELUM CUKUP | 29 | 144/66 | +0.60 | 39 | -10.71 | -0.64 | 8.2 | -0.49 | +0.51 | -1.51 |
| 94 | `M67` Rayner Teo: Ujian Ketiga pada  | **40.6** | 39 | 32 | 47 | 8 | BELUM CUKUP | 25 | 46/28 | -1.71 | 39 | -4.90 | -0.41 | 7.5 | -0.42 | -1.75 | -1.35 |
| 95 | `M111` Sistem Volatiliti Wilder | **40.5** | 37 | 32 | 55 | 12 | BELUM CUKUP | 36 | 396/192 | -1.88 | 39 | -3.29 | -0.31 | 5.6 | -0.10 | -0.71 | -0.21 |
| 96 | `M134` First Kiss After Daylight (Lan | **40.1** | 38 | 25 | 53 | 15 | BELUM CUKUP | 29 | 90/49 | -1.51 | 39 | -8.94 | -0.67 | 7.0 | +0.03 | -0.15 | 0.03 |
| 97 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **40.0** | 34 | 35 | 50 | 13 | BELUM CUKUP | 34 | 175/82 | -2.70 | 39 | -1.06 | -0.10 | 5.7 | -0.58 | -0.54 | -1.64 |
| 98 | `M150` Trend Bar Failure (Brooks) | **40.0** | 35 | 28 | 49 | 18 | BELUM CUKUP | 31 | 148/122 | -1.54 | 39 | -9.16 | -0.88 | 5.5 | -0.71 | +0.86 | -2.15 |
| 99 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **39.7** | 43 | 23 | 54 | 16 | BELUM CUKUP | 38 | 1468/1374 | -0.16 | 39 | -12.19 | -1.00 | 8.0 | -0.24 | +0.31 | -1.25 |
| 100 | `M107` Golden Cross SMA50/200 | **39.6** | 28 | 32 | 46 | 17 | BELUM CUKUP | 26 | 58/17 | -2.29 | 39 | -4.44 | -0.43 | 4.8 | -0.34 | +0.62 | -0.41 |
| 101 | `M116` 2/20 EMA Breakout (Landry) | **39.3** | 41 | 25 | 53 | 14 | BELUM CUKUP | 38 | 823/652 | -0.95 | 39 | -7.53 | -0.48 | 9.4 | -0.41 | -0.32 | -1.52 |
| 102 | `M126` Hidden Smash Day (beli, Larry  | **39.3** | 23 | 24 | 37 | 15 | BELUM CUKUP | 15 | 25/13 | -3.08 | 38 | -9.36 | -0.84 | 6.0 | -0.85 | – | -0.83 |
| 103 | `M125` 2-Bar Breakout | **39.1** | 36 | 30 | 50 | 13 | BELUM CUKUP | 38 | 1525/749 | -2.78 | 39 | -2.95 | -0.20 | 6.6 | -0.71 | -0.65 | -0.34 |
| 104 | `M50` Elder Triple Screen | **39.1** | 40 | 24 | 52 | 15 | BELUM CUKUP | 38 | 799/609 | -1.34 | 39 | -10.93 | -0.79 | 8.2 | -0.51 | +0.03 | -0.71 |
| 105 | `M88` O'Neil Shakeout +3 | **39.1** | 34 | 29 | 49 | 11 | BELUM CUKUP | 30 | 146/100 | -3.63 | 39 | -6.42 | -0.39 | 9.6 | -0.72 | -1.06 | -0.98 |
| 106 | `M136` Short/Intermediate-term Low (L | **39.0** | 31 | 31 | 52 | 16 | BELUM CUKUP | 38 | 1227/601 | -2.05 | 39 | -6.04 | -0.57 | 4.7 | -0.51 | +0.15 | -0.26 |
| 107 | `M152` Spike & Ledge | **39.0** | 29 | 32 | 44 | 16 | BELUM CUKUP | 29 | 87/16 | -2.75 | 39 | -3.62 | -0.29 | 5.7 | -0.56 | +0.30 | -1.23 |
| 108 | `M26` Garis Trend Undur 3 Sentuhan + | **38.9** | 36 | 23 | 50 | 16 | BELUM CUKUP | 30 | 116/84 | -0.91 | 39 | -11.23 | -0.92 | 6.1 | -0.60 | +0.39 | -0.69 |
| 109 | `M55` Guppy GMMA | **38.8** | 38 | 24 | 51 | 14 | BELUM CUKUP | 35 | 378/229 | -1.43 | 39 | -8.41 | -0.73 | 6.6 | -0.53 | -0.30 | -1.06 |
| 110 | `M05` MACD Divergence + Pengesahan | **38.7** | 30 | 29 | 40 | 10 | BELUM CUKUP | 22 | 50/22 | -3.62 | 39 | -6.68 | -0.61 | 4.0 | -1.11 | -1.47 | -1.47 |
| 111 | `N37X16` Gap and go → keluar bila super | **38.4** | 28 | 17 | 46 | 30 | BELUM CUKUP | 21 | 122/64 | -1.84 | 26 | -5.94 | -0.84 | 3.9 | -0.55 | – | – |
| 112 | `M11` NR7 Breakout + Volume | **38.2** | 39 | 21 | 51 | 14 | BELUM CUKUP | 34 | 169/127 | -0.63 | 39 | -13.11 | -0.76 | 11.0 | -0.57 | -0.24 | -0.47 |
| 113 | `M140` 猎豹出击 (Serangan Cheetah) | **38.0** | 30 | 20 | 43 | 13 | BELUM CUKUP | 22 | 55/34 | -2.09 | 39 | -8.70 | -0.86 | 6.3 | -0.86 | -0.49 | -0.79 |
| 114 | `M156` Single Penetration (DiNapoli) | **37.9** | 40 | 20 | 50 | 16 | BELUM CUKUP | 37 | 377/312 | -0.91 | 39 | -10.58 | -0.63 | 9.9 | -0.67 | +0.30 | -1.64 |
| 115 | `M06` Minervini VCP Breakout | **37.6** | 31 | 28 | 48 | 10 | BELUM CUKUP | 32 | 110/66 | -2.98 | 39 | -5.73 | -0.59 | 5.7 | -0.74 | -1.38 | -1.57 |
| 116 | `M57` Landry Trend Knockout (TKO) | **37.5** | 35 | 24 | 48 | 13 | BELUM CUKUP | 36 | 233/175 | -1.94 | 39 | -8.46 | -0.97 | 5.0 | -0.98 | -0.61 | -2.20 |
| 117 | `N22X14` BB pecah atas + RSI → keluar b | **37.4** | 23 | 20 | 47 | 30 | BELUM CUKUP | 24 | 244/100 | -3.01 | 26 | -9.45 | -0.78 | 7.3 | -0.62 | – | – |
| 118 | `M95` Nisbah Kebaharuan High 52 Ming | **37.3** | 30 | 22 | 52 | 15 | BELUM CUKUP | 30 | 156/90 | -1.70 | 39 | -10.66 | -0.81 | 8.3 | -0.33 | -0.10 | -0.57 |
| 119 | `M119` 180 Bullish (Cooper) | **37.2** | 29 | 23 | 50 | 17 | BELUM CUKUP | 32 | 243/142 | -1.59 | 39 | -12.88 | -0.84 | 7.5 | -0.60 | +0.44 | -1.35 |
| 120 | `M82` Arthur Hill Rotasi Sasaran 10% | **37.1** | 41 | 16 | 54 | 18 | BELUM CUKUP | 38 | 670/360 | -1.30 | 39 | -4.18 | -0.21 | 12.0 | -0.31 | +0.67 | -1.03 |
| 121 | `M66` IBD Undur Pertama ke Purata 50 | **37.0** | 36 | 21 | 51 | 12 | BELUM CUKUP | 37 | 412/276 | -1.56 | 39 | -8.80 | -0.67 | 9.0 | -0.65 | -0.73 | -1.23 |
| 122 | `M29` EMA3 + RSI75 + Stokastik | **36.9** | 32 | 23 | 44 | 6 | BELUM CUKUP | 25 | 76/52 | -1.47 | 39 | -11.30 | -0.84 | 9.0 | -1.01 | -2.47 | -3.48 |
| 123 | `M91` Stochastic Pop (Bernstein/Stec | **36.9** | 30 | 14 | 51 | 13 | BELUM CUKUP | 22 | 45/36 | -3.38 | 39 | -5.37 | -0.31 | 10.1 | +0.04 | -1.64 | 0.13 |
| 124 | `M31` Band Walk (BB 20/2) | **36.4** | 37 | 13 | 56 | 18 | BELUM CUKUP | 33 | 446/271 | -1.37 | 39 | -7.96 | -0.49 | 10.2 | +0.01 | +0.81 | 0.01 |
| 125 | `M155` Market Cycle Strategy | **36.2** | 29 | 24 | 51 | 14 | BELUM CUKUP | 38 | 1134/741 | -2.75 | 39 | -6.76 | -0.55 | 6.3 | -0.63 | -0.33 | -1.55 |
| 126 | `M59` Anjakan Julat RSI | **36.0** | 23 | 14 | 44 | 3 | BELUM CUKUP | 17 | 40/25 | -5.62 | 39 | -7.89 | -0.72 | 6.5 | -0.52 | -3.12 | -1.39 |
| 127 | `M141` First Thrust (Landry) | **35.3** | 12 | 3 | 37 | 15 | BELUM CUKUP | 12 | 41/22 | -4.93 | 39 | -15.75 | -0.84 | 10.8 | -1.18 | – | -3.44 |
| 128 | `M101` Bulkowski: Tiga lembah menaik | **35.2** | 24 | 12 | 51 | 19 | BELUM CUKUP | 24 | 56/29 | -2.27 | 39 | -12.61 | -0.74 | 10.8 | +0.12 | -1.01 | 0.25 |
| 129 | `M154` HOLP (High of Low Period) | **34.5** | 22 | 20 | 46 | 11 | BELUM CUKUP | 30 | 172/68 | -2.24 | 39 | -10.13 | -0.66 | 8.8 | -0.93 | -1.14 | -3.02 |
| 130 | `M79` Radge: 20% Flipper | **34.3** | 25 | 21 | 47 | 12 | BELUM CUKUP | 37 | 621/287 | -3.93 | 39 | -8.59 | -0.54 | 8.6 | -1.08 | -0.82 | -1.94 |
| 131 | `M81` Bensdorp Long Trend High Momen | **34.1** | 4 | 6 | 44 | 16 | BELUM CUKUP | 13 | 431/239 | -5.17 | 39 | -22.56 | -0.85 | 18.5 | -0.91 | +0.39 | -2.28 |
| 132 | `M122` Moving Momentum (ChartSchool) | **33.8** | 25 | 20 | 44 | 12 | BELUM CUKUP | 37 | 245/106 | -2.24 | 39 | -11.76 | -0.70 | 8.6 | -1.44 | -0.72 | -3.99 |
| 133 | `M161` EMA 10/21 + Supertrend (10,3) | **33.5** | 28 | 13 | 54 | 17 | BELUM CUKUP | 38 | 659/458 | -1.18 | 39 | -17.90 | -0.81 | 14.1 | -0.30 | +0.52 | -0.56 |
| 134 | `M147` Improved Three-Bar Pullback | **31.4** | 12 | 12 | 40 | 11 | BELUM CUKUP | 24 | 156/65 | -4.52 | 39 | -16.86 | -0.79 | 12.5 | -1.47 | -0.95 | -1.17 |
| 135 | `N202X36` RSI2<10 dalam trend naik x X36 | **30.0**⌈ | 94 | 83 | 51 | 70 | GAGAL | 15 | 141/30 | +1.87 | 19 | +1.49 | +0.56 | 1.5 | +0.50 | – | – |
| 136 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **30.0**⌈ | 79 | 59 | 43 | 70 | GAGAL | 12 | 27/5 | +1.20 | 19 | -0.83 | -0.08 | 4.1 | +0.38 | – | – |
| 137 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 83 | 48 | 50 | 53 | GAGAL | 24 | 453/287 | +1.91 | 26 | -4.58 | -0.48 | 4.4 | -0.28 | – | – |
| 138 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 56 | 65 | 52 | 70 | GAGAL | 25 | 428/261 | -0.51 | 26 | +7.05 | +0.84 | 3.2 | -0.14 | – | – |
| 139 | `M160` Measured Move Up | **30.0**⌈ | 50 | 59 | 61 | 84 | GAGAL | 35 | 215/179 | -1.16 | 39 | +1.69 | +0.29 | 2.6 | +0.61 | -0.38 | 3.03 |
| 140 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 54 | 54 | 46 | 53 | GAGAL | 38 | 3027/2754 | -0.79 | 39 | +1.97 | +0.23 | 3.6 | -1.19 | -0.63 | -5.65 |
| 141 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 61 | 44 | 44 | 70 | GAGAL | 17 | 57/13 | +0.12 | 19 | -2.52 | -0.34 | 3.8 | +0.01 | – | – |
| 142 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 42 | 66 | 51 | 54 | GAGAL | 38 | 1336/940 | -1.74 | 39 | +9.20 | +1.39 | 2.2 | -0.64 | -0.41 | -1.45 |
| 143 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 49 | 48 | 50 | 70 | GAGAL | 24 | 200/97 | -1.19 | 26 | -0.36 | -0.08 | 1.7 | -0.24 | – | – |
| 144 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 65 | 43 | 49 | 39 | GAGAL | 25 | 700/511 | +0.41 | 26 | -4.99 | -0.39 | 5.6 | -0.44 | – | – |
| 145 | `N68X36` Bullish engulfing + EMA21 → ke | **30.0**⌈ | 49 | 48 | 50 | 70 | GAGAL | 24 | 228/100 | -1.17 | 26 | +2.22 | +0.25 | 4.0 | -0.32 | – | – |
| 146 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 49 | 47 | 44 | 70 | GAGAL | 25 | 1083/951 | -0.59 | 26 | -3.29 | -0.38 | 3.3 | -0.99 | – | – |
| 147 | `M08` SMA20 + SMA200 | **30.0**⌈ | 53 | 36 | 54 | 57 | GAGAL | 36 | 346/295 | -0.89 | 39 | -4.16 | -0.78 | 3.3 | -0.22 | +0.62 | -0.44 |
| 148 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 45 | 44 | 45 | 70 | GAGAL | 25 | 342/208 | -1.47 | 26 | +1.33 | +0.14 | 3.7 | -0.92 | – | – |
| 149 | `M102` Stockbee SLTB | **30.0**⌈ | 56 | 42 | 54 | 22 | GAGAL | 37 | 539/418 | -1.09 | 39 | -1.95 | -0.17 | 6.1 | -0.31 | -0.10 | -0.60 |
| 150 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 51 | 36 | 54 | 30 | GAGAL | 24 | 189/96 | -0.80 | 26 | -3.61 | -0.37 | 5.0 | +0.13 | – | – |
| 151 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **30.0**⌈ | 75 | 30 | 37 | 30 | GAGAL | 17 | 152/2 | +1.14 | 26 | -5.94 | -0.77 | 4.8 | -0.29 | – | – |
| 152 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 41 | 37 | 47 | 57 | GAGAL | 25 | 578/430 | -1.05 | 26 | -3.75 | -0.36 | 5.0 | -0.65 | – | – |
| 153 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 48 | 30 | 44 | 70 | GAGAL | 21 | 318/99 | -0.24 | 26 | -6.90 | -0.62 | 6.7 | -0.87 | – | – |
| 154 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 58 | 30 | 42 | 40 | GAGAL | 23 | 349/21 | +0.31 | 26 | -8.30 | -0.62 | 7.9 | -0.62 | – | – |
| 155 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 66 | 32 | 37 | 30 | GAGAL | 25 | 200/5 | +0.72 | 26 | -6.39 | -0.70 | 5.7 | -0.64 | – | – |
| 156 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 36 | 40 | 47 | 70 | GAGAL | 23 | 175/55 | -1.91 | 26 | -1.63 | -0.34 | 2.3 | -0.35 | – | – |
| 157 | `M18` EMA9/21 Pullback | **30.0**⌈ | 52 | 31 | 56 | 22 | GAGAL | 38 | 659/572 | -0.45 | 39 | -11.17 | -1.00 | 5.6 | +0.02 | +1.25 | 0.06 |
| 158 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 46 | 37 | 47 | 30 | GAGAL | 25 | 1012/892 | -0.46 | 26 | -8.29 | -0.61 | 5.8 | -0.72 | – | – |
| 159 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 37 | 36 | 45 | 70 | GAGAL | 25 | 399/195 | -1.69 | 26 | -2.93 | -0.39 | 3.3 | -0.90 | – | – |
| 160 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 39 | 34 | 48 | 51 | GAGAL | 22 | 145/47 | -1.51 | 26 | -2.63 | -0.24 | 5.2 | -0.17 | – | – |
| 161 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 33 | 36 | 47 | 59 | GAGAL | 22 | 160/64 | -1.99 | 26 | -2.66 | -0.36 | 3.0 | -0.41 | – | – |
| 162 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 36 | 34 | 45 | 54 | GAGAL | 25 | 382/172 | -1.67 | 26 | -3.56 | -0.49 | 3.2 | -0.86 | – | – |
| 163 | `N42X17` Lonjakan volum 2x → keluar bil | **30.0**⌈ | 49 | 23 | 50 | 50 | GAGAL | 24 | 298/157 | -0.41 | 26 | -7.15 | -0.48 | 7.9 | -0.36 | – | – |
| 164 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 41 | 33 | 46 | 30 | GAGAL | 24 | 535/392 | -1.22 | 26 | -5.85 | -0.68 | 4.8 | -0.70 | – | – |
| 165 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 41 | 34 | 44 | 30 | GAGAL | 25 | 901/712 | -0.80 | 26 | -6.66 | -0.72 | 4.3 | -0.97 | – | – |
| 166 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 58 | 25 | 39 | 30 | GAGAL | 23 | 273/5 | +0.51 | 26 | -9.43 | -0.82 | 7.2 | -0.42 | – | – |
| 167 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 63 | 21 | 40 | 30 | GAGAL | 23 | 240/6 | +1.01 | 26 | -11.40 | -0.98 | 6.7 | -0.39 | – | – |
| 168 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 39 | 34 | 44 | 30 | GAGAL | 25 | 1381/1151 | -0.88 | 26 | -7.59 | -0.68 | 5.7 | -1.06 | – | – |
| 169 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 39 | 33 | 44 | 30 | GAGAL | 25 | 2007/1716 | -0.73 | 26 | -9.10 | -0.67 | 7.1 | -1.06 | – | – |
| 170 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 39 | 33 | 43 | 30 | GAGAL | 25 | 1122/907 | -1.06 | 26 | -7.32 | -0.80 | 4.5 | -1.15 | – | – |
| 171 | `N113X16` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 46 | 26 | 46 | 30 | GAGAL | 25 | 910/755 | -0.15 | 26 | -11.02 | -0.77 | 9.5 | -0.79 | – | – |
| 172 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 45 | 26 | 46 | 30 | GAGAL | 25 | 856/694 | -0.31 | 26 | -10.57 | -0.78 | 8.9 | -0.84 | – | – |
| 173 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 38 | 32 | 45 | 30 | GAGAL | 25 | 450/272 | -1.53 | 26 | -6.03 | -0.52 | 6.3 | -0.87 | – | – |
| 174 | `N42X15` Lonjakan volum 2x → ekori Chan | **30.0**⌈ | 51 | 22 | 33 | 63 | GAGAL | 24 | 247/0 | -0.29 | 26 | -7.66 | -0.57 | 6.8 | -0.37 | – | – |
| 175 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 33 | 32 | 48 | 31 | GAGAL | 25 | 263/114 | -1.70 | 26 | -3.08 | -0.51 | 3.0 | -0.51 | – | – |
| 176 | `N51X36` BB squeeze + Supertrend → kelu | **30.0**⌈ | 41 | 33 | 34 | 30 | GAGAL | 17 | 34/8 | -1.16 | 26 | -4.88 | -0.57 | 4.8 | -1.06 | – | – |
| 177 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 37 | 28 | 48 | 30 | GAGAL | 24 | 297/144 | -1.34 | 26 | -5.75 | -0.49 | 5.9 | -0.57 | – | – |
| 178 | `N22X36` BB pecah atas + RSI → keluar s | **30.0**⌈ | 30 | 31 | 51 | 30 | GAGAL | 24 | 219/112 | -2.12 | 26 | -4.83 | -0.42 | 5.7 | -0.19 | – | – |
| 179 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 42 | 27 | 51 | 14 | GAGAL | 38 | 739/540 | -0.90 | 39 | -6.88 | -0.46 | 7.8 | -0.63 | -0.35 | -2.18 |
| 180 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 57 | 20 | 33 | 30 | GAGAL | 23 | 232/0 | +0.65 | 26 | -11.40 | -0.98 | 6.7 | -0.43 | – | – |
| 181 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 32 | 28 | 48 | 30 | GAGAL | 25 | 275/173 | -1.76 | 26 | -5.80 | -0.61 | 4.2 | -0.51 | – | – |
| 182 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 33 | 26 | 47 | 33 | GAGAL | 25 | 383/162 | -1.52 | 26 | -6.23 | -0.38 | 7.3 | -0.70 | – | – |
| 183 | `M106` DMI Wilder | **30.0**⌈ | 34 | 32 | 49 | 14 | GAGAL | 34 | 209/172 | -1.92 | 39 | -5.59 | -0.74 | 3.6 | -0.76 | -0.23 | -1.64 |
| 184 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 29 | 31 | 46 | 30 | GAGAL | 24 | 297/147 | -2.23 | 26 | -4.46 | -0.48 | 4.4 | -0.77 | – | – |
| 185 | `M14` Walking with the Whales | **30.0**⌈ | 44 | 21 | 52 | 16 | GAGAL | 38 | 1354/1060 | -0.90 | 39 | -12.90 | -0.82 | 10.0 | -0.56 | +0.13 | -0.79 |
| 186 | `N42X36` Lonjakan volum 2x → keluar sel | **30.0**⌈ | 38 | 22 | 45 | 30 | GAGAL | 25 | 317/211 | -1.05 | 26 | -8.38 | -0.79 | 5.9 | -0.85 | – | – |
| 187 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 39 | 27 | 48 | 12 | GAGAL | 38 | 825/702 | -1.08 | 39 | -11.31 | -0.85 | 6.4 | -1.01 | -0.80 | -5.14 |
| 188 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 37 | 21 | 47 | 30 | GAGAL | 25 | 320/190 | -0.91 | 26 | -9.33 | -0.96 | 5.3 | -0.64 | – | – |
| 189 | `N33X14` Donchian20 + penapis MA200 → k | **30.0**⌈ | 30 | 27 | 46 | 30 | GAGAL | 21 | 193/79 | -2.73 | 26 | -4.53 | -0.74 | 3.6 | -0.57 | – | – |
| 190 | `N36X16` Pocket pivot → keluar bila sup | **30.0**⌈ | 31 | 27 | 45 | 30 | GAGAL | 25 | 367/229 | -1.67 | 26 | -6.12 | -0.55 | 5.1 | -0.89 | – | – |
| 191 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 27 | 28 | 48 | 30 | GAGAL | 23 | 197/99 | -2.41 | 26 | -4.75 | -0.49 | 4.2 | -0.56 | – | – |
| 192 | `M92` CCI-50 | **30.0**⌈ | 34 | 24 | 51 | 16 | GAGAL | 38 | 826/642 | -1.25 | 39 | -11.54 | -0.73 | 7.9 | -0.64 | +0.14 | -1.08 |
| 193 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 30 | 23 | 46 | 30 | GAGAL | 25 | 649/492 | -1.36 | 26 | -8.96 | -0.83 | 6.2 | -0.79 | – | – |
| 194 | `N66X36` 52w tinggi + pengesahan 1% → k | **30.0**⌈ | 28 | 22 | 39 | 70 | GAGAL | 16 | 55/9 | -1.78 | 25 | -4.56 | -0.55 | 3.9 | -0.48 | – | – |
| 195 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 44 | 21 | 30 | 30 | GAGAL | 23 | 312/0 | -0.25 | 26 | -11.19 | -0.71 | 10.3 | -0.73 | – | – |
| 196 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 26 | 23 | 43 | 54 | GAGAL | 24 | 395/222 | -1.97 | 26 | -8.69 | -0.60 | 9.2 | -1.14 | – | – |
| 197 | `N33X36` Donchian20 + penapis MA200 → k | **30.0**⌈ | 27 | 24 | 45 | 30 | GAGAL | 20 | 152/59 | -2.56 | 26 | -5.61 | -0.65 | 4.5 | -0.58 | – | – |
| 198 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 27 | 24 | 45 | 30 | GAGAL | 25 | 473/359 | -1.49 | 26 | -10.38 | -0.79 | 7.3 | -0.92 | – | – |
| 199 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 26 | 27 | 39 | 30 | GAGAL | 25 | 88/39 | -2.37 | 26 | -7.22 | -0.88 | 4.5 | -1.26 | – | – |
| 200 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 28 | 22 | 43 | 30 | GAGAL | 25 | 222/36 | -1.74 | 26 | -7.13 | -0.58 | 6.0 | -0.72 | – | – |
| 201 | `N40X36` OBV tinggi baharu + MA50 → kel | **30.0**⌈ | 34 | 16 | 50 | 30 | GAGAL | 25 | 148/50 | -1.06 | 26 | -11.51 | -0.79 | 9.9 | -0.02 | – | – |
| 202 | `M02` MACD + SMA200 | **30.0**⌈ | 33 | 21 | 47 | 14 | GAGAL | 38 | 251/160 | -2.29 | 39 | -4.78 | -0.30 | 9.4 | -1.09 | -0.18 | -5.64 |
| 203 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 28 | 22 | 45 | 30 | GAGAL | 24 | 184/69 | -1.86 | 26 | -7.00 | -0.55 | 6.3 | -0.72 | – | – |
| 204 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 24 | 18 | 44 | 65 | GAGAL | 21 | 247/75 | -2.77 | 26 | -6.77 | -0.73 | 5.2 | -0.84 | – | – |
| 205 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 25 | 20 | 48 | 30 | GAGAL | 25 | 243/83 | -1.85 | 26 | -7.48 | -0.85 | 5.1 | -0.47 | – | – |
| 206 | `N33X16` Donchian20 + penapis MA200 → k | **30.0**⌈ | 26 | 20 | 44 | 30 | GAGAL | 20 | 164/65 | -3.60 | 26 | -5.48 | -0.77 | 3.8 | -0.68 | – | – |
| 207 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 23 | 20 | 42 | 34 | GAGAL | 20 | 135/32 | -3.15 | 26 | -5.71 | -0.58 | 4.5 | -0.71 | – | – |
| 208 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 22 | 19 | 48 | 30 | GAGAL | 23 | 164/59 | -2.12 | 26 | -9.72 | -0.82 | 7.5 | -0.28 | – | – |
| 209 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 29 | 18 | 26 | 66 | GAGAL | 10 | 58/0 | -1.60 | 26 | -6.02 | -0.53 | 5.9 | -0.89 | – | – |
| 210 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 23 | 18 | 46 | 30 | GAGAL | 23 | 199/66 | -2.61 | 26 | -7.64 | -0.83 | 5.0 | -0.53 | – | – |
| 211 | `M148` Natural Number Method | **30.0**⌈ | 23 | 27 | 45 | 9 | GAGAL | 37 | 304/270 | -2.55 | 39 | -11.99 | -0.67 | 7.5 | -1.30 | -1.48 | -4.35 |
| 212 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 25 | 17 | 43 | 30 | GAGAL | 25 | 614/439 | -1.53 | 26 | -11.11 | -0.94 | 7.6 | -1.16 | – | – |
| 213 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 24 | 20 | 39 | 30 | GAGAL | 20 | 76/18 | -2.64 | 26 | -4.88 | -0.77 | 3.4 | -0.80 | – | – |
| 214 | `M47` Holy Grail Raschke | **30.0**⌈ | 26 | 23 | 38 | 13 | GAGAL | 25 | 72/61 | -1.72 | 39 | -9.40 | -0.75 | 7.9 | -1.81 | -0.63 | -12.42 |
| 215 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 23 | 19 | 49 | 12 | GAGAL | 36 | 674/452 | -2.88 | 39 | -9.69 | -0.65 | 8.3 | -0.86 | -0.70 | -9.47 |
| 216 | `N06X36` Golden cross MA50/MA200 → kelu | **30.0**⌈ | 21 | 20 | 36 | 30 | GAGAL | 22 | 56/10 | -1.76 | 26 | -9.31 | -1.00 | 4.4 | -1.02 | – | – |
| 217 | `N57X36` ADX bangkit daripada <20 → kel | **30.0**⌈ | 23 | 16 | 43 | 30 | GAGAL | 21 | 95/33 | -3.46 | 26 | -6.13 | -0.73 | 4.8 | -0.65 | – | – |
| 218 | `N42X16` Lonjakan volum 2x → keluar bil | **30.0**⌈ | 23 | 14 | 44 | 30 | GAGAL | 25 | 324/223 | -1.49 | 26 | -12.15 | -1.00 | 7.1 | -1.00 | – | – |
| 219 | `N57X16` ADX bangkit daripada <20 → kel | **30.0**⌈ | 22 | 15 | 43 | 30 | GAGAL | 22 | 96/44 | -3.98 | 26 | -6.91 | -0.76 | 5.8 | -0.71 | – | – |
| 220 | `N22X16` BB pecah atas + RSI → keluar b | **30.0**⌈ | 22 | 12 | 49 | 30 | GAGAL | 23 | 223/110 | -3.27 | 26 | -9.28 | -0.88 | 7.0 | -0.41 | – | – |
| 221 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 21 | 14 | 38 | 30 | GAGAL | 19 | 65/15 | -3.07 | 26 | -6.18 | -0.88 | 3.9 | -0.79 | – | – |
| 222 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 22 | 20 | 37 | 10 | GAGAL | 36 | 337/301 | -1.50 | 39 | -17.85 | -1.00 | 11.5 | -2.27 | -1.19 | -3.79 |
| 223 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 18 | 16 | 45 | 12 | GAGAL | 28 | 104/96 | -2.45 | 39 | -14.12 | -0.96 | 9.1 | -1.14 | -0.92 | -3.91 |
| 224 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 19 | 10 | 45 | 30 | GAGAL | 24 | 356/209 | -1.75 | 26 | -15.36 | -1.00 | 10.7 | -0.93 | – | – |
| 225 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 18 | 10 | 46 | 30 | GAGAL | 25 | 363/206 | -1.71 | 26 | -14.69 | -1.00 | 9.7 | -0.78 | – | – |
| 226 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 10 | 10 | 43 | 30 | GAGAL | 23 | 297/138 | -2.60 | 26 | -17.27 | -0.88 | 12.8 | -1.08 | – | – |
| 227 | `N39X36` NR7 kemudian pecah → keluar se | **30.0**⌈ | 11 | 1 | 36 | 30 | GAGAL | 16 | 64/18 | -2.97 | 25 | -14.68 | -0.97 | 10.7 | -1.09 | – | – |
| 228 | `M90` Pring KST | **29.7** | 12 | 15 | 47 | 10 | BELUM CUKUP | 35 | 149/83 | -2.83 | 39 | -18.17 | -0.86 | 14.7 | -0.98 | -1.23 | -2.86 |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.0** | 0 | 8 | 29 | 5 | BELUM CUKUP | 21 | 57/39 | -5.44 | 39 | -22.82 | -1.00 | 14.1 | -2.52 | -2.73 | -10.71 |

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

