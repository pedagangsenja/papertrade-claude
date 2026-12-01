# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-11-30):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 218 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-01 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-11-30; 227 kaedah; 31 hari beli langsung (rejim ON 1, OFF 30). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 227 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-23 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = -0.234 (p = 0.000). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **62.7** | 80 | 73 | 60 | 95 | BELUM CUKUP | 23 | 84/50 | +0.69 | 31 | +6.31 | +0.90 | 3.2 | +1.00 | +2.69 | 1.84 |
| 2 | `M160` Measured Move Up | **58.3** | 52 | 75 | 62 | 87 | BELUM CUKUP | 29 | 201/128 | -0.89 | 31 | +5.79 | +1.01 | 2.5 | +0.76 | +0.60 | 4.47 |
| 3 | `M48` Cooper 1-2-3-4 | **58.0** | 68 | 64 | 56 | 83 | BELUM CUKUP | 24 | 89/27 | +0.33 | 31 | +10.79 | +1.88 | 2.4 | +0.65 | -0.62 | 1.32 |
| 4 | `M151` Outside Bar Failure | **57.8** | 59 | 77 | 56 | 61 | BELUM CUKUP | 28 | 158/87 | -0.61 | 31 | +6.32 | +1.58 | 1.2 | +0.12 | -0.16 | 0.21 |
| 5 | `N202X36` RSI2<10 dalam trend naik x X36 | **57.7** | 93 | 95 | 47 | 70 | BELUM CUKUP | 8 | 113/20 | +2.15 | 11 | +3.81 | +1.80 | 0.9 | +0.46 | – | – |
| 6 | `M118` Expansion Pivot (Cooper) | **56.1** | 60 | 60 | 56 | 90 | BELUM CUKUP | 23 | 111/47 | -0.49 | 31 | +5.33 | +0.64 | 3.4 | +0.51 | +1.40 | 1.53 |
| 7 | `M133` Bull Hook (Crabel) | **55.3** | 58 | 65 | 59 | 73 | BELUM CUKUP | 17 | 55/46 | -0.69 | 31 | +3.49 | +0.58 | 2.9 | +0.99 | +3.26 | 7.00 |
| 8 | `M25` VWAP Wave (proksi harian) | **55.3** | 59 | 63 | 59 | 50 | BELUM CUKUP | 27 | 210/175 | -0.81 | 31 | +5.10 | +0.64 | 4.1 | +0.52 | +1.27 | 2.55 |
| 9 | `M70` Pecahan Hari Dalam | **55.3** | 63 | 74 | 55 | 28 | BELUM CUKUP | 31 | 561/481 | -0.57 | 31 | +4.83 | +0.84 | 2.4 | -0.10 | -1.12 | -0.22 |
| 10 | `M74` Lulus Baharu Trend Template Mi | **54.7** | 63 | 61 | 56 | 38 | BELUM CUKUP | 31 | 119/83 | -0.61 | 31 | +3.27 | +0.44 | 3.3 | +0.16 | -0.07 | 0.25 |
| 11 | `M46` Jurang Naik Boleh Beli (Buyabl | **54.0** | 57 | 71 | 50 | 68 | BELUM CUKUP | 14 | 37/27 | -1.01 | 31 | +4.22 | +0.86 | 1.7 | +0.23 | +0.53 | 0.36 |
| 12 | `M23` Breitstein Kapitulasi + Kesina | **53.4** | 58 | 53 | 61 | 46 | BELUM CUKUP | 26 | 134/110 | -0.62 | 31 | -0.74 | -0.11 | 3.4 | +0.72 | +0.38 | 2.44 |
| 13 | `N204X36` Undur RSI2, gap 2%, RSI silang | **53.3** | 65 | 90 | 46 | 70 | BELUM CUKUP | 5 | 13/1 | +0.88 | 6 | +2.08 | +1.01 | 1.1 | +1.53 | – | – |
| 14 | `N25X36` Supertrend + EMA + ADX>23 → ke | **53.0** | 54 | 63 | 49 | 70 | BELUM CUKUP | 17 | 151/66 | -0.96 | 18 | +3.03 | +0.68 | 1.8 | -0.12 | – | – |
| 15 | `M158` Doubly Adaptive Profit Targets | **52.8** | 62 | 45 | 60 | 50 | BELUM CUKUP | 28 | 409/225 | -0.31 | 31 | +1.21 | +0.11 | 4.8 | +0.52 | +1.40 | 1.07 |
| 16 | `M137` Livermore System | **52.7** | 45 | 64 | 56 | 63 | BELUM CUKUP | 29 | 197/102 | -1.47 | 31 | +6.43 | +1.09 | 2.3 | +0.09 | +0.95 | 0.15 |
| 17 | `M145` Yum-Yum Continuation | **51.6** | 43 | 63 | 55 | 57 | BELUM CUKUP | 26 | 315/113 | -1.44 | 31 | +4.46 | +1.15 | 1.5 | -0.02 | +0.65 | -0.02 |
| 18 | `M104` High Tight Flag / Power Play | **51.1** | 85 | 90 | 45 | 85 | BELUM CUKUP | 1 | 1/0 | +30.04 | 16 | +3.02 | +10.00 | 0.1 | +2.14 | – | 9.85 |
| 19 | `M93` Bollinger Kaedah II: %b + MFI | **51.1** | 63 | 42 | 58 | 36 | BELUM CUKUP | 27 | 277/127 | -0.10 | 31 | +1.07 | +0.11 | 4.3 | +0.36 | +1.86 | 0.48 |
| 20 | `M33` Supertrend + SMA10 | **50.9** | 37 | 60 | 57 | 87 | BELUM CUKUP | 25 | 226/127 | -1.86 | 31 | +6.93 | +0.95 | 2.7 | +0.24 | +0.51 | 1.11 |
| 21 | `M51` O'Neil Cawan & Pemegang | **50.6** | 74 | 61 | 38 | 50 | BELUM CUKUP | 2 | 3/1 | +0.45 | 21 | +0.17 | +0.10 | 0.7 | +0.84 | – | 2.56 |
| 22 | `M142` Pecahan volum dari dasar (底部放量 | **50.3** | 59 | 41 | 47 | 64 | BELUM CUKUP | 19 | 58/14 | +0.07 | 29 | +1.80 | +0.22 | 3.4 | +0.19 | – | 0.31 |
| 23 | `M08` SMA20 + SMA200 | **50.2** | 49 | 47 | 54 | 58 | BELUM CUKUP | 29 | 311/222 | -1.01 | 31 | -0.97 | -0.18 | 3.5 | -0.19 | +0.90 | -0.44 |
| 24 | `M45` High 52 Minggu (George & Hwang | **50.1** | 56 | 52 | 37 | 85 | BELUM CUKUP | 1 | 2/1 | -0.20 | 20 | -0.02 | -0.01 | 0.8 | +0.89 | – | 2.12 |
| 25 | `M10` EMA3 + CCI + MACD | **50.1** | 41 | 59 | 53 | 56 | BELUM CUKUP | 25 | 136/78 | -1.92 | 31 | +10.40 | +1.58 | 2.7 | -0.06 | +0.26 | -0.17 |
| 26 | `N75X14` RSI14 < 40 tanpa penapis → kel | **49.6** | 64 | 46 | 46 | 30 | BELUM CUKUP | 17 | 404/148 | +0.77 | 18 | -3.46 | -0.36 | 5.0 | -0.65 | – | – |
| 27 | `M07` Qullamaggie Breakout | **49.3** | 32 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 31 | -0.25 | -0.21 | 0.9 | -0.22 | – | -1.12 |
| 28 | `N201X36` MA20 silang MA50 atas MA50 x X | **49.1** | 54 | 54 | 40 | 30 | BELUM CUKUP | 10 | 33/8 | -0.19 | 11 | -1.34 | -0.18 | 3.9 | -0.07 | – | – |
| 29 | `N53X36` Supertrend + ADX>25 → keluar s | **48.9** | 60 | 39 | 53 | 30 | BELUM CUKUP | 17 | 152/67 | -0.08 | 18 | -2.54 | -0.27 | 4.4 | +0.34 | – | – |
| 30 | `N75X17` RSI14 < 40 tanpa penapis → kel | **48.9** | 56 | 47 | 46 | 30 | BELUM CUKUP | 18 | 620/387 | +0.01 | 18 | -1.82 | -0.14 | 6.0 | -0.69 | – | – |
| 31 | `M41` FW Penyatuan Mingguan | **48.8** | 57 | 34 | 46 | 46 | BELUM CUKUP | 7 | 70/14 | +0.24 | 30 | -3.00 | -0.25 | 6.1 | +0.49 | +1.98 | 0.77 |
| 32 | `M27` Price Action 4 Tiang | **48.6** | 40 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/520 | -1.30 | 31 | -4.16 | -0.81 | 3.4 | -0.26 | – | -0.92 |
| 33 | `M84` Jarak purata bergerak MAD 21/2 | **48.6** | 23 | 13 | 38 | 15 | BELUM CUKUP | 1 | 58/43 | -3.52 | 20 | -7.40 | -0.84 | 7.1 | -0.19 | – | -0.44 |
| 34 | `M100` Bulkowski Segi Empat & Segi Ti | **48.5** | 54 | 51 | 51 | 18 | BELUM CUKUP | 20 | 71/45 | -0.71 | 31 | +1.04 | +0.13 | 3.5 | -0.05 | +0.93 | -0.22 |
| 35 | `N68X36` Bullish engulfing + EMA21 → ke | **48.5** | 51 | 48 | 48 | 30 | BELUM CUKUP | 17 | 159/50 | -0.71 | 18 | +1.33 | +0.15 | 4.6 | -0.17 | – | – |
| 36 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **48.2** | 42 | 47 | 43 | 70 | BELUM CUKUP | 18 | 744/612 | -0.74 | 18 | -1.72 | -0.21 | 3.6 | -0.95 | – | – |
| 37 | `N45X16` Undur EMA21 cerun positif → ke | **48.2** | 44 | 53 | 49 | 30 | BELUM CUKUP | 18 | 256/163 | -1.09 | 18 | +3.95 | +0.47 | 3.7 | -0.26 | – | – |
| 38 | `M96` Momo India: Ranking Sharpe 3/6 | **48.2** | 19 | 7 | 9 | 15 | BELUM CUKUP | 1 | 6/6 | -13.71 | 20 | -8.21 | -1.00 | 7.4 | -5.92 | – | -15.55 |
| 39 | `M35` Pocket Pivot Morales & Kacher | **48.1** | 58 | 42 | 55 | 20 | BELUM CUKUP | 29 | 375/327 | -0.47 | 31 | -2.69 | -0.29 | 5.9 | +0.02 | +0.73 | 0.08 |
| 40 | `M138` 直升机空中加油 (Helikopter isi minyak | **48.0** | 43 | 60 | 27 | 15 | BELUM CUKUP | 4 | 4/0 | -0.70 | 24 | -0.20 | -0.09 | 0.9 | -0.35 | – | -0.66 |
| 41 | `M131` Ross Hook (Joe Ross) | **47.9** | 49 | 48 | 56 | 22 | BELUM CUKUP | 28 | 284/163 | -1.18 | 31 | +0.47 | +0.05 | 4.4 | +0.08 | +0.50 | 0.18 |
| 42 | `M37` Weinstein Peringkat 2 | **47.9** | 41 | 55 | 31 | 15 | BELUM CUKUP | 4 | 8/1 | -0.85 | 25 | -0.54 | -0.11 | 1.7 | -0.24 | – | -0.34 |
| 43 | `M94` Pecutan Momentum (Chen, Yu & W | **47.9** | 2 | 6 | 19 | 15 | BELUM CUKUP | 1 | 33/0 | -10.87 | 20 | -15.06 | -0.69 | 12.4 | -0.86 | – | -2.57 |
| 44 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **47.8** | 50 | 51 | 37 | 35 | BELUM CUKUP | 16 | 30/9 | -0.59 | 30 | +0.34 | +0.06 | 2.2 | -0.67 | – | -5.04 |
| 45 | `M12` Parabolic SAR | **47.6** | 42 | 52 | 52 | 33 | BELUM CUKUP | 31 | 520/303 | -1.78 | 31 | +1.98 | +0.30 | 3.2 | -0.37 | -0.90 | -0.79 |
| 46 | `M124` 'Last' Stochastic Technique (C | **47.6** | 37 | 52 | 53 | 44 | BELUM CUKUP | 30 | 469/338 | -2.07 | 31 | +3.66 | +0.41 | 3.9 | -0.24 | -0.52 | -0.59 |
| 47 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.5** | 21 | 19 | 41 | 15 | BELUM CUKUP | 2 | 73/47 | -2.60 | 30 | -8.85 | -0.79 | 8.6 | -0.11 | – | -0.30 |
| 48 | `M39` Radge Pecahan Bollinger 100 ha | **47.4** | 33 | 55 | 52 | 54 | BELUM CUKUP | 26 | 256/71 | -2.44 | 31 | +4.91 | +0.75 | 2.2 | -0.19 | -0.36 | -0.36 |
| 49 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **47.4** | 40 | 47 | 38 | 30 | BELUM CUKUP | 7 | 15/3 | -0.97 | 11 | -1.57 | -0.15 | 5.4 | +0.10 | – | – |
| 50 | `M30` BB Free Bar + Himpitan 50/2.5 | **47.3** | 50 | 35 | 57 | 35 | BELUM CUKUP | 22 | 231/126 | -0.97 | 31 | +1.12 | +0.10 | 6.0 | +0.34 | +0.25 | 0.64 |
| 51 | `M77` Undercut & Rally pada Purata B | **47.1** | 54 | 44 | 49 | 18 | BELUM CUKUP | 22 | 64/50 | -0.70 | 31 | -3.01 | -0.37 | 3.3 | -0.37 | +0.91 | -0.43 |
| 52 | `M80` Radge Saluran Purata Bergerak  | **47.0** | 50 | 36 | 58 | 34 | BELUM CUKUP | 28 | 316/131 | -0.70 | 31 | -1.23 | -0.12 | 5.7 | +0.30 | +1.65 | 0.41 |
| 53 | `M102` Stockbee SLTB | **46.8** | 53 | 45 | 53 | 15 | BELUM CUKUP | 30 | 483/367 | -1.07 | 31 | +0.14 | +0.01 | 6.4 | -0.25 | -0.01 | -0.58 |
| 54 | `N25X16` Supertrend + EMA + ADX>23 → ke | **46.7** | 30 | 51 | 45 | 70 | BELUM CUKUP | 16 | 132/48 | -2.48 | 18 | +1.36 | +0.28 | 2.4 | -0.36 | – | – |
| 55 | `M129` Wick Play | **46.6** | 36 | 46 | 45 | 39 | BELUM CUKUP | 13 | 33/13 | -1.93 | 31 | +1.69 | +0.30 | 2.4 | -0.09 | – | -0.26 |
| 56 | `M54` IBD Power Trend | **46.5** | 41 | 48 | 52 | 27 | BELUM CUKUP | 26 | 240/144 | -1.79 | 31 | +3.04 | +0.29 | 5.6 | -0.33 | +0.10 | -0.65 |
| 57 | `M21` Marius 3 Persediaan (Pecahan+J | **46.3** | 32 | 47 | 39 | 19 | BELUM CUKUP | 7 | 9/5 | -1.48 | 23 | -1.26 | -0.47 | 1.9 | +0.11 | – | 0.14 |
| 58 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **46.2** | 46 | 39 | 47 | 30 | BELUM CUKUP | 18 | 692/553 | -0.38 | 18 | -5.26 | -0.40 | 5.9 | -0.53 | – | – |
| 59 | `N48X36` Inside day pecah → keluar sele | **46.1** | 46 | 36 | 46 | 37 | BELUM CUKUP | 18 | 436/325 | -0.16 | 18 | -4.93 | -0.57 | 5.8 | -0.67 | – | – |
| 60 | `N124X15` Episodic pivot gap 8-10% → eko | **46.1** | 63 | 30 | 32 | 30 | BELUM CUKUP | 12 | 55/0 | +0.81 | 18 | -2.68 | -0.20 | 6.3 | -0.24 | – | – |
| 61 | `M157` Consolidation Pivot Breakout ( | **46.1** | 41 | 41 | 32 | 15 | BELUM CUKUP | 7 | 9/3 | -1.62 | 28 | -1.35 | -0.39 | 1.9 | -0.62 | – | -1.18 |
| 62 | `M117` Landry Pullback (high 2 bulan) | **46.0** | 51 | 28 | 56 | 38 | BELUM CUKUP | 23 | 168/45 | -0.18 | 31 | -7.40 | -0.63 | 6.3 | +0.52 | +2.03 | 0.52 |
| 63 | `N64X17` Episodic pivot → keluar bila a | **46.0** | 43 | 34 | 41 | 33 | BELUM CUKUP | 11 | 57/19 | -0.89 | 18 | +0.28 | +0.03 | 3.8 | -0.40 | – | – |
| 64 | `M115` Bow Tie (Landry) | **45.9** | 34 | 37 | 50 | 40 | BELUM CUKUP | 12 | 37/31 | -2.09 | 31 | -3.68 | -0.39 | 5.7 | +0.20 | -0.12 | 0.83 |
| 65 | `M128` Inventory Retracement Bar (IRB | **45.8** | 49 | 36 | 56 | 24 | BELUM CUKUP | 28 | 217/149 | -0.66 | 31 | -3.25 | -0.29 | 7.4 | +0.06 | +0.52 | 0.24 |
| 66 | `N65X36` Gap 4% + volum + hampir 52w →  | **45.8** | 38 | 31 | 34 | 30 | BELUM CUKUP | 7 | 34/6 | -1.26 | 18 | -0.80 | -0.10 | 3.7 | -0.53 | – | – |
| 67 | `M05` MACD Divergence + Pengesahan | **45.7** | 34 | 47 | 42 | 50 | BELUM CUKUP | 18 | 44/18 | -2.80 | 31 | +0.90 | +0.13 | 2.7 | -0.71 | -1.39 | -1.13 |
| 68 | `N06X36` Golden cross MA50/MA200 → kelu | **45.7** | 46 | 42 | 35 | 30 | BELUM CUKUP | 15 | 37/6 | -0.32 | 18 | -3.38 | -0.45 | 3.9 | -0.81 | – | – |
| 69 | `N36X36` Pocket pivot → keluar selepas  | **45.6** | 35 | 42 | 44 | 58 | BELUM CUKUP | 18 | 210/127 | -2.05 | 18 | +2.18 | +0.23 | 4.2 | -0.90 | – | – |
| 70 | `M153` Range Leader | **45.4** | 51 | 39 | 52 | 17 | BELUM CUKUP | 31 | 1652/1523 | -0.48 | 31 | -2.42 | -0.18 | 8.3 | -0.42 | +0.62 | -2.50 |
| 71 | `N16X13` RSI2<10 tanpa penapis → keluar | **45.3** | 48 | 36 | 37 | 30 | BELUM CUKUP | 16 | 314/10 | +0.04 | 18 | -6.29 | -0.47 | 8.4 | -0.70 | – | – |
| 72 | `M32` Momentum Burst | **45.2** | 49 | 29 | 52 | 26 | BELUM CUKUP | 19 | 75/50 | -0.95 | 31 | -3.75 | -0.26 | 8.8 | +0.14 | +0.76 | 0.27 |
| 73 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **45.2** | 48 | 37 | 30 | 30 | BELUM CUKUP | 13 | 146/0 | -0.16 | 18 | -3.58 | -0.46 | 4.5 | -0.48 | – | – |
| 74 | `N64X36` Episodic pivot → keluar selepa | **45.1** | 40 | 32 | 40 | 30 | BELUM CUKUP | 11 | 57/16 | -1.09 | 18 | -0.14 | -0.02 | 4.0 | -0.40 | – | – |
| 75 | `M15` Break & Retest + Henti ATR | **44.9** | 48 | 31 | 56 | 29 | BELUM CUKUP | 30 | 346/297 | -0.52 | 31 | -7.50 | -0.49 | 7.6 | +0.12 | +1.51 | 0.27 |
| 76 | `N119X13` 3 tutup turun berturut → kelua | **44.9** | 42 | 34 | 42 | 30 | BELUM CUKUP | 15 | 289/79 | -0.42 | 18 | -4.82 | -0.44 | 7.4 | -0.94 | – | – |
| 77 | `N37X17` Gap and go → keluar bila adx14 | **44.9** | 36 | 36 | 43 | 43 | BELUM CUKUP | 15 | 96/43 | -1.65 | 18 | +1.21 | +0.14 | 3.9 | -0.56 | – | – |
| 78 | `N64X16` Episodic pivot → keluar bila s | **44.9** | 37 | 31 | 41 | 30 | BELUM CUKUP | 11 | 57/22 | -1.24 | 18 | -0.73 | -0.09 | 3.4 | -0.38 | – | – |
| 79 | `M120` Reversal New Highs | **44.7** | 42 | 37 | 45 | 15 | BELUM CUKUP | 14 | 20/13 | -1.41 | 31 | -2.10 | -0.32 | 3.8 | -0.06 | – | -0.28 |
| 80 | `N55X13` BB + RSI + ADX>20 → keluar bil | **44.6** | 56 | 35 | 29 | 30 | BELUM CUKUP | 18 | 157/0 | +0.45 | 18 | -5.77 | -0.64 | 5.8 | -0.79 | – | – |
| 81 | `M87` IBD Tapak Menaik | **44.6** | 35 | 35 | 43 | 15 | BELUM CUKUP | 10 | 13/8 | -2.46 | 31 | -3.14 | -0.40 | 4.7 | -0.01 | – | -0.03 |
| 82 | `N65X14` Gap 4% + volum + hampir 52w →  | **44.6** | 27 | 27 | 36 | 30 | BELUM CUKUP | 7 | 34/13 | -2.13 | 18 | -2.12 | -0.25 | 3.9 | -0.65 | – | – |
| 83 | `N64X14` Episodic pivot → keluar bila r | **44.5** | 34 | 31 | 41 | 30 | BELUM CUKUP | 11 | 57/22 | -1.47 | 18 | -0.85 | -0.10 | 3.4 | -0.42 | – | – |
| 84 | `M38` Darvas Kotak | **44.5** | 21 | 24 | 35 | 32 | BELUM CUKUP | 6 | 31/1 | -2.51 | 30 | -4.78 | -0.41 | 7.1 | +0.17 | – | 0.57 |
| 85 | `N43X36` Undur EMA8 + penapis MA50 → ke | **44.4** | 36 | 39 | 45 | 30 | BELUM CUKUP | 18 | 331/124 | -1.34 | 18 | -1.94 | -0.27 | 3.6 | -0.77 | – | – |
| 86 | `M64` O'Neil Tiga Minggu Ketat | **44.2** | 20 | 21 | 27 | 15 | BELUM CUKUP | 5 | 7/3 | -5.79 | 31 | -3.95 | -0.84 | 3.3 | -1.27 | – | -13.27 |
| 87 | `M132` Ascending Scallop (Bulkowski) | **44.0** | 36 | 47 | 52 | 13 | BELUM CUKUP | 22 | 102/52 | -2.24 | 31 | +1.43 | +0.19 | 3.4 | -0.05 | -0.46 | -0.28 |
| 88 | `N113X36` 80-20 bar (sisi beli) → keluar | **43.9** | 42 | 30 | 44 | 30 | BELUM CUKUP | 18 | 616/497 | -0.23 | 18 | -8.09 | -0.60 | 9.1 | -0.85 | – | – |
| 89 | `N75X13` RSI14 < 40 tanpa penapis → kel | **43.9** | 49 | 31 | 33 | 30 | BELUM CUKUP | 17 | 216/1 | +0.14 | 18 | -7.17 | -0.61 | 6.0 | -0.56 | – | – |
| 90 | `N68X16` Bullish engulfing + EMA21 → ke | **43.6** | 34 | 32 | 47 | 30 | BELUM CUKUP | 17 | 158/68 | -1.21 | 18 | -2.54 | -0.22 | 6.9 | -0.36 | – | – |
| 91 | `M149` 3-Step Pullback | **43.5** | 40 | 37 | 56 | 17 | BELUM CUKUP | 29 | 281/113 | -1.35 | 31 | -0.61 | -0.05 | 6.7 | +0.11 | -0.08 | 0.09 |
| 92 | `M150` Trend Bar Failure (Brooks) | **43.5** | 38 | 37 | 52 | 21 | BELUM CUKUP | 25 | 122/98 | -1.21 | 31 | -5.43 | -0.56 | 4.9 | -0.25 | +1.56 | -0.88 |
| 93 | `M106` DMI Wilder | **43.4** | 40 | 42 | 52 | 13 | BELUM CUKUP | 27 | 154/120 | -1.45 | 31 | -1.95 | -0.26 | 3.5 | -0.31 | -0.52 | -0.79 |
| 94 | `N09X36` Undur EMA10 + penapis EMA50 →  | **43.4** | 31 | 38 | 44 | 30 | BELUM CUKUP | 18 | 340/141 | -1.59 | 18 | -2.01 | -0.27 | 3.7 | -0.86 | – | – |
| 95 | `N113X16` 80-20 bar (sisi beli) → keluar | **43.4** | 43 | 26 | 45 | 30 | BELUM CUKUP | 18 | 656/555 | -0.03 | 18 | -8.93 | -0.62 | 9.8 | -0.77 | – | – |
| 96 | `N53X17` Supertrend + ADX>25 → keluar b | **43.4** | 29 | 36 | 45 | 30 | BELUM CUKUP | 15 | 115/26 | -1.96 | 18 | -0.72 | -0.07 | 5.8 | -0.19 | – | – |
| 97 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **43.3** | 33 | 33 | 48 | 30 | BELUM CUKUP | 18 | 201/127 | -1.76 | 18 | -2.02 | -0.21 | 4.4 | -0.41 | – | – |
| 98 | `M127` Slingshot Bullish | **43.2** | 34 | 39 | 49 | 19 | BELUM CUKUP | 21 | 115/94 | -1.78 | 31 | -5.45 | -0.56 | 5.1 | -0.55 | +1.06 | -0.66 |
| 99 | `N75X15` RSI14 < 40 tanpa penapis → eko | **43.2** | 48 | 29 | 30 | 30 | BELUM CUKUP | 17 | 210/0 | +0.06 | 18 | -7.17 | -0.61 | 6.0 | -0.56 | – | – |
| 100 | `N42X14` Lonjakan volum 2x → keluar bil | **43.2** | 39 | 26 | 46 | 30 | BELUM CUKUP | 17 | 226/78 | -1.02 | 18 | -3.57 | -0.29 | 6.7 | -0.47 | – | – |
| 101 | `N25X17` Supertrend + EMA + ADX>23 → ke | **43.1** | 26 | 38 | 44 | 30 | BELUM CUKUP | 15 | 125/42 | -2.60 | 18 | -1.46 | -0.20 | 3.5 | -0.46 | – | – |
| 102 | `M130` 多方炮 (dua lilin hijau mengapit  | **43.1** | 22 | 24 | 40 | 18 | BELUM CUKUP | 8 | 12/5 | -2.46 | 29 | -2.77 | -0.28 | 5.0 | +0.11 | – | 0.10 |
| 103 | `M68` Kell Base n' Break | **43.0** | 32 | 46 | 48 | 12 | BELUM CUKUP | 19 | 66/20 | -2.14 | 31 | +0.60 | +0.07 | 3.2 | -0.04 | -0.88 | -0.19 |
| 104 | `N40X16` OBV tinggi baharu + MA50 → kel | **42.9** | 45 | 20 | 51 | 30 | BELUM CUKUP | 18 | 121/61 | -0.19 | 18 | -8.05 | -0.50 | 8.7 | +0.14 | – | – |
| 105 | `N08X36` tutup>EMA20 tidak terlalu jauh | **42.8** | 29 | 39 | 41 | 30 | BELUM CUKUP | 18 | 644/445 | -1.61 | 18 | -3.67 | -0.38 | 4.7 | -1.25 | – | – |
| 106 | `N37X36` Gap and go → keluar selepas DU | **42.8** | 28 | 32 | 41 | 40 | BELUM CUKUP | 15 | 96/44 | -2.54 | 18 | -0.12 | -0.02 | 3.7 | -0.79 | – | – |
| 107 | `M49` Ichimoku (Tutup Atas Awan + Te | **42.7** | 39 | 43 | 49 | 13 | BELUM CUKUP | 31 | 397/273 | -1.94 | 31 | +0.59 | +0.05 | 4.9 | -0.76 | -0.62 | -1.07 |
| 108 | `M111` Sistem Volatiliti Wilder | **42.7** | 36 | 41 | 55 | 13 | BELUM CUKUP | 29 | 287/174 | -1.97 | 31 | +1.70 | +0.16 | 5.2 | +0.01 | -0.74 | 0.02 |
| 109 | `M04` BB Squeeze Breakout | **42.7** | 33 | 34 | 55 | 22 | BELUM CUKUP | 23 | 158/90 | -2.26 | 31 | +1.74 | +0.16 | 5.5 | +0.17 | -0.30 | 0.26 |
| 110 | `N73X13` Tutup bawah jalur bawah BB(20, | **42.6** | 42 | 30 | 33 | 30 | BELUM CUKUP | 18 | 234/1 | -0.35 | 18 | -6.85 | -0.59 | 6.7 | -0.59 | – | – |
| 111 | `M116` 2/20 EMA Breakout (Landry) | **42.5** | 43 | 33 | 53 | 14 | BELUM CUKUP | 31 | 671/579 | -0.96 | 31 | -1.20 | -0.09 | 8.6 | -0.33 | -0.16 | -1.44 |
| 112 | `M26` Garis Trend Undur 3 Sentuhan + | **42.5** | 38 | 36 | 48 | 17 | BELUM CUKUP | 25 | 105/68 | -0.90 | 31 | -4.62 | -0.45 | 5.2 | -0.59 | +0.54 | -0.80 |
| 113 | `M121` High 2 bull flag (Brooks) | **42.5** | 19 | 21 | 27 | 15 | BELUM CUKUP | 7 | 10/3 | -3.85 | 27 | -3.79 | -0.49 | 5.0 | -1.15 | – | -11.04 |
| 114 | `M105` Supertrend tulen | **42.4** | 34 | 38 | 55 | 15 | BELUM CUKUP | 27 | 396/231 | -2.14 | 31 | +0.89 | +0.07 | 6.1 | -0.01 | -0.04 | -0.03 |
| 115 | `N42X15` Lonjakan volum 2x → ekori Chan | **42.4** | 42 | 28 | 31 | 30 | BELUM CUKUP | 17 | 209/0 | -0.76 | 18 | -3.58 | -0.27 | 7.3 | -0.49 | – | – |
| 116 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **42.2** | 26 | 35 | 44 | 30 | BELUM CUKUP | 17 | 330/244 | -1.88 | 18 | -4.19 | -0.48 | 5.0 | -0.89 | – | – |
| 117 | `M144` Screw Bar | **42.2** | 15 | 30 | 36 | 15 | BELUM CUKUP | 8 | 29/26 | -5.19 | 29 | -7.28 | -0.83 | 3.2 | -0.98 | – | -1.29 |
| 118 | `N42X36` Lonjakan volum 2x → keluar sel | **42.1** | 35 | 26 | 44 | 30 | BELUM CUKUP | 18 | 252/170 | -1.11 | 18 | -5.50 | -0.52 | 6.2 | -0.85 | – | – |
| 119 | `N16X15` RSI2<10 tanpa penapis → ekori  | **42.0** | 40 | 27 | 29 | 30 | BELUM CUKUP | 16 | 286/0 | -0.20 | 18 | -8.88 | -0.56 | 10.6 | -0.75 | – | – |
| 120 | `N07X16` Tiga MA tersusun → keluar bila | **41.9** | 24 | 37 | 46 | 30 | BELUM CUKUP | 18 | 189/81 | -2.34 | 18 | -1.68 | -0.28 | 3.2 | -0.60 | – | – |
| 121 | `N66X36` 52w tinggi + pengesahan 1% → k | **41.9** | 23 | 25 | 36 | 30 | BELUM CUKUP | 11 | 45/7 | -2.03 | 17 | -2.59 | -0.31 | 4.3 | -0.52 | – | – |
| 122 | `N76X16` Tutup > MA50 (penapis trend tu | **41.8** | 26 | 36 | 41 | 30 | BELUM CUKUP | 18 | 544/414 | -1.59 | 18 | -2.88 | -0.31 | 4.3 | -1.21 | – | – |
| 123 | `M44` Tapak Rata IBD | **41.7** | 21 | 37 | 32 | 15 | BELUM CUKUP | 11 | 12/8 | -3.82 | 31 | -4.47 | -0.78 | 3.8 | -1.31 | – | -20.89 |
| 124 | `M119` 180 Bullish (Cooper) | **41.6** | 36 | 31 | 51 | 19 | BELUM CUKUP | 27 | 208/113 | -1.30 | 31 | -5.71 | -0.53 | 6.4 | -0.49 | +0.99 | -1.30 |
| 125 | `N40X36` OBV tinggi baharu + MA50 → kel | **41.5** | 43 | 16 | 50 | 30 | BELUM CUKUP | 18 | 100/37 | -0.29 | 18 | -9.95 | -0.68 | 8.9 | +0.16 | – | – |
| 126 | `N27X16` Ichimoku atas awan → keluar bi | **41.5** | 28 | 29 | 44 | 30 | BELUM CUKUP | 18 | 239/154 | -1.43 | 18 | -4.95 | -0.51 | 5.1 | -0.86 | – | – |
| 127 | `N33X14` Donchian20 + penapis MA200 → k | **41.5** | 25 | 26 | 43 | 30 | BELUM CUKUP | 14 | 132/62 | -4.10 | 18 | -3.30 | -0.54 | 3.6 | -0.73 | – | – |
| 128 | `N124X36` Episodic pivot gap 8-10% → kel | **41.4** | 22 | 25 | 38 | 30 | BELUM CUKUP | 12 | 56/30 | -2.20 | 18 | -5.84 | -0.49 | 6.1 | -0.90 | – | – |
| 129 | `M135` 3rd Watch | **41.4** | 20 | 21 | 35 | 15 | BELUM CUKUP | 9 | 15/7 | -7.69 | 31 | -4.11 | -0.48 | 4.9 | -0.88 | – | -4.93 |
| 130 | `M36` Turtle 55/20 | **41.3** | 34 | 33 | 54 | 16 | BELUM CUKUP | 28 | 365/231 | -1.86 | 31 | -1.83 | -0.13 | 7.9 | -0.12 | +0.26 | -0.25 |
| 131 | `N36X16` Pocket pivot → keluar bila sup | **41.3** | 25 | 31 | 44 | 30 | BELUM CUKUP | 18 | 218/141 | -2.24 | 18 | -1.35 | -0.12 | 5.0 | -0.81 | – | – |
| 132 | `M89` Chande 65sma-3cc | **41.2** | 32 | 38 | 52 | 13 | BELUM CUKUP | 27 | 226/155 | -2.43 | 31 | -1.08 | -0.10 | 6.1 | -0.29 | -0.61 | -0.87 |
| 133 | `N22X36` BB pecah atas + RSI → keluar s | **41.2** | 23 | 30 | 48 | 30 | BELUM CUKUP | 17 | 135/78 | -3.10 | 18 | -4.01 | -0.35 | 5.9 | -0.25 | – | – |
| 134 | `N33X36` Donchian20 + penapis MA200 → k | **41.2** | 21 | 27 | 42 | 30 | BELUM CUKUP | 13 | 109/54 | -3.66 | 18 | -3.78 | -0.44 | 4.4 | -0.75 | – | – |
| 135 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.0** | 32 | 40 | 49 | 12 | BELUM CUKUP | 27 | 124/63 | -3.01 | 31 | +1.44 | +0.13 | 5.4 | -0.50 | -0.71 | -1.60 |
| 136 | `N76X36` Tutup > MA50 (penapis trend tu | **41.0** | 25 | 30 | 44 | 30 | BELUM CUKUP | 18 | 302/159 | -1.74 | 18 | -6.73 | -0.58 | 6.7 | -0.87 | – | – |
| 137 | `M91` Stochastic Pop (Bernstein/Stec | **41.0** | 31 | 21 | 51 | 25 | BELUM CUKUP | 17 | 40/34 | -3.57 | 31 | -1.68 | -0.10 | 8.6 | +0.13 | -1.32 | 0.49 |
| 138 | `M92` CCI-50 | **40.9** | 36 | 33 | 51 | 16 | BELUM CUKUP | 31 | 703/543 | -1.21 | 31 | -6.10 | -0.45 | 6.5 | -0.54 | +0.27 | -1.08 |
| 139 | `M34` Carter TTM Squeeze | **40.9** | 36 | 29 | 52 | 15 | BELUM CUKUP | 25 | 111/68 | -1.55 | 31 | -3.54 | -0.28 | 6.5 | -0.13 | -0.10 | -0.32 |
| 140 | `N42X17` Lonjakan volum 2x → keluar bil | **40.9** | 35 | 18 | 47 | 30 | BELUM CUKUP | 17 | 245/100 | -0.69 | 18 | -8.71 | -0.59 | 9.0 | -0.45 | – | – |
| 141 | `M126` Hidden Smash Day (beli, Larry  | **40.9** | 22 | 31 | 37 | 15 | BELUM CUKUP | 13 | 21/11 | -2.86 | 30 | -5.13 | -0.64 | 5.2 | -0.64 | – | -0.75 |
| 142 | `M156` Single Penetration (DiNapoli) | **40.8** | 41 | 28 | 51 | 15 | BELUM CUKUP | 30 | 318/249 | -0.94 | 31 | -5.11 | -0.35 | 8.6 | -0.51 | +0.10 | -1.52 |
| 143 | `M88` O'Neil Shakeout +3 | **40.8** | 30 | 36 | 48 | 14 | BELUM CUKUP | 24 | 104/77 | -4.27 | 31 | -1.67 | -0.11 | 8.2 | -0.65 | -0.31 | -1.03 |
| 144 | `N38X36` VCP pecah → keluar selepas DUA | **40.8** | 24 | 35 | 38 | 30 | BELUM CUKUP | 18 | 67/27 | -1.98 | 18 | -4.04 | -0.49 | 4.0 | -1.10 | – | – |
| 145 | `N56X36` RSI>50 + ADX>20 → keluar selep | **40.8** | 24 | 29 | 45 | 30 | BELUM CUKUP | 18 | 258/159 | -1.86 | 18 | -5.34 | -0.41 | 7.4 | -0.78 | – | – |
| 146 | `N33X16` Donchian20 + penapis MA200 → k | **40.8** | 20 | 25 | 41 | 30 | BELUM CUKUP | 13 | 115/58 | -4.87 | 18 | -3.60 | -0.51 | 3.5 | -0.81 | – | – |
| 147 | `N53X16` Supertrend + ADX>25 → keluar b | **40.7** | 21 | 28 | 47 | 30 | BELUM CUKUP | 16 | 127/50 | -2.54 | 18 | -4.48 | -0.41 | 6.7 | -0.23 | – | – |
| 148 | `N37X14` Gap and go → keluar bila rsi14 | **40.7** | 23 | 22 | 42 | 30 | BELUM CUKUP | 14 | 94/42 | -2.99 | 18 | -3.27 | -0.25 | 6.3 | -0.63 | – | – |
| 149 | `N51X16` BB squeeze + Supertrend → kelu | **40.6** | 17 | 33 | 27 | 30 | BELUM CUKUP | 12 | 19/4 | -2.90 | 18 | -5.33 | -0.64 | 4.5 | -1.45 | – | – |
| 150 | `M107` Golden Cross SMA50/200 | **40.4** | 28 | 33 | 47 | 18 | BELUM CUKUP | 22 | 47/14 | -1.49 | 31 | -3.76 | -0.36 | 4.6 | -0.12 | +0.77 | -0.17 |
| 151 | `N35X36` Pecah 52 minggu tinggi → kelua | **40.4** | 21 | 27 | 35 | 30 | BELUM CUKUP | 14 | 63/11 | -3.44 | 18 | -2.13 | -0.34 | 3.1 | -0.97 | – | – |
| 152 | `M50` Elder Triple Screen | **40.3** | 37 | 28 | 52 | 16 | BELUM CUKUP | 31 | 694/528 | -1.35 | 31 | -8.69 | -0.63 | 7.9 | -0.43 | +0.26 | -0.71 |
| 153 | `N45X36` Undur EMA21 cerun positif → ke | **40.3** | 21 | 28 | 46 | 30 | BELUM CUKUP | 17 | 185/106 | -2.26 | 18 | -4.10 | -0.35 | 6.1 | -0.67 | – | – |
| 154 | `N74X16` MACD atas garis isyarat (keada | **40.2** | 24 | 27 | 42 | 30 | BELUM CUKUP | 18 | 1000/810 | -1.30 | 18 | -8.42 | -0.62 | 7.3 | -1.15 | – | – |
| 155 | `N50X14` Mampat + pecah volum 1.5x → ke | **40.2** | 25 | 21 | 36 | 30 | BELUM CUKUP | 14 | 43/12 | -1.16 | 18 | -8.19 | -0.58 | 7.7 | -0.90 | – | – |
| 156 | `N119X15` 3 tutup turun berturut → ekori | **40.2** | 15 | 17 | 24 | 30 | BELUM CUKUP | 9 | 57/0 | -2.56 | 18 | -5.70 | -0.50 | 6.7 | -1.11 | – | – |
| 157 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **40.1** | 21 | 26 | 43 | 30 | BELUM CUKUP | 16 | 143/66 | -3.68 | 18 | -3.75 | -0.39 | 4.5 | -0.73 | – | – |
| 158 | `N54X16` Supertrend + RSI>50 → keluar b | **40.1** | 19 | 23 | 40 | 37 | BELUM CUKUP | 14 | 147/72 | -5.03 | 18 | -2.83 | -0.31 | 5.6 | -1.06 | – | – |
| 159 | `M136` Short/Intermediate-term Low (L | **40.0** | 28 | 37 | 50 | 17 | BELUM CUKUP | 31 | 1091/542 | -2.63 | 31 | -3.11 | -0.30 | 4.5 | -0.65 | +0.42 | -0.39 |
| 160 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **40.0** | 21 | 29 | 46 | 30 | BELUM CUKUP | 18 | 321/216 | -1.75 | 18 | -5.17 | -0.50 | 5.7 | -0.66 | – | – |
| 161 | `N42X16` Lonjakan volum 2x → keluar bil | **39.9** | 28 | 20 | 44 | 30 | BELUM CUKUP | 18 | 257/179 | -1.34 | 18 | -7.43 | -0.70 | 6.6 | -0.88 | – | – |
| 162 | `N07X36` Tiga MA tersusun → keluar sele | **39.8** | 21 | 27 | 45 | 30 | BELUM CUKUP | 18 | 183/68 | -2.50 | 18 | -4.68 | -0.59 | 4.6 | -0.57 | – | – |
| 163 | `M148` Natural Number Method | **39.7** | 31 | 41 | 47 | 9 | BELUM CUKUP | 30 | 266/225 | -2.44 | 31 | -1.88 | -0.18 | 5.4 | -1.02 | -1.58 | -3.98 |
| 164 | `M99` Three Line Break | **39.7** | 32 | 34 | 50 | 11 | BELUM CUKUP | 29 | 238/147 | -2.51 | 31 | -1.17 | -0.09 | 6.0 | -0.59 | -1.00 | -2.05 |
| 165 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **39.7** | 21 | 26 | 43 | 30 | BELUM CUKUP | 17 | 174/80 | -3.55 | 18 | -3.93 | -0.42 | 4.6 | -0.91 | – | – |
| 166 | `N57X36` ADX bangkit daripada <20 → kel | **39.7** | 19 | 25 | 39 | 30 | BELUM CUKUP | 15 | 83/27 | -4.50 | 18 | -2.64 | -0.32 | 4.4 | -0.84 | – | – |
| 167 | `N37X16` Gap and go → keluar bila super | **39.7** | 21 | 21 | 42 | 30 | BELUM CUKUP | 15 | 96/52 | -2.79 | 18 | -4.07 | -0.57 | 3.8 | -0.76 | – | – |
| 168 | `N31X36` Turtle sistem 2 → keluar selep | **39.7** | 20 | 21 | 40 | 30 | BELUM CUKUP | 14 | 115/27 | -3.55 | 18 | -4.35 | -0.44 | 4.9 | -0.78 | – | – |
| 169 | `M55` Guppy GMMA | **39.6** | 33 | 29 | 50 | 14 | BELUM CUKUP | 28 | 351/203 | -1.59 | 31 | -5.87 | -0.51 | 6.4 | -0.57 | -0.29 | -1.37 |
| 170 | `M14` Walking with the Whales | **39.5** | 38 | 24 | 51 | 16 | BELUM CUKUP | 31 | 1191/916 | -0.94 | 31 | -11.53 | -0.70 | 9.6 | -0.52 | +0.21 | -0.89 |
| 171 | `M67` Rayner Teo: Ujian Ketiga pada  | **39.5** | 34 | 32 | 44 | 5 | BELUM CUKUP | 21 | 37/28 | -2.33 | 31 | -4.27 | -0.36 | 7.5 | -0.63 | -2.68 | -2.34 |
| 172 | `N08X16` tutup>EMA20 tidak terlalu jauh | **39.5** | 20 | 29 | 41 | 30 | BELUM CUKUP | 18 | 764/578 | -1.64 | 18 | -7.39 | -0.63 | 5.8 | -1.23 | – | – |
| 173 | `N50X17` Mampat + pecah volum 1.5x → ke | **39.5** | 22 | 19 | 35 | 30 | BELUM CUKUP | 14 | 42/9 | -1.25 | 18 | -8.53 | -0.54 | 9.0 | -0.88 | – | – |
| 174 | `M134` First Kiss After Daylight (Lan | **39.4** | 25 | 31 | 49 | 15 | BELUM CUKUP | 23 | 71/41 | -2.82 | 31 | -4.86 | -0.44 | 6.1 | -0.26 | +0.09 | -0.31 |
| 175 | `N80X36` Tinggi sepanjang masa → keluar | **39.4** | 17 | 21 | 35 | 30 | BELUM CUKUP | 13 | 50/9 | -3.73 | 18 | -3.93 | -0.56 | 3.8 | -0.86 | – | – |
| 176 | `M57` Landry Trend Knockout (TKO) | **39.2** | 32 | 34 | 46 | 11 | BELUM CUKUP | 31 | 210/158 | -2.08 | 31 | -4.25 | -0.49 | 4.8 | -1.07 | -1.03 | -2.74 |
| 177 | `M152` Spike & Ledge | **39.1** | 26 | 34 | 43 | 16 | BELUM CUKUP | 25 | 69/15 | -3.33 | 31 | -2.44 | -0.20 | 5.5 | -0.59 | +0.28 | -1.55 |
| 178 | `N36X14` Pocket pivot → keluar bila rsi | **39.1** | 22 | 22 | 43 | 30 | BELUM CUKUP | 18 | 215/97 | -2.90 | 18 | -3.76 | -0.37 | 5.5 | -0.96 | – | – |
| 179 | `M66` IBD Undur Pertama ke Purata 50 | **39.0** | 33 | 27 | 50 | 14 | BELUM CUKUP | 30 | 365/219 | -1.58 | 31 | -5.39 | -0.41 | 8.2 | -0.59 | -0.33 | -1.35 |
| 180 | `M29` EMA3 + RSI75 + Stokastik | **39.0** | 37 | 28 | 44 | 5 | BELUM CUKUP | 22 | 72/40 | -1.01 | 31 | -9.05 | -0.65 | 8.9 | -0.87 | -2.70 | -3.80 |
| 181 | `M140` 猎豹出击 (Serangan Cheetah) | **39.0** | 23 | 24 | 38 | 14 | BELUM CUKUP | 16 | 48/26 | -3.08 | 31 | -6.86 | -0.73 | 5.4 | -1.18 | -0.23 | -1.19 |
| 182 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **39.0** | 18 | 22 | 44 | 30 | BELUM CUKUP | 16 | 136/62 | -4.04 | 18 | -4.62 | -0.50 | 4.6 | -0.63 | – | – |
| 183 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **38.9** | 20 | 24 | 44 | 30 | BELUM CUKUP | 18 | 299/93 | -1.91 | 18 | -6.05 | -0.37 | 8.1 | -0.79 | – | – |
| 184 | `N22X14` BB pecah atas + RSI → keluar b | **38.9** | 20 | 21 | 45 | 30 | BELUM CUKUP | 17 | 150/77 | -4.04 | 18 | -7.05 | -0.58 | 6.8 | -0.59 | – | – |
| 185 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **38.7** | 17 | 28 | 43 | 30 | BELUM CUKUP | 18 | 398/307 | -2.29 | 18 | -5.14 | -0.51 | 5.5 | -1.00 | – | – |
| 186 | `N51X36` BB squeeze + Supertrend → kelu | **38.6** | 13 | 24 | 24 | 30 | BELUM CUKUP | 12 | 19/7 | -3.87 | 18 | -6.99 | -0.82 | 5.0 | -2.07 | – | – |
| 187 | `M06` Minervini VCP Breakout | **38.5** | 27 | 32 | 47 | 10 | BELUM CUKUP | 26 | 96/61 | -3.28 | 31 | -3.92 | -0.42 | 4.9 | -0.76 | -1.22 | -1.87 |
| 188 | `N29X36` PSAR naik + tutup>MA50 → kelua | **38.4** | 18 | 22 | 41 | 30 | BELUM CUKUP | 17 | 234/129 | -2.76 | 18 | -8.18 | -0.56 | 10.0 | -1.20 | – | – |
| 189 | `M11` NR7 Breakout + Volume | **38.3** | 32 | 23 | 49 | 14 | BELUM CUKUP | 27 | 143/107 | -0.84 | 31 | -10.40 | -0.61 | 10.2 | -0.66 | -0.30 | -0.65 |
| 190 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **38.2** | 18 | 24 | 39 | 30 | BELUM CUKUP | 18 | 188/23 | -2.06 | 18 | -4.84 | -0.40 | 6.3 | -0.84 | – | – |
| 191 | `N57X16` ADX bangkit daripada <20 → kel | **38.1** | 17 | 19 | 41 | 30 | BELUM CUKUP | 16 | 82/42 | -4.83 | 18 | -4.82 | -0.54 | 5.0 | -0.81 | – | – |
| 192 | `M31` Band Walk (BB 20/2) | **37.9** | 33 | 16 | 55 | 20 | BELUM CUKUP | 27 | 408/211 | -1.43 | 31 | -5.51 | -0.34 | 9.6 | +0.05 | +0.79 | 0.08 |
| 193 | `M59` Anjakan Julat RSI | **37.9** | 21 | 20 | 44 | 3 | BELUM CUKUP | 14 | 36/24 | -5.63 | 31 | -5.04 | -0.48 | 6.0 | -0.42 | -3.13 | -1.32 |
| 194 | `N27X36` Ichimoku atas awan → keluar se | **37.8** | 17 | 20 | 41 | 30 | BELUM CUKUP | 17 | 141/55 | -3.09 | 18 | -6.48 | -0.51 | 6.8 | -1.00 | – | – |
| 195 | `M95` Nisbah Kebaharuan High 52 Ming | **37.7** | 23 | 26 | 51 | 16 | BELUM CUKUP | 25 | 140/83 | -1.89 | 31 | -8.49 | -0.68 | 7.4 | -0.37 | +0.19 | -0.76 |
| 196 | `M141` First Thrust (Landry) | **37.6** | 6 | 6 | 35 | 15 | BELUM CUKUP | 9 | 27/19 | -7.17 | 31 | -13.97 | -0.75 | 9.3 | -1.19 | – | -4.15 |
| 197 | `N39X36` NR7 kemudian pecah → keluar se | **37.4** | 5 | 5 | 31 | 30 | BELUM CUKUP | 9 | 36/12 | -5.19 | 17 | -12.06 | -0.79 | 9.5 | -1.27 | – | – |
| 198 | `N22X16` BB pecah atas + RSI → keluar b | **37.3** | 16 | 15 | 46 | 30 | BELUM CUKUP | 16 | 136/81 | -4.93 | 18 | -7.10 | -0.67 | 6.2 | -0.47 | – | – |
| 199 | `M155` Market Cycle Strategy | **37.1** | 26 | 27 | 49 | 14 | BELUM CUKUP | 31 | 878/664 | -3.59 | 31 | -4.33 | -0.37 | 6.0 | -0.80 | -0.13 | -2.09 |
| 200 | `M47` Holy Grail Raschke | **36.9** | 23 | 24 | 36 | 12 | BELUM CUKUP | 21 | 61/40 | -1.62 | 31 | -8.70 | -0.69 | 7.7 | -1.71 | -0.89 | -13.86 |
| 201 | `M125` 2-Bar Breakout | **36.8** | 26 | 26 | 49 | 12 | BELUM CUKUP | 31 | 1287/687 | -3.25 | 31 | -5.23 | -0.36 | 6.8 | -0.76 | -0.77 | -0.42 |
| 202 | `M02` MACD + SMA200 | **36.8** | 29 | 23 | 46 | 14 | BELUM CUKUP | 31 | 174/130 | -3.18 | 31 | -3.25 | -0.20 | 7.9 | -1.05 | -0.33 | -6.55 |
| 203 | `M01` Bollinger Band + RSI | **36.8** | 39 | 12 | 46 | 18 | BELUM CUKUP | 26 | 141/34 | -0.43 | 31 | -10.54 | -0.63 | 7.9 | -0.64 | +0.81 | -2.26 |
| 204 | `M101` Bulkowski: Tiga lembah menaik | **36.1** | 19 | 15 | 50 | 15 | BELUM CUKUP | 20 | 49/29 | -2.66 | 31 | -8.26 | -0.55 | 9.7 | +0.04 | -0.83 | 0.09 |
| 205 | `M79` Radge: 20% Flipper | **36.0** | 23 | 27 | 46 | 12 | BELUM CUKUP | 30 | 466/256 | -4.91 | 31 | -3.91 | -0.25 | 8.6 | -1.15 | -0.81 | -2.34 |
| 206 | `M154` HOLP (High of Low Period) | **35.9** | 19 | 22 | 44 | 13 | BELUM CUKUP | 23 | 144/53 | -2.48 | 31 | -8.60 | -0.56 | 8.9 | -0.95 | -0.55 | -3.68 |
| 207 | `N29X16` PSAR naik + tutup>MA50 → kelua | **35.8** | 12 | 18 | 40 | 30 | BELUM CUKUP | 18 | 315/217 | -2.94 | 18 | -8.55 | -0.72 | 7.3 | -1.35 | – | – |
| 208 | `N54X36` Supertrend + RSI>50 → keluar s | **35.6** | 13 | 13 | 42 | 30 | BELUM CUKUP | 17 | 236/147 | -2.57 | 18 | -11.14 | -0.78 | 9.8 | -1.12 | – | – |
| 209 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **35.3** | 10 | 18 | 44 | 30 | BELUM CUKUP | 18 | 264/112 | -2.41 | 18 | -11.04 | -0.80 | 8.5 | -0.88 | – | – |
| 210 | `M82` Arthur Hill Rotasi Sasaran 10% | **34.6** | 26 | 14 | 52 | 18 | BELUM CUKUP | 31 | 623/313 | -1.78 | 31 | -5.34 | -0.27 | 12.1 | -0.46 | +0.67 | -1.78 |
| 211 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **34.2** | 6 | 14 | 41 | 30 | BELUM CUKUP | 16 | 221/88 | -3.00 | 18 | -14.21 | -0.73 | 11.9 | -1.10 | – | – |
| 212 | `M81` Bensdorp Long Trend High Momen | **34.1** | 3 | 7 | 44 | 16 | BELUM CUKUP | 13 | 432/225 | -5.34 | 31 | -21.24 | -0.80 | 17.5 | -1.01 | +0.38 | -2.94 |
| 213 | `M161` EMA 10/21 + Supertrend (10,3) | **33.9** | 22 | 14 | 53 | 18 | BELUM CUKUP | 31 | 600/399 | -1.23 | 31 | -16.23 | -0.73 | 13.0 | -0.28 | +0.68 | -0.63 |
| 214 | `M122` Moving Momentum (ChartSchool) | **33.6** | 19 | 22 | 42 | 10 | BELUM CUKUP | 30 | 155/85 | -3.24 | 31 | -9.31 | -0.55 | 8.6 | -1.46 | -1.35 | -4.69 |
| 215 | `M147` Improved Three-Bar Pullback | **33.2** | 10 | 15 | 39 | 10 | BELUM CUKUP | 19 | 125/64 | -5.54 | 31 | -13.22 | -0.62 | 10.5 | -1.55 | -1.36 | -1.42 |
| 216 | `M123` CCI Correction (Lambert, Chart | **32.2** | 14 | 22 | 37 | 10 | BELUM CUKUP | 29 | 255/210 | -1.67 | 31 | -14.92 | -0.89 | 9.9 | -2.16 | -1.20 | -4.18 |
| 217 | `M90` Pring KST | **30.4** | 9 | 16 | 46 | 10 | BELUM CUKUP | 28 | 105/68 | -3.48 | 31 | -14.46 | -0.72 | 13.6 | -0.94 | -1.44 | -3.28 |
| 218 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 53 | 70 | 46 | 53 | GAGAL | 31 | 2538/2008 | -0.83 | 31 | +9.76 | +1.59 | 3.3 | -1.14 | -0.56 | -6.17 |
| 219 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 37 | 64 | 49 | 53 | GAGAL | 31 | 1056/800 | -2.13 | 31 | +7.29 | +1.10 | 2.3 | -0.75 | -0.60 | -1.90 |
| 220 | `M18` EMA9/21 Pullback | **30.0**⌈ | 52 | 41 | 55 | 20 | GAGAL | 31 | 550/456 | -0.58 | 31 | -5.40 | -0.55 | 5.0 | -0.05 | +1.40 | -0.15 |
| 221 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 44 | 35 | 48 | 14 | GAGAL | 27 | 173/139 | -0.84 | 31 | -6.09 | -0.63 | 6.2 | -0.78 | -0.16 | -5.71 |
| 222 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **30.0**⌈ | 41 | 30 | 53 | 15 | GAGAL | 31 | 1331/1211 | -0.24 | 31 | -8.32 | -0.66 | 7.7 | -0.31 | +0.11 | -1.93 |
| 223 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 38 | 36 | 47 | 12 | GAGAL | 31 | 729/553 | -1.21 | 31 | -5.91 | -0.53 | 5.3 | -1.02 | -0.84 | -6.17 |
| 224 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 20 | 25 | 48 | 12 | GAGAL | 29 | 573/368 | -3.16 | 31 | -6.52 | -0.44 | 7.2 | -0.86 | -0.67 | -11.01 |
| 225 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 18 | 23 | 48 | 14 | GAGAL | 31 | 626/431 | -1.51 | 31 | -10.08 | -0.68 | 7.2 | -0.84 | -0.30 | -3.18 |
| 226 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 20 | 25 | 48 | 8 | GAGAL | 26 | 101/87 | -2.09 | 31 | -8.53 | -0.58 | 8.7 | -0.79 | -1.83 | -3.44 |
| 227 | `M09` Volumatic VIDYA Pivot Retest | **28.4** | 0 | 11 | 30 | 6 | BELUM CUKUP | 19 | 51/33 | -5.17 | 31 | -18.42 | -0.97 | 11.8 | -2.37 | -2.37 | -11.85 |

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

