# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-09):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 147 · GAGAL 82 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-10 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-09; 229 kaedah; 38 hari beli langsung (rejim ON 1, OFF 37). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-12-02 lawan pulangan lorong T4 sejak itu, 229 kaedah: Spearman ρ = +0.057 (p = 0.389). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **64.7** | 79 | 76 | 62 | 96 | BELUM CUKUP | 29 | 95/58 | +0.63 | 38 | +7.12 | +1.01 | 3.1 | +0.99 | +2.80 | 1.52 |
| 2 | `N202X36` RSI2<10 dalam trend naik x X36 | **61.5** | 93 | 90 | 51 | 70 | BELUM CUKUP | 15 | 141/30 | +1.87 | 18 | +2.24 | +0.90 | 1.5 | +0.50 | – | – |
| 3 | `N204X36` Undur RSI2, gap 2%, RSI silang | **58.2** | 94 | 94 | 52 | 70 | BELUM CUKUP | 8 | 19/5 | +3.15 | 13 | +5.26 | +2.08 | 1.2 | +1.53 | – | – |
| 4 | `M151` Outside Bar Failure | **57.5** | 57 | 76 | 56 | 56 | BELUM CUKUP | 34 | 180/102 | -0.75 | 38 | +6.24 | +1.56 | 1.4 | +0.02 | -0.07 | 0.04 |
| 5 | `M74` Lulus Baharu Trend Template Mi | **57.0** | 61 | 64 | 57 | 59 | BELUM CUKUP | 38 | 137/94 | -0.71 | 38 | +4.06 | +0.55 | 3.1 | +0.10 | +0.11 | 0.13 |
| 6 | `M48` Cooper 1-2-3-4 | **56.9** | 62 | 63 | 56 | 77 | BELUM CUKUP | 27 | 96/39 | -0.28 | 38 | +9.82 | +1.71 | 2.2 | +0.47 | -0.62 | 0.82 |
| 7 | `M25` VWAP Wave (proksi harian) | **56.0** | 58 | 60 | 59 | 64 | BELUM CUKUP | 34 | 270/219 | -0.88 | 38 | +3.52 | +0.44 | 4.0 | +0.36 | +1.34 | 1.49 |
| 8 | `M23` Breitstein Kapitulasi + Kesina | **55.0** | 63 | 55 | 61 | 46 | BELUM CUKUP | 32 | 147/121 | -0.62 | 38 | +0.36 | +0.05 | 3.3 | +0.66 | +0.21 | 1.93 |
| 9 | `M70` Pecahan Hari Dalam | **55.0** | 62 | 59 | 54 | 51 | BELUM CUKUP | 38 | 656/571 | -0.69 | 38 | +0.81 | +0.14 | 2.6 | -0.27 | -1.02 | -0.51 |
| 10 | `M10` EMA3 + CCI + MACD | **53.4** | 50 | 62 | 56 | 58 | BELUM CUKUP | 32 | 178/95 | -1.28 | 38 | +11.95 | +1.81 | 2.4 | +0.03 | +0.21 | 0.08 |
| 11 | `M138` 直升机空中加油 (Helikopter isi minyak | **53.3** | 96 | 75 | 33 | 51 | BELUM CUKUP | 6 | 6/0 | +1.71 | 31 | +1.13 | +0.50 | 0.8 | +0.20 | – | 0.34 |
| 12 | `M158` Doubly Adaptive Profit Targets | **53.2** | 62 | 48 | 60 | 44 | BELUM CUKUP | 35 | 447/263 | -0.44 | 38 | +2.40 | +0.22 | 4.4 | +0.46 | +1.48 | 0.78 |
| 13 | `N124X15` Episodic pivot gap 8-10% → eko | **53.0** | 93 | 44 | 35 | 70 | BELUM CUKUP | 17 | 64/0 | +2.19 | 25 | +1.54 | +0.11 | 5.5 | -0.03 | – | – |
| 14 | `M133` Bull Hook (Crabel) | **52.9** | 54 | 54 | 59 | 56 | BELUM CUKUP | 22 | 66/59 | -0.82 | 38 | +0.82 | +0.13 | 3.3 | +0.80 | +3.07 | 4.80 |
| 15 | `M46` Jurang Naik Boleh Beli (Buyabl | **52.6** | 51 | 68 | 49 | 57 | BELUM CUKUP | 17 | 43/31 | -1.43 | 38 | +3.41 | +0.69 | 1.6 | +0.01 | +0.40 | 0.02 |
| 16 | `M104` High Tight Flag / Power Play | **52.4** | 96 | 83 | 47 | 85 | BELUM CUKUP | 2 | 2/0 | +17.50 | 23 | +3.54 | +7.36 | 0.1 | +2.24 | – | 7.85 |
| 17 | `M51` O'Neil Cawan & Pemegang | **51.9** | 100 | 72 | 41 | 85 | BELUM CUKUP | 2 | 3/1 | +3.55 | 28 | +1.10 | +0.67 | 0.6 | +1.17 | – | 3.69 |
| 18 | `M145` Yum-Yum Continuation | **51.6** | 43 | 63 | 55 | 57 | BELUM CUKUP | 30 | 334/123 | -1.44 | 38 | +4.16 | +1.08 | 1.6 | -0.04 | +0.62 | -0.03 |
| 19 | `M118` Expansion Pivot (Cooper) | **51.6** | 50 | 48 | 56 | 73 | BELUM CUKUP | 29 | 125/62 | -1.11 | 38 | +2.01 | +0.23 | 4.4 | +0.27 | +1.29 | 0.71 |
| 20 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.0** | 84 | 89 | 39 | 85 | BELUM CUKUP | 1 | 1/0 | +12.55 | 7 | +1.27 | +1.77 | 0.4 | +1.39 | – | 4.10 |
| 21 | `N68X36` Bullish engulfing + EMA21 → ke | **51.0** | 49 | 52 | 50 | 70 | BELUM CUKUP | 24 | 228/100 | -1.17 | 25 | +3.80 | +0.42 | 4.0 | -0.32 | – | – |
| 22 | `M33` Supertrend + SMA10 | **50.9** | 38 | 60 | 57 | 76 | BELUM CUKUP | 32 | 254/137 | -1.89 | 38 | +7.07 | +0.97 | 2.8 | +0.17 | +0.50 | 0.65 |
| 23 | `M93` Bollinger Kaedah II: %b + MFI | **50.7** | 59 | 44 | 58 | 36 | BELUM CUKUP | 34 | 317/142 | -0.47 | 38 | +2.38 | +0.25 | 4.1 | +0.26 | +1.73 | 0.28 |
| 24 | `M131` Ross Hook (Joe Ross) | **50.5** | 57 | 50 | 57 | 27 | BELUM CUKUP | 34 | 306/178 | -0.88 | 38 | +1.19 | +0.14 | 4.2 | +0.18 | +0.58 | 0.32 |
| 25 | `M137` Livermore System | **50.5** | 43 | 55 | 56 | 58 | BELUM CUKUP | 35 | 217/116 | -1.62 | 38 | +3.22 | +0.54 | 2.4 | -0.00 | +0.76 | -0.01 |
| 26 | `N37X17` Gap and go → keluar bila adx14 | **50.3** | 52 | 46 | 47 | 70 | BELUM CUKUP | 20 | 125/67 | -0.79 | 25 | +3.41 | +0.40 | 3.3 | -0.36 | – | – |
| 27 | `M132` Ascending Scallop (Bulkowski) | **50.1** | 41 | 59 | 54 | 52 | BELUM CUKUP | 26 | 108/59 | -1.72 | 38 | +5.87 | +0.76 | 3.3 | +0.08 | -0.39 | 0.40 |
| 28 | `N42X14` Lonjakan volum 2x → keluar bil | **50.0** | 59 | 37 | 50 | 70 | BELUM CUKUP | 24 | 279/131 | -0.31 | 25 | +0.65 | +0.05 | 5.7 | -0.31 | – | – |
| 29 | `M45` High 52 Minggu (George & Hwang | **49.7** | 45 | 48 | 37 | 85 | BELUM CUKUP | 2 | 6/1 | -0.90 | 27 | -0.44 | -0.20 | 1.0 | +0.72 | – | 1.43 |
| 30 | `M12` Parabolic SAR | **49.6** | 43 | 55 | 52 | 52 | BELUM CUKUP | 38 | 643/393 | -1.73 | 38 | +2.59 | +0.39 | 2.9 | -0.47 | -0.89 | -0.83 |
| 31 | `M117` Landry Pullback (high 2 bulan) | **49.5** | 63 | 35 | 58 | 37 | BELUM CUKUP | 28 | 182/52 | +0.09 | 38 | -3.33 | -0.28 | 6.2 | +0.59 | +1.82 | 0.50 |
| 32 | `M124` 'Last' Stochastic Technique (C | **49.5** | 40 | 56 | 54 | 53 | BELUM CUKUP | 37 | 592/393 | -1.83 | 38 | +4.77 | +0.54 | 3.6 | -0.26 | -0.44 | -0.55 |
| 33 | `M07` Qullamaggie Breakout | **49.3** | 35 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 38 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 34 | `M35` Pocket Pivot Morales & Kacher | **49.2** | 63 | 46 | 56 | 17 | BELUM CUKUP | 36 | 450/389 | -0.48 | 38 | -1.10 | -0.12 | 5.7 | -0.05 | +0.56 | -0.19 |
| 35 | `M56` Gray & Vogel Momentum Lancar ( | **48.7** | 17 | 33 | 27 | 15 | BELUM CUKUP | 1 | 5/1 | -2.72 | 7 | -1.28 | -0.19 | 3.8 | -0.24 | – | -0.86 |
| 36 | `M27` Price Action 4 Tiang | **48.6** | 42 | 31 | 43 | 15 | BELUM CUKUP | 2 | 545/531 | -1.33 | 38 | -4.16 | -0.81 | 3.6 | -0.39 | – | -1.14 |
| 37 | `M54` IBD Power Trend | **48.5** | 42 | 49 | 52 | 55 | BELUM CUKUP | 32 | 259/153 | -1.79 | 38 | +2.95 | +0.28 | 5.3 | -0.36 | -0.03 | -0.59 |
| 38 | `M84` Jarak purata bergerak MAD 21/2 | **48.5** | 35 | 23 | 41 | 55 | BELUM CUKUP | 2 | 111/50 | -1.53 | 27 | -4.31 | -0.49 | 6.4 | -0.10 | – | -0.20 |
| 39 | `M80` Radge Saluran Purata Bergerak  | **48.4** | 58 | 35 | 59 | 35 | BELUM CUKUP | 34 | 406/142 | -0.26 | 38 | -1.83 | -0.17 | 6.0 | +0.40 | +1.54 | 0.46 |
| 40 | `M142` Pecahan volum dari dasar (底部放量 | **48.1** | 58 | 34 | 48 | 50 | BELUM CUKUP | 21 | 66/18 | -0.12 | 36 | -0.61 | -0.07 | 3.9 | +0.16 | +2.32 | 0.22 |
| 41 | `N64X17` Episodic pivot → keluar bila a | **48.1** | 47 | 40 | 44 | 70 | BELUM CUKUP | 17 | 76/33 | -0.80 | 25 | +0.36 | +0.04 | 3.3 | -0.38 | – | – |
| 42 | `M129` Wick Play | **48.0** | 42 | 52 | 46 | 40 | BELUM CUKUP | 15 | 36/16 | -1.71 | 38 | +3.26 | +0.57 | 2.5 | -0.06 | +0.47 | -0.16 |
| 43 | `N50X14` Mampat + pecah volum 1.5x → ke | **47.8** | 62 | 40 | 42 | 30 | BELUM CUKUP | 20 | 66/24 | +0.39 | 25 | -4.94 | -0.35 | 7.1 | -0.62 | – | – |
| 44 | `M39` Radge Pecahan Bollinger 100 ha | **47.7** | 33 | 58 | 53 | 54 | BELUM CUKUP | 32 | 274/82 | -2.56 | 38 | +6.00 | +0.92 | 2.3 | -0.24 | -0.40 | -0.39 |
| 45 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.7** | 25 | 18 | 41 | 15 | BELUM CUKUP | 2 | 73/50 | -2.56 | 37 | -8.85 | -0.79 | 9.2 | -0.10 | – | -0.23 |
| 46 | `M30` BB Free Bar + Himpitan 50/2.5 | **47.6** | 49 | 38 | 57 | 38 | BELUM CUKUP | 27 | 240/141 | -1.15 | 38 | +2.36 | +0.21 | 5.8 | +0.27 | +0.37 | 0.42 |
| 47 | `N37X36` Gap and go → keluar selepas DU | **47.5** | 42 | 42 | 45 | 70 | BELUM CUKUP | 21 | 123/58 | -1.48 | 25 | +2.40 | +0.31 | 3.3 | -0.56 | – | – |
| 48 | `M41` FW Penyatuan Mingguan | **47.3** | 50 | 29 | 46 | 38 | BELUM CUKUP | 8 | 80/16 | -0.37 | 37 | -4.32 | -0.37 | 6.2 | +0.40 | +2.06 | 0.52 |
| 49 | `M96` Momo India: Ranking Sharpe 3/6 | **47.0** | 17 | 17 | 20 | 15 | BELUM CUKUP | 2 | 13/6 | -5.30 | 27 | -6.44 | -0.83 | 6.9 | -1.74 | – | -7.13 |
| 50 | `M100` Bulkowski Segi Empat & Segi Ti | **46.8** | 51 | 44 | 51 | 17 | BELUM CUKUP | 22 | 74/48 | -0.83 | 38 | -0.83 | -0.10 | 3.8 | -0.11 | +0.52 | -0.38 |
| 51 | `N64X36` Episodic pivot → keluar selepa | **46.7** | 46 | 35 | 43 | 62 | BELUM CUKUP | 17 | 75/22 | -0.82 | 25 | -0.48 | -0.06 | 3.6 | -0.35 | – | – |
| 52 | `N65X36` Gap 4% + volum + hampir 52w →  | **46.7** | 46 | 32 | 37 | 70 | BELUM CUKUP | 11 | 42/6 | -0.78 | 25 | -0.59 | -0.08 | 3.2 | -0.43 | – | – |
| 53 | `M94` Pecutan Momentum (Chen, Yu & W | **46.7** | 12 | 9 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -5.12 | 27 | -11.67 | -0.54 | 12.4 | -0.48 | – | -1.31 |
| 54 | `M37` Weinstein Peringkat 2 | **46.5** | 29 | 50 | 31 | 15 | BELUM CUKUP | 5 | 11/1 | -1.66 | 32 | -1.58 | -0.32 | 1.6 | -0.30 | – | -0.38 |
| 55 | `N64X14` Episodic pivot → keluar bila r | **46.4** | 41 | 36 | 44 | 70 | BELUM CUKUP | 17 | 75/28 | -1.27 | 25 | -0.77 | -0.10 | 3.0 | -0.39 | – | – |
| 56 | `M77` Undercut & Rally pada Purata B | **46.3** | 54 | 42 | 50 | 17 | BELUM CUKUP | 28 | 75/58 | -0.80 | 38 | -3.82 | -0.47 | 3.7 | -0.44 | +0.53 | -0.42 |
| 57 | `M130` 多方炮 (dua lilin hijau mengapit  | **46.3** | 52 | 30 | 43 | 23 | BELUM CUKUP | 10 | 16/5 | -0.30 | 36 | -0.35 | -0.04 | 4.7 | +0.35 | – | 0.28 |
| 58 | `N51X16` BB squeeze + Supertrend → kelu | **46.2** | 51 | 43 | 35 | 30 | BELUM CUKUP | 17 | 33/6 | -0.51 | 25 | -2.51 | -0.30 | 4.2 | -0.82 | – | – |
| 59 | `N68X16` Bullish engulfing + EMA21 → ke | **45.9** | 49 | 36 | 50 | 30 | BELUM CUKUP | 24 | 230/121 | -0.90 | 25 | -0.22 | -0.02 | 6.4 | -0.35 | – | – |
| 60 | `M28` VWAP Separator + Kiss Pivot | **45.3** | 54 | 38 | 51 | 15 | BELUM CUKUP | 33 | 183/169 | -0.44 | 38 | -5.37 | -0.53 | 6.3 | -0.54 | +0.03 | -3.50 |
| 61 | `N42X17` Lonjakan volum 2x → keluar bil | **45.1** | 49 | 26 | 50 | 50 | BELUM CUKUP | 24 | 298/157 | -0.41 | 25 | -4.35 | -0.29 | 7.9 | -0.36 | – | – |
| 62 | `N65X14` Gap 4% + volum + hampir 52w →  | **45.0** | 30 | 33 | 38 | 70 | BELUM CUKUP | 11 | 42/14 | -2.00 | 25 | +0.04 | +0.00 | 3.4 | -0.65 | – | – |
| 63 | `M15` Break & Retest + Henti ATR | **44.9** | 51 | 29 | 58 | 32 | BELUM CUKUP | 37 | 429/350 | -0.47 | 38 | -7.89 | -0.51 | 8.4 | +0.19 | +1.55 | 0.36 |
| 64 | `N50X17` Mampat + pecah volum 1.5x → ke | **44.8** | 54 | 30 | 40 | 30 | BELUM CUKUP | 20 | 65/18 | +0.04 | 25 | -7.20 | -0.45 | 8.7 | -0.69 | – | – |
| 65 | `M38` Darvas Kotak | **44.8** | 30 | 23 | 39 | 37 | BELUM CUKUP | 7 | 35/3 | -1.67 | 37 | -3.64 | -0.31 | 7.7 | +0.26 | – | 0.72 |
| 66 | `M87` IBD Tapak Menaik | **44.7** | 34 | 35 | 44 | 17 | BELUM CUKUP | 10 | 13/9 | -2.40 | 38 | -3.06 | -0.39 | 4.8 | +0.03 | – | 0.07 |
| 67 | `N42X15` Lonjakan volum 2x → ekori Chan | **44.6** | 53 | 28 | 33 | 70 | BELUM CUKUP | 24 | 247/0 | -0.29 | 25 | -3.59 | -0.27 | 6.6 | -0.37 | – | – |
| 68 | `M64` O'Neil Tiga Minggu Ketat | **44.6** | 23 | 22 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.25 | 38 | -3.58 | -0.76 | 3.5 | -1.15 | – | -9.71 |
| 69 | `M128` Inventory Retracement Bar (IRB | **44.3** | 49 | 36 | 54 | 16 | BELUM CUKUP | 35 | 257/201 | -1.01 | 38 | -2.27 | -0.20 | 7.2 | -0.24 | +0.31 | -0.84 |
| 70 | `M157` Consolidation Pivot Breakout ( | **44.3** | 30 | 41 | 33 | 15 | BELUM CUKUP | 9 | 11/5 | -1.99 | 35 | -2.06 | -0.60 | 2.0 | -0.69 | – | -1.06 |
| 71 | `N64X16` Episodic pivot → keluar bila s | **44.2** | 33 | 32 | 43 | 63 | BELUM CUKUP | 17 | 76/27 | -1.56 | 25 | -1.33 | -0.17 | 3.0 | -0.47 | – | – |
| 72 | `M149` 3-Step Pullback | **43.8** | 43 | 38 | 56 | 16 | BELUM CUKUP | 33 | 290/126 | -1.51 | 38 | -0.04 | -0.00 | 6.4 | +0.05 | -0.10 | 0.04 |
| 73 | `M120` Reversal New Highs | **43.7** | 40 | 34 | 44 | 15 | BELUM CUKUP | 15 | 24/15 | -1.84 | 38 | -3.50 | -0.53 | 4.0 | -0.28 | – | -1.12 |
| 74 | `N51X36` BB squeeze + Supertrend → kelu | **43.6** | 40 | 36 | 34 | 30 | BELUM CUKUP | 17 | 34/8 | -1.16 | 25 | -3.45 | -0.41 | 4.8 | -1.06 | – | – |
| 75 | `M89` Chande 65sma-3cc | **43.3** | 40 | 44 | 53 | 13 | BELUM CUKUP | 34 | 253/164 | -2.27 | 38 | +2.14 | +0.19 | 6.3 | -0.32 | -0.45 | -0.80 |
| 76 | `N36X14` Pocket pivot → keluar bila rsi | **43.3** | 34 | 31 | 46 | 70 | BELUM CUKUP | 25 | 356/154 | -1.67 | 25 | -2.67 | -0.26 | 4.8 | -0.83 | – | – |
| 77 | `M115` Bow Tie (Landry) | **43.3** | 35 | 31 | 46 | 14 | BELUM CUKUP | 13 | 39/31 | -2.65 | 38 | -5.69 | -0.60 | 6.2 | -0.23 | -0.26 | -0.83 |
| 78 | `M153` Range Leader | **43.2** | 49 | 34 | 51 | 16 | BELUM CUKUP | 38 | 2050/1880 | -0.58 | 38 | -5.07 | -0.39 | 8.7 | -0.59 | +0.32 | -3.06 |
| 79 | `M68` Kell Base n' Break | **43.2** | 37 | 46 | 49 | 10 | BELUM CUKUP | 23 | 72/27 | -2.23 | 38 | +0.75 | +0.09 | 3.0 | -0.09 | -1.24 | -0.42 |
| 80 | `M21` Marius 3 Persediaan (Pecahan+J | **43.2** | 28 | 39 | 41 | 15 | BELUM CUKUP | 12 | 17/12 | -2.20 | 30 | -3.60 | -0.80 | 2.2 | -0.21 | – | -0.21 |
| 81 | `M04` BB Squeeze Breakout | **43.0** | 36 | 34 | 57 | 24 | BELUM CUKUP | 29 | 171/99 | -2.02 | 38 | +0.91 | +0.08 | 5.3 | +0.20 | -0.17 | 0.26 |
| 82 | `M121` High 2 bull flag (Brooks) | **43.0** | 24 | 29 | 29 | 15 | BELUM CUKUP | 8 | 12/3 | -2.34 | 34 | -2.75 | -0.36 | 4.8 | -0.97 | – | -8.08 |
| 83 | `N37X14` Gap and go → keluar bila rsi14 | **42.7** | 33 | 29 | 47 | 41 | BELUM CUKUP | 20 | 121/59 | -1.66 | 25 | -2.52 | -0.19 | 5.7 | -0.39 | – | – |
| 84 | `N124X36` Episodic pivot gap 8-10% → kel | **42.7** | 38 | 27 | 43 | 30 | BELUM CUKUP | 18 | 67/32 | -1.18 | 25 | -5.19 | -0.44 | 5.9 | -0.57 | – | – |
| 85 | `M34` Carter TTM Squeeze | **42.5** | 45 | 32 | 53 | 15 | BELUM CUKUP | 32 | 140/76 | -1.45 | 38 | -1.89 | -0.15 | 6.9 | -0.17 | -0.12 | -0.36 |
| 86 | `M127` Slingshot Bullish | **42.3** | 36 | 35 | 49 | 19 | BELUM CUKUP | 25 | 125/102 | -1.83 | 38 | -6.45 | -0.67 | 5.7 | -0.65 | +0.96 | -0.66 |
| 87 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **42.3** | 33 | 38 | 37 | 18 | BELUM CUKUP | 17 | 31/20 | -1.69 | 37 | -2.09 | -0.39 | 2.4 | -0.98 | – | -5.88 |
| 88 | `M99` Three Line Break | **42.2** | 40 | 38 | 52 | 14 | BELUM CUKUP | 36 | 284/169 | -1.83 | 38 | +0.08 | +0.01 | 5.8 | -0.47 | -0.28 | -1.39 |
| 89 | `M105` Supertrend tulen | **42.2** | 38 | 37 | 55 | 15 | BELUM CUKUP | 34 | 492/257 | -1.93 | 38 | +0.08 | +0.01 | 6.2 | -0.05 | -0.06 | -0.12 |
| 90 | `M36` Turtle 55/20 | **42.0** | 39 | 35 | 54 | 16 | BELUM CUKUP | 35 | 398/247 | -1.92 | 38 | -0.31 | -0.02 | 7.7 | -0.19 | +0.18 | -0.34 |
| 91 | `M01` Bollinger Band + RSI | **42.0** | 61 | 20 | 50 | 17 | BELUM CUKUP | 29 | 144/66 | +0.60 | 38 | -7.54 | -0.45 | 8.2 | -0.49 | +0.51 | -1.51 |
| 92 | `M32` Momentum Burst | **41.9** | 42 | 26 | 53 | 19 | BELUM CUKUP | 25 | 87/56 | -1.28 | 38 | -6.38 | -0.45 | 9.1 | +0.02 | +0.74 | 0.04 |
| 93 | `N42X36` Lonjakan volum 2x → keluar sel | **41.7** | 38 | 27 | 45 | 30 | BELUM CUKUP | 25 | 317/211 | -1.05 | 25 | -5.92 | -0.56 | 5.8 | -0.85 | – | – |
| 94 | `N33X14` Donchian20 + penapis MA200 → k | **41.7** | 29 | 33 | 46 | 30 | BELUM CUKUP | 21 | 193/79 | -2.73 | 25 | -2.83 | -0.46 | 3.5 | -0.57 | – | – |
| 95 | `M144` Screw Bar | **41.7** | 16 | 28 | 36 | 15 | BELUM CUKUP | 9 | 31/27 | -4.96 | 36 | -7.63 | -0.84 | 4.5 | -1.00 | – | -1.06 |
| 96 | `M49` Ichimoku (Tutup Atas Awan + Te | **41.6** | 40 | 38 | 50 | 14 | BELUM CUKUP | 38 | 454/314 | -1.84 | 38 | -2.52 | -0.22 | 4.9 | -0.75 | -0.41 | -0.91 |
| 97 | `M135` 3rd Watch | **41.6** | 22 | 20 | 35 | 15 | BELUM CUKUP | 9 | 15/8 | -8.09 | 38 | -4.58 | -0.54 | 4.8 | -0.90 | – | -4.34 |
| 98 | `M111` Sistem Volatiliti Wilder | **41.5** | 37 | 37 | 55 | 12 | BELUM CUKUP | 36 | 396/192 | -1.88 | 38 | -0.92 | -0.09 | 5.4 | -0.10 | -0.71 | -0.21 |
| 99 | `M134` First Kiss After Daylight (Lan | **41.5** | 40 | 29 | 53 | 15 | BELUM CUKUP | 29 | 90/49 | -1.51 | 38 | -5.25 | -0.47 | 6.7 | +0.03 | -0.15 | 0.03 |
| 100 | `N48X36` Inside day pecah → keluar sele | **41.4** | 37 | 27 | 45 | 30 | BELUM CUKUP | 25 | 549/419 | -0.63 | 25 | -9.00 | -0.83 | 6.3 | -0.93 | – | – |
| 101 | `N40X16` OBV tinggi baharu + MA50 → kel | **41.4** | 34 | 26 | 51 | 30 | BELUM CUKUP | 25 | 183/92 | -1.13 | 25 | -6.14 | -0.38 | 8.3 | -0.14 | – | – |
| 102 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **41.0** | 43 | 28 | 54 | 16 | BELUM CUKUP | 38 | 1468/1374 | -0.16 | 38 | -9.52 | -0.78 | 7.8 | -0.24 | +0.31 | -1.25 |
| 103 | `N37X16` Gap and go → keluar bila super | **41.0** | 30 | 28 | 46 | 30 | BELUM CUKUP | 21 | 122/64 | -1.84 | 25 | -2.21 | -0.31 | 3.8 | -0.55 | – | – |
| 104 | `M67` Rayner Teo: Ujian Ketiga pada  | **40.8** | 38 | 35 | 47 | 8 | BELUM CUKUP | 25 | 46/28 | -1.71 | 38 | -3.29 | -0.27 | 7.5 | -0.42 | -1.75 | -1.35 |
| 105 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **40.7** | 34 | 39 | 50 | 13 | BELUM CUKUP | 34 | 175/82 | -2.70 | 38 | +0.99 | +0.09 | 5.6 | -0.58 | -0.54 | -1.64 |
| 106 | `M150` Trend Bar Failure (Brooks) | **40.5** | 34 | 31 | 49 | 18 | BELUM CUKUP | 31 | 148/122 | -1.54 | 38 | -7.32 | -0.75 | 5.3 | -0.71 | +0.86 | -2.15 |
| 107 | `M44` Tapak Rata IBD | **40.5** | 19 | 33 | 30 | 15 | BELUM CUKUP | 12 | 14/9 | -4.66 | 38 | -6.34 | -0.90 | 4.2 | -1.66 | – | -23.01 |
| 108 | `M136` Short/Intermediate-term Low (L | **40.4** | 32 | 38 | 52 | 16 | BELUM CUKUP | 38 | 1227/601 | -2.05 | 38 | -2.91 | -0.28 | 4.6 | -0.51 | +0.15 | -0.26 |
| 109 | `N33X36` Donchian20 + penapis MA200 → k | **40.3** | 25 | 28 | 45 | 30 | BELUM CUKUP | 20 | 152/59 | -2.56 | 25 | -4.23 | -0.49 | 4.5 | -0.58 | – | – |
| 110 | `M05` MACD Divergence + Pengesahan | **40.1** | 32 | 34 | 40 | 12 | BELUM CUKUP | 22 | 50/22 | -3.62 | 38 | -3.22 | -0.39 | 3.6 | -1.11 | -1.47 | -1.47 |
| 111 | `M116` 2/20 EMA Breakout (Landry) | **39.8** | 40 | 27 | 53 | 14 | BELUM CUKUP | 38 | 823/652 | -0.95 | 38 | -5.42 | -0.39 | 9.2 | -0.41 | -0.32 | -1.52 |
| 112 | `M88` O'Neil Shakeout +3 | **39.8** | 35 | 32 | 49 | 11 | BELUM CUKUP | 30 | 146/100 | -3.63 | 38 | -3.74 | -0.24 | 9.4 | -0.72 | -1.06 | -0.98 |
| 113 | `M55` Guppy GMMA | **39.7** | 38 | 28 | 51 | 14 | BELUM CUKUP | 35 | 378/229 | -1.43 | 38 | -6.18 | -0.54 | 6.6 | -0.53 | -0.30 | -1.06 |
| 114 | `M107` Golden Cross SMA50/200 | **39.7** | 27 | 35 | 46 | 17 | BELUM CUKUP | 26 | 58/17 | -2.29 | 38 | -3.13 | -0.30 | 4.7 | -0.34 | +0.62 | -0.41 |
| 115 | `M125` 2-Bar Breakout | **39.6** | 35 | 33 | 50 | 13 | BELUM CUKUP | 38 | 1525/749 | -2.78 | 38 | -0.89 | -0.06 | 6.6 | -0.71 | -0.65 | -0.34 |
| 116 | `M152` Spike & Ledge | **39.5** | 29 | 36 | 44 | 16 | BELUM CUKUP | 29 | 87/16 | -2.75 | 38 | -1.50 | -0.12 | 5.6 | -0.56 | +0.30 | -1.23 |
| 117 | `N40X36` OBV tinggi baharu + MA50 → kel | **39.5** | 33 | 19 | 50 | 30 | BELUM CUKUP | 25 | 148/50 | -1.06 | 25 | -9.19 | -0.63 | 9.7 | -0.02 | – | – |
| 118 | `M26` Garis Trend Undur 3 Sentuhan + | **39.4** | 36 | 25 | 50 | 16 | BELUM CUKUP | 30 | 116/84 | -0.91 | 38 | -8.66 | -0.85 | 5.8 | -0.60 | +0.39 | -0.69 |
| 119 | `M126` Hidden Smash Day (beli, Larry  | **39.4** | 22 | 25 | 37 | 15 | BELUM CUKUP | 15 | 25/13 | -3.08 | 37 | -7.23 | -0.80 | 5.8 | -0.85 | – | -0.83 |
| 120 | `M11` NR7 Breakout + Volume | **39.2** | 39 | 24 | 51 | 14 | BELUM CUKUP | 34 | 169/127 | -0.63 | 38 | -10.34 | -0.60 | 10.8 | -0.57 | -0.24 | -0.47 |
| 121 | `N57X36` ADX bangkit daripada <20 → kel | **39.2** | 24 | 25 | 43 | 30 | BELUM CUKUP | 21 | 95/33 | -3.46 | 25 | -2.37 | -0.29 | 4.6 | -0.65 | – | – |
| 122 | `M50` Elder Triple Screen | **39.1** | 38 | 26 | 52 | 15 | BELUM CUKUP | 38 | 799/609 | -1.34 | 38 | -9.94 | -0.72 | 8.1 | -0.51 | +0.03 | -0.71 |
| 123 | `M57` Landry Trend Knockout (TKO) | **38.7** | 35 | 30 | 48 | 13 | BELUM CUKUP | 36 | 233/175 | -1.94 | 38 | -6.21 | -0.71 | 4.8 | -0.98 | -0.61 | -2.20 |
| 124 | `M140` 猎豹出击 (Serangan Cheetah) | **38.4** | 29 | 24 | 43 | 13 | BELUM CUKUP | 22 | 55/34 | -2.09 | 38 | -7.04 | -0.71 | 6.2 | -0.86 | -0.49 | -0.79 |
| 125 | `M06` Minervini VCP Breakout | **38.1** | 30 | 31 | 48 | 10 | BELUM CUKUP | 32 | 110/66 | -2.98 | 38 | -3.96 | -0.43 | 5.5 | -0.74 | -1.38 | -1.57 |
| 126 | `M155` Market Cycle Strategy | **37.9** | 30 | 29 | 51 | 14 | BELUM CUKUP | 38 | 1134/741 | -2.75 | 38 | -3.31 | -0.27 | 6.2 | -0.63 | -0.33 | -1.55 |
| 127 | `M66` IBD Undur Pertama ke Purata 50 | **37.9** | 36 | 24 | 51 | 12 | BELUM CUKUP | 37 | 412/276 | -1.56 | 38 | -6.64 | -0.51 | 8.9 | -0.65 | -0.73 | -1.23 |
| 128 | `M91` Stochastic Pop (Bernstein/Stec | **37.9** | 31 | 17 | 51 | 13 | BELUM CUKUP | 22 | 45/36 | -3.38 | 38 | -2.46 | -0.15 | 9.9 | +0.04 | -1.64 | 0.13 |
| 129 | `M29` EMA3 + RSI75 + Stokastik | **37.7** | 32 | 27 | 44 | 6 | BELUM CUKUP | 25 | 76/52 | -1.47 | 38 | -8.75 | -0.65 | 8.9 | -1.01 | -2.47 | -3.48 |
| 130 | `M82` Arthur Hill Rotasi Sasaran 10% | **37.6** | 40 | 18 | 54 | 18 | BELUM CUKUP | 38 | 670/360 | -1.30 | 38 | -2.37 | -0.12 | 11.9 | -0.31 | +0.67 | -1.03 |
| 131 | `N22X14` BB pecah atas + RSI → keluar b | **37.5** | 21 | 22 | 47 | 30 | BELUM CUKUP | 24 | 244/100 | -3.01 | 25 | -8.04 | -0.66 | 7.1 | -0.62 | – | – |
| 132 | `M31` Band Walk (BB 20/2) | **37.4** | 37 | 16 | 56 | 18 | BELUM CUKUP | 33 | 446/271 | -1.37 | 38 | -5.74 | -0.35 | 10.1 | +0.01 | +0.81 | 0.01 |
| 133 | `M119` 180 Bullish (Cooper) | **37.2** | 28 | 24 | 50 | 17 | BELUM CUKUP | 32 | 243/142 | -1.59 | 38 | -11.25 | -0.82 | 7.2 | -0.60 | +0.44 | -1.35 |
| 134 | `M95` Nisbah Kebaharuan High 52 Ming | **37.1** | 28 | 22 | 52 | 15 | BELUM CUKUP | 30 | 156/90 | -1.70 | 38 | -9.72 | -0.78 | 8.2 | -0.33 | -0.10 | -0.57 |
| 135 | `N42X16` Lonjakan volum 2x → keluar bil | **37.0** | 24 | 18 | 44 | 30 | BELUM CUKUP | 25 | 324/223 | -1.49 | 25 | -8.84 | -0.83 | 6.8 | -1.00 | – | – |
| 136 | `M59` Anjakan Julat RSI | **36.3** | 22 | 17 | 44 | 3 | BELUM CUKUP | 17 | 40/25 | -5.62 | 38 | -6.14 | -0.59 | 6.4 | -0.52 | -3.12 | -1.39 |
| 137 | `M141` First Thrust (Landry) | **36.1** | 12 | 6 | 37 | 15 | BELUM CUKUP | 12 | 41/22 | -4.93 | 38 | -13.25 | -0.71 | 10.6 | -1.18 | – | -3.44 |
| 138 | `M122` Moving Momentum (ChartSchool) | **35.3** | 27 | 25 | 44 | 12 | BELUM CUKUP | 37 | 245/106 | -2.24 | 38 | -7.99 | -0.48 | 8.5 | -1.44 | -0.72 | -3.99 |
| 139 | `M79` Radge: 20% Flipper | **35.1** | 25 | 25 | 47 | 12 | BELUM CUKUP | 37 | 621/287 | -3.93 | 38 | -6.11 | -0.38 | 8.5 | -1.08 | -0.82 | -1.94 |
| 140 | `M154` HOLP (High of Low Period) | **35.1** | 22 | 23 | 46 | 11 | BELUM CUKUP | 30 | 172/68 | -2.24 | 38 | -7.82 | -0.51 | 8.8 | -0.93 | -1.14 | -3.02 |
| 141 | `M101` Bulkowski: Tiga lembah menaik | **35.1** | 22 | 12 | 51 | 19 | BELUM CUKUP | 24 | 56/29 | -2.27 | 38 | -10.94 | -0.71 | 10.5 | +0.12 | -1.01 | 0.25 |
| 142 | `M81` Bensdorp Long Trend High Momen | **34.3** | 4 | 7 | 44 | 16 | BELUM CUKUP | 13 | 431/239 | -5.17 | 38 | -21.69 | -0.82 | 18.4 | -0.91 | +0.39 | -2.28 |
| 143 | `M161` EMA 10/21 + Supertrend (10,3) | **33.7** | 26 | 14 | 54 | 17 | BELUM CUKUP | 38 | 659/458 | -1.18 | 38 | -16.40 | -0.74 | 13.9 | -0.30 | +0.52 | -0.56 |
| 144 | `N39X36` NR7 kemudian pecah → keluar se | **32.6** | 10 | 3 | 36 | 30 | BELUM CUKUP | 16 | 64/18 | -2.97 | 24 | -12.75 | -0.84 | 10.5 | -1.09 | – | – |
| 145 | `M147` Improved Three-Bar Pullback | **32.2** | 12 | 15 | 40 | 11 | BELUM CUKUP | 24 | 156/65 | -4.52 | 38 | -13.88 | -0.65 | 12.2 | -1.47 | -0.95 | -1.17 |
| 146 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **30.0**⌈ | 80 | 65 | 43 | 70 | GAGAL | 12 | 27/5 | +1.20 | 18 | +2.23 | +0.22 | 4.2 | +0.38 | – | – |
| 147 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 84 | 55 | 50 | 55 | GAGAL | 24 | 453/287 | +1.91 | 25 | -1.37 | -0.14 | 4.4 | -0.28 | – | – |
| 148 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 56 | 68 | 52 | 70 | GAGAL | 25 | 428/261 | -0.51 | 25 | +9.60 | +1.15 | 3.2 | -0.14 | – | – |
| 149 | `M160` Measured Move Up | **30.0**⌈ | 50 | 61 | 61 | 84 | GAGAL | 35 | 215/179 | -1.16 | 38 | +2.08 | +0.36 | 2.5 | +0.61 | -0.38 | 3.03 |
| 150 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 62 | 54 | 44 | 70 | GAGAL | 17 | 57/13 | +0.12 | 18 | +0.85 | +0.11 | 3.6 | +0.01 | – | – |
| 151 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 68 | 50 | 49 | 46 | GAGAL | 25 | 700/511 | +0.41 | 25 | -0.40 | -0.03 | 5.5 | -0.44 | – | – |
| 152 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 49 | 62 | 50 | 70 | GAGAL | 24 | 200/97 | -1.19 | 25 | +2.59 | +0.58 | 1.6 | -0.24 | – | – |
| 153 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 54 | 64 | 46 | 53 | GAGAL | 38 | 3027/2754 | -0.79 | 38 | +4.36 | +0.67 | 3.4 | -1.19 | -0.63 | -5.65 |
| 154 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 42 | 66 | 51 | 54 | GAGAL | 38 | 1336/940 | -1.74 | 38 | +10.43 | +1.57 | 2.2 | -0.64 | -0.41 | -1.45 |
| 155 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 48 | 51 | 44 | 70 | GAGAL | 25 | 1083/951 | -0.59 | 25 | -1.53 | -0.17 | 3.3 | -0.99 | – | – |
| 156 | `M08` SMA20 + SMA200 | **30.0**⌈ | 51 | 40 | 54 | 57 | GAGAL | 36 | 346/295 | -0.89 | 38 | -2.95 | -0.55 | 3.3 | -0.22 | +0.62 | -0.44 |
| 157 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 45 | 48 | 45 | 70 | GAGAL | 25 | 342/208 | -1.47 | 25 | +3.04 | +0.32 | 3.7 | -0.92 | – | – |
| 158 | `M102` Stockbee SLTB | **30.0**⌈ | 55 | 45 | 54 | 23 | GAGAL | 37 | 539/418 | -1.09 | 38 | -0.38 | -0.03 | 6.1 | -0.31 | -0.10 | -0.60 |
| 159 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 36 | 50 | 47 | 70 | GAGAL | 23 | 175/55 | -1.91 | 25 | +0.91 | +0.19 | 2.2 | -0.35 | – | – |
| 160 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **30.0**⌈ | 74 | 35 | 37 | 30 | GAGAL | 17 | 152/2 | +1.14 | 25 | -4.02 | -0.52 | 4.7 | -0.29 | – | – |
| 161 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 49 | 38 | 54 | 30 | GAGAL | 24 | 189/96 | -0.80 | 25 | -2.54 | -0.26 | 4.9 | +0.13 | – | – |
| 162 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 48 | 34 | 44 | 70 | GAGAL | 21 | 318/99 | -0.24 | 25 | -4.48 | -0.41 | 6.7 | -0.87 | – | – |
| 163 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 58 | 34 | 42 | 42 | GAGAL | 23 | 349/21 | +0.31 | 25 | -5.74 | -0.43 | 7.9 | -0.62 | – | – |
| 164 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 65 | 35 | 37 | 30 | GAGAL | 25 | 200/5 | +0.72 | 25 | -4.81 | -0.53 | 5.7 | -0.64 | – | – |
| 165 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 37 | 43 | 45 | 70 | GAGAL | 25 | 399/195 | -1.69 | 25 | -0.39 | -0.05 | 3.3 | -0.90 | – | – |
| 166 | `M18` EMA9/21 Pullback | **30.0**⌈ | 52 | 34 | 56 | 22 | GAGAL | 38 | 659/572 | -0.45 | 38 | -8.72 | -0.89 | 5.4 | +0.02 | +1.25 | 0.06 |
| 167 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 39 | 39 | 47 | 55 | GAGAL | 25 | 578/430 | -1.05 | 25 | -2.69 | -0.26 | 5.0 | -0.65 | – | – |
| 168 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 45 | 40 | 47 | 30 | GAGAL | 25 | 1012/892 | -0.46 | 25 | -6.28 | -0.46 | 5.7 | -0.72 | – | – |
| 169 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 65 | 29 | 40 | 30 | GAGAL | 23 | 240/6 | +1.01 | 25 | -7.19 | -0.62 | 6.5 | -0.39 | – | – |
| 170 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 33 | 43 | 47 | 63 | GAGAL | 22 | 160/64 | -1.99 | 25 | -0.17 | -0.02 | 3.0 | -0.41 | – | – |
| 171 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 60 | 33 | 39 | 30 | GAGAL | 23 | 273/5 | +0.51 | 25 | -5.48 | -0.47 | 7.0 | -0.42 | – | – |
| 172 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 35 | 39 | 45 | 61 | GAGAL | 25 | 382/172 | -1.67 | 25 | -1.69 | -0.23 | 3.2 | -0.86 | – | – |
| 173 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 41 | 40 | 46 | 30 | GAGAL | 24 | 535/392 | -1.22 | 25 | -3.10 | -0.36 | 4.7 | -0.70 | – | – |
| 174 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 37 | 36 | 48 | 51 | GAGAL | 22 | 145/47 | -1.51 | 25 | -1.46 | -0.14 | 5.3 | -0.17 | – | – |
| 175 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 41 | 40 | 44 | 30 | GAGAL | 25 | 901/712 | -0.80 | 25 | -4.10 | -0.44 | 4.1 | -0.97 | – | – |
| 176 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 41 | 41 | 43 | 30 | GAGAL | 25 | 1122/907 | -1.06 | 25 | -3.77 | -0.41 | 4.3 | -1.15 | – | – |
| 177 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 40 | 38 | 44 | 30 | GAGAL | 25 | 1381/1151 | -0.88 | 25 | -4.96 | -0.44 | 5.6 | -1.06 | – | – |
| 178 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 40 | 38 | 44 | 30 | GAGAL | 25 | 2007/1716 | -0.73 | 25 | -5.90 | -0.43 | 7.0 | -1.06 | – | – |
| 179 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 32 | 39 | 48 | 39 | GAGAL | 25 | 263/114 | -1.70 | 25 | -1.07 | -0.18 | 2.9 | -0.51 | – | – |
| 180 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 60 | 28 | 33 | 30 | GAGAL | 23 | 232/0 | +0.65 | 25 | -7.19 | -0.62 | 6.5 | -0.43 | – | – |
| 181 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 44 | 29 | 46 | 30 | GAGAL | 25 | 856/694 | -0.31 | 25 | -9.05 | -0.67 | 8.8 | -0.84 | – | – |
| 182 | `N113X16` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 45 | 28 | 46 | 30 | GAGAL | 25 | 910/755 | -0.15 | 25 | -9.64 | -0.67 | 9.5 | -0.79 | – | – |
| 183 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 43 | 32 | 51 | 14 | GAGAL | 38 | 739/540 | -0.90 | 38 | -3.30 | -0.22 | 7.7 | -0.63 | -0.35 | -2.18 |
| 184 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 36 | 32 | 48 | 30 | GAGAL | 24 | 297/144 | -1.34 | 25 | -3.40 | -0.29 | 5.8 | -0.57 | – | – |
| 185 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 39 | 29 | 47 | 30 | GAGAL | 25 | 320/190 | -0.91 | 25 | -5.67 | -0.59 | 5.1 | -0.64 | – | – |
| 186 | `N22X36` BB pecah atas + RSI → keluar s | **30.0**⌈ | 30 | 35 | 51 | 30 | GAGAL | 24 | 219/112 | -2.12 | 25 | -2.47 | -0.21 | 5.6 | -0.19 | – | – |
| 187 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 35 | 33 | 45 | 30 | GAGAL | 25 | 450/272 | -1.53 | 25 | -5.29 | -0.45 | 6.3 | -0.87 | – | – |
| 188 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 31 | 32 | 48 | 36 | GAGAL | 25 | 275/173 | -1.76 | 25 | -4.03 | -0.42 | 4.2 | -0.51 | – | – |
| 189 | `N36X16` Pocket pivot → keluar bila sup | **30.0**⌈ | 32 | 33 | 45 | 30 | GAGAL | 25 | 367/229 | -1.67 | 25 | -2.94 | -0.27 | 4.9 | -0.89 | – | – |
| 190 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 33 | 29 | 47 | 34 | GAGAL | 25 | 383/162 | -1.52 | 25 | -3.74 | -0.23 | 7.3 | -0.70 | – | – |
| 191 | `M106` DMI Wilder | **30.0**⌈ | 33 | 36 | 49 | 14 | GAGAL | 34 | 209/172 | -1.92 | 38 | -4.19 | -0.55 | 3.5 | -0.76 | -0.23 | -1.64 |
| 192 | `M14` Walking with the Whales | **30.0**⌈ | 42 | 23 | 52 | 16 | GAGAL | 38 | 1354/1060 | -0.90 | 38 | -11.42 | -0.72 | 9.8 | -0.56 | +0.13 | -0.79 |
| 193 | `N66X36` 52w tinggi + pengesahan 1% → k | **30.0**⌈ | 28 | 27 | 39 | 70 | GAGAL | 16 | 55/9 | -1.78 | 24 | -2.25 | -0.27 | 3.8 | -0.48 | – | – |
| 194 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 38 | 28 | 48 | 12 | GAGAL | 38 | 825/702 | -1.08 | 38 | -9.63 | -0.83 | 6.1 | -1.01 | -0.80 | -5.14 |
| 195 | `M92` CCI-50 | **30.0**⌈ | 35 | 27 | 51 | 16 | GAGAL | 38 | 826/642 | -1.25 | 38 | -8.19 | -0.61 | 7.6 | -0.64 | +0.14 | -1.08 |
| 196 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 26 | 32 | 48 | 30 | GAGAL | 23 | 197/99 | -2.41 | 25 | -2.95 | -0.31 | 4.2 | -0.56 | – | – |
| 197 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 30 | 27 | 46 | 30 | GAGAL | 25 | 649/492 | -1.36 | 25 | -6.72 | -0.67 | 6.0 | -0.79 | – | – |
| 198 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 40 | 22 | 50 | 16 | GAGAL | 37 | 377/312 | -0.91 | 38 | -8.31 | -0.57 | 9.6 | -0.67 | +0.30 | -1.64 |
| 199 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 27 | 29 | 45 | 32 | GAGAL | 25 | 473/359 | -1.49 | 25 | -7.42 | -0.56 | 7.2 | -0.92 | – | – |
| 200 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 44 | 23 | 30 | 30 | GAGAL | 23 | 312/0 | -0.25 | 25 | -9.06 | -0.58 | 10.3 | -0.73 | – | – |
| 201 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 29 | 27 | 43 | 31 | GAGAL | 25 | 222/36 | -1.74 | 25 | -4.32 | -0.35 | 5.9 | -0.72 | – | – |
| 202 | `M02` MACD + SMA200 | **30.0**⌈ | 34 | 26 | 47 | 14 | GAGAL | 38 | 251/160 | -2.29 | 38 | -1.76 | -0.11 | 9.2 | -1.09 | -0.18 | -5.64 |
| 203 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 24 | 24 | 44 | 70 | GAGAL | 21 | 247/75 | -2.77 | 25 | -4.43 | -0.48 | 5.1 | -0.84 | – | – |
| 204 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 25 | 25 | 43 | 54 | GAGAL | 24 | 395/222 | -1.97 | 25 | -7.20 | -0.49 | 9.3 | -1.14 | – | – |
| 205 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 24 | 30 | 46 | 30 | GAGAL | 24 | 297/147 | -2.23 | 25 | -5.03 | -0.54 | 4.4 | -0.77 | – | – |
| 206 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 26 | 25 | 48 | 30 | GAGAL | 25 | 243/83 | -1.85 | 25 | -4.69 | -0.59 | 4.9 | -0.47 | – | – |
| 207 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 27 | 25 | 45 | 30 | GAGAL | 24 | 184/69 | -1.86 | 25 | -4.75 | -0.37 | 6.3 | -0.72 | – | – |
| 208 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 25 | 27 | 42 | 38 | GAGAL | 20 | 135/32 | -3.15 | 25 | -2.25 | -0.23 | 4.4 | -0.71 | – | – |
| 209 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 25 | 31 | 39 | 30 | GAGAL | 25 | 88/39 | -2.37 | 25 | -5.74 | -0.70 | 4.4 | -1.26 | – | – |
| 210 | `N33X16` Donchian20 + penapis MA200 → k | **30.0**⌈ | 25 | 26 | 44 | 30 | GAGAL | 20 | 164/65 | -3.60 | 25 | -3.10 | -0.44 | 3.7 | -0.68 | – | – |
| 211 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 30 | 24 | 26 | 69 | GAGAL | 10 | 58/0 | -1.60 | 25 | -2.49 | -0.22 | 5.9 | -0.89 | – | – |
| 212 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 25 | 22 | 43 | 30 | GAGAL | 25 | 614/439 | -1.53 | 25 | -8.38 | -0.71 | 7.5 | -1.16 | – | – |
| 213 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 22 | 23 | 46 | 30 | GAGAL | 23 | 199/66 | -2.61 | 25 | -5.54 | -0.60 | 4.9 | -0.53 | – | – |
| 214 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 23 | 26 | 39 | 30 | GAGAL | 20 | 76/18 | -2.64 | 25 | -2.99 | -0.47 | 3.2 | -0.80 | – | – |
| 215 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 22 | 23 | 48 | 30 | GAGAL | 23 | 164/59 | -2.12 | 25 | -7.42 | -0.69 | 7.3 | -0.28 | – | – |
| 216 | `N06X36` Golden cross MA50/MA200 → kelu | **30.0**⌈ | 23 | 26 | 36 | 30 | GAGAL | 22 | 56/10 | -1.76 | 25 | -5.64 | -0.75 | 4.1 | -1.02 | – | – |
| 217 | `M148` Natural Number Method | **30.0**⌈ | 22 | 29 | 45 | 9 | GAGAL | 37 | 304/270 | -2.55 | 38 | -9.76 | -0.62 | 7.0 | -1.30 | -1.48 | -4.35 |
| 218 | `N22X16` BB pecah atas + RSI → keluar b | **30.0**⌈ | 22 | 18 | 49 | 30 | GAGAL | 23 | 223/110 | -3.27 | 25 | -6.67 | -0.63 | 6.8 | -0.41 | – | – |
| 219 | `N57X16` ADX bangkit daripada <20 → kel | **30.0**⌈ | 22 | 20 | 43 | 30 | GAGAL | 22 | 96/44 | -3.98 | 25 | -4.61 | -0.52 | 5.6 | -0.71 | – | – |
| 220 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 22 | 22 | 49 | 12 | GAGAL | 36 | 674/452 | -2.88 | 38 | -7.58 | -0.51 | 8.1 | -0.86 | -0.70 | -9.47 |
| 221 | `M47` Holy Grail Raschke | **30.0**⌈ | 23 | 24 | 38 | 13 | GAGAL | 25 | 72/61 | -1.72 | 38 | -8.90 | -0.71 | 7.9 | -1.81 | -0.63 | -12.42 |
| 222 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 20 | 20 | 38 | 30 | GAGAL | 19 | 65/15 | -3.07 | 25 | -4.37 | -0.62 | 3.8 | -0.79 | – | – |
| 223 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 19 | 21 | 45 | 12 | GAGAL | 28 | 104/96 | -2.45 | 38 | -10.85 | -0.74 | 8.9 | -1.14 | -0.92 | -3.91 |
| 224 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 21 | 21 | 37 | 10 | GAGAL | 36 | 337/301 | -1.50 | 38 | -16.07 | -0.94 | 11.3 | -2.27 | -1.19 | -3.79 |
| 225 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 18 | 13 | 46 | 30 | GAGAL | 25 | 363/206 | -1.71 | 25 | -12.46 | -0.90 | 9.4 | -0.78 | – | – |
| 226 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 19 | 12 | 45 | 30 | GAGAL | 24 | 356/209 | -1.75 | 25 | -13.02 | -0.89 | 10.5 | -0.93 | – | – |
| 227 | `M90` Pring KST | **30.0** | 12 | 17 | 47 | 10 | BELUM CUKUP | 35 | 149/83 | -2.83 | 38 | -15.72 | -0.79 | 14.5 | -0.98 | -1.23 | -2.86 |
| 228 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 8 | 12 | 43 | 30 | GAGAL | 23 | 297/138 | -2.60 | 25 | -15.97 | -0.82 | 12.5 | -1.08 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.0** | 0 | 8 | 29 | 5 | BELUM CUKUP | 21 | 57/39 | -5.44 | 38 | -20.30 | -0.98 | 13.8 | -2.52 | -2.73 | -10.71 |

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

