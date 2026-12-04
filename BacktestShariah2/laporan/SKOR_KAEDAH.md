# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-03):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 174 · GAGAL 55 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-04 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-03; 229 kaedah; 34 hari beli langsung (rejim ON 1, OFF 33). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-25 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = -0.332 (p = 0.000). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **65.5** | 84 | 78 | 62 | 95 | BELUM CUKUP | 26 | 91/52 | +1.03 | 34 | +7.90 | +1.13 | 3.2 | +1.15 | +2.69 | 1.92 |
| 2 | `M151` Outside Bar Failure | **59.0** | 62 | 77 | 57 | 64 | BELUM CUKUP | 30 | 165/93 | -0.43 | 34 | +5.74 | +1.43 | 1.4 | +0.19 | -0.27 | 0.32 |
| 3 | `N202X36` RSI2<10 dalam trend naik x X36 | **58.9** | 90 | 88 | 50 | 70 | BELUM CUKUP | 11 | 123/24 | +2.31 | 14 | +1.67 | +0.67 | 1.2 | +0.58 | – | – |
| 4 | `M70` Pecahan Hari Dalam | **58.8** | 65 | 76 | 56 | 51 | BELUM CUKUP | 34 | 594/509 | -0.47 | 34 | +5.62 | +0.97 | 2.3 | -0.02 | -1.17 | -0.03 |
| 5 | `M48` Cooper 1-2-3-4 | **58.2** | 69 | 63 | 56 | 84 | BELUM CUKUP | 24 | 89/33 | +0.28 | 34 | +10.29 | +1.79 | 2.3 | +0.62 | -0.40 | 1.17 |
| 6 | `M25` VWAP Wave (proksi harian) | **58.1** | 63 | 68 | 61 | 57 | BELUM CUKUP | 30 | 231/193 | -0.54 | 34 | +6.57 | +0.82 | 4.0 | +0.66 | +1.34 | 2.97 |
| 7 | `M160` Measured Move Up | **58.1** | 53 | 72 | 62 | 85 | BELUM CUKUP | 31 | 202/153 | -0.92 | 34 | +4.87 | +0.85 | 2.4 | +0.75 | +0.07 | 4.03 |
| 8 | `N204X36` Undur RSI2, gap 2%, RSI silang | **57.6** | 88 | 98 | 56 | 70 | BELUM CUKUP | 7 | 18/3 | +5.14 | 9 | +6.20 | +3.00 | 0.9 | +2.24 | – | – |
| 9 | `M74` Lulus Baharu Trend Template Mi | **57.4** | 63 | 66 | 57 | 57 | BELUM CUKUP | 34 | 128/90 | -0.59 | 34 | +5.04 | +0.69 | 3.2 | +0.15 | +0.11 | 0.23 |
| 10 | `M133` Bull Hook (Crabel) | **56.1** | 60 | 65 | 60 | 72 | BELUM CUKUP | 19 | 61/55 | -0.48 | 34 | +3.36 | +0.56 | 2.9 | +1.02 | +3.27 | 6.59 |
| 11 | `M118` Expansion Pivot (Cooper) | **55.9** | 61 | 55 | 57 | 90 | BELUM CUKUP | 25 | 113/55 | -0.35 | 34 | +3.55 | +0.43 | 3.8 | +0.54 | +1.41 | 1.50 |
| 12 | `M46` Jurang Naik Boleh Beli (Buyabl | **55.3** | 60 | 73 | 51 | 72 | BELUM CUKUP | 15 | 38/27 | -0.78 | 34 | +4.81 | +0.98 | 1.6 | +0.33 | +0.54 | 0.50 |
| 13 | `M23` Breitstein Kapitulasi + Kesina | **55.0** | 62 | 57 | 62 | 46 | BELUM CUKUP | 28 | 138/115 | -0.41 | 34 | +0.43 | +0.06 | 3.4 | +0.87 | +0.24 | 2.70 |
| 14 | `M10` EMA3 + CCI + MACD | **54.5** | 55 | 60 | 56 | 66 | BELUM CUKUP | 28 | 158/84 | -0.94 | 34 | +12.17 | +1.85 | 2.6 | +0.13 | +0.25 | 0.34 |
| 15 | `M35` Pocket Pivot Morales & Kacher | **54.0** | 64 | 51 | 58 | 46 | BELUM CUKUP | 32 | 417/351 | -0.25 | 34 | +0.79 | +0.09 | 5.8 | +0.22 | +0.70 | 0.95 |
| 16 | `N124X15` Episodic pivot gap 8-10% → eko | **53.9** | 89 | 60 | 36 | 52 | BELUM CUKUP | 14 | 58/0 | +4.77 | 21 | +3.58 | +0.26 | 5.9 | +0.14 | – | – |
| 17 | `M137` Livermore System | **53.3** | 47 | 63 | 57 | 64 | BELUM CUKUP | 32 | 203/107 | -1.33 | 34 | +5.53 | +0.94 | 2.2 | +0.12 | +0.77 | 0.19 |
| 18 | `M158` Doubly Adaptive Profit Targets | **53.1** | 62 | 46 | 60 | 50 | BELUM CUKUP | 31 | 424/240 | -0.21 | 34 | +1.20 | +0.11 | 4.6 | +0.55 | +1.43 | 1.03 |
| 19 | `N42X15` Lonjakan volum 2x → ekori Chan | **52.6** | 82 | 49 | 34 | 65 | BELUM CUKUP | 20 | 235/0 | +1.38 | 21 | +3.27 | +0.24 | 6.7 | -0.17 | – | – |
| 20 | `N75X14` RSI14 < 40 tanpa penapis → kel | **52.6** | 76 | 51 | 48 | 30 | BELUM CUKUP | 20 | 416/230 | +1.71 | 21 | -3.21 | -0.34 | 4.7 | -0.39 | – | – |
| 21 | `N68X36` Bullish engulfing + EMA21 → ke | **52.5** | 59 | 57 | 49 | 52 | BELUM CUKUP | 20 | 192/62 | -0.37 | 21 | +4.43 | +0.50 | 4.3 | -0.10 | – | – |
| 22 | `M104` High Tight Flag / Power Play | **52.4** | 84 | 94 | 49 | 85 | BELUM CUKUP | 2 | 2/0 | +17.33 | 19 | +3.51 | +10.00 | 0.1 | +2.43 | – | 9.44 |
| 23 | `N75X17` RSI14 < 40 tanpa penapis → kel | **52.3** | 68 | 54 | 49 | 33 | BELUM CUKUP | 21 | 647/432 | +0.64 | 21 | +0.50 | +0.04 | 5.7 | -0.37 | – | – |
| 24 | `M145` Yum-Yum Continuation | **52.2** | 47 | 60 | 55 | 58 | BELUM CUKUP | 28 | 319/117 | -1.20 | 34 | +3.32 | +0.86 | 1.6 | +0.04 | +0.64 | 0.03 |
| 25 | `M142` Pecahan volum dari dasar (底部放量 | **52.1** | 67 | 42 | 48 | 77 | BELUM CUKUP | 19 | 58/15 | +0.68 | 32 | +1.54 | +0.19 | 3.5 | +0.29 | +2.50 | 0.43 |
| 26 | `M51` O'Neil Cawan & Pemegang | **52.0** | 96 | 75 | 42 | 85 | BELUM CUKUP | 2 | 3/1 | +4.30 | 24 | +1.33 | +0.81 | 0.7 | +1.39 | – | 4.75 |
| 27 | `N42X14` Lonjakan volum 2x → keluar bil | **51.5** | 65 | 40 | 51 | 68 | BELUM CUKUP | 20 | 259/106 | +0.46 | 21 | +0.55 | +0.04 | 6.2 | -0.14 | – | – |
| 28 | `M12` Parabolic SAR | **51.5** | 47 | 59 | 53 | 52 | BELUM CUKUP | 34 | 597/347 | -1.37 | 34 | +4.10 | +0.62 | 3.1 | -0.31 | -0.89 | -0.60 |
| 29 | `M33` Supertrend + SMA10 | **51.4** | 39 | 59 | 57 | 86 | BELUM CUKUP | 28 | 236/132 | -1.83 | 34 | +7.00 | +0.96 | 2.8 | +0.22 | +0.50 | 0.96 |
| 30 | `M56` Gray & Vogel Momentum Lancar ( | **51.2** | 84 | 99 | 51 | 65 | BELUM CUKUP | 1 | 5/0 | +7.87 | 3 | +4.04 | +7.62 | 0.3 | +2.80 | – | 9.53 |
| 31 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.1** | 80 | 90 | 51 | 65 | BELUM CUKUP | 1 | 1/0 | +11.62 | 3 | +1.18 | +7.30 | 0.1 | +3.10 | – | 8.69 |
| 32 | `M93` Bollinger Kaedah II: %b + MFI | **51.1** | 64 | 41 | 59 | 37 | BELUM CUKUP | 30 | 285/134 | +0.02 | 34 | +0.76 | +0.08 | 4.3 | +0.40 | +1.88 | 0.49 |
| 33 | `M138` 直升机空中加油 (Helikopter isi minyak | **50.9** | 88 | 72 | 31 | 21 | BELUM CUKUP | 4 | 4/0 | +1.43 | 27 | +0.65 | +0.29 | 0.9 | +0.10 | – | 0.20 |
| 34 | `M131` Ross Hook (Joe Ross) | **50.8** | 56 | 50 | 57 | 32 | BELUM CUKUP | 30 | 294/172 | -0.76 | 34 | +1.31 | +0.15 | 4.3 | +0.24 | +0.57 | 0.48 |
| 35 | `M124` 'Last' Stochastic Technique (C | **50.7** | 45 | 55 | 55 | 53 | BELUM CUKUP | 33 | 530/357 | -1.47 | 34 | +4.82 | +0.55 | 3.8 | -0.08 | -0.50 | -0.18 |
| 36 | `M45` High 52 Minggu (George & Hwang | **50.5** | 65 | 56 | 38 | 85 | BELUM CUKUP | 2 | 6/1 | +0.41 | 23 | +0.35 | +0.19 | 0.8 | +0.91 | – | 1.98 |
| 37 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **50.0** | 80 | 49 | 33 | 30 | BELUM CUKUP | 13 | 146/0 | +2.54 | 21 | -3.67 | -0.47 | 4.5 | -0.13 | – | – |
| 38 | `N37X17` Gap and go → keluar bila adx14 | **49.7** | 52 | 44 | 47 | 70 | BELUM CUKUP | 18 | 114/51 | -0.48 | 21 | +2.21 | +0.26 | 3.6 | -0.30 | – | – |
| 39 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **49.7** | 51 | 53 | 40 | 58 | BELUM CUKUP | 9 | 19/3 | +0.03 | 14 | -0.99 | -0.10 | 4.7 | +0.22 | – | – |
| 40 | `N53X36` Supertrend + ADX>25 → keluar s | **49.6** | 61 | 41 | 55 | 30 | BELUM CUKUP | 20 | 164/75 | +0.12 | 21 | -1.21 | -0.12 | 4.9 | +0.45 | – | – |
| 41 | `M117` Landry Pullback (high 2 bulan) | **49.3** | 61 | 34 | 58 | 40 | BELUM CUKUP | 24 | 168/50 | +0.38 | 34 | -4.18 | -0.35 | 6.4 | +0.67 | +1.95 | 0.61 |
| 42 | `M07` Qullamaggie Breakout | **49.3** | 31 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 34 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 43 | `M30` BB Free Bar + Himpitan 50/2.5 | **48.9** | 54 | 40 | 58 | 36 | BELUM CUKUP | 25 | 235/131 | -0.83 | 34 | +3.74 | +0.33 | 5.9 | +0.38 | +0.35 | 0.65 |
| 44 | `N50X14` Mampat + pecah volum 1.5x → ke | **48.9** | 65 | 43 | 41 | 30 | BELUM CUKUP | 17 | 60/18 | +1.03 | 21 | -5.07 | -0.36 | 7.4 | -0.54 | – | – |
| 45 | `M84` Jarak purata bergerak MAD 21/2 | **48.8** | 44 | 28 | 42 | 26 | BELUM CUKUP | 2 | 111/45 | -0.60 | 23 | -2.99 | -0.34 | 6.8 | +0.10 | – | 0.22 |
| 46 | `N64X17` Episodic pivot → keluar bila a | **48.5** | 49 | 42 | 43 | 61 | BELUM CUKUP | 14 | 65/22 | -0.25 | 21 | +0.25 | +0.03 | 3.5 | -0.27 | – | – |
| 47 | `M27` Price Action 4 Tiang | **48.5** | 38 | 31 | 43 | 15 | BELUM CUKUP | 2 | 545/529 | -1.32 | 34 | -4.16 | -0.81 | 3.5 | -0.34 | – | -1.11 |
| 48 | `M54` IBD Power Trend | **48.4** | 44 | 50 | 53 | 39 | BELUM CUKUP | 28 | 245/149 | -1.60 | 34 | +3.51 | +0.34 | 5.5 | -0.26 | +0.05 | -0.47 |
| 49 | `N64X14` Episodic pivot → keluar bila r | **48.4** | 51 | 40 | 44 | 56 | BELUM CUKUP | 14 | 65/25 | -0.37 | 21 | +1.10 | +0.14 | 3.2 | -0.19 | – | – |
| 50 | `M41` FW Penyatuan Mingguan | **48.4** | 56 | 32 | 46 | 44 | BELUM CUKUP | 7 | 70/15 | +0.28 | 33 | -4.02 | -0.34 | 6.2 | +0.51 | +1.99 | 0.71 |
| 51 | `N50X17` Mampat + pecah volum 1.5x → ke | **48.3** | 64 | 42 | 39 | 30 | BELUM CUKUP | 17 | 59/11 | +0.83 | 21 | -3.73 | -0.24 | 8.6 | -0.60 | – | – |
| 52 | `M37` Weinstein Peringkat 2 | **48.1** | 43 | 57 | 31 | 15 | BELUM CUKUP | 4 | 8/1 | -0.69 | 28 | -0.41 | -0.08 | 1.6 | -0.18 | – | -0.26 |
| 53 | `M129` Wick Play | **47.9** | 42 | 52 | 46 | 34 | BELUM CUKUP | 14 | 34/16 | -1.65 | 34 | +3.44 | +0.60 | 2.5 | -0.03 | – | -0.09 |
| 54 | `M130` 多方炮 (dua lilin hijau mengapit  | **47.9** | 59 | 36 | 43 | 27 | BELUM CUKUP | 9 | 15/5 | +0.43 | 32 | +0.58 | +0.06 | 4.9 | +0.44 | – | 0.39 |
| 55 | `M102` Stockbee SLTB | **47.8** | 56 | 47 | 54 | 15 | BELUM CUKUP | 33 | 506/377 | -0.84 | 34 | +1.08 | +0.09 | 6.2 | -0.14 | +0.02 | -0.29 |
| 56 | `N42X17` Lonjakan volum 2x → keluar bil | **47.8** | 60 | 34 | 50 | 30 | BELUM CUKUP | 20 | 276/121 | +0.39 | 21 | -1.59 | -0.11 | 8.4 | -0.18 | – | – |
| 57 | `M100` Bulkowski Segi Empat & Segi Ti | **47.6** | 52 | 47 | 51 | 18 | BELUM CUKUP | 21 | 73/47 | -0.60 | 34 | -0.35 | -0.04 | 3.6 | -0.00 | +0.87 | -0.00 |
| 58 | `M77` Undercut & Rally pada Purata B | **47.5** | 56 | 44 | 50 | 19 | BELUM CUKUP | 25 | 68/54 | -0.50 | 34 | -2.78 | -0.34 | 3.6 | -0.26 | +1.18 | -0.27 |
| 59 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.5** | 20 | 18 | 41 | 15 | BELUM CUKUP | 2 | 73/49 | -2.66 | 33 | -8.85 | -0.79 | 8.9 | -0.13 | – | -0.34 |
| 60 | `M80` Radge Saluran Purata Bergerak  | **47.4** | 52 | 34 | 59 | 36 | BELUM CUKUP | 30 | 319/137 | -0.33 | 34 | -2.39 | -0.22 | 5.8 | +0.40 | +1.58 | 0.51 |
| 61 | `N36X36` Pocket pivot → keluar selepas  | **47.4** | 40 | 44 | 45 | 70 | BELUM CUKUP | 21 | 280/165 | -1.40 | 21 | +2.14 | +0.23 | 3.9 | -0.82 | – | – |
| 62 | `M128` Inventory Retracement Bar (IRB | **47.2** | 52 | 39 | 56 | 25 | BELUM CUKUP | 31 | 234/174 | -0.57 | 34 | -1.32 | -0.12 | 7.3 | +0.08 | +0.24 | 0.29 |
| 63 | `M39` Radge Pecahan Bollinger 100 ha | **47.1** | 34 | 52 | 53 | 54 | BELUM CUKUP | 29 | 263/77 | -2.13 | 34 | +4.00 | +0.61 | 2.4 | -0.13 | -0.41 | -0.22 |
| 64 | `M15` Break & Retest + Henti ATR | **46.9** | 51 | 32 | 59 | 45 | BELUM CUKUP | 33 | 372/310 | -0.19 | 34 | -7.74 | -0.50 | 8.0 | +0.38 | +1.52 | 0.80 |
| 65 | `M94` Pecutan Momentum (Chen, Yu & W | **46.9** | 15 | 11 | 25 | 15 | BELUM CUKUP | 2 | 45/0 | -3.32 | 23 | -9.44 | -0.43 | 12.3 | -0.35 | – | -1.14 |
| 66 | `N65X36` Gap 4% + volum + hampir 52w →  | **46.7** | 45 | 30 | 36 | 64 | BELUM CUKUP | 9 | 36/6 | -0.45 | 21 | -1.03 | -0.13 | 3.4 | -0.40 | – | – |
| 67 | `M96` Momo India: Ranking Sharpe 3/6 | **46.6** | 12 | 15 | 12 | 15 | BELUM CUKUP | 2 | 13/6 | -5.37 | 23 | -6.94 | -0.85 | 7.4 | -2.72 | – | -10.05 |
| 68 | `N64X36` Episodic pivot → keluar selepa | **46.3** | 44 | 34 | 43 | 50 | BELUM CUKUP | 14 | 65/21 | -0.42 | 21 | -0.66 | -0.08 | 3.8 | -0.27 | – | – |
| 69 | `M132` Ascending Scallop (Bulkowski) | **46.1** | 38 | 51 | 53 | 22 | BELUM CUKUP | 23 | 103/56 | -1.89 | 34 | +2.97 | +0.39 | 3.4 | +0.05 | -0.50 | 0.30 |
| 70 | `N119X13` 3 tutup turun berturut → kelua | **46.1** | 44 | 34 | 43 | 59 | BELUM CUKUP | 17 | 304/84 | -0.27 | 21 | -4.35 | -0.39 | 7.0 | -0.89 | – | – |
| 71 | `M111` Sistem Volatiliti Wilder | **46.0** | 45 | 44 | 56 | 19 | BELUM CUKUP | 32 | 337/180 | -1.42 | 34 | +3.09 | +0.29 | 5.2 | +0.09 | -0.61 | 0.22 |
| 72 | `M21` Marius 3 Persediaan (Pecahan+J | **46.0** | 36 | 45 | 41 | 18 | BELUM CUKUP | 9 | 12/7 | -1.38 | 26 | -1.56 | -0.58 | 1.9 | +0.08 | – | 0.09 |
| 73 | `N40X16` OBV tinggi baharu + MA50 → kel | **45.6** | 55 | 26 | 54 | 30 | BELUM CUKUP | 21 | 147/74 | +0.36 | 21 | -5.82 | -0.36 | 8.5 | +0.30 | – | – |
| 74 | `N68X16` Bullish engulfing + EMA21 → ke | **45.6** | 42 | 39 | 49 | 30 | BELUM CUKUP | 20 | 192/86 | -0.91 | 21 | +0.32 | +0.03 | 6.6 | -0.32 | – | – |
| 75 | `M87` IBD Tapak Menaik | **45.6** | 35 | 38 | 44 | 26 | BELUM CUKUP | 10 | 13/8 | -1.80 | 34 | -2.27 | -0.29 | 4.7 | +0.15 | – | 0.37 |
| 76 | `M157` Consolidation Pivot Breakout ( | **45.5** | 34 | 42 | 33 | 15 | BELUM CUKUP | 7 | 9/4 | -1.47 | 31 | -1.22 | -0.36 | 1.9 | -0.58 | – | -1.00 |
| 77 | `M38` Darvas Kotak | **45.4** | 29 | 22 | 39 | 44 | BELUM CUKUP | 6 | 31/3 | -1.28 | 33 | -4.16 | -0.36 | 7.5 | +0.31 | – | 0.97 |
| 78 | `M49` Ichimoku (Tutup Atas Awan + Te | **45.3** | 48 | 48 | 51 | 12 | BELUM CUKUP | 34 | 413/286 | -1.57 | 34 | +2.97 | +0.26 | 4.8 | -0.57 | -0.69 | -0.76 |
| 79 | `N51X16` BB squeeze + Supertrend → kelu | **45.3** | 44 | 41 | 33 | 30 | BELUM CUKUP | 14 | 28/5 | -0.55 | 21 | -2.34 | -0.28 | 4.5 | -0.87 | – | – |
| 80 | `N65X14` Gap 4% + volum + hampir 52w →  | **45.3** | 32 | 33 | 37 | 47 | BELUM CUKUP | 9 | 36/13 | -1.70 | 21 | +0.00 | +0.00 | 3.6 | -0.57 | – | – |
| 81 | `N64X16` Episodic pivot → keluar bila s | **45.2** | 38 | 32 | 43 | 48 | BELUM CUKUP | 14 | 65/25 | -0.75 | 21 | -1.47 | -0.19 | 3.2 | -0.29 | – | – |
| 82 | `M153` Range Leader | **45.0** | 50 | 37 | 54 | 18 | BELUM CUKUP | 34 | 1907/1680 | -0.26 | 34 | -4.31 | -0.33 | 8.5 | -0.22 | +0.66 | -1.26 |
| 83 | `M32` Momentum Burst | **45.0** | 49 | 29 | 54 | 27 | BELUM CUKUP | 22 | 83/52 | -0.71 | 34 | -4.14 | -0.29 | 8.8 | +0.18 | +0.74 | 0.32 |
| 84 | `M115` Bow Tie (Landry) | **45.0** | 33 | 36 | 49 | 28 | BELUM CUKUP | 12 | 37/31 | -2.20 | 34 | -3.83 | -0.40 | 5.9 | +0.12 | -0.27 | 0.47 |
| 85 | `N37X36` Gap and go → keluar selepas DU | **44.9** | 34 | 36 | 45 | 59 | BELUM CUKUP | 18 | 114/55 | -1.43 | 21 | +0.67 | +0.09 | 3.5 | -0.53 | – | – |
| 86 | `N37X14` Gap and go → keluar bila rsi14 | **44.5** | 42 | 31 | 47 | 30 | BELUM CUKUP | 17 | 112/52 | -0.94 | 21 | -0.58 | -0.04 | 6.0 | -0.22 | – | – |
| 87 | `N06X36` Golden cross MA50/MA200 → kelu | **44.4** | 40 | 42 | 36 | 30 | BELUM CUKUP | 18 | 46/7 | -0.52 | 21 | -3.63 | -0.48 | 3.9 | -0.84 | – | – |
| 88 | `N53X17` Supertrend + ADX>25 → keluar b | **44.3** | 32 | 38 | 47 | 39 | BELUM CUKUP | 18 | 127/37 | -1.45 | 21 | -1.08 | -0.10 | 5.5 | -0.10 | – | – |
| 89 | `M64` O'Neil Tiga Minggu Ketat | **44.3** | 19 | 23 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -5.10 | 34 | -3.49 | -0.74 | 3.4 | -1.16 | – | -10.98 |
| 90 | `M149` 3-Step Pullback | **44.2** | 42 | 38 | 57 | 18 | BELUM CUKUP | 31 | 286/121 | -1.18 | 34 | -0.12 | -0.01 | 6.5 | +0.15 | -0.20 | 0.11 |
| 91 | `M01` Bollinger Band + RSI | **44.1** | 66 | 24 | 50 | 17 | BELUM CUKUP | 26 | 141/56 | +1.33 | 34 | -7.64 | -0.46 | 8.0 | -0.38 | +0.43 | -1.32 |
| 92 | `M04` BB Squeeze Breakout | **44.0** | 37 | 36 | 57 | 26 | BELUM CUKUP | 26 | 162/92 | -1.85 | 34 | +2.53 | +0.24 | 5.4 | +0.26 | -0.19 | 0.38 |
| 93 | `N113X16` 80-20 bar (sisi beli) → keluar | **44.0** | 46 | 29 | 47 | 30 | BELUM CUKUP | 21 | 784/648 | +0.17 | 21 | -8.87 | -0.62 | 9.6 | -0.62 | – | – |
| 94 | `M05` MACD Divergence + Pengesahan | **43.8** | 31 | 42 | 40 | 46 | BELUM CUKUP | 20 | 47/20 | -3.45 | 34 | -0.54 | -0.08 | 2.9 | -0.99 | -1.47 | -1.45 |
| 95 | `N119X15` 3 tutup turun berturut → ekori | **43.8** | 37 | 25 | 26 | 40 | BELUM CUKUP | 9 | 57/0 | -1.06 | 21 | -1.69 | -0.15 | 6.3 | -0.83 | – | – |
| 96 | `N48X36` Inside day pecah → keluar sele | **43.6** | 40 | 30 | 46 | 34 | BELUM CUKUP | 21 | 481/366 | -0.27 | 21 | -6.69 | -0.77 | 5.9 | -0.74 | – | – |
| 97 | `M120` Reversal New Highs | **43.5** | 36 | 35 | 44 | 15 | BELUM CUKUP | 14 | 20/14 | -1.68 | 34 | -2.65 | -0.40 | 3.9 | -0.17 | – | -0.75 |
| 98 | `N36X16` Pocket pivot → keluar bila sup | **43.4** | 35 | 36 | 46 | 30 | BELUM CUKUP | 21 | 297/186 | -1.38 | 21 | -0.57 | -0.05 | 4.8 | -0.68 | – | – |
| 99 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **43.3** | 32 | 41 | 38 | 29 | BELUM CUKUP | 17 | 31/14 | -1.48 | 33 | -1.56 | -0.29 | 2.3 | -0.81 | – | -5.47 |
| 100 | `N66X36` 52w tinggi + pengesahan 1% → k | **43.3** | 30 | 27 | 38 | 58 | BELUM CUKUP | 13 | 47/8 | -1.48 | 20 | -1.95 | -0.23 | 4.1 | -0.41 | – | – |
| 101 | `M36` Turtle 55/20 | **43.2** | 41 | 37 | 55 | 16 | BELUM CUKUP | 31 | 376/234 | -1.54 | 34 | +0.52 | +0.04 | 7.8 | -0.01 | +0.20 | -0.01 |
| 102 | `M99` Three Line Break | **43.2** | 41 | 41 | 52 | 14 | BELUM CUKUP | 32 | 266/154 | -1.68 | 34 | +2.75 | +0.22 | 6.0 | -0.41 | -0.33 | -1.34 |
| 103 | `M119` 180 Bullish (Cooper) | **43.1** | 42 | 33 | 52 | 18 | BELUM CUKUP | 28 | 216/124 | -0.93 | 34 | -4.55 | -0.42 | 6.5 | -0.35 | +0.82 | -0.86 |
| 104 | `M68` Kell Base n' Break | **43.0** | 32 | 47 | 49 | 11 | BELUM CUKUP | 21 | 68/22 | -1.90 | 34 | +1.46 | +0.18 | 3.1 | +0.00 | -1.08 | 0.01 |
| 105 | `N42X36` Lonjakan volum 2x → keluar sel | **43.0** | 40 | 29 | 46 | 30 | BELUM CUKUP | 21 | 292/192 | -0.76 | 21 | -4.63 | -0.44 | 5.9 | -0.70 | – | – |
| 106 | `N36X14` Pocket pivot → keluar bila rsi | **42.9** | 32 | 31 | 46 | 46 | BELUM CUKUP | 21 | 293/122 | -1.50 | 21 | -1.42 | -0.14 | 5.2 | -0.72 | – | – |
| 107 | `M105` Supertrend tulen | **42.8** | 36 | 36 | 56 | 20 | BELUM CUKUP | 30 | 429/239 | -1.76 | 34 | +0.04 | +0.00 | 6.2 | +0.06 | +0.00 | 0.15 |
| 108 | `M121` High 2 bull flag (Brooks) | **42.8** | 22 | 30 | 29 | 15 | BELUM CUKUP | 8 | 12/3 | -1.93 | 30 | -2.31 | -0.30 | 4.9 | -0.95 | – | -8.82 |
| 109 | `M106` DMI Wilder | **42.7** | 38 | 41 | 52 | 13 | BELUM CUKUP | 30 | 183/128 | -1.36 | 34 | -2.27 | -0.30 | 3.4 | -0.41 | -0.65 | -0.94 |
| 110 | `M34` Carter TTM Squeeze | **42.6** | 44 | 31 | 54 | 15 | BELUM CUKUP | 28 | 124/71 | -1.07 | 34 | -2.27 | -0.18 | 6.7 | -0.01 | -0.11 | -0.03 |
| 111 | `M127` Slingshot Bullish | **42.6** | 34 | 38 | 50 | 19 | BELUM CUKUP | 23 | 118/98 | -1.77 | 34 | -5.38 | -0.56 | 5.4 | -0.55 | +0.98 | -0.62 |
| 112 | `M89` Chande 65sma-3cc | **42.4** | 37 | 41 | 53 | 12 | BELUM CUKUP | 30 | 242/158 | -2.22 | 34 | +0.76 | +0.07 | 6.4 | -0.27 | -0.69 | -0.74 |
| 113 | `N51X36` BB squeeze + Supertrend → kelu | **42.4** | 30 | 34 | 32 | 30 | BELUM CUKUP | 14 | 28/7 | -1.23 | 21 | -3.36 | -0.39 | 5.0 | -1.13 | – | – |
| 114 | `M150` Trend Bar Failure (Brooks) | **42.3** | 35 | 37 | 51 | 19 | BELUM CUKUP | 28 | 130/105 | -1.37 | 34 | -4.89 | -0.50 | 5.0 | -0.47 | +1.11 | -1.53 |
| 115 | `M92` CCI-50 | **42.2** | 41 | 34 | 53 | 16 | BELUM CUKUP | 34 | 766/579 | -0.88 | 34 | -4.39 | -0.33 | 7.0 | -0.37 | +0.28 | -0.69 |
| 116 | `N22X36` BB pecah atas + RSI → keluar s | **42.1** | 27 | 34 | 51 | 30 | BELUM CUKUP | 20 | 169/83 | -1.79 | 21 | -2.37 | -0.20 | 5.7 | -0.02 | – | – |
| 117 | `N40X36` OBV tinggi baharu + MA50 → kel | **41.9** | 47 | 18 | 51 | 30 | BELUM CUKUP | 21 | 121/39 | +0.15 | 21 | -10.05 | -0.69 | 9.4 | +0.26 | – | – |
| 118 | `M116` 2/20 EMA Breakout (Landry) | **41.8** | 42 | 33 | 53 | 14 | BELUM CUKUP | 34 | 737/611 | -0.84 | 34 | -2.25 | -0.17 | 8.8 | -0.29 | -0.18 | -1.17 |
| 119 | `M144` Screw Bar | **41.7** | 15 | 31 | 38 | 15 | BELUM CUKUP | 9 | 31/26 | -4.69 | 32 | -6.76 | -0.77 | 3.8 | -0.81 | – | -1.00 |
| 120 | `M135` 3rd Watch | **41.5** | 19 | 22 | 36 | 15 | BELUM CUKUP | 9 | 15/7 | -7.05 | 34 | -3.53 | -0.42 | 4.8 | -0.74 | – | -3.92 |
| 121 | `M67` Rayner Teo: Ujian Ketiga pada  | **41.4** | 38 | 37 | 47 | 7 | BELUM CUKUP | 22 | 41/28 | -1.56 | 34 | -2.41 | -0.20 | 7.5 | -0.37 | -2.03 | -1.32 |
| 122 | `M44` Tapak Rata IBD | **41.3** | 19 | 35 | 32 | 15 | BELUM CUKUP | 11 | 12/8 | -4.02 | 34 | -4.71 | -0.82 | 4.0 | -1.36 | – | -20.25 |
| 123 | `M136` Short/Intermediate-term Low (L | **41.2** | 32 | 40 | 52 | 17 | BELUM CUKUP | 34 | 1144/564 | -1.87 | 34 | -1.41 | -0.13 | 4.6 | -0.42 | +0.44 | -0.25 |
| 124 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **41.2** | 22 | 36 | 47 | 30 | BELUM CUKUP | 19 | 165/79 | -2.57 | 21 | -1.27 | -0.13 | 4.3 | -0.49 | – | – |
| 125 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.1** | 31 | 40 | 51 | 13 | BELUM CUKUP | 30 | 160/67 | -1.76 | 34 | +1.50 | +0.14 | 5.4 | -0.31 | -0.44 | -0.97 |
| 126 | `N37X16` Gap and go → keluar bila super | **41.0** | 28 | 26 | 46 | 30 | BELUM CUKUP | 18 | 112/61 | -1.54 | 21 | -2.75 | -0.39 | 3.9 | -0.44 | – | – |
| 127 | `N33X14` Donchian20 + penapis MA200 → k | **41.0** | 23 | 30 | 46 | 30 | BELUM CUKUP | 17 | 152/69 | -2.75 | 21 | -3.05 | -0.50 | 3.6 | -0.45 | – | – |
| 128 | `M107` Golden Cross SMA50/200 | **40.9** | 30 | 36 | 47 | 17 | BELUM CUKUP | 25 | 56/16 | -1.48 | 34 | -2.19 | -0.21 | 4.7 | -0.16 | +0.62 | -0.22 |
| 129 | `N42X16` Lonjakan volum 2x → keluar bil | **40.9** | 34 | 23 | 46 | 30 | BELUM CUKUP | 21 | 298/204 | -0.92 | 21 | -6.40 | -0.60 | 6.6 | -0.70 | – | – |
| 130 | `M91` Stochastic Pop (Bernstein/Stec | **40.6** | 30 | 21 | 52 | 32 | BELUM CUKUP | 20 | 43/36 | -3.14 | 34 | -0.78 | -0.05 | 9.1 | +0.23 | -1.66 | 0.79 |
| 131 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **40.5** | 39 | 28 | 54 | 16 | BELUM CUKUP | 34 | 1398/1306 | -0.18 | 34 | -9.24 | -0.74 | 7.8 | -0.25 | +0.14 | -1.45 |
| 132 | `M26` Garis Trend Undur 3 Sentuhan + | **40.4** | 34 | 30 | 49 | 15 | BELUM CUKUP | 27 | 108/76 | -0.81 | 34 | -6.76 | -0.66 | 5.4 | -0.54 | +0.12 | -0.68 |
| 133 | `N124X36` Episodic pivot gap 8-10% → kel | **40.4** | 20 | 25 | 40 | 30 | BELUM CUKUP | 14 | 59/30 | -1.84 | 21 | -5.68 | -0.48 | 6.1 | -0.74 | – | – |
| 134 | `M14` Walking with the Whales | **40.3** | 42 | 26 | 52 | 15 | BELUM CUKUP | 34 | 1254/966 | -0.76 | 34 | -9.70 | -0.59 | 9.9 | -0.42 | +0.09 | -0.66 |
| 135 | `M31` Band Walk (BB 20/2) | **40.3** | 40 | 20 | 56 | 25 | BELUM CUKUP | 29 | 421/223 | -1.10 | 34 | -2.99 | -0.18 | 9.8 | +0.14 | +0.83 | 0.23 |
| 136 | `M50` Elder Triple Screen | **40.2** | 38 | 28 | 53 | 16 | BELUM CUKUP | 34 | 738/549 | -1.13 | 34 | -8.75 | -0.63 | 8.0 | -0.31 | +0.15 | -0.48 |
| 137 | `M126` Hidden Smash Day (beli, Larry  | **40.2** | 18 | 30 | 39 | 15 | BELUM CUKUP | 13 | 21/12 | -2.52 | 33 | -5.31 | -0.66 | 5.4 | -0.50 | – | -0.53 |
| 138 | `M57` Landry Trend Knockout (TKO) | **40.0** | 36 | 34 | 48 | 12 | BELUM CUKUP | 33 | 215/164 | -1.75 | 34 | -4.22 | -0.48 | 4.8 | -0.88 | -0.89 | -2.15 |
| 139 | `M88` O'Neil Shakeout +3 | **39.6** | 26 | 34 | 50 | 16 | BELUM CUKUP | 27 | 133/80 | -2.83 | 34 | -3.28 | -0.21 | 8.8 | -0.45 | +0.25 | -0.68 |
| 140 | `N33X16` Donchian20 + penapis MA200 → k | **39.6** | 20 | 23 | 45 | 30 | BELUM CUKUP | 16 | 128/59 | -3.55 | 21 | -4.28 | -0.60 | 3.7 | -0.51 | – | – |
| 141 | `N57X36` ADX bangkit daripada <20 → kel | **39.5** | 20 | 26 | 42 | 30 | BELUM CUKUP | 17 | 85/30 | -3.80 | 21 | -2.14 | -0.26 | 4.5 | -0.64 | – | – |
| 142 | `N33X36` Donchian20 + penapis MA200 → k | **39.4** | 19 | 24 | 45 | 30 | BELUM CUKUP | 16 | 120/55 | -2.59 | 21 | -5.35 | -0.62 | 4.4 | -0.47 | – | – |
| 143 | `M11` NR7 Breakout + Volume | **39.3** | 36 | 26 | 51 | 14 | BELUM CUKUP | 30 | 158/119 | -0.59 | 34 | -9.46 | -0.55 | 10.5 | -0.52 | -0.34 | -0.47 |
| 144 | `M134` First Kiss After Daylight (Lan | **39.3** | 26 | 32 | 50 | 14 | BELUM CUKUP | 25 | 74/43 | -2.45 | 34 | -3.97 | -0.36 | 6.3 | -0.15 | -0.19 | -0.16 |
| 145 | `M29` EMA3 + RSI75 + Stokastik | **39.2** | 34 | 28 | 44 | 8 | BELUM CUKUP | 22 | 71/50 | -1.30 | 34 | -8.55 | -0.62 | 9.1 | -0.93 | -1.97 | -3.68 |
| 146 | `M152` Spike & Ledge | **38.9** | 24 | 37 | 45 | 15 | BELUM CUKUP | 27 | 76/16 | -2.44 | 34 | -0.71 | -0.06 | 5.6 | -0.47 | +0.08 | -1.15 |
| 147 | `M95` Nisbah Kebaharuan High 52 Ming | **38.8** | 29 | 25 | 53 | 15 | BELUM CUKUP | 26 | 142/85 | -1.46 | 34 | -8.58 | -0.69 | 7.7 | -0.20 | +0.02 | -0.38 |
| 148 | `M59` Anjakan Julat RSI | **38.8** | 26 | 25 | 46 | 3 | BELUM CUKUP | 15 | 37/24 | -4.88 | 34 | -2.56 | -0.25 | 6.1 | -0.20 | -3.12 | -0.62 |
| 149 | `M55` Guppy GMMA | **38.7** | 34 | 26 | 51 | 13 | BELUM CUKUP | 31 | 358/223 | -1.35 | 34 | -7.37 | -0.64 | 6.5 | -0.49 | -0.52 | -1.10 |
| 150 | `N35X36` Pecah 52 minggu tinggi → kelua | **38.6** | 17 | 25 | 39 | 30 | BELUM CUKUP | 17 | 69/16 | -2.34 | 21 | -2.62 | -0.41 | 3.1 | -0.71 | – | – |
| 151 | `M155` Market Cycle Strategy | **38.4** | 28 | 31 | 53 | 14 | BELUM CUKUP | 34 | 989/690 | -2.34 | 34 | -1.74 | -0.14 | 6.2 | -0.33 | -0.14 | -0.96 |
| 152 | `M140` 猎豹出击 (Serangan Cheetah) | **38.4** | 22 | 24 | 41 | 14 | BELUM CUKUP | 18 | 50/30 | -2.46 | 34 | -6.17 | -0.66 | 5.8 | -0.94 | -0.33 | -0.94 |
| 153 | `N57X16` ADX bangkit daripada <20 → kel | **37.7** | 18 | 20 | 43 | 30 | BELUM CUKUP | 18 | 85/44 | -4.34 | 21 | -4.31 | -0.48 | 5.4 | -0.67 | – | – |
| 154 | `N80X36` Tinggi sepanjang masa → keluar | **37.7** | 15 | 20 | 39 | 30 | BELUM CUKUP | 16 | 56/14 | -2.62 | 21 | -4.25 | -0.61 | 3.8 | -0.64 | – | – |
| 155 | `M125` 2-Bar Breakout | **37.6** | 27 | 30 | 52 | 12 | BELUM CUKUP | 34 | 1488/707 | -2.07 | 34 | -2.91 | -0.20 | 6.8 | -0.51 | -0.77 | -0.28 |
| 156 | `M66` IBD Undur Pertama ke Purata 50 | **37.4** | 31 | 24 | 51 | 13 | BELUM CUKUP | 33 | 388/253 | -1.45 | 34 | -7.24 | -0.55 | 8.6 | -0.57 | -0.55 | -1.21 |
| 157 | `N22X14` BB pecah atas + RSI → keluar b | **37.4** | 16 | 22 | 48 | 30 | BELUM CUKUP | 20 | 187/83 | -2.70 | 21 | -7.54 | -0.62 | 6.9 | -0.41 | – | – |
| 158 | `M06` Minervini VCP Breakout | **37.3** | 24 | 31 | 49 | 10 | BELUM CUKUP | 29 | 102/62 | -2.56 | 34 | -4.24 | -0.46 | 5.3 | -0.54 | -1.34 | -1.27 |
| 159 | `M82` Arthur Hill Rotasi Sasaran 10% | **37.2** | 34 | 19 | 53 | 18 | BELUM CUKUP | 34 | 636/333 | -1.47 | 34 | -1.36 | -0.07 | 12.2 | -0.35 | +0.67 | -1.28 |
| 160 | `M47` Holy Grail Raschke | **37.0** | 24 | 24 | 38 | 13 | BELUM CUKUP | 22 | 63/49 | -1.52 | 34 | -8.62 | -0.68 | 7.8 | -1.66 | -0.45 | -12.69 |
| 161 | `M101` Bulkowski: Tiga lembah menaik | **37.0** | 22 | 14 | 52 | 27 | BELUM CUKUP | 21 | 51/29 | -1.89 | 34 | -9.12 | -0.61 | 10.1 | +0.24 | -0.87 | 0.52 |
| 162 | `M141` First Thrust (Landry) | **36.4** | 6 | 5 | 36 | 15 | BELUM CUKUP | 10 | 31/19 | -6.18 | 34 | -14.43 | -0.77 | 10.0 | -1.16 | – | -3.74 |
| 163 | `N22X16` BB pecah atas + RSI → keluar b | **36.3** | 14 | 16 | 49 | 30 | BELUM CUKUP | 19 | 171/86 | -3.18 | 21 | -7.18 | -0.68 | 6.5 | -0.22 | – | – |
| 164 | `M02` MACD + SMA200 | **36.2** | 27 | 25 | 47 | 14 | BELUM CUKUP | 34 | 230/142 | -2.35 | 34 | -2.74 | -0.17 | 8.6 | -1.04 | -0.41 | -5.96 |
| 165 | `M154` HOLP (High of Low Period) | **36.1** | 21 | 25 | 45 | 12 | BELUM CUKUP | 26 | 152/59 | -2.12 | 34 | -6.17 | -0.40 | 8.9 | -0.89 | -0.91 | -3.20 |
| 166 | `M79` Radge: 20% Flipper | **35.9** | 22 | 27 | 49 | 13 | BELUM CUKUP | 33 | 569/260 | -3.10 | 34 | -3.80 | -0.24 | 8.6 | -0.80 | -0.57 | -1.64 |
| 167 | `M81` Bensdorp Long Trend High Momen | **34.6** | 5 | 8 | 45 | 16 | BELUM CUKUP | 13 | 431/233 | -4.93 | 34 | -20.19 | -0.76 | 17.9 | -0.85 | +0.37 | -2.36 |
| 168 | `M161` EMA 10/21 + Supertrend (10,3) | **34.5** | 26 | 15 | 54 | 17 | BELUM CUKUP | 34 | 623/425 | -0.98 | 34 | -15.43 | -0.70 | 13.4 | -0.18 | +0.65 | -0.37 |
| 169 | `N39X36` NR7 kemudian pecah → keluar se | **34.3** | 4 | 3 | 35 | 30 | BELUM CUKUP | 12 | 47/13 | -3.01 | 20 | -12.62 | -0.83 | 10.0 | -0.98 | – | – |
| 170 | `M122` Moving Momentum (ChartSchool) | **34.2** | 21 | 25 | 44 | 10 | BELUM CUKUP | 33 | 215/97 | -2.24 | 34 | -7.52 | -0.45 | 8.6 | -1.42 | -1.41 | -4.29 |
| 171 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **33.4** | 7 | 14 | 44 | 30 | BELUM CUKUP | 19 | 252/100 | -2.32 | 21 | -13.06 | -0.67 | 12.1 | -0.93 | – | – |
| 172 | `M147` Improved Three-Bar Pullback | **33.1** | 11 | 16 | 41 | 11 | BELUM CUKUP | 21 | 129/65 | -5.10 | 34 | -11.99 | -0.56 | 11.2 | -1.38 | -1.10 | -1.22 |
| 173 | `M90` Pring KST | **30.7** | 12 | 17 | 48 | 10 | BELUM CUKUP | 31 | 114/74 | -2.85 | 34 | -14.35 | -0.72 | 14.0 | -0.81 | -1.32 | -2.62 |
| 174 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 70 | 68 | 43 | 70 | GAGAL | 13 | 40/9 | +0.73 | 14 | +2.47 | +0.33 | 3.5 | +0.11 | – | – |
| 175 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 60 | 73 | 50 | 53 | GAGAL | 34 | 2854/2357 | -0.39 | 34 | +9.35 | +1.53 | 3.2 | -0.73 | -0.57 | -3.97 |
| 176 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 58 | 66 | 52 | 55 | GAGAL | 21 | 310/195 | -0.36 | 21 | +8.16 | +0.98 | 3.5 | -0.01 | – | – |
| 177 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 55 | 62 | 51 | 70 | GAGAL | 20 | 167/74 | -0.60 | 21 | +2.79 | +0.63 | 1.7 | -0.02 | – | – |
| 178 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 48 | 65 | 52 | 54 | GAGAL | 34 | 1208/846 | -1.30 | 34 | +7.58 | +1.14 | 2.3 | -0.41 | -0.35 | -1.06 |
| 179 | `M08` SMA20 + SMA200 | **30.0**⌈ | 51 | 46 | 55 | 58 | GAGAL | 32 | 324/239 | -0.76 | 34 | -1.45 | -0.27 | 3.4 | -0.08 | +0.72 | -0.17 |
| 180 | `M18` EMA9/21 Pullback | **30.0**⌈ | 56 | 46 | 57 | 32 | GAGAL | 34 | 585/487 | -0.34 | 34 | -3.88 | -0.40 | 5.0 | +0.14 | +1.29 | 0.41 |
| 181 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 45 | 52 | 45 | 70 | GAGAL | 21 | 920/778 | -0.52 | 21 | -0.91 | -0.10 | 3.5 | -0.81 | – | – |
| 182 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 50 | 45 | 49 | 30 | GAGAL | 21 | 855/712 | -0.16 | 21 | -3.02 | -0.22 | 5.8 | -0.37 | – | – |
| 183 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 41 | 46 | 46 | 48 | GAGAL | 21 | 369/166 | -1.22 | 21 | +1.24 | +0.16 | 3.5 | -0.74 | – | – |
| 184 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 69 | 34 | 35 | 30 | GAGAL | 21 | 173/2 | +1.38 | 21 | -5.80 | -0.64 | 5.7 | -0.56 | – | – |
| 185 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 41 | 42 | 46 | 43 | GAGAL | 21 | 352/145 | -1.04 | 21 | -0.43 | -0.06 | 3.4 | -0.66 | – | – |
| 186 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 44 | 41 | 48 | 30 | GAGAL | 20 | 419/293 | -0.82 | 21 | -2.19 | -0.25 | 4.8 | -0.47 | – | – |
| 187 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 28 | 50 | 46 | 70 | GAGAL | 19 | 151/49 | -2.08 | 21 | +1.04 | +0.22 | 2.3 | -0.33 | – | – |
| 188 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 46 | 37 | 44 | 31 | GAGAL | 21 | 213/34 | -0.43 | 21 | -1.67 | -0.14 | 5.9 | -0.50 | – | – |
| 189 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 49 | 39 | 51 | 15 | GAGAL | 29 | 177/160 | -0.42 | 34 | -5.45 | -0.56 | 6.1 | -0.51 | -0.06 | -3.70 |
| 190 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 53 | 34 | 40 | 30 | GAGAL | 19 | 327/13 | +0.39 | 21 | -7.10 | -0.53 | 8.1 | -0.61 | – | – |
| 191 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 41 | 41 | 45 | 30 | GAGAL | 21 | 1445/1193 | -0.65 | 21 | -2.74 | -0.20 | 7.0 | -0.86 | – | – |
| 192 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 59 | 31 | 37 | 30 | GAGAL | 20 | 223/3 | +0.76 | 21 | -7.31 | -0.63 | 6.1 | -0.44 | – | – |
| 193 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 40 | 41 | 44 | 30 | GAGAL | 21 | 906/664 | -0.77 | 21 | -4.16 | -0.43 | 4.7 | -0.92 | – | – |
| 194 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 43 | 35 | 48 | 30 | GAGAL | 21 | 339/125 | -0.88 | 21 | -0.76 | -0.05 | 7.6 | -0.52 | – | – |
| 195 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 46 | 32 | 47 | 30 | GAGAL | 21 | 740/585 | +0.09 | 21 | -8.45 | -0.63 | 8.9 | -0.63 | – | – |
| 196 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 53 | 32 | 38 | 30 | GAGAL | 20 | 244/4 | +0.46 | 21 | -7.25 | -0.63 | 6.9 | -0.43 | – | – |
| 197 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 36 | 39 | 47 | 30 | GAGAL | 21 | 464/332 | -1.01 | 21 | -1.77 | -0.17 | 5.3 | -0.54 | – | – |
| 198 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 59 | 30 | 32 | 30 | GAGAL | 20 | 217/0 | +0.76 | 21 | -7.31 | -0.63 | 6.1 | -0.43 | – | – |
| 199 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 40 | 33 | 48 | 30 | GAGAL | 21 | 269/171 | -0.64 | 21 | -4.75 | -0.49 | 5.0 | -0.53 | – | – |
| 200 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 35 | 40 | 44 | 30 | GAGAL | 21 | 717/555 | -0.89 | 21 | -3.23 | -0.35 | 4.1 | -0.91 | – | – |
| 201 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 31 | 42 | 48 | 30 | GAGAL | 21 | 200/87 | -1.67 | 21 | +0.01 | +0.00 | 3.0 | -0.37 | – | – |
| 202 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 27 | 45 | 46 | 44 | GAGAL | 18 | 140/51 | -1.89 | 21 | -0.21 | -0.03 | 3.2 | -0.32 | – | – |
| 203 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 38 | 33 | 47 | 30 | GAGAL | 21 | 375/192 | -0.86 | 21 | -5.17 | -0.44 | 6.5 | -0.63 | – | – |
| 204 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 43 | 31 | 53 | 14 | GAGAL | 34 | 708/504 | -0.12 | 34 | -7.59 | -0.51 | 7.6 | -0.36 | -0.22 | -1.46 |
| 205 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 35 | 31 | 50 | 34 | GAGAL | 21 | 223/140 | -1.30 | 21 | -3.50 | -0.37 | 4.2 | -0.27 | – | – |
| 206 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 31 | 37 | 47 | 30 | GAGAL | 20 | 254/105 | -1.44 | 21 | -1.51 | -0.16 | 4.4 | -0.54 | – | – |
| 207 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 34 | 31 | 47 | 30 | GAGAL | 21 | 376/250 | -1.03 | 21 | -5.84 | -0.44 | 7.2 | -0.64 | – | – |
| 208 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 38 | 35 | 48 | 12 | GAGAL | 34 | 771/628 | -1.09 | 34 | -5.99 | -0.54 | 5.5 | -0.97 | -0.89 | -5.40 |
| 209 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 32 | 34 | 44 | 30 | GAGAL | 21 | 1089/871 | -0.87 | 21 | -6.87 | -0.59 | 5.9 | -0.94 | – | – |
| 210 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 32 | 31 | 48 | 30 | GAGAL | 20 | 215/113 | -1.48 | 21 | -2.29 | -0.20 | 5.9 | -0.45 | – | – |
| 211 | `M148` Natural Number Method | **30.0**⌈ | 30 | 41 | 48 | 9 | GAGAL | 33 | 282/239 | -2.26 | 34 | -1.67 | -0.16 | 5.7 | -0.96 | -1.55 | -3.48 |
| 212 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 27 | 31 | 46 | 30 | GAGAL | 21 | 509/382 | -1.46 | 21 | -4.27 | -0.43 | 5.5 | -0.73 | – | – |
| 213 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 37 | 24 | 52 | 15 | GAGAL | 33 | 332/272 | -0.87 | 34 | -7.47 | -0.52 | 9.0 | -0.50 | +0.10 | -1.36 |
| 214 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 44 | 24 | 30 | 30 | GAGAL | 19 | 296/0 | +0.12 | 21 | -10.37 | -0.66 | 10.4 | -0.68 | – | – |
| 215 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 26 | 27 | 48 | 30 | GAGAL | 21 | 192/74 | -1.76 | 21 | -3.80 | -0.48 | 4.8 | -0.35 | – | – |
| 216 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 26 | 26 | 44 | 30 | GAGAL | 20 | 322/149 | -1.54 | 21 | -6.22 | -0.43 | 9.7 | -0.97 | – | – |
| 217 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 20 | 23 | 44 | 67 | GAGAL | 17 | 189/72 | -3.02 | 21 | -3.59 | -0.39 | 5.3 | -0.77 | – | – |
| 218 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 19 | 26 | 47 | 30 | GAGAL | 19 | 141/52 | -2.37 | 21 | -5.56 | -0.51 | 6.8 | -0.26 | – | – |
| 219 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 20 | 26 | 42 | 30 | GAGAL | 17 | 122/30 | -2.84 | 21 | -2.40 | -0.24 | 4.7 | -0.61 | – | – |
| 220 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 21 | 23 | 45 | 30 | GAGAL | 20 | 153/64 | -1.90 | 21 | -5.32 | -0.42 | 6.5 | -0.66 | – | – |
| 221 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 18 | 29 | 39 | 30 | GAGAL | 21 | 76/30 | -1.87 | 21 | -6.44 | -0.78 | 4.2 | -1.06 | – | – |
| 222 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 20 | 22 | 43 | 30 | GAGAL | 21 | 453/309 | -1.63 | 21 | -6.94 | -0.59 | 7.3 | -1.06 | – | – |
| 223 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 20 | 26 | 50 | 12 | GAGAL | 32 | 640/399 | -2.18 | 34 | -6.00 | -0.40 | 7.7 | -0.65 | -0.67 | -8.16 |
| 224 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 18 | 23 | 46 | 30 | GAGAL | 19 | 162/63 | -2.98 | 21 | -5.24 | -0.57 | 4.7 | -0.49 | – | – |
| 225 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 20 | 24 | 47 | 9 | GAGAL | 26 | 101/92 | -2.26 | 34 | -8.68 | -0.59 | 8.7 | -0.90 | -1.62 | -3.44 |
| 226 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 18 | 22 | 37 | 10 | GAGAL | 32 | 299/260 | -1.47 | 34 | -15.07 | -0.88 | 10.7 | -2.14 | -1.19 | -3.93 |
| 227 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 17 | 13 | 45 | 30 | GAGAL | 20 | 281/166 | -1.60 | 21 | -11.87 | -0.82 | 10.1 | -0.80 | – | – |
| 228 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 12 | 16 | 46 | 30 | GAGAL | 21 | 304/158 | -1.81 | 21 | -11.11 | -0.80 | 8.9 | -0.71 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.8** | 0 | 11 | 31 | 5 | BELUM CUKUP | 20 | 53/37 | -4.91 | 34 | -18.81 | -0.96 | 12.9 | -2.25 | -2.77 | -11.87 |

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

