# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-08):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 148 · GAGAL 81 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-09 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-08; 229 kaedah; 37 hari beli langsung (rejim ON 1, OFF 36). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-12-01 lawan pulangan lorong T4 sejak itu, 229 kaedah: Spearman ρ = -0.001 (p = 0.991). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **65.1** | 82 | 77 | 62 | 95 | BELUM CUKUP | 28 | 93/55 | +0.81 | 37 | +7.91 | +1.13 | 3.1 | +1.06 | +2.69 | 1.65 |
| 2 | `M74` Lulus Baharu Trend Template Mi | **58.8** | 65 | 68 | 58 | 64 | BELUM CUKUP | 37 | 135/92 | -0.47 | 37 | +5.40 | +0.73 | 3.1 | +0.20 | +0.16 | 0.27 |
| 3 | `N204X36` Undur RSI2, gap 2%, RSI silang | **58.5** | 96 | 95 | 53 | 70 | BELUM CUKUP | 8 | 19/4 | +3.29 | 12 | +6.61 | +2.62 | 1.1 | +1.69 | – | – |
| 4 | `M25` VWAP Wave (proksi harian) | **58.2** | 61 | 68 | 60 | 67 | BELUM CUKUP | 33 | 256/213 | -0.75 | 37 | +6.70 | +0.84 | 3.9 | +0.48 | +1.34 | 2.03 |
| 5 | `M151` Outside Bar Failure | **57.8** | 59 | 76 | 56 | 57 | BELUM CUKUP | 33 | 176/99 | -0.72 | 37 | +6.80 | +1.70 | 1.4 | +0.05 | -0.17 | 0.07 |
| 6 | `M48` Cooper 1-2-3-4 | **57.3** | 64 | 63 | 56 | 80 | BELUM CUKUP | 26 | 95/39 | -0.15 | 37 | +11.00 | +1.92 | 2.2 | +0.51 | -0.48 | 0.90 |
| 7 | `M23` Breitstein Kapitulasi + Kesina | **56.6** | 67 | 58 | 63 | 46 | BELUM CUKUP | 31 | 146/117 | -0.32 | 37 | +0.72 | +0.11 | 3.3 | +0.93 | +0.29 | 2.66 |
| 8 | `M70` Pecahan Hari Dalam | **56.0** | 63 | 62 | 55 | 51 | BELUM CUKUP | 37 | 637/553 | -0.61 | 37 | +1.71 | +0.30 | 2.5 | -0.18 | -1.03 | -0.34 |
| 9 | `M46` Jurang Naik Boleh Beli (Buyabl | **54.5** | 56 | 72 | 51 | 65 | BELUM CUKUP | 17 | 43/30 | -1.06 | 37 | +4.36 | +0.88 | 1.6 | +0.18 | +0.53 | 0.26 |
| 10 | `M10` EMA3 + CCI + MACD | **54.5** | 54 | 62 | 56 | 62 | BELUM CUKUP | 31 | 174/93 | -1.11 | 37 | +11.60 | +1.76 | 2.5 | +0.08 | +0.24 | 0.20 |
| 11 | `M133` Bull Hook (Crabel) | **54.2** | 56 | 59 | 60 | 59 | BELUM CUKUP | 21 | 64/59 | -0.66 | 37 | +1.96 | +0.33 | 3.1 | +0.92 | +3.07 | 5.58 |
| 12 | `M158` Doubly Adaptive Profit Targets | **53.8** | 63 | 50 | 60 | 45 | BELUM CUKUP | 34 | 443/254 | -0.43 | 37 | +3.47 | +0.32 | 4.5 | +0.47 | +1.45 | 0.82 |
| 13 | `M137` Livermore System | **52.8** | 49 | 55 | 57 | 64 | BELUM CUKUP | 34 | 213/112 | -1.18 | 37 | +3.21 | +0.54 | 2.3 | +0.14 | +0.79 | 0.21 |
| 14 | `M104` High Tight Flag / Power Play | **52.7** | 91 | 100 | 50 | 85 | BELUM CUKUP | 2 | 2/0 | +19.88 | 22 | +4.04 | +10.00 | 0.1 | +2.54 | – | 8.72 |
| 15 | `M35` Pocket Pivot Morales & Kacher | **52.3** | 66 | 48 | 57 | 30 | BELUM CUKUP | 35 | 442/371 | -0.35 | 37 | -0.39 | -0.04 | 5.7 | +0.11 | +0.57 | 0.44 |
| 16 | `M132` Ascending Scallop (Bulkowski) | **52.2** | 46 | 62 | 54 | 61 | BELUM CUKUP | 25 | 107/58 | -1.42 | 37 | +6.79 | +0.88 | 3.3 | +0.18 | -0.40 | 0.91 |
| 17 | `M51` O'Neil Cawan & Pemegang | **52.1** | 96 | 77 | 43 | 85 | BELUM CUKUP | 2 | 3/1 | +4.85 | 27 | +1.49 | +0.91 | 0.6 | +1.45 | – | 4.54 |
| 18 | `M117` Landry Pullback (high 2 bulan) | **52.0** | 73 | 39 | 58 | 39 | BELUM CUKUP | 27 | 177/52 | +0.31 | 37 | -1.44 | -0.12 | 6.3 | +0.65 | +1.86 | 0.56 |
| 19 | `M145` Yum-Yum Continuation | **51.8** | 44 | 63 | 55 | 57 | BELUM CUKUP | 29 | 327/120 | -1.45 | 37 | +4.19 | +1.08 | 1.6 | -0.03 | +0.62 | -0.02 |
| 20 | `M93` Bollinger Kaedah II: %b + MFI | **51.6** | 59 | 49 | 58 | 34 | BELUM CUKUP | 33 | 312/141 | -0.50 | 37 | +4.21 | +0.44 | 4.1 | +0.25 | +1.84 | 0.28 |
| 21 | `M118` Expansion Pivot (Cooper) | **51.5** | 48 | 49 | 55 | 77 | BELUM CUKUP | 28 | 122/61 | -1.24 | 37 | +2.22 | +0.26 | 4.2 | +0.23 | +1.41 | 0.63 |
| 22 | `M138` 直升机空中加油 (Helikopter isi minyak | **51.3** | 82 | 70 | 32 | 30 | BELUM CUKUP | 6 | 6/0 | +0.87 | 30 | +0.63 | +0.28 | 0.8 | +0.05 | – | 0.08 |
| 23 | `M131` Ross Hook (Joe Ross) | **51.2** | 57 | 51 | 58 | 30 | BELUM CUKUP | 33 | 305/177 | -0.77 | 37 | +1.77 | +0.20 | 4.3 | +0.23 | +0.57 | 0.42 |
| 24 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.1** | 86 | 90 | 44 | 85 | BELUM CUKUP | 1 | 1/0 | +14.11 | 6 | +1.43 | +2.53 | 0.3 | +2.00 | – | 5.29 |
| 25 | `M12` Parabolic SAR | **50.8** | 43 | 61 | 52 | 52 | BELUM CUKUP | 37 | 638/380 | -1.73 | 37 | +4.40 | +0.67 | 2.9 | -0.47 | -0.85 | -0.85 |
| 26 | `M54` IBD Power Trend | **50.5** | 47 | 53 | 53 | 54 | BELUM CUKUP | 31 | 256/153 | -1.54 | 37 | +5.03 | +0.48 | 5.3 | -0.25 | +0.05 | -0.42 |
| 27 | `N124X15` Episodic pivot gap 8-10% → eko | **50.3** | 82 | 36 | 34 | 70 | BELUM CUKUP | 16 | 63/0 | +1.44 | 24 | -0.54 | -0.04 | 5.6 | -0.09 | – | – |
| 28 | `M33` Supertrend + SMA10 | **50.0** | 36 | 60 | 56 | 67 | BELUM CUKUP | 31 | 250/136 | -2.21 | 37 | +8.02 | +1.10 | 2.8 | +0.09 | +0.50 | 0.35 |
| 29 | `M142` Pecahan volum dari dasar (底部放量 | **49.5** | 63 | 35 | 48 | 58 | BELUM CUKUP | 21 | 66/17 | +0.13 | 35 | -0.61 | -0.07 | 3.8 | +0.21 | +2.31 | 0.28 |
| 30 | `M84` Jarak purata bergerak MAD 21/2 | **49.5** | 55 | 31 | 43 | 62 | BELUM CUKUP | 2 | 111/50 | -0.56 | 26 | -0.96 | -0.11 | 6.4 | +0.11 | – | 0.23 |
| 31 | `N42X14` Lonjakan volum 2x → keluar bil | **49.4** | 56 | 37 | 49 | 70 | BELUM CUKUP | 23 | 274/123 | -0.62 | 24 | +2.03 | +0.16 | 5.8 | -0.38 | – | – |
| 32 | `M45` High 52 Minggu (George & Hwang | **49.4** | 41 | 44 | 36 | 85 | BELUM CUKUP | 2 | 6/1 | -1.55 | 26 | -0.82 | -0.38 | 0.9 | +0.64 | – | 1.34 |
| 33 | `M07` Qullamaggie Breakout | **49.4** | 36 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 37 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 34 | `N68X36` Bullish engulfing + EMA21 → ke | **49.3** | 43 | 50 | 48 | 70 | BELUM CUKUP | 23 | 222/84 | -1.52 | 24 | +3.73 | +0.42 | 4.1 | -0.40 | – | – |
| 35 | `N37X17` Gap and go → keluar bila adx14 | **49.3** | 47 | 46 | 46 | 70 | BELUM CUKUP | 20 | 125/66 | -1.20 | 24 | +4.00 | +0.47 | 3.4 | -0.47 | – | – |
| 36 | `M124` 'Last' Stochastic Technique (C | **48.9** | 38 | 56 | 53 | 53 | BELUM CUKUP | 36 | 586/386 | -2.04 | 37 | +4.95 | +0.56 | 3.7 | -0.33 | -0.42 | -0.72 |
| 37 | `M129` Wick Play | **48.8** | 46 | 53 | 46 | 39 | BELUM CUKUP | 14 | 34/16 | -1.50 | 37 | +3.76 | +0.66 | 2.5 | +0.01 | – | 0.03 |
| 38 | `M56` Gray & Vogel Momentum Lancar ( | **48.8** | 24 | 29 | 24 | 15 | BELUM CUKUP | 1 | 5/1 | -5.84 | 6 | -2.84 | -0.43 | 3.6 | -0.66 | – | -3.39 |
| 39 | `M37` Weinstein Peringkat 2 | **48.7** | 55 | 59 | 33 | 15 | BELUM CUKUP | 5 | 11/1 | -0.47 | 31 | -0.31 | -0.06 | 1.6 | -0.06 | – | -0.08 |
| 40 | `M27` Price Action 4 Tiang | **48.7** | 44 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/531 | -1.31 | 37 | -4.16 | -0.81 | 3.6 | -0.31 | – | -0.93 |
| 41 | `M77` Undercut & Rally pada Purata B | **48.5** | 61 | 45 | 51 | 19 | BELUM CUKUP | 28 | 75/57 | -0.54 | 37 | -2.33 | -0.29 | 3.7 | -0.29 | +1.09 | -0.28 |
| 42 | `M100` Bulkowski Segi Empat & Segi Ti | **48.4** | 56 | 47 | 52 | 20 | BELUM CUKUP | 22 | 74/47 | -0.56 | 37 | -0.43 | -0.05 | 3.8 | +0.02 | +0.88 | 0.07 |
| 43 | `N51X16` BB squeeze + Supertrend → kelu | **48.3** | 61 | 49 | 35 | 30 | BELUM CUKUP | 17 | 33/5 | -0.03 | 24 | -1.19 | -0.14 | 4.3 | -0.73 | – | – |
| 44 | `M39` Radge Pecahan Bollinger 100 ha | **48.2** | 34 | 60 | 53 | 54 | BELUM CUKUP | 31 | 272/82 | -2.33 | 37 | +7.40 | +1.13 | 2.3 | -0.18 | -0.40 | -0.30 |
| 45 | `N37X36` Gap and go → keluar selepas DU | **48.2** | 45 | 43 | 46 | 70 | BELUM CUKUP | 21 | 123/57 | -1.38 | 24 | +2.73 | +0.36 | 3.3 | -0.54 | – | – |
| 46 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.8** | 27 | 18 | 42 | 18 | BELUM CUKUP | 2 | 73/50 | -2.22 | 36 | -8.85 | -0.79 | 9.1 | +0.05 | – | 0.11 |
| 47 | `M30` BB Free Bar + Himpitan 50/2.5 | **47.7** | 49 | 38 | 57 | 37 | BELUM CUKUP | 27 | 240/137 | -1.13 | 37 | +2.66 | +0.24 | 5.8 | +0.27 | +0.35 | 0.44 |
| 48 | `M41` FW Penyatuan Mingguan | **47.7** | 53 | 31 | 46 | 39 | BELUM CUKUP | 8 | 80/16 | -0.34 | 36 | -3.45 | -0.29 | 6.2 | +0.41 | +2.06 | 0.54 |
| 49 | `N64X14` Episodic pivot → keluar bila r | **47.5** | 45 | 38 | 44 | 70 | BELUM CUKUP | 17 | 75/28 | -1.07 | 24 | -0.19 | -0.02 | 3.0 | -0.35 | – | – |
| 50 | `N64X17` Episodic pivot → keluar bila a | **47.4** | 46 | 37 | 44 | 70 | BELUM CUKUP | 17 | 76/32 | -0.95 | 24 | -0.29 | -0.04 | 3.3 | -0.41 | – | – |
| 51 | `N65X36` Gap 4% + volum + hampir 52w →  | **47.4** | 54 | 31 | 37 | 70 | BELUM CUKUP | 11 | 42/6 | -0.32 | 24 | -1.14 | -0.15 | 3.2 | -0.37 | – | – |
| 52 | `N64X36` Episodic pivot → keluar selepa | **47.1** | 49 | 34 | 43 | 60 | BELUM CUKUP | 17 | 75/22 | -0.65 | 24 | -1.00 | -0.11 | 3.6 | -0.32 | – | – |
| 53 | `N65X14` Gap 4% + volum + hampir 52w →  | **46.9** | 43 | 35 | 39 | 70 | BELUM CUKUP | 11 | 42/14 | -1.26 | 24 | +0.61 | +0.07 | 3.4 | -0.51 | – | – |
| 54 | `M96` Momo India: Ranking Sharpe 3/6 | **46.9** | 17 | 15 | 19 | 15 | BELUM CUKUP | 2 | 13/6 | -5.60 | 26 | -7.21 | -0.88 | 7.3 | -1.91 | – | -7.86 |
| 55 | `M80` Radge Saluran Purata Bergerak  | **46.6** | 53 | 33 | 58 | 31 | BELUM CUKUP | 33 | 394/142 | -0.71 | 37 | -2.51 | -0.23 | 6.0 | +0.30 | +1.54 | 0.35 |
| 56 | `M94` Pecutan Momentum (Chen, Yu & W | **46.5** | 10 | 7 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -4.80 | 26 | -14.31 | -0.66 | 12.4 | -0.46 | – | -1.29 |
| 57 | `M128` Inventory Retracement Bar (IRB | **46.1** | 55 | 39 | 55 | 17 | BELUM CUKUP | 34 | 251/195 | -0.83 | 37 | -1.21 | -0.11 | 7.2 | -0.10 | +0.48 | -0.35 |
| 58 | `M87` IBD Tapak Menaik | **45.9** | 40 | 36 | 44 | 23 | BELUM CUKUP | 10 | 13/9 | -2.09 | 37 | -2.66 | -0.34 | 4.8 | +0.12 | – | 0.27 |
| 59 | `M130` 多方炮 (dua lilin hijau mengapit  | **45.8** | 50 | 29 | 42 | 22 | BELUM CUKUP | 10 | 16/5 | -0.75 | 35 | -0.80 | -0.08 | 4.7 | +0.29 | – | 0.24 |
| 60 | `N51X36` BB squeeze + Supertrend → kelu | **45.5** | 50 | 39 | 35 | 30 | BELUM CUKUP | 17 | 34/8 | -0.67 | 24 | -2.56 | -0.30 | 4.8 | -0.97 | – | – |
| 61 | `M38` Darvas Kotak | **45.5** | 38 | 23 | 39 | 38 | BELUM CUKUP | 7 | 35/3 | -1.62 | 36 | -2.83 | -0.24 | 7.6 | +0.26 | – | 0.76 |
| 62 | `M157` Consolidation Pivot Breakout ( | **45.4** | 38 | 40 | 33 | 15 | BELUM CUKUP | 8 | 10/4 | -1.56 | 34 | -1.44 | -0.42 | 1.9 | -0.60 | – | -0.95 |
| 63 | `M21` Marius 3 Persediaan (Pecahan+J | **45.1** | 40 | 42 | 42 | 15 | BELUM CUKUP | 12 | 17/10 | -1.45 | 29 | -2.30 | -0.71 | 2.1 | -0.03 | – | -0.03 |
| 64 | `M153` Range Leader | **44.8** | 52 | 37 | 51 | 17 | BELUM CUKUP | 37 | 2030/1827 | -0.59 | 37 | -3.12 | -0.24 | 8.7 | -0.60 | +0.63 | -3.20 |
| 65 | `N64X16` Episodic pivot → keluar bila s | **44.8** | 37 | 32 | 43 | 62 | BELUM CUKUP | 17 | 76/26 | -1.39 | 24 | -1.45 | -0.18 | 3.0 | -0.43 | – | – |
| 66 | `M15` Break & Retest + Henti ATR | **44.7** | 51 | 30 | 57 | 26 | BELUM CUKUP | 36 | 412/341 | -0.63 | 37 | -7.04 | -0.46 | 8.3 | +0.09 | +1.51 | 0.17 |
| 67 | `M64` O'Neil Tiga Minggu Ketat | **44.7** | 25 | 22 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.15 | 37 | -3.51 | -0.75 | 3.5 | -1.14 | – | -9.92 |
| 68 | `M149` 3-Step Pullback | **44.5** | 44 | 41 | 56 | 15 | BELUM CUKUP | 33 | 290/126 | -1.54 | 37 | +1.88 | +0.16 | 6.4 | +0.04 | -0.17 | 0.03 |
| 69 | `N68X16` Bullish engulfing + EMA21 → ke | **44.5** | 42 | 35 | 48 | 30 | BELUM CUKUP | 23 | 223/116 | -1.31 | 24 | -0.53 | -0.04 | 6.4 | -0.48 | – | – |
| 70 | `M32` Momentum Burst | **44.4** | 51 | 27 | 54 | 24 | BELUM CUKUP | 24 | 85/56 | -0.88 | 37 | -5.33 | -0.37 | 9.0 | +0.14 | +0.74 | 0.22 |
| 71 | `M120` Reversal New Highs | **44.4** | 44 | 35 | 45 | 15 | BELUM CUKUP | 15 | 24/15 | -1.67 | 37 | -3.08 | -0.47 | 3.9 | -0.21 | – | -0.87 |
| 72 | `M115` Bow Tie (Landry) | **44.4** | 37 | 34 | 48 | 14 | BELUM CUKUP | 12 | 37/31 | -2.45 | 37 | -4.41 | -0.46 | 6.1 | -0.06 | -0.26 | -0.20 |
| 73 | `M89` Chande 65sma-3cc | **44.3** | 40 | 48 | 54 | 14 | BELUM CUKUP | 33 | 250/162 | -2.15 | 37 | +4.66 | +0.42 | 6.3 | -0.26 | -0.38 | -0.67 |
| 74 | `N50X14` Mampat + pecah volum 1.5x → ke | **44.0** | 47 | 30 | 40 | 30 | BELUM CUKUP | 20 | 66/22 | -0.54 | 24 | -5.20 | -0.37 | 7.2 | -0.74 | – | – |
| 75 | `M121` High 2 bull flag (Brooks) | **44.0** | 32 | 32 | 30 | 15 | BELUM CUKUP | 8 | 12/3 | -1.55 | 33 | -1.84 | -0.24 | 4.8 | -0.90 | – | -7.72 |
| 76 | `M99` Three Line Break | **43.9** | 44 | 42 | 53 | 14 | BELUM CUKUP | 35 | 282/164 | -1.57 | 37 | +2.68 | +0.21 | 5.8 | -0.39 | -0.26 | -1.19 |
| 77 | `M67` Rayner Teo: Ujian Ketiga pada  | **43.8** | 51 | 39 | 48 | 8 | BELUM CUKUP | 24 | 45/28 | -1.13 | 37 | -1.17 | -0.10 | 7.4 | -0.27 | -1.84 | -0.90 |
| 78 | `M68` Kell Base n' Break | **43.8** | 37 | 49 | 50 | 12 | BELUM CUKUP | 23 | 72/27 | -2.02 | 37 | +1.93 | +0.24 | 3.0 | -0.04 | -0.91 | -0.20 |
| 79 | `M127` Slingshot Bullish | **43.7** | 40 | 37 | 50 | 19 | BELUM CUKUP | 24 | 122/101 | -1.69 | 37 | -5.38 | -0.56 | 5.6 | -0.52 | +0.98 | -0.54 |
| 80 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **43.5** | 53 | 25 | 31 | 30 | BELUM CUKUP | 16 | 151/0 | -0.28 | 24 | -4.01 | -0.52 | 4.6 | -0.42 | – | – |
| 81 | `N66X36` 52w tinggi + pengesahan 1% → k | **43.5** | 35 | 25 | 39 | 70 | BELUM CUKUP | 15 | 54/8 | -1.36 | 23 | -3.10 | -0.37 | 3.9 | -0.41 | – | – |
| 82 | `M34` Carter TTM Squeeze | **43.4** | 49 | 33 | 54 | 15 | BELUM CUKUP | 31 | 137/75 | -1.27 | 37 | -1.23 | -0.10 | 6.8 | -0.10 | -0.11 | -0.22 |
| 83 | `M04` BB Squeeze Breakout | **43.2** | 37 | 33 | 57 | 25 | BELUM CUKUP | 28 | 169/98 | -1.93 | 37 | +0.76 | +0.07 | 5.3 | +0.22 | -0.19 | 0.30 |
| 84 | `M105` Supertrend tulen | **43.0** | 38 | 41 | 55 | 15 | BELUM CUKUP | 33 | 481/255 | -2.17 | 37 | +2.47 | +0.20 | 6.1 | -0.11 | +0.00 | -0.26 |
| 85 | `N124X36` Episodic pivot gap 8-10% → kel | **43.0** | 39 | 27 | 42 | 30 | BELUM CUKUP | 17 | 66/32 | -1.19 | 24 | -5.35 | -0.45 | 6.0 | -0.57 | – | – |
| 86 | `M36` Turtle 55/20 | **42.8** | 41 | 36 | 55 | 16 | BELUM CUKUP | 34 | 395/244 | -1.84 | 37 | +0.25 | +0.02 | 7.7 | -0.15 | +0.21 | -0.27 |
| 87 | `N36X14` Pocket pivot → keluar bila rsi | **42.7** | 31 | 31 | 45 | 69 | BELUM CUKUP | 24 | 339/143 | -2.20 | 24 | -1.42 | -0.14 | 4.9 | -0.93 | – | – |
| 88 | `M150` Trend Bar Failure (Brooks) | **42.6** | 40 | 35 | 51 | 19 | BELUM CUKUP | 31 | 148/117 | -1.38 | 37 | -5.67 | -0.58 | 5.2 | -0.56 | +1.07 | -1.71 |
| 89 | `M49` Ichimoku (Tutup Atas Awan + Te | **42.5** | 42 | 39 | 50 | 14 | BELUM CUKUP | 37 | 450/302 | -1.85 | 37 | -1.65 | -0.15 | 4.8 | -0.75 | -0.36 | -0.93 |
| 90 | `M111` Sistem Volatiliti Wilder | **42.4** | 37 | 42 | 55 | 13 | BELUM CUKUP | 35 | 387/190 | -1.99 | 37 | +1.30 | +0.12 | 5.3 | -0.12 | -0.62 | -0.26 |
| 91 | `N42X36` Lonjakan volum 2x → keluar sel | **42.4** | 39 | 29 | 45 | 30 | BELUM CUKUP | 24 | 312/209 | -1.09 | 24 | -4.83 | -0.45 | 5.8 | -0.86 | – | – |
| 92 | `N40X16` OBV tinggi baharu + MA50 → kel | **42.4** | 38 | 27 | 51 | 30 | BELUM CUKUP | 24 | 176/87 | -1.13 | 24 | -5.01 | -0.31 | 8.3 | -0.13 | – | – |
| 93 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **42.3** | 32 | 38 | 38 | 18 | BELUM CUKUP | 17 | 31/18 | -1.84 | 36 | -2.23 | -0.42 | 2.4 | -0.87 | – | -5.43 |
| 94 | `N37X16` Gap and go → keluar bila super | **42.1** | 34 | 30 | 46 | 30 | BELUM CUKUP | 21 | 122/63 | -1.75 | 24 | -1.52 | -0.21 | 3.8 | -0.53 | – | – |
| 95 | `N37X14` Gap and go → keluar bila rsi14 | **42.1** | 31 | 28 | 46 | 38 | BELUM CUKUP | 20 | 121/59 | -1.88 | 24 | -2.48 | -0.19 | 5.8 | -0.44 | – | – |
| 96 | `M135` 3rd Watch | **41.8** | 23 | 20 | 35 | 15 | BELUM CUKUP | 9 | 15/7 | -7.42 | 37 | -4.29 | -0.51 | 4.8 | -0.79 | – | -3.90 |
| 97 | `M136` Short/Intermediate-term Low (L | **41.6** | 35 | 40 | 51 | 16 | BELUM CUKUP | 37 | 1205/598 | -2.44 | 37 | -1.62 | -0.15 | 4.5 | -0.61 | +0.16 | -0.33 |
| 98 | `M55` Guppy GMMA | **41.6** | 44 | 31 | 52 | 14 | BELUM CUKUP | 34 | 371/226 | -1.32 | 37 | -4.83 | -0.42 | 6.5 | -0.49 | -0.18 | -1.01 |
| 99 | `N36X16` Pocket pivot → keluar bila sup | **41.6** | 31 | 33 | 45 | 30 | BELUM CUKUP | 24 | 353/219 | -1.77 | 24 | -2.84 | -0.26 | 4.9 | -0.90 | – | – |
| 100 | `N33X14` Donchian20 + penapis MA200 → k | **41.6** | 30 | 29 | 46 | 30 | BELUM CUKUP | 20 | 181/78 | -2.84 | 24 | -3.18 | -0.52 | 3.6 | -0.56 | – | – |
| 101 | `M144` Screw Bar | **41.3** | 15 | 26 | 34 | 15 | BELUM CUKUP | 9 | 31/27 | -5.31 | 35 | -8.68 | -0.96 | 4.3 | -1.25 | – | -1.38 |
| 102 | `M116` 2/20 EMA Breakout (Landry) | **41.2** | 44 | 30 | 52 | 14 | BELUM CUKUP | 37 | 810/636 | -1.03 | 37 | -3.24 | -0.24 | 9.0 | -0.46 | -0.21 | -1.73 |
| 103 | `N22X36` BB pecah atas + RSI → keluar s | **41.2** | 28 | 30 | 50 | 30 | BELUM CUKUP | 23 | 209/104 | -2.34 | 24 | -4.40 | -0.38 | 5.7 | -0.22 | – | – |
| 104 | `M44` Tapak Rata IBD | **41.1** | 22 | 34 | 31 | 15 | BELUM CUKUP | 12 | 14/8 | -4.02 | 37 | -5.46 | -0.88 | 4.1 | -1.50 | – | -20.70 |
| 105 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.0** | 34 | 39 | 49 | 13 | BELUM CUKUP | 33 | 168/76 | -3.13 | 37 | +1.21 | +0.11 | 5.5 | -0.65 | -0.44 | -1.90 |
| 106 | `M152` Spike & Ledge | **41.0** | 34 | 38 | 45 | 16 | BELUM CUKUP | 29 | 87/16 | -2.32 | 37 | -0.41 | -0.03 | 5.6 | -0.49 | +0.30 | -1.10 |
| 107 | `M107` Golden Cross SMA50/200 | **41.0** | 31 | 36 | 46 | 17 | BELUM CUKUP | 26 | 58/17 | -2.05 | 37 | -2.19 | -0.21 | 4.7 | -0.29 | +0.62 | -0.36 |
| 108 | `M05` MACD Divergence + Pengesahan | **40.8** | 31 | 33 | 39 | 20 | BELUM CUKUP | 21 | 48/22 | -4.07 | 37 | -3.72 | -0.46 | 3.4 | -1.19 | -1.47 | -1.65 |
| 109 | `M126` Hidden Smash Day (beli, Larry  | **40.8** | 27 | 27 | 38 | 15 | BELUM CUKUP | 14 | 22/13 | -2.87 | 36 | -6.23 | -0.75 | 5.7 | -0.66 | – | -0.66 |
| 110 | `M57` Landry Trend Knockout (TKO) | **40.6** | 41 | 31 | 49 | 13 | BELUM CUKUP | 35 | 230/171 | -1.62 | 37 | -5.30 | -0.61 | 4.8 | -0.81 | -0.63 | -1.87 |
| 111 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **40.4** | 42 | 26 | 53 | 16 | BELUM CUKUP | 37 | 1443/1358 | -0.22 | 37 | -10.13 | -0.83 | 7.8 | -0.34 | +0.32 | -1.86 |
| 112 | `M50` Elder Triple Screen | **40.3** | 41 | 28 | 52 | 15 | BELUM CUKUP | 37 | 778/597 | -1.32 | 37 | -8.78 | -0.63 | 8.0 | -0.47 | +0.09 | -0.67 |
| 113 | `M88` O'Neil Shakeout +3 | **40.3** | 35 | 34 | 49 | 11 | BELUM CUKUP | 29 | 142/98 | -3.72 | 37 | -2.75 | -0.18 | 9.2 | -0.72 | -1.07 | -1.00 |
| 114 | `M11` NR7 Breakout + Volume | **40.2** | 42 | 26 | 51 | 15 | BELUM CUKUP | 33 | 168/127 | -0.61 | 37 | -9.46 | -0.55 | 10.7 | -0.55 | -0.06 | -0.47 |
| 115 | `N48X36` Inside day pecah → keluar sele | **40.2** | 35 | 22 | 44 | 30 | BELUM CUKUP | 24 | 540/407 | -0.65 | 24 | -10.86 | -1.00 | 6.2 | -0.94 | – | – |
| 116 | `M29` EMA3 + RSI75 + Stokastik | **40.2** | 40 | 29 | 44 | 9 | BELUM CUKUP | 24 | 75/51 | -1.41 | 37 | -7.28 | -0.53 | 9.2 | -0.96 | -1.57 | -3.52 |
| 117 | `M125` 2-Bar Breakout | **40.1** | 37 | 34 | 49 | 13 | BELUM CUKUP | 37 | 1516/742 | -3.20 | 37 | -0.31 | -0.02 | 6.6 | -0.81 | -0.63 | -0.41 |
| 118 | `M26` Garis Trend Undur 3 Sentuhan + | **40.1** | 38 | 27 | 49 | 16 | BELUM CUKUP | 30 | 116/84 | -0.98 | 37 | -7.72 | -0.76 | 5.7 | -0.64 | +0.31 | -0.76 |
| 119 | `N33X36` Donchian20 + penapis MA200 → k | **39.9** | 27 | 23 | 45 | 30 | BELUM CUKUP | 19 | 140/58 | -2.87 | 24 | -4.76 | -0.55 | 4.5 | -0.60 | – | – |
| 120 | `M134` First Kiss After Daylight (Lan | **39.7** | 34 | 28 | 51 | 14 | BELUM CUKUP | 28 | 81/48 | -2.33 | 37 | -6.18 | -0.56 | 6.6 | -0.18 | -0.16 | -0.18 |
| 121 | `M95` Nisbah Kebaharuan High 52 Ming | **39.6** | 35 | 25 | 53 | 15 | BELUM CUKUP | 29 | 153/90 | -1.47 | 37 | -8.37 | -0.67 | 8.0 | -0.23 | +0.02 | -0.41 |
| 122 | `M101` Bulkowski: Tiga lembah menaik | **39.4** | 36 | 15 | 53 | 33 | BELUM CUKUP | 23 | 55/29 | -1.36 | 37 | -9.09 | -0.61 | 10.4 | +0.35 | -0.87 | 0.72 |
| 123 | `N57X36` ADX bangkit daripada <20 → kel | **39.4** | 27 | 22 | 42 | 30 | BELUM CUKUP | 20 | 90/32 | -4.17 | 24 | -3.47 | -0.42 | 4.5 | -0.76 | – | – |
| 124 | `M155` Market Cycle Strategy | **39.3** | 34 | 32 | 50 | 14 | BELUM CUKUP | 37 | 1107/726 | -3.21 | 37 | -1.74 | -0.14 | 6.2 | -0.75 | -0.36 | -1.91 |
| 125 | `M119` 180 Bullish (Cooper) | **39.2** | 34 | 25 | 51 | 18 | BELUM CUKUP | 31 | 242/139 | -1.43 | 37 | -9.95 | -0.78 | 7.0 | -0.54 | +0.74 | -1.24 |
| 126 | `M82` Arthur Hill Rotasi Sasaran 10% | **39.1** | 44 | 20 | 54 | 18 | BELUM CUKUP | 37 | 662/356 | -1.32 | 37 | -0.08 | -0.00 | 12.0 | -0.31 | +0.67 | -1.06 |
| 127 | `M06` Minervini VCP Breakout | **39.1** | 32 | 33 | 49 | 10 | BELUM CUKUP | 31 | 106/65 | -2.74 | 37 | -3.34 | -0.36 | 5.4 | -0.63 | -1.36 | -1.37 |
| 128 | `N50X17` Mampat + pecah volum 1.5x → ke | **39.0** | 31 | 18 | 39 | 30 | BELUM CUKUP | 20 | 65/17 | -1.16 | 24 | -9.13 | -0.57 | 8.8 | -0.83 | – | – |
| 129 | `N40X36` OBV tinggi baharu + MA50 → kel | **38.8** | 29 | 20 | 49 | 30 | BELUM CUKUP | 24 | 142/45 | -1.47 | 24 | -9.09 | -0.62 | 9.7 | -0.10 | – | – |
| 130 | `N42X16` Lonjakan volum 2x → keluar bil | **38.7** | 30 | 20 | 45 | 30 | BELUM CUKUP | 24 | 319/219 | -1.32 | 24 | -8.05 | -0.75 | 6.7 | -0.92 | – | – |
| 131 | `M140` 猎豹出击 (Serangan Cheetah) | **38.6** | 30 | 22 | 42 | 14 | BELUM CUKUP | 21 | 54/34 | -2.30 | 37 | -7.85 | -0.79 | 6.1 | -0.93 | -0.33 | -0.86 |
| 132 | `M66` IBD Undur Pertama ke Purata 50 | **38.5** | 38 | 24 | 51 | 13 | BELUM CUKUP | 36 | 407/269 | -1.48 | 37 | -6.85 | -0.52 | 8.8 | -0.60 | -0.58 | -1.17 |
| 133 | `M91` Stochastic Pop (Bernstein/Stec | **37.8** | 33 | 17 | 50 | 9 | BELUM CUKUP | 21 | 44/36 | -3.63 | 37 | -3.22 | -0.20 | 9.7 | -0.03 | -1.65 | -0.11 |
| 134 | `M31` Band Walk (BB 20/2) | **37.7** | 38 | 16 | 56 | 18 | BELUM CUKUP | 32 | 435/262 | -1.48 | 37 | -4.73 | -0.29 | 10.0 | -0.02 | +0.82 | -0.03 |
| 135 | `M59` Anjakan Julat RSI | **37.5** | 27 | 20 | 45 | 3 | BELUM CUKUP | 17 | 40/25 | -5.19 | 37 | -4.59 | -0.44 | 6.3 | -0.39 | -3.13 | -1.08 |
| 136 | `N57X16` ADX bangkit daripada <20 → kel | **37.4** | 23 | 18 | 43 | 30 | BELUM CUKUP | 21 | 91/44 | -4.44 | 24 | -5.64 | -0.63 | 5.6 | -0.77 | – | – |
| 137 | `N22X14` BB pecah atas + RSI → keluar b | **37.3** | 22 | 18 | 47 | 30 | BELUM CUKUP | 23 | 233/96 | -3.31 | 24 | -8.46 | -0.70 | 7.1 | -0.66 | – | – |
| 138 | `M01` Bollinger Band + RSI | **37.1** | 43 | 13 | 48 | 17 | BELUM CUKUP | 28 | 143/62 | -0.35 | 37 | -9.88 | -0.59 | 8.2 | -0.63 | +0.51 | -2.03 |
| 139 | `M79` Radge: 20% Flipper | **36.9** | 30 | 28 | 46 | 12 | BELUM CUKUP | 36 | 617/279 | -4.43 | 37 | -3.87 | -0.24 | 8.5 | -1.19 | -0.78 | -2.20 |
| 140 | `M154` HOLP (High of Low Period) | **36.9** | 27 | 25 | 46 | 12 | BELUM CUKUP | 29 | 169/65 | -2.04 | 37 | -6.31 | -0.41 | 8.8 | -0.88 | -0.82 | -2.96 |
| 141 | `M141` First Thrust (Landry) | **36.7** | 13 | 5 | 35 | 15 | BELUM CUKUP | 11 | 40/21 | -5.73 | 37 | -14.10 | -0.75 | 10.5 | -1.30 | – | -3.86 |
| 142 | `M122` Moving Momentum (ChartSchool) | **36.4** | 29 | 26 | 44 | 12 | BELUM CUKUP | 36 | 243/104 | -2.03 | 37 | -6.60 | -0.39 | 8.5 | -1.39 | -0.75 | -3.96 |
| 143 | `M81` Bensdorp Long Trend High Momen | **34.8** | 6 | 7 | 45 | 16 | BELUM CUKUP | 13 | 431/238 | -5.11 | 37 | -21.12 | -0.80 | 18.2 | -0.89 | +0.38 | -2.30 |
| 144 | `M161` EMA 10/21 + Supertrend (10,3) | **34.2** | 28 | 14 | 54 | 17 | BELUM CUKUP | 37 | 649/442 | -1.16 | 37 | -16.35 | -0.74 | 13.8 | -0.28 | +0.62 | -0.54 |
| 145 | `N39X36` NR7 kemudian pecah → keluar se | **33.9** | 14 | 4 | 36 | 30 | BELUM CUKUP | 15 | 62/15 | -2.77 | 23 | -12.54 | -0.83 | 10.4 | -1.05 | – | – |
| 146 | `M147` Improved Three-Bar Pullback | **32.5** | 13 | 14 | 40 | 11 | BELUM CUKUP | 23 | 140/65 | -5.18 | 37 | -14.32 | -0.67 | 12.0 | -1.51 | -0.95 | -1.23 |
| 147 | `M90` Pring KST | **31.6** | 16 | 18 | 47 | 11 | BELUM CUKUP | 34 | 146/80 | -2.56 | 37 | -14.40 | -0.72 | 14.3 | -0.90 | -1.17 | -2.68 |
| 148 | `N202X36` RSI2<10 dalam trend naik x X36 | **30.0**⌈ | 89 | 86 | 50 | 70 | GAGAL | 14 | 135/28 | +1.66 | 17 | +1.84 | +0.74 | 1.4 | +0.41 | – | – |
| 149 | `M160` Measured Move Up | **30.0**⌈ | 50 | 64 | 61 | 84 | GAGAL | 34 | 213/168 | -1.12 | 37 | +3.06 | +0.53 | 2.4 | +0.64 | -0.18 | 3.24 |
| 150 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 78 | 50 | 49 | 47 | GAGAL | 23 | 437/272 | +1.51 | 24 | -2.14 | -0.23 | 4.5 | -0.42 | – | – |
| 151 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 53 | 66 | 51 | 70 | GAGAL | 24 | 397/240 | -0.74 | 24 | +9.39 | +1.12 | 3.3 | -0.21 | – | – |
| 152 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **30.0**⌈ | 67 | 54 | 42 | 70 | GAGAL | 12 | 27/4 | +0.20 | 17 | +0.82 | +0.08 | 4.3 | +0.24 | – | – |
| 153 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 54 | 70 | 46 | 53 | GAGAL | 37 | 3009/2659 | -0.83 | 37 | +6.09 | +0.99 | 3.2 | -1.22 | -0.56 | -6.02 |
| 154 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 43 | 64 | 49 | 70 | GAGAL | 23 | 193/93 | -1.67 | 24 | +3.27 | +0.73 | 1.6 | -0.38 | – | – |
| 155 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 65 | 47 | 48 | 42 | GAGAL | 24 | 682/494 | +0.21 | 24 | -1.11 | -0.09 | 5.6 | -0.53 | – | – |
| 156 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 49 | 51 | 44 | 70 | GAGAL | 24 | 1050/916 | -0.65 | 24 | -1.06 | -0.12 | 3.3 | -1.04 | – | – |
| 157 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 39 | 66 | 50 | 54 | GAGAL | 37 | 1315/923 | -2.03 | 37 | +12.63 | +1.90 | 2.2 | -0.75 | -0.37 | -1.74 |
| 158 | `M102` Stockbee SLTB | **30.0**⌈ | 58 | 46 | 54 | 22 | GAGAL | 36 | 531/404 | -0.96 | 37 | +0.44 | +0.04 | 6.1 | -0.23 | -0.05 | -0.44 |
| 159 | `M08` SMA20 + SMA200 | **30.0**⌈ | 51 | 39 | 54 | 58 | GAGAL | 35 | 337/273 | -0.93 | 37 | -3.38 | -0.63 | 3.3 | -0.23 | +0.67 | -0.48 |
| 160 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 41 | 50 | 44 | 70 | GAGAL | 24 | 328/198 | -1.71 | 24 | +4.08 | +0.44 | 3.8 | -0.98 | – | – |
| 161 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 35 | 49 | 46 | 70 | GAGAL | 22 | 172/53 | -2.26 | 24 | +0.68 | +0.14 | 2.2 | -0.43 | – | – |
| 162 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 35 | 44 | 44 | 70 | GAGAL | 24 | 388/181 | -1.92 | 24 | +0.21 | +0.03 | 3.3 | -0.95 | – | – |
| 163 | `M18` EMA9/21 Pullback | **30.0**⌈ | 52 | 33 | 56 | 20 | GAGAL | 37 | 646/549 | -0.54 | 37 | -9.02 | -0.92 | 5.2 | -0.05 | +1.26 | -0.14 |
| 164 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 41 | 35 | 42 | 70 | GAGAL | 16 | 54/11 | -1.22 | 17 | -1.92 | -0.26 | 3.6 | -0.22 | – | – |
| 165 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 53 | 37 | 50 | 14 | GAGAL | 32 | 182/168 | -0.51 | 37 | -5.72 | -0.57 | 6.3 | -0.62 | -0.22 | -4.11 |
| 166 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 37 | 38 | 46 | 50 | GAGAL | 24 | 555/418 | -1.24 | 24 | -2.77 | -0.27 | 5.1 | -0.73 | – | – |
| 167 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 42 | 38 | 46 | 30 | GAGAL | 24 | 983/850 | -0.60 | 24 | -7.02 | -0.51 | 5.8 | -0.83 | – | – |
| 168 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 41 | 30 | 43 | 70 | GAGAL | 20 | 315/94 | -0.71 | 24 | -4.86 | -0.44 | 6.7 | -0.97 | – | – |
| 169 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 39 | 37 | 52 | 30 | GAGAL | 23 | 185/93 | -1.42 | 24 | -2.87 | -0.29 | 4.9 | -0.08 | – | – |
| 170 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 32 | 38 | 46 | 58 | GAGAL | 21 | 158/60 | -2.45 | 24 | -1.34 | -0.18 | 3.1 | -0.52 | – | – |
| 171 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 39 | 39 | 46 | 30 | GAGAL | 23 | 517/375 | -1.42 | 24 | -3.11 | -0.36 | 4.7 | -0.78 | – | – |
| 172 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 40 | 38 | 44 | 30 | GAGAL | 24 | 861/675 | -0.95 | 24 | -3.96 | -0.43 | 4.1 | -1.03 | – | – |
| 173 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 31 | 40 | 45 | 60 | GAGAL | 24 | 370/158 | -1.97 | 24 | -1.19 | -0.16 | 3.2 | -0.92 | – | – |
| 174 | `N113X16` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 47 | 30 | 45 | 30 | GAGAL | 24 | 882/742 | -0.21 | 24 | -7.68 | -0.54 | 9.4 | -0.83 | – | – |
| 175 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 48 | 30 | 40 | 37 | GAGAL | 22 | 343/18 | -0.39 | 24 | -5.79 | -0.43 | 7.9 | -0.73 | – | – |
| 176 | `N42X17` Lonjakan volum 2x → keluar bil | **30.0**⌈ | 45 | 25 | 49 | 46 | GAGAL | 23 | 293/149 | -0.68 | 24 | -4.49 | -0.30 | 8.0 | -0.42 | – | – |
| 177 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 38 | 40 | 42 | 30 | GAGAL | 24 | 1075/860 | -1.25 | 24 | -3.90 | -0.41 | 4.7 | -1.25 | – | – |
| 178 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 45 | 30 | 45 | 30 | GAGAL | 24 | 826/665 | -0.34 | 24 | -7.98 | -0.59 | 8.8 | -0.85 | – | – |
| 179 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 32 | 38 | 48 | 38 | GAGAL | 24 | 246/101 | -2.05 | 24 | -0.99 | -0.17 | 2.9 | -0.57 | – | – |
| 180 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 58 | 25 | 39 | 30 | GAGAL | 22 | 230/6 | +0.51 | 24 | -7.87 | -0.67 | 6.4 | -0.47 | – | – |
| 181 | `N42X15` Lonjakan volum 2x → ekori Chan | **30.0**⌈ | 45 | 27 | 33 | 70 | GAGAL | 23 | 244/0 | -0.95 | 24 | -3.18 | -0.24 | 6.6 | -0.45 | – | – |
| 182 | `M106` DMI Wilder | **30.0**⌈ | 37 | 40 | 50 | 14 | GAGAL | 33 | 207/163 | -1.87 | 37 | -2.51 | -0.33 | 3.4 | -0.71 | -0.19 | -1.57 |
| 183 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 52 | 28 | 36 | 30 | GAGAL | 24 | 194/4 | -0.09 | 24 | -5.19 | -0.57 | 5.7 | -0.76 | – | – |
| 184 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 37 | 34 | 43 | 30 | GAGAL | 24 | 1323/1114 | -1.01 | 24 | -6.46 | -0.55 | 6.1 | -1.13 | – | – |
| 185 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 30 | 34 | 47 | 48 | GAGAL | 21 | 143/45 | -2.02 | 24 | -1.84 | -0.17 | 5.3 | -0.29 | – | – |
| 186 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 36 | 34 | 43 | 30 | GAGAL | 24 | 1880/1595 | -0.92 | 24 | -7.50 | -0.55 | 7.0 | -1.17 | – | – |
| 187 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 58 | 24 | 32 | 30 | GAGAL | 22 | 223/0 | +0.50 | 24 | -7.87 | -0.67 | 6.4 | -0.46 | – | – |
| 188 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 43 | 32 | 48 | 12 | GAGAL | 37 | 808/680 | -1.03 | 37 | -7.42 | -0.67 | 5.9 | -0.95 | -0.66 | -4.96 |
| 189 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 37 | 29 | 47 | 30 | GAGAL | 24 | 311/186 | -1.09 | 24 | -5.56 | -0.57 | 5.1 | -0.69 | – | – |
| 190 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 46 | 26 | 37 | 30 | GAGAL | 22 | 261/4 | -0.31 | 24 | -6.89 | -0.60 | 7.0 | -0.54 | – | – |
| 191 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 31 | 33 | 44 | 30 | GAGAL | 24 | 434/238 | -1.85 | 24 | -5.23 | -0.45 | 6.3 | -0.95 | – | – |
| 192 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 29 | 32 | 47 | 36 | GAGAL | 24 | 261/163 | -2.30 | 24 | -3.87 | -0.40 | 4.2 | -0.64 | – | – |
| 193 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 30 | 29 | 47 | 30 | GAGAL | 23 | 275/124 | -1.83 | 24 | -3.66 | -0.31 | 5.8 | -0.65 | – | – |
| 194 | `M02` MACD + SMA200 | **30.0**⌈ | 36 | 28 | 48 | 14 | GAGAL | 37 | 249/156 | -2.16 | 37 | +0.15 | +0.01 | 8.9 | -1.02 | -0.13 | -5.44 |
| 195 | `M92` CCI-50 | **30.0**⌈ | 34 | 28 | 50 | 16 | GAGAL | 37 | 818/628 | -1.38 | 37 | -7.87 | -0.58 | 7.4 | -0.71 | +0.24 | -1.25 |
| 196 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 28 | 24 | 43 | 70 | GAGAL | 20 | 238/75 | -3.21 | 24 | -4.09 | -0.44 | 5.1 | -0.90 | – | – |
| 197 | `M14` Walking with the Whales | **30.0**⌈ | 41 | 22 | 51 | 15 | GAGAL | 37 | 1323/1039 | -0.93 | 37 | -12.48 | -0.76 | 10.2 | -0.56 | +0.09 | -0.82 |
| 198 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 27 | 31 | 44 | 33 | GAGAL | 24 | 457/338 | -1.72 | 24 | -6.01 | -0.46 | 7.1 | -1.00 | – | – |
| 199 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 40 | 22 | 50 | 16 | GAGAL | 36 | 357/312 | -0.98 | 37 | -8.02 | -0.55 | 9.4 | -0.68 | +0.29 | -1.73 |
| 200 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 34 | 28 | 50 | 14 | GAGAL | 37 | 734/532 | -1.36 | 37 | -5.40 | -0.36 | 7.8 | -0.78 | -0.30 | -2.83 |
| 201 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 28 | 29 | 46 | 30 | GAGAL | 22 | 187/93 | -2.85 | 24 | -3.81 | -0.39 | 4.2 | -0.64 | – | – |
| 202 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 28 | 26 | 42 | 51 | GAGAL | 23 | 381/189 | -2.27 | 24 | -5.79 | -0.40 | 9.3 | -1.20 | – | – |
| 203 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 29 | 26 | 45 | 30 | GAGAL | 24 | 627/485 | -1.50 | 24 | -7.08 | -0.71 | 5.9 | -0.85 | – | – |
| 204 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 26 | 28 | 45 | 30 | GAGAL | 23 | 288/140 | -2.80 | 24 | -5.47 | -0.59 | 4.4 | -0.89 | – | – |
| 205 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 24 | 34 | 38 | 30 | GAGAL | 24 | 87/35 | -2.40 | 24 | -5.03 | -0.61 | 4.3 | -1.26 | – | – |
| 206 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 28 | 23 | 47 | 30 | GAGAL | 24 | 229/78 | -2.30 | 24 | -4.63 | -0.58 | 4.8 | -0.55 | – | – |
| 207 | `N33X16` Donchian20 + penapis MA200 → k | **30.0**⌈ | 28 | 24 | 45 | 30 | GAGAL | 19 | 153/62 | -3.61 | 24 | -3.50 | -0.49 | 3.7 | -0.64 | – | – |
| 208 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 26 | 28 | 40 | 30 | GAGAL | 19 | 74/18 | -2.16 | 24 | -2.26 | -0.36 | 3.2 | -0.68 | – | – |
| 209 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 26 | 25 | 46 | 30 | GAGAL | 24 | 372/152 | -2.08 | 24 | -4.86 | -0.30 | 7.4 | -0.81 | – | – |
| 210 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 27 | 25 | 41 | 32 | GAGAL | 19 | 132/32 | -3.63 | 24 | -2.78 | -0.28 | 4.5 | -0.79 | – | – |
| 211 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 26 | 23 | 44 | 30 | GAGAL | 23 | 179/66 | -2.39 | 24 | -4.40 | -0.35 | 6.4 | -0.82 | – | – |
| 212 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 24 | 23 | 47 | 30 | GAGAL | 22 | 161/58 | -2.43 | 24 | -7.22 | -0.67 | 7.2 | -0.36 | – | – |
| 213 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 37 | 19 | 29 | 30 | GAGAL | 22 | 309/0 | -0.78 | 24 | -9.11 | -0.58 | 10.3 | -0.80 | – | – |
| 214 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 24 | 21 | 45 | 30 | GAGAL | 22 | 189/65 | -3.18 | 24 | -6.36 | -0.69 | 4.9 | -0.62 | – | – |
| 215 | `M148` Natural Number Method | **30.0**⌈ | 24 | 30 | 45 | 10 | GAGAL | 36 | 299/262 | -2.61 | 37 | -8.88 | -0.59 | 6.6 | -1.31 | -1.46 | -4.52 |
| 216 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 24 | 23 | 48 | 13 | GAGAL | 35 | 671/434 | -3.25 | 37 | -7.01 | -0.47 | 8.0 | -0.95 | -0.43 | -10.82 |
| 217 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 23 | 20 | 42 | 30 | GAGAL | 24 | 590/416 | -1.69 | 24 | -9.15 | -0.77 | 7.4 | -1.20 | – | – |
| 218 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 25 | 22 | 25 | 63 | GAGAL | 10 | 58/0 | -2.56 | 24 | -3.53 | -0.31 | 6.0 | -1.00 | – | – |
| 219 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 22 | 21 | 39 | 30 | GAGAL | 18 | 63/15 | -2.58 | 24 | -3.98 | -0.57 | 3.8 | -0.68 | – | – |
| 220 | `N22X16` BB pecah atas + RSI → keluar b | **30.0**⌈ | 23 | 17 | 49 | 30 | GAGAL | 22 | 214/109 | -3.42 | 24 | -6.73 | -0.64 | 6.7 | -0.41 | – | – |
| 221 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 22 | 20 | 42 | 30 | GAGAL | 24 | 220/35 | -2.58 | 24 | -6.75 | -0.55 | 5.9 | -0.85 | – | – |
| 222 | `M47` Holy Grail Raschke | **30.0**⌈ | 26 | 24 | 37 | 13 | GAGAL | 24 | 70/56 | -1.71 | 37 | -8.68 | -0.69 | 7.9 | -1.78 | -0.46 | -12.61 |
| 223 | `N06X36` Golden cross MA50/MA200 → kelu | **30.0**⌈ | 21 | 21 | 35 | 30 | GAGAL | 21 | 54/10 | -2.41 | 24 | -5.95 | -0.79 | 4.0 | -1.09 | – | – |
| 224 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 21 | 22 | 46 | 11 | GAGAL | 28 | 104/95 | -2.35 | 37 | -10.10 | -0.69 | 8.9 | -1.03 | -0.97 | -3.61 |
| 225 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 23 | 22 | 37 | 11 | GAGAL | 35 | 333/293 | -1.48 | 37 | -15.45 | -0.90 | 11.1 | -2.21 | -1.08 | -3.80 |
| 226 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 18 | 14 | 45 | 30 | GAGAL | 24 | 343/202 | -2.09 | 24 | -10.90 | -0.79 | 9.3 | -0.88 | – | – |
| 227 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 17 | 13 | 44 | 30 | GAGAL | 23 | 341/193 | -2.16 | 24 | -12.54 | -0.86 | 10.4 | -1.02 | – | – |
| 228 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 14 | 13 | 42 | 30 | GAGAL | 22 | 281/123 | -3.05 | 24 | -13.77 | -0.70 | 12.4 | -1.15 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.5** | 1 | 8 | 29 | 5 | BELUM CUKUP | 20 | 56/38 | -5.43 | 37 | -20.64 | -1.00 | 13.6 | -2.49 | -2.74 | -10.87 |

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

