# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-08):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 148 · GAGAL 81 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-10 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-08; 229 kaedah; 37 hari beli langsung (rejim ON 1, OFF 36). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-12-01 lawan pulangan lorong T4 sejak itu, 229 kaedah: Spearman ρ = +0.039 (p = 0.554). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **65.2** | 82 | 77 | 62 | 95 | BELUM CUKUP | 28 | 93/55 | +0.81 | 38 | +7.51 | +1.07 | 3.1 | +1.06 | +2.69 | 1.65 |
| 2 | `N202X36` RSI2<10 dalam trend naik x X36 | **60.5** | 89 | 90 | 50 | 70 | BELUM CUKUP | 14 | 135/28 | +1.66 | 18 | +2.44 | +0.98 | 1.4 | +0.41 | – | – |
| 3 | `N204X36` Undur RSI2, gap 2%, RSI silang | **58.3** | 94 | 94 | 53 | 70 | BELUM CUKUP | 8 | 19/4 | +3.29 | 13 | +5.47 | +2.17 | 1.2 | +1.69 | – | – |
| 4 | `M74` Lulus Baharu Trend Template Mi | **58.2** | 65 | 64 | 58 | 64 | BELUM CUKUP | 37 | 135/92 | -0.47 | 38 | +4.06 | +0.55 | 3.1 | +0.20 | +0.16 | 0.27 |
| 5 | `M151` Outside Bar Failure | **57.8** | 59 | 76 | 56 | 57 | BELUM CUKUP | 33 | 176/99 | -0.72 | 38 | +6.24 | +1.56 | 1.4 | +0.05 | -0.17 | 0.07 |
| 6 | `M48` Cooper 1-2-3-4 | **57.3** | 64 | 63 | 56 | 80 | BELUM CUKUP | 26 | 95/39 | -0.15 | 38 | +9.82 | +1.71 | 2.2 | +0.51 | -0.48 | 0.90 |
| 7 | `M25` VWAP Wave (proksi harian) | **56.7** | 61 | 61 | 60 | 64 | BELUM CUKUP | 33 | 256/213 | -0.75 | 38 | +3.72 | +0.47 | 4.0 | +0.48 | +1.34 | 2.03 |
| 8 | `M23` Breitstein Kapitulasi + Kesina | **56.5** | 67 | 57 | 63 | 46 | BELUM CUKUP | 31 | 146/117 | -0.32 | 38 | +0.48 | +0.07 | 3.3 | +0.93 | +0.29 | 2.66 |
| 9 | `M70` Pecahan Hari Dalam | **55.5** | 63 | 60 | 55 | 51 | BELUM CUKUP | 37 | 637/553 | -0.61 | 38 | +1.05 | +0.18 | 2.6 | -0.18 | -1.03 | -0.34 |
| 10 | `M10` EMA3 + CCI + MACD | **54.5** | 54 | 62 | 56 | 62 | BELUM CUKUP | 31 | 174/93 | -1.11 | 38 | +11.42 | +1.73 | 2.5 | +0.08 | +0.24 | 0.20 |
| 11 | `M46` Jurang Naik Boleh Beli (Buyabl | **54.0** | 56 | 68 | 51 | 65 | BELUM CUKUP | 17 | 43/30 | -1.06 | 38 | +3.40 | +0.69 | 1.6 | +0.18 | +0.53 | 0.26 |
| 12 | `M133` Bull Hook (Crabel) | **53.9** | 56 | 58 | 60 | 56 | BELUM CUKUP | 21 | 64/59 | -0.66 | 38 | +1.60 | +0.27 | 3.2 | +0.92 | +3.07 | 5.58 |
| 13 | `M158` Doubly Adaptive Profit Targets | **53.3** | 63 | 48 | 60 | 45 | BELUM CUKUP | 34 | 443/254 | -0.43 | 38 | +2.40 | +0.22 | 4.4 | +0.47 | +1.45 | 0.82 |
| 14 | `M104` High Tight Flag / Power Play | **52.7** | 89 | 100 | 50 | 85 | BELUM CUKUP | 2 | 2/0 | +19.88 | 23 | +3.54 | +7.36 | 0.1 | +2.54 | – | 8.72 |
| 15 | `M137` Livermore System | **52.7** | 49 | 55 | 57 | 64 | BELUM CUKUP | 34 | 213/112 | -1.18 | 38 | +3.17 | +0.54 | 2.4 | +0.14 | +0.79 | 0.21 |
| 16 | `M35` Pocket Pivot Morales & Kacher | **52.3** | 66 | 48 | 57 | 30 | BELUM CUKUP | 35 | 442/371 | -0.35 | 38 | -0.28 | -0.03 | 5.7 | +0.11 | +0.57 | 0.44 |
| 17 | `M132` Ascending Scallop (Bulkowski) | **52.1** | 46 | 59 | 54 | 67 | BELUM CUKUP | 25 | 107/58 | -1.42 | 38 | +5.87 | +0.76 | 3.3 | +0.18 | -0.40 | 0.91 |
| 18 | `M138` 直升机空中加油 (Helikopter isi minyak | **52.0** | 82 | 73 | 32 | 42 | BELUM CUKUP | 6 | 6/0 | +0.87 | 31 | +0.97 | +0.43 | 0.8 | +0.05 | – | 0.08 |
| 19 | `M51` O'Neil Cawan & Pemegang | **51.9** | 96 | 72 | 43 | 85 | BELUM CUKUP | 2 | 3/1 | +4.85 | 28 | +1.10 | +0.67 | 0.6 | +1.45 | – | 4.54 |
| 20 | `M145` Yum-Yum Continuation | **51.8** | 44 | 63 | 55 | 57 | BELUM CUKUP | 29 | 327/120 | -1.45 | 38 | +4.16 | +1.08 | 1.6 | -0.03 | +0.62 | -0.02 |
| 21 | `M118` Expansion Pivot (Cooper) | **51.2** | 48 | 48 | 55 | 72 | BELUM CUKUP | 28 | 122/61 | -1.24 | 38 | +2.20 | +0.26 | 4.4 | +0.23 | +1.41 | 0.63 |
| 22 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.1** | 85 | 89 | 44 | 85 | BELUM CUKUP | 1 | 1/0 | +14.11 | 7 | +1.43 | +2.53 | 0.3 | +2.00 | – | 5.29 |
| 23 | `N124X15` Episodic pivot gap 8-10% → eko | **51.0** | 84 | 39 | 34 | 70 | BELUM CUKUP | 16 | 63/0 | +1.44 | 25 | +1.31 | +0.10 | 5.5 | -0.09 | – | – |
| 24 | `M93` Bollinger Kaedah II: %b + MFI | **51.0** | 59 | 45 | 58 | 36 | BELUM CUKUP | 33 | 312/141 | -0.50 | 38 | +2.38 | +0.25 | 4.1 | +0.25 | +1.84 | 0.28 |
| 25 | `M131` Ross Hook (Joe Ross) | **50.9** | 57 | 50 | 58 | 30 | BELUM CUKUP | 33 | 305/177 | -0.77 | 38 | +1.19 | +0.14 | 4.2 | +0.23 | +0.57 | 0.42 |
| 26 | `M117` Landry Pullback (high 2 bulan) | **50.7** | 69 | 36 | 58 | 39 | BELUM CUKUP | 27 | 177/52 | +0.31 | 38 | -3.33 | -0.28 | 6.2 | +0.65 | +1.86 | 0.56 |
| 27 | `M54` IBD Power Trend | **50.0** | 47 | 49 | 53 | 55 | BELUM CUKUP | 31 | 256/153 | -1.54 | 38 | +3.06 | +0.29 | 5.3 | -0.25 | +0.05 | -0.42 |
| 28 | `M12` Parabolic SAR | **49.9** | 43 | 56 | 52 | 52 | BELUM CUKUP | 37 | 638/380 | -1.73 | 38 | +2.76 | +0.42 | 2.9 | -0.47 | -0.85 | -0.85 |
| 29 | `M33` Supertrend + SMA10 | **49.9** | 36 | 60 | 56 | 67 | BELUM CUKUP | 31 | 250/136 | -2.21 | 38 | +7.07 | +0.97 | 2.8 | +0.09 | +0.50 | 0.35 |
| 30 | `N68X36` Bullish engulfing + EMA21 → ke | **49.5** | 43 | 51 | 48 | 70 | BELUM CUKUP | 23 | 222/84 | -1.52 | 25 | +4.06 | +0.45 | 4.0 | -0.40 | – | – |
| 31 | `M45` High 52 Minggu (George & Hwang | **49.5** | 40 | 48 | 36 | 85 | BELUM CUKUP | 2 | 6/1 | -1.55 | 27 | -0.44 | -0.20 | 1.0 | +0.64 | – | 1.34 |
| 32 | `M07` Qullamaggie Breakout | **49.3** | 35 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 38 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 33 | `M124` 'Last' Stochastic Technique (C | **49.0** | 38 | 56 | 53 | 53 | BELUM CUKUP | 36 | 586/386 | -2.04 | 38 | +5.01 | +0.57 | 3.6 | -0.33 | -0.42 | -0.72 |
| 34 | `M142` Pecahan volum dari dasar (底部放量 | **49.0** | 62 | 35 | 48 | 52 | BELUM CUKUP | 21 | 66/17 | +0.13 | 36 | -0.73 | -0.09 | 3.9 | +0.21 | +2.31 | 0.28 |
| 35 | `N37X17` Gap and go → keluar bila adx14 | **49.0** | 47 | 44 | 46 | 70 | BELUM CUKUP | 20 | 125/66 | -1.20 | 25 | +3.19 | +0.37 | 3.3 | -0.47 | – | – |
| 36 | `M84` Jarak purata bergerak MAD 21/2 | **49.0** | 50 | 23 | 43 | 62 | BELUM CUKUP | 2 | 111/50 | -0.56 | 27 | -4.31 | -0.49 | 6.4 | +0.11 | – | 0.23 |
| 37 | `M56` Gray & Vogel Momentum Lancar ( | **48.9** | 26 | 34 | 24 | 15 | BELUM CUKUP | 1 | 5/1 | -5.84 | 7 | -1.12 | -0.17 | 3.8 | -0.66 | – | -3.39 |
| 38 | `N42X14` Lonjakan volum 2x → keluar bil | **48.8** | 54 | 36 | 49 | 70 | BELUM CUKUP | 23 | 274/123 | -0.62 | 25 | +0.87 | +0.07 | 5.7 | -0.38 | – | – |
| 39 | `M129` Wick Play | **48.7** | 46 | 52 | 46 | 39 | BELUM CUKUP | 14 | 34/16 | -1.50 | 38 | +3.31 | +0.58 | 2.5 | +0.01 | – | 0.03 |
| 40 | `M27` Price Action 4 Tiang | **48.6** | 43 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/531 | -1.31 | 38 | -4.16 | -0.81 | 3.6 | -0.31 | – | -0.93 |
| 41 | `M37` Weinstein Peringkat 2 | **48.3** | 52 | 53 | 33 | 15 | BELUM CUKUP | 5 | 11/1 | -0.47 | 32 | -1.69 | -0.34 | 1.6 | -0.06 | – | -0.08 |
| 42 | `M100` Bulkowski Segi Empat & Segi Ti | **48.2** | 55 | 46 | 52 | 20 | BELUM CUKUP | 22 | 74/47 | -0.56 | 38 | -0.62 | -0.08 | 3.8 | +0.02 | +0.88 | 0.07 |
| 43 | `M39` Radge Pecahan Bollinger 100 ha | **48.1** | 34 | 59 | 53 | 54 | BELUM CUKUP | 31 | 272/82 | -2.33 | 38 | +6.22 | +0.95 | 2.3 | -0.18 | -0.40 | -0.30 |
| 44 | `N37X36` Gap and go → keluar selepas DU | **48.1** | 45 | 42 | 46 | 70 | BELUM CUKUP | 21 | 123/57 | -1.38 | 25 | +2.46 | +0.32 | 3.3 | -0.54 | – | – |
| 45 | `M30` BB Free Bar + Himpitan 50/2.5 | **47.7** | 49 | 38 | 57 | 39 | BELUM CUKUP | 27 | 240/137 | -1.13 | 38 | +2.36 | +0.21 | 5.8 | +0.27 | +0.35 | 0.44 |
| 46 | `N51X16` BB squeeze + Supertrend → kelu | **47.7** | 59 | 46 | 35 | 30 | BELUM CUKUP | 17 | 33/5 | -0.03 | 25 | -2.29 | -0.28 | 4.2 | -0.73 | – | – |
| 47 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.7** | 26 | 18 | 42 | 18 | BELUM CUKUP | 2 | 73/50 | -2.22 | 37 | -8.85 | -0.79 | 9.2 | +0.05 | – | 0.11 |
| 48 | `N64X17` Episodic pivot → keluar bila a | **47.6** | 46 | 38 | 44 | 70 | BELUM CUKUP | 17 | 76/32 | -0.95 | 25 | +0.14 | +0.02 | 3.3 | -0.41 | – | – |
| 49 | `N65X36` Gap 4% + volum + hampir 52w →  | **47.5** | 53 | 32 | 37 | 70 | BELUM CUKUP | 11 | 42/6 | -0.32 | 25 | -0.81 | -0.11 | 3.2 | -0.37 | – | – |
| 50 | `M77` Undercut & Rally pada Purata B | **47.4** | 58 | 42 | 51 | 19 | BELUM CUKUP | 28 | 75/57 | -0.54 | 38 | -3.82 | -0.47 | 3.7 | -0.29 | +1.09 | -0.28 |
| 51 | `N64X36` Episodic pivot → keluar selepa | **47.4** | 49 | 36 | 43 | 62 | BELUM CUKUP | 17 | 75/22 | -0.65 | 25 | -0.42 | -0.05 | 3.6 | -0.32 | – | – |
| 52 | `M41` FW Penyatuan Mingguan | **47.4** | 51 | 29 | 46 | 39 | BELUM CUKUP | 8 | 80/16 | -0.34 | 37 | -4.32 | -0.37 | 6.2 | +0.41 | +2.06 | 0.54 |
| 53 | `N64X14` Episodic pivot → keluar bila r | **47.0** | 44 | 37 | 44 | 70 | BELUM CUKUP | 17 | 75/28 | -1.07 | 25 | -0.71 | -0.09 | 3.0 | -0.35 | – | – |
| 54 | `M96` Momo India: Ranking Sharpe 3/6 | **46.9** | 16 | 15 | 19 | 15 | BELUM CUKUP | 2 | 13/6 | -5.60 | 27 | -7.08 | -0.86 | 7.3 | -1.91 | – | -7.86 |
| 55 | `M80` Radge Saluran Purata Bergerak  | **46.7** | 52 | 34 | 58 | 31 | BELUM CUKUP | 33 | 394/142 | -0.71 | 38 | -2.08 | -0.19 | 6.0 | +0.30 | +1.54 | 0.35 |
| 56 | `M94` Pecutan Momentum (Chen, Yu & W | **46.7** | 13 | 9 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -4.80 | 27 | -11.51 | -0.53 | 12.4 | -0.46 | – | -1.29 |
| 57 | `N65X14` Gap 4% + volum + hampir 52w →  | **46.5** | 42 | 33 | 39 | 70 | BELUM CUKUP | 11 | 42/14 | -1.26 | 25 | -0.18 | -0.02 | 3.4 | -0.51 | – | – |
| 58 | `M130` 多方炮 (dua lilin hijau mengapit  | **45.9** | 49 | 30 | 42 | 22 | BELUM CUKUP | 10 | 16/5 | -0.75 | 36 | -0.35 | -0.04 | 4.7 | +0.29 | – | 0.24 |
| 59 | `M87` IBD Tapak Menaik | **45.6** | 38 | 35 | 44 | 23 | BELUM CUKUP | 10 | 13/9 | -2.09 | 38 | -3.27 | -0.42 | 4.8 | +0.12 | – | 0.27 |
| 60 | `M128` Inventory Retracement Bar (IRB | **45.5** | 53 | 37 | 55 | 17 | BELUM CUKUP | 34 | 251/195 | -0.83 | 38 | -1.95 | -0.18 | 7.2 | -0.10 | +0.48 | -0.35 |
| 61 | `M157` Consolidation Pivot Breakout ( | **45.4** | 37 | 40 | 33 | 15 | BELUM CUKUP | 8 | 10/4 | -1.56 | 35 | -1.43 | -0.42 | 2.0 | -0.60 | – | -0.95 |
| 62 | `M38` Darvas Kotak | **45.2** | 36 | 21 | 39 | 38 | BELUM CUKUP | 7 | 35/3 | -1.62 | 37 | -3.64 | -0.31 | 7.7 | +0.26 | – | 0.76 |
| 63 | `N51X36` BB squeeze + Supertrend → kelu | **45.1** | 48 | 38 | 35 | 30 | BELUM CUKUP | 17 | 34/8 | -0.67 | 25 | -3.23 | -0.38 | 4.8 | -0.97 | – | – |
| 64 | `N64X16` Episodic pivot → keluar bila s | **44.8** | 36 | 33 | 43 | 63 | BELUM CUKUP | 17 | 76/26 | -1.39 | 25 | -1.27 | -0.16 | 3.0 | -0.43 | – | – |
| 65 | `N42X17` Lonjakan volum 2x → keluar bil | **44.7** | 46 | 27 | 49 | 52 | BELUM CUKUP | 23 | 293/149 | -0.68 | 25 | -3.45 | -0.23 | 7.9 | -0.42 | – | – |
| 66 | `M64` O'Neil Tiga Minggu Ketat | **44.7** | 24 | 22 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.15 | 38 | -3.58 | -0.76 | 3.5 | -1.14 | – | -9.92 |
| 67 | `M28` VWAP Separator + Kiss Pivot | **44.6** | 53 | 38 | 50 | 14 | BELUM CUKUP | 32 | 182/168 | -0.51 | 38 | -5.67 | -0.56 | 6.3 | -0.62 | -0.22 | -4.11 |
| 68 | `N68X16` Bullish engulfing + EMA21 → ke | **44.6** | 42 | 35 | 48 | 30 | BELUM CUKUP | 23 | 223/116 | -1.31 | 25 | -0.22 | -0.02 | 6.4 | -0.48 | – | – |
| 69 | `M21` Marius 3 Persediaan (Pecahan+J | **44.6** | 37 | 40 | 42 | 15 | BELUM CUKUP | 12 | 17/10 | -1.45 | 30 | -3.57 | -0.79 | 2.2 | -0.03 | – | -0.03 |
| 70 | `N50X14` Mampat + pecah volum 1.5x → ke | **44.1** | 47 | 31 | 40 | 30 | BELUM CUKUP | 20 | 66/22 | -0.54 | 25 | -4.84 | -0.34 | 7.1 | -0.74 | – | – |
| 71 | `M15` Break & Retest + Henti ATR | **44.0** | 49 | 29 | 57 | 26 | BELUM CUKUP | 36 | 412/341 | -0.63 | 38 | -7.90 | -0.51 | 8.4 | +0.09 | +1.51 | 0.17 |
| 72 | `M149` 3-Step Pullback | **43.9** | 44 | 38 | 56 | 15 | BELUM CUKUP | 33 | 290/126 | -1.54 | 38 | -0.04 | -0.00 | 6.4 | +0.04 | -0.17 | 0.03 |
| 73 | `M120` Reversal New Highs | **43.9** | 42 | 33 | 45 | 15 | BELUM CUKUP | 15 | 24/15 | -1.67 | 38 | -3.70 | -0.56 | 4.0 | -0.21 | – | -0.87 |
| 74 | `M115` Bow Tie (Landry) | **43.9** | 35 | 32 | 48 | 14 | BELUM CUKUP | 12 | 37/31 | -2.45 | 38 | -5.20 | -0.55 | 6.2 | -0.06 | -0.26 | -0.20 |
| 75 | `M32` Momentum Burst | **43.8** | 49 | 26 | 54 | 24 | BELUM CUKUP | 24 | 85/56 | -0.88 | 38 | -6.17 | -0.43 | 9.1 | +0.14 | +0.74 | 0.22 |
| 76 | `M153` Range Leader | **43.6** | 50 | 34 | 51 | 17 | BELUM CUKUP | 37 | 2030/1827 | -0.59 | 38 | -4.75 | -0.36 | 8.7 | -0.60 | +0.63 | -3.20 |
| 77 | `M121` High 2 bull flag (Brooks) | **43.6** | 30 | 29 | 30 | 15 | BELUM CUKUP | 8 | 12/3 | -1.55 | 34 | -2.75 | -0.36 | 4.8 | -0.90 | – | -7.72 |
| 78 | `M89` Chande 65sma-3cc | **43.5** | 40 | 43 | 54 | 14 | BELUM CUKUP | 33 | 250/162 | -2.15 | 38 | +2.14 | +0.19 | 6.3 | -0.26 | -0.38 | -0.67 |
| 79 | `M68` Kell Base n' Break | **43.5** | 37 | 46 | 50 | 12 | BELUM CUKUP | 23 | 72/27 | -2.02 | 38 | +0.92 | +0.11 | 3.0 | -0.04 | -0.91 | -0.20 |
| 80 | `M04` BB Squeeze Breakout | **43.3** | 37 | 33 | 57 | 26 | BELUM CUKUP | 28 | 169/98 | -1.93 | 38 | +0.99 | +0.09 | 5.3 | +0.22 | -0.19 | 0.30 |
| 81 | `M127` Slingshot Bullish | **43.2** | 39 | 36 | 50 | 19 | BELUM CUKUP | 24 | 122/101 | -1.69 | 38 | -5.94 | -0.61 | 5.7 | -0.52 | +0.98 | -0.54 |
| 82 | `M99` Three Line Break | **43.0** | 44 | 37 | 53 | 14 | BELUM CUKUP | 35 | 282/164 | -1.57 | 38 | -0.20 | -0.02 | 5.8 | -0.39 | -0.26 | -1.19 |
| 83 | `M34` Carter TTM Squeeze | **42.9** | 47 | 32 | 54 | 15 | BELUM CUKUP | 31 | 137/75 | -1.27 | 38 | -1.89 | -0.15 | 6.9 | -0.10 | -0.11 | -0.22 |
| 84 | `N124X36` Episodic pivot gap 8-10% → kel | **42.9** | 38 | 27 | 42 | 30 | BELUM CUKUP | 17 | 66/32 | -1.19 | 25 | -5.45 | -0.46 | 5.9 | -0.57 | – | – |
| 85 | `N42X15` Lonjakan volum 2x → ekori Chan | **42.8** | 43 | 26 | 33 | 70 | BELUM CUKUP | 23 | 244/0 | -0.95 | 25 | -3.79 | -0.28 | 6.6 | -0.45 | – | – |
| 86 | `M36` Turtle 55/20 | **42.6** | 41 | 35 | 55 | 16 | BELUM CUKUP | 34 | 395/244 | -1.84 | 38 | -0.31 | -0.02 | 7.7 | -0.15 | +0.21 | -0.27 |
| 87 | `M67` Rayner Teo: Ujian Ketiga pada  | **42.6** | 48 | 35 | 48 | 8 | BELUM CUKUP | 24 | 45/28 | -1.13 | 38 | -3.29 | -0.27 | 7.5 | -0.27 | -1.84 | -0.90 |
| 88 | `M105` Supertrend tulen | **42.3** | 38 | 37 | 55 | 15 | BELUM CUKUP | 33 | 481/255 | -2.17 | 38 | +0.08 | +0.01 | 6.2 | -0.11 | +0.00 | -0.26 |
| 89 | `N37X14` Gap and go → keluar bila rsi14 | **42.1** | 30 | 28 | 46 | 41 | BELUM CUKUP | 20 | 121/59 | -1.88 | 25 | -2.47 | -0.19 | 5.7 | -0.44 | – | – |
| 90 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **42.0** | 32 | 38 | 38 | 15 | BELUM CUKUP | 17 | 31/18 | -1.84 | 37 | -2.09 | -0.39 | 2.4 | -0.87 | – | -5.43 |
| 91 | `N36X14` Pocket pivot → keluar bila rsi | **41.8** | 28 | 29 | 45 | 70 | BELUM CUKUP | 24 | 339/143 | -2.20 | 25 | -2.55 | -0.25 | 4.8 | -0.93 | – | – |
| 92 | `N33X14` Donchian20 + penapis MA200 → k | **41.8** | 30 | 30 | 46 | 30 | BELUM CUKUP | 20 | 181/78 | -2.84 | 25 | -2.83 | -0.46 | 3.5 | -0.56 | – | – |
| 93 | `M49` Ichimoku (Tutup Atas Awan + Te | **41.7** | 40 | 37 | 50 | 14 | BELUM CUKUP | 37 | 450/302 | -1.85 | 38 | -2.59 | -0.23 | 4.9 | -0.75 | -0.36 | -0.93 |
| 94 | `N40X16` OBV tinggi baharu + MA50 → kel | **41.7** | 35 | 26 | 51 | 30 | BELUM CUKUP | 24 | 176/87 | -1.13 | 25 | -6.14 | -0.38 | 8.3 | -0.13 | – | – |
| 95 | `M111` Sistem Volatiliti Wilder | **41.6** | 36 | 38 | 55 | 13 | BELUM CUKUP | 35 | 387/190 | -1.99 | 38 | -0.51 | -0.05 | 5.4 | -0.12 | -0.62 | -0.26 |
| 96 | `M135` 3rd Watch | **41.6** | 22 | 20 | 35 | 15 | BELUM CUKUP | 9 | 15/7 | -7.42 | 38 | -4.59 | -0.54 | 4.8 | -0.79 | – | -3.90 |
| 97 | `M144` Screw Bar | **41.6** | 16 | 28 | 34 | 15 | BELUM CUKUP | 9 | 31/27 | -5.31 | 36 | -7.63 | -0.84 | 4.5 | -1.25 | – | -1.38 |
| 98 | `N37X16` Gap and go → keluar bila super | **41.5** | 32 | 28 | 46 | 30 | BELUM CUKUP | 21 | 122/63 | -1.75 | 25 | -2.15 | -0.30 | 3.8 | -0.53 | – | – |
| 99 | `M150` Trend Bar Failure (Brooks) | **41.4** | 37 | 32 | 51 | 19 | BELUM CUKUP | 31 | 148/117 | -1.38 | 38 | -7.18 | -0.74 | 5.3 | -0.56 | +1.07 | -1.71 |
| 100 | `N36X16` Pocket pivot → keluar bila sup | **41.4** | 30 | 33 | 45 | 30 | BELUM CUKUP | 24 | 353/219 | -1.77 | 25 | -2.94 | -0.27 | 4.9 | -0.90 | – | – |
| 101 | `N42X36` Lonjakan volum 2x → keluar sel | **41.4** | 36 | 26 | 45 | 30 | BELUM CUKUP | 24 | 312/209 | -1.09 | 25 | -6.28 | -0.59 | 5.8 | -0.86 | – | – |
| 102 | `N48X36` Inside day pecah → keluar sele | **41.2** | 37 | 25 | 44 | 30 | BELUM CUKUP | 24 | 540/407 | -0.65 | 25 | -9.08 | -0.84 | 6.3 | -0.94 | – | – |
| 103 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **40.9** | 34 | 39 | 49 | 13 | BELUM CUKUP | 33 | 168/76 | -3.13 | 38 | +0.99 | +0.09 | 5.6 | -0.65 | -0.44 | -1.90 |
| 104 | `M55` Guppy GMMA | **40.7** | 42 | 29 | 52 | 14 | BELUM CUKUP | 34 | 371/226 | -1.32 | 38 | -5.97 | -0.52 | 6.6 | -0.49 | -0.18 | -1.01 |
| 105 | `M44` Tapak Rata IBD | **40.7** | 20 | 33 | 31 | 15 | BELUM CUKUP | 12 | 14/8 | -4.02 | 38 | -6.44 | -0.90 | 4.2 | -1.50 | – | -20.70 |
| 106 | `M126` Hidden Smash Day (beli, Larry  | **40.5** | 26 | 26 | 38 | 15 | BELUM CUKUP | 14 | 22/13 | -2.87 | 37 | -6.81 | -0.79 | 5.8 | -0.66 | – | -0.66 |
| 107 | `M107` Golden Cross SMA50/200 | **40.4** | 30 | 35 | 46 | 17 | BELUM CUKUP | 26 | 58/17 | -2.05 | 38 | -2.90 | -0.28 | 4.7 | -0.29 | +0.62 | -0.36 |
| 108 | `M136` Short/Intermediate-term Low (L | **40.3** | 32 | 37 | 51 | 16 | BELUM CUKUP | 37 | 1205/598 | -2.44 | 38 | -3.16 | -0.30 | 4.6 | -0.61 | +0.16 | -0.33 |
| 109 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **40.3** | 41 | 26 | 53 | 16 | BELUM CUKUP | 37 | 1443/1358 | -0.22 | 38 | -10.08 | -0.82 | 7.9 | -0.34 | +0.32 | -1.86 |
| 110 | `M152` Spike & Ledge | **40.2** | 32 | 36 | 45 | 16 | BELUM CUKUP | 29 | 87/16 | -2.32 | 38 | -1.50 | -0.12 | 5.6 | -0.49 | +0.30 | -1.10 |
| 111 | `N33X36` Donchian20 + penapis MA200 → k | **40.2** | 27 | 24 | 45 | 30 | BELUM CUKUP | 19 | 140/58 | -2.87 | 25 | -4.23 | -0.49 | 4.5 | -0.60 | – | – |
| 112 | `M88` O'Neil Shakeout +3 | **40.1** | 34 | 34 | 49 | 11 | BELUM CUKUP | 29 | 142/98 | -3.72 | 38 | -2.82 | -0.18 | 9.3 | -0.72 | -1.07 | -1.00 |
| 113 | `M05` MACD Divergence + Pengesahan | **40.1** | 31 | 34 | 39 | 12 | BELUM CUKUP | 21 | 48/22 | -4.07 | 38 | -3.30 | -0.40 | 3.6 | -1.19 | -1.47 | -1.65 |
| 114 | `M134` First Kiss After Daylight (Lan | **40.0** | 34 | 29 | 51 | 14 | BELUM CUKUP | 28 | 81/48 | -2.33 | 38 | -5.47 | -0.49 | 6.8 | -0.18 | -0.16 | -0.18 |
| 115 | `M57` Landry Trend Knockout (TKO) | **39.9** | 40 | 30 | 49 | 13 | BELUM CUKUP | 35 | 230/171 | -1.62 | 38 | -6.00 | -0.69 | 4.8 | -0.81 | -0.63 | -1.87 |
| 116 | `M125` 2-Bar Breakout | **39.8** | 36 | 34 | 49 | 13 | BELUM CUKUP | 37 | 1516/742 | -3.20 | 38 | -0.66 | -0.05 | 6.6 | -0.81 | -0.63 | -0.41 |
| 117 | `N50X17` Mampat + pecah volum 1.5x → ke | **39.8** | 33 | 21 | 39 | 30 | BELUM CUKUP | 20 | 65/17 | -1.16 | 25 | -7.31 | -0.46 | 8.7 | -0.83 | – | – |
| 118 | `N57X36` ADX bangkit daripada <20 → kel | **39.8** | 27 | 24 | 42 | 30 | BELUM CUKUP | 20 | 90/32 | -4.17 | 25 | -2.67 | -0.32 | 4.6 | -0.76 | – | – |
| 119 | `M116` 2/20 EMA Breakout (Landry) | **39.7** | 40 | 27 | 52 | 14 | BELUM CUKUP | 37 | 810/636 | -1.03 | 38 | -5.42 | -0.39 | 9.2 | -0.46 | -0.21 | -1.73 |
| 120 | `M11` NR7 Breakout + Volume | **39.5** | 40 | 25 | 51 | 15 | BELUM CUKUP | 33 | 168/127 | -0.61 | 38 | -10.34 | -0.60 | 10.8 | -0.55 | -0.06 | -0.47 |
| 121 | `M50` Elder Triple Screen | **39.3** | 38 | 26 | 52 | 15 | BELUM CUKUP | 37 | 778/597 | -1.32 | 38 | -9.94 | -0.72 | 8.1 | -0.47 | +0.09 | -0.67 |
| 122 | `M29` EMA3 + RSI75 + Stokastik | **39.3** | 37 | 26 | 44 | 9 | BELUM CUKUP | 24 | 75/51 | -1.41 | 38 | -8.78 | -0.64 | 9.2 | -0.96 | -1.57 | -3.52 |
| 123 | `M26` Garis Trend Undur 3 Sentuhan + | **39.2** | 36 | 25 | 49 | 16 | BELUM CUKUP | 30 | 116/84 | -0.98 | 38 | -8.66 | -0.85 | 5.8 | -0.64 | +0.31 | -0.76 |
| 124 | `M140` 猎豹出击 (Serangan Cheetah) | **38.9** | 31 | 24 | 42 | 14 | BELUM CUKUP | 21 | 54/34 | -2.30 | 38 | -7.04 | -0.71 | 6.2 | -0.93 | -0.33 | -0.86 |
| 125 | `N40X36` OBV tinggi baharu + MA50 → kel | **38.7** | 28 | 20 | 49 | 30 | BELUM CUKUP | 24 | 142/45 | -1.47 | 25 | -8.91 | -0.61 | 9.7 | -0.10 | – | – |
| 126 | `M06` Minervini VCP Breakout | **38.5** | 31 | 31 | 49 | 10 | BELUM CUKUP | 31 | 106/65 | -2.74 | 38 | -3.96 | -0.43 | 5.5 | -0.63 | -1.36 | -1.37 |
| 127 | `M95` Nisbah Kebaharuan High 52 Ming | **38.5** | 33 | 22 | 53 | 15 | BELUM CUKUP | 29 | 153/90 | -1.47 | 38 | -9.72 | -0.78 | 8.2 | -0.23 | +0.02 | -0.41 |
| 128 | `M66` IBD Undur Pertama ke Purata 50 | **38.3** | 38 | 24 | 51 | 13 | BELUM CUKUP | 36 | 407/269 | -1.48 | 38 | -6.85 | -0.52 | 8.9 | -0.60 | -0.58 | -1.17 |
| 129 | `M119` 180 Bullish (Cooper) | **38.3** | 32 | 24 | 51 | 18 | BELUM CUKUP | 31 | 242/139 | -1.43 | 38 | -11.41 | -0.82 | 7.2 | -0.54 | +0.74 | -1.24 |
| 130 | `M01` Bollinger Band + RSI | **38.2** | 45 | 15 | 48 | 17 | BELUM CUKUP | 28 | 143/62 | -0.35 | 38 | -8.00 | -0.48 | 8.2 | -0.63 | +0.51 | -2.03 |
| 131 | `M101` Bulkowski: Tiga lembah menaik | **38.1** | 33 | 12 | 53 | 33 | BELUM CUKUP | 23 | 55/29 | -1.36 | 38 | -10.97 | -0.71 | 10.5 | +0.35 | -0.87 | 0.72 |
| 132 | `M91` Stochastic Pop (Bernstein/Stec | **38.0** | 34 | 17 | 50 | 9 | BELUM CUKUP | 21 | 44/36 | -3.63 | 38 | -2.41 | -0.15 | 9.9 | -0.03 | -1.65 | -0.11 |
| 133 | `M155` Market Cycle Strategy | **37.8** | 31 | 28 | 50 | 14 | BELUM CUKUP | 37 | 1107/726 | -3.21 | 38 | -3.80 | -0.31 | 6.2 | -0.75 | -0.36 | -1.91 |
| 134 | `M82` Arthur Hill Rotasi Sasaran 10% | **37.5** | 40 | 17 | 54 | 18 | BELUM CUKUP | 37 | 662/356 | -1.32 | 38 | -2.77 | -0.14 | 12.0 | -0.31 | +0.67 | -1.06 |
| 135 | `N42X16` Lonjakan volum 2x → keluar bil | **37.5** | 27 | 17 | 45 | 30 | BELUM CUKUP | 24 | 319/219 | -1.32 | 25 | -9.39 | -0.88 | 6.9 | -0.92 | – | – |
| 136 | `N22X14` BB pecah atas + RSI → keluar b | **37.4** | 22 | 19 | 47 | 30 | BELUM CUKUP | 23 | 233/96 | -3.31 | 25 | -8.04 | -0.66 | 7.1 | -0.66 | – | – |
| 137 | `M141` First Thrust (Landry) | **37.0** | 13 | 6 | 35 | 15 | BELUM CUKUP | 11 | 40/21 | -5.73 | 38 | -13.25 | -0.71 | 10.6 | -1.30 | – | -3.86 |
| 138 | `M31` Band Walk (BB 20/2) | **36.9** | 36 | 15 | 56 | 18 | BELUM CUKUP | 32 | 435/262 | -1.48 | 38 | -5.74 | -0.35 | 10.1 | -0.02 | +0.82 | -0.03 |
| 139 | `M59` Anjakan Julat RSI | **36.6** | 24 | 17 | 45 | 3 | BELUM CUKUP | 17 | 40/25 | -5.19 | 38 | -6.14 | -0.59 | 6.4 | -0.39 | -3.13 | -1.08 |
| 140 | `M154` HOLP (High of Low Period) | **35.9** | 24 | 23 | 46 | 12 | BELUM CUKUP | 29 | 169/65 | -2.04 | 38 | -7.82 | -0.51 | 8.8 | -0.88 | -0.82 | -2.96 |
| 141 | `M79` Radge: 20% Flipper | **35.7** | 27 | 25 | 46 | 12 | BELUM CUKUP | 36 | 617/279 | -4.43 | 38 | -5.74 | -0.36 | 8.5 | -1.19 | -0.78 | -2.20 |
| 142 | `M122` Moving Momentum (ChartSchool) | **35.4** | 26 | 25 | 44 | 12 | BELUM CUKUP | 36 | 243/104 | -2.03 | 38 | -8.01 | -0.48 | 8.5 | -1.39 | -0.75 | -3.96 |
| 143 | `M81` Bensdorp Long Trend High Momen | **34.7** | 6 | 7 | 45 | 16 | BELUM CUKUP | 13 | 431/238 | -5.11 | 38 | -22.11 | -0.83 | 18.4 | -0.89 | +0.38 | -2.30 |
| 144 | `M161` EMA 10/21 + Supertrend (10,3) | **34.1** | 27 | 14 | 54 | 17 | BELUM CUKUP | 37 | 649/442 | -1.16 | 38 | -16.38 | -0.74 | 13.9 | -0.28 | +0.62 | -0.54 |
| 145 | `N39X36` NR7 kemudian pecah → keluar se | **33.6** | 12 | 3 | 36 | 30 | BELUM CUKUP | 15 | 62/15 | -2.77 | 24 | -12.75 | -0.84 | 10.5 | -1.05 | – | – |
| 146 | `M147` Improved Three-Bar Pullback | **32.5** | 12 | 14 | 40 | 11 | BELUM CUKUP | 23 | 140/65 | -5.18 | 38 | -14.07 | -0.66 | 12.2 | -1.51 | -0.95 | -1.23 |
| 147 | `M90` Pring KST | **30.5** | 13 | 17 | 47 | 11 | BELUM CUKUP | 34 | 146/80 | -2.56 | 38 | -15.72 | -0.79 | 14.5 | -0.90 | -1.17 | -2.68 |
| 148 | `M160` Measured Move Up | **30.0**⌈ | 50 | 62 | 61 | 84 | GAGAL | 34 | 213/168 | -1.12 | 38 | +2.50 | +0.43 | 2.5 | +0.64 | -0.18 | 3.24 |
| 149 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 78 | 52 | 49 | 55 | GAGAL | 23 | 437/272 | +1.51 | 25 | -1.43 | -0.15 | 4.4 | -0.42 | – | – |
| 150 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 53 | 66 | 51 | 70 | GAGAL | 24 | 397/240 | -0.74 | 25 | +9.60 | +1.15 | 3.2 | -0.21 | – | – |
| 151 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **30.0**⌈ | 68 | 56 | 42 | 70 | GAGAL | 12 | 27/4 | +0.20 | 18 | +1.85 | +0.18 | 4.2 | +0.24 | – | – |
| 152 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 54 | 64 | 46 | 53 | GAGAL | 37 | 3009/2659 | -0.83 | 38 | +4.41 | +0.68 | 3.4 | -1.22 | -0.56 | -6.02 |
| 153 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 65 | 48 | 48 | 45 | GAGAL | 24 | 682/494 | +0.21 | 25 | -0.58 | -0.04 | 5.5 | -0.53 | – | – |
| 154 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 43 | 60 | 49 | 70 | GAGAL | 23 | 193/93 | -1.67 | 25 | +2.37 | +0.53 | 1.6 | -0.38 | – | – |
| 155 | `M08` SMA20 + SMA200 | **30.0**⌈ | 52 | 43 | 54 | 58 | GAGAL | 35 | 337/273 | -0.93 | 38 | -2.37 | -0.44 | 3.3 | -0.23 | +0.67 | -0.48 |
| 156 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 39 | 66 | 50 | 54 | GAGAL | 37 | 1315/923 | -2.03 | 38 | +11.36 | +1.71 | 2.1 | -0.75 | -0.37 | -1.74 |
| 157 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 47 | 49 | 44 | 70 | GAGAL | 24 | 1050/916 | -0.65 | 25 | -2.01 | -0.23 | 3.3 | -1.04 | – | – |
| 158 | `M102` Stockbee SLTB | **30.0**⌈ | 57 | 46 | 54 | 23 | GAGAL | 36 | 531/404 | -0.96 | 38 | -0.18 | -0.02 | 6.1 | -0.23 | -0.05 | -0.44 |
| 159 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 41 | 47 | 44 | 70 | GAGAL | 24 | 328/198 | -1.71 | 25 | +2.82 | +0.30 | 3.7 | -0.98 | – | – |
| 160 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 43 | 42 | 42 | 70 | GAGAL | 16 | 54/11 | -1.22 | 18 | +0.46 | +0.06 | 3.6 | -0.22 | – | – |
| 161 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 34 | 49 | 46 | 70 | GAGAL | 22 | 172/53 | -2.26 | 25 | +0.62 | +0.13 | 2.2 | -0.43 | – | – |
| 162 | `M18` EMA9/21 Pullback | **30.0**⌈ | 51 | 33 | 56 | 20 | GAGAL | 37 | 646/549 | -0.54 | 38 | -8.90 | -0.91 | 5.4 | -0.05 | +1.26 | -0.14 |
| 163 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 33 | 42 | 44 | 70 | GAGAL | 24 | 388/181 | -1.92 | 25 | -0.61 | -0.08 | 3.3 | -0.95 | – | – |
| 164 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 37 | 38 | 46 | 55 | GAGAL | 24 | 555/418 | -1.24 | 25 | -2.74 | -0.26 | 5.0 | -0.73 | – | – |
| 165 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 42 | 40 | 46 | 30 | GAGAL | 24 | 983/850 | -0.60 | 25 | -6.33 | -0.46 | 5.8 | -0.83 | – | – |
| 166 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 41 | 31 | 43 | 70 | GAGAL | 20 | 315/94 | -0.71 | 25 | -4.49 | -0.41 | 6.7 | -0.97 | – | – |
| 167 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 39 | 38 | 52 | 30 | GAGAL | 23 | 185/93 | -1.42 | 25 | -2.50 | -0.25 | 4.9 | -0.08 | – | – |
| 168 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 32 | 40 | 46 | 60 | GAGAL | 21 | 158/60 | -2.45 | 25 | -1.00 | -0.14 | 3.0 | -0.52 | – | – |
| 169 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 39 | 38 | 44 | 30 | GAGAL | 24 | 861/675 | -0.95 | 25 | -3.94 | -0.43 | 4.1 | -1.03 | – | – |
| 170 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 37 | 38 | 46 | 30 | GAGAL | 23 | 517/375 | -1.42 | 25 | -3.61 | -0.42 | 4.7 | -0.78 | – | – |
| 171 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 46 | 30 | 40 | 41 | GAGAL | 22 | 343/18 | -0.39 | 25 | -6.26 | -0.47 | 7.9 | -0.73 | – | – |
| 172 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 58 | 26 | 39 | 30 | GAGAL | 22 | 230/6 | +0.51 | 25 | -7.35 | -0.63 | 6.5 | -0.47 | – | – |
| 173 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 29 | 38 | 45 | 60 | GAGAL | 24 | 370/158 | -1.97 | 25 | -1.91 | -0.26 | 3.2 | -0.92 | – | – |
| 174 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 52 | 29 | 36 | 30 | GAGAL | 24 | 194/4 | -0.09 | 25 | -4.81 | -0.53 | 5.7 | -0.76 | – | – |
| 175 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 36 | 38 | 42 | 30 | GAGAL | 24 | 1075/860 | -1.25 | 25 | -4.84 | -0.51 | 4.7 | -1.25 | – | – |
| 176 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 30 | 35 | 47 | 51 | GAGAL | 21 | 143/45 | -2.02 | 25 | -1.41 | -0.13 | 5.3 | -0.29 | – | – |
| 177 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 31 | 36 | 48 | 38 | GAGAL | 24 | 246/101 | -2.05 | 25 | -1.45 | -0.24 | 2.9 | -0.57 | – | – |
| 178 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 48 | 29 | 37 | 30 | GAGAL | 22 | 261/4 | -0.31 | 25 | -5.63 | -0.49 | 7.0 | -0.54 | – | – |
| 179 | `N113X16` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 43 | 27 | 45 | 30 | GAGAL | 24 | 882/742 | -0.21 | 25 | -9.77 | -0.68 | 9.5 | -0.83 | – | – |
| 180 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 58 | 25 | 32 | 30 | GAGAL | 22 | 223/0 | +0.50 | 25 | -7.35 | -0.63 | 6.5 | -0.46 | – | – |
| 181 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 42 | 27 | 45 | 30 | GAGAL | 24 | 826/665 | -0.34 | 25 | -9.53 | -0.71 | 8.8 | -0.85 | – | – |
| 182 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 36 | 34 | 43 | 30 | GAGAL | 24 | 1323/1114 | -1.01 | 25 | -6.48 | -0.56 | 6.2 | -1.13 | – | – |
| 183 | `N66X36` 52w tinggi + pengesahan 1% → k | **30.0**⌈ | 35 | 27 | 39 | 70 | GAGAL | 15 | 54/8 | -1.36 | 24 | -2.24 | -0.27 | 3.8 | -0.41 | – | – |
| 184 | `M106` DMI Wilder | **30.0**⌈ | 35 | 38 | 50 | 14 | GAGAL | 33 | 207/163 | -1.87 | 38 | -3.54 | -0.47 | 3.4 | -0.71 | -0.19 | -1.57 |
| 185 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 36 | 29 | 47 | 30 | GAGAL | 24 | 311/186 | -1.09 | 25 | -5.67 | -0.59 | 5.1 | -0.69 | – | – |
| 186 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 34 | 33 | 43 | 30 | GAGAL | 24 | 1880/1595 | -0.92 | 25 | -8.24 | -0.60 | 7.1 | -1.17 | – | – |
| 187 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **30.0**⌈ | 53 | 25 | 31 | 30 | GAGAL | 16 | 151/0 | -0.28 | 25 | -4.02 | -0.52 | 4.7 | -0.42 | – | – |
| 188 | `N22X36` BB pecah atas + RSI → keluar s | **30.0**⌈ | 30 | 33 | 50 | 30 | GAGAL | 23 | 209/104 | -2.34 | 25 | -2.70 | -0.23 | 5.6 | -0.22 | – | – |
| 189 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 41 | 30 | 48 | 12 | GAGAL | 37 | 808/680 | -1.03 | 38 | -8.30 | -0.75 | 6.0 | -0.95 | -0.66 | -4.96 |
| 190 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 37 | 32 | 50 | 14 | GAGAL | 37 | 734/532 | -1.36 | 38 | -2.87 | -0.19 | 7.7 | -0.78 | -0.30 | -2.83 |
| 191 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 30 | 33 | 44 | 30 | GAGAL | 24 | 434/238 | -1.85 | 25 | -5.16 | -0.44 | 6.3 | -0.95 | – | – |
| 192 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 28 | 31 | 47 | 36 | GAGAL | 24 | 261/163 | -2.30 | 25 | -3.94 | -0.41 | 4.2 | -0.64 | – | – |
| 193 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 30 | 30 | 47 | 30 | GAGAL | 23 | 275/124 | -1.83 | 25 | -3.40 | -0.29 | 5.8 | -0.65 | – | – |
| 194 | `M14` Walking with the Whales | **30.0**⌈ | 41 | 23 | 51 | 15 | GAGAL | 37 | 1323/1039 | -0.93 | 38 | -11.76 | -0.72 | 10.3 | -0.56 | +0.09 | -0.82 |
| 195 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 28 | 31 | 46 | 30 | GAGAL | 22 | 187/93 | -2.85 | 25 | -3.10 | -0.32 | 4.2 | -0.64 | – | – |
| 196 | `M92` CCI-50 | **30.0**⌈ | 34 | 28 | 50 | 16 | GAGAL | 37 | 818/628 | -1.38 | 38 | -7.58 | -0.56 | 7.6 | -0.71 | +0.24 | -1.25 |
| 197 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 27 | 23 | 43 | 70 | GAGAL | 20 | 238/75 | -3.21 | 25 | -4.45 | -0.48 | 5.1 | -0.90 | – | – |
| 198 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 26 | 30 | 45 | 30 | GAGAL | 23 | 288/140 | -2.80 | 25 | -4.56 | -0.49 | 4.4 | -0.89 | – | – |
| 199 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 39 | 21 | 50 | 16 | GAGAL | 36 | 357/312 | -0.98 | 38 | -8.45 | -0.58 | 9.6 | -0.68 | +0.29 | -1.73 |
| 200 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 27 | 27 | 46 | 34 | GAGAL | 24 | 372/152 | -2.08 | 25 | -3.74 | -0.23 | 7.3 | -0.81 | – | – |
| 201 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 28 | 26 | 45 | 30 | GAGAL | 24 | 627/485 | -1.50 | 25 | -7.05 | -0.70 | 6.0 | -0.85 | – | – |
| 202 | `M02` MACD + SMA200 | **30.0**⌈ | 34 | 26 | 48 | 14 | GAGAL | 37 | 249/156 | -2.16 | 38 | -1.78 | -0.11 | 9.0 | -1.02 | -0.13 | -5.44 |
| 203 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 25 | 29 | 44 | 33 | GAGAL | 24 | 457/338 | -1.72 | 25 | -7.23 | -0.55 | 7.1 | -1.00 | – | – |
| 204 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 26 | 26 | 41 | 38 | GAGAL | 19 | 132/32 | -3.63 | 25 | -2.47 | -0.25 | 4.4 | -0.79 | – | – |
| 205 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 25 | 24 | 42 | 55 | GAGAL | 23 | 381/189 | -2.27 | 25 | -7.17 | -0.49 | 9.3 | -1.20 | – | – |
| 206 | `N33X16` Donchian20 + penapis MA200 → k | **30.0**⌈ | 27 | 24 | 45 | 30 | GAGAL | 19 | 153/62 | -3.61 | 25 | -3.48 | -0.49 | 3.7 | -0.64 | – | – |
| 207 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 27 | 23 | 47 | 30 | GAGAL | 24 | 229/78 | -2.30 | 25 | -4.69 | -0.59 | 4.9 | -0.55 | – | – |
| 208 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 23 | 33 | 38 | 30 | GAGAL | 24 | 87/35 | -2.40 | 25 | -5.30 | -0.64 | 4.4 | -1.26 | – | – |
| 209 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 25 | 24 | 42 | 31 | GAGAL | 24 | 220/35 | -2.58 | 25 | -4.32 | -0.35 | 5.9 | -0.85 | – | – |
| 210 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 25 | 23 | 44 | 30 | GAGAL | 23 | 179/66 | -2.39 | 25 | -4.75 | -0.37 | 6.3 | -0.82 | – | – |
| 211 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 24 | 25 | 40 | 30 | GAGAL | 19 | 74/18 | -2.16 | 25 | -3.21 | -0.51 | 3.3 | -0.68 | – | – |
| 212 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 24 | 22 | 45 | 30 | GAGAL | 22 | 189/65 | -3.18 | 25 | -5.83 | -0.63 | 4.9 | -0.62 | – | – |
| 213 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 26 | 24 | 25 | 69 | GAGAL | 10 | 58/0 | -2.56 | 25 | -2.50 | -0.22 | 5.9 | -1.00 | – | – |
| 214 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 35 | 19 | 29 | 30 | GAGAL | 22 | 309/0 | -0.78 | 25 | -9.58 | -0.61 | 10.3 | -0.80 | – | – |
| 215 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 22 | 22 | 47 | 30 | GAGAL | 22 | 161/58 | -2.43 | 25 | -7.71 | -0.71 | 7.3 | -0.36 | – | – |
| 216 | `M148` Natural Number Method | **30.0**⌈ | 23 | 30 | 45 | 10 | GAGAL | 36 | 299/262 | -2.61 | 38 | -8.95 | -0.59 | 7.0 | -1.31 | -1.46 | -4.52 |
| 217 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 23 | 21 | 42 | 30 | GAGAL | 24 | 590/416 | -1.69 | 25 | -8.53 | -0.72 | 7.5 | -1.20 | – | – |
| 218 | `N57X16` ADX bangkit daripada <20 → kel | **30.0**⌈ | 24 | 19 | 43 | 30 | GAGAL | 21 | 91/44 | -4.44 | 25 | -4.90 | -0.55 | 5.7 | -0.77 | – | – |
| 219 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 23 | 22 | 48 | 13 | GAGAL | 35 | 671/434 | -3.25 | 38 | -7.56 | -0.51 | 8.1 | -0.95 | -0.43 | -10.82 |
| 220 | `N22X16` BB pecah atas + RSI → keluar b | **30.0**⌈ | 22 | 17 | 49 | 30 | GAGAL | 22 | 214/109 | -3.42 | 25 | -6.67 | -0.63 | 6.8 | -0.41 | – | – |
| 221 | `M47` Holy Grail Raschke | **30.0**⌈ | 25 | 24 | 37 | 13 | GAGAL | 24 | 70/56 | -1.71 | 38 | -8.58 | -0.68 | 7.9 | -1.78 | -0.46 | -12.61 |
| 222 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 21 | 19 | 39 | 30 | GAGAL | 18 | 63/15 | -2.58 | 25 | -4.59 | -0.66 | 3.8 | -0.68 | – | – |
| 223 | `N06X36` Golden cross MA50/MA200 → kelu | **30.0**⌈ | 20 | 21 | 35 | 30 | GAGAL | 21 | 54/10 | -2.41 | 25 | -5.85 | -0.77 | 4.1 | -1.09 | – | – |
| 224 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 19 | 20 | 46 | 11 | GAGAL | 28 | 104/95 | -2.35 | 38 | -10.98 | -0.75 | 8.9 | -1.03 | -0.97 | -3.61 |
| 225 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 21 | 21 | 37 | 11 | GAGAL | 35 | 333/293 | -1.48 | 38 | -16.00 | -0.93 | 11.3 | -2.21 | -1.08 | -3.80 |
| 226 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 15 | 12 | 44 | 30 | GAGAL | 23 | 341/193 | -2.16 | 25 | -13.36 | -0.92 | 10.5 | -1.02 | – | – |
| 227 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 14 | 12 | 45 | 30 | GAGAL | 24 | 343/202 | -2.09 | 25 | -12.61 | -0.91 | 9.4 | -0.88 | – | – |
| 228 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 10 | 11 | 42 | 30 | GAGAL | 22 | 281/123 | -3.05 | 25 | -15.68 | -0.80 | 12.5 | -1.15 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.5** | 1 | 8 | 29 | 5 | BELUM CUKUP | 20 | 56/38 | -5.43 | 38 | -20.44 | -0.99 | 13.8 | -2.49 | -2.74 | -10.87 |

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

