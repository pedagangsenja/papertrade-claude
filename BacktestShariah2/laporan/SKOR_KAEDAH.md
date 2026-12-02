# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-11-30):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 218 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-02 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-11-30; 227 kaedah; 31 hari beli langsung (rejim ON 1, OFF 30). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 227 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-23 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = -0.209 (p = 0.002). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **62.0** | 80 | 69 | 60 | 95 | BELUM CUKUP | 23 | 84/50 | +0.69 | 32 | +4.79 | +0.68 | 3.2 | +1.00 | +2.69 | 1.84 |
| 2 | `M160` Measured Move Up | **58.2** | 52 | 74 | 62 | 87 | BELUM CUKUP | 29 | 201/128 | -0.89 | 32 | +5.62 | +0.98 | 2.5 | +0.76 | +0.60 | 4.47 |
| 3 | `M48` Cooper 1-2-3-4 | **58.0** | 68 | 64 | 56 | 83 | BELUM CUKUP | 24 | 89/27 | +0.33 | 32 | +10.86 | +1.90 | 2.3 | +0.65 | -0.62 | 1.32 |
| 4 | `M151` Outside Bar Failure | **57.8** | 59 | 77 | 56 | 61 | BELUM CUKUP | 28 | 158/87 | -0.61 | 32 | +4.68 | +1.17 | 1.3 | +0.12 | -0.16 | 0.21 |
| 5 | `N202X36` RSI2<10 dalam trend naik x X36 | **57.5** | 91 | 95 | 47 | 70 | BELUM CUKUP | 8 | 113/20 | +2.15 | 12 | +3.09 | +1.46 | 1.0 | +0.46 | – | – |
| 6 | `M70` Pecahan Hari Dalam | **57.0** | 63 | 77 | 55 | 39 | BELUM CUKUP | 31 | 561/481 | -0.57 | 32 | +6.05 | +1.05 | 2.4 | -0.10 | -1.12 | -0.22 |
| 7 | `M118` Expansion Pivot (Cooper) | **56.2** | 60 | 60 | 56 | 90 | BELUM CUKUP | 23 | 111/47 | -0.49 | 32 | +5.64 | +0.68 | 3.5 | +0.51 | +1.40 | 1.53 |
| 8 | `M25` VWAP Wave (proksi harian) | **55.4** | 59 | 64 | 59 | 50 | BELUM CUKUP | 27 | 210/175 | -0.81 | 32 | +5.43 | +0.68 | 4.1 | +0.52 | +1.27 | 2.55 |
| 9 | `M74` Lulus Baharu Trend Template Mi | **55.4** | 63 | 63 | 56 | 43 | BELUM CUKUP | 31 | 119/83 | -0.61 | 32 | +3.98 | +0.54 | 3.3 | +0.16 | -0.07 | 0.25 |
| 10 | `M133` Bull Hook (Crabel) | **55.0** | 58 | 64 | 59 | 71 | BELUM CUKUP | 17 | 55/46 | -0.69 | 32 | +3.22 | +0.53 | 2.9 | +0.99 | +3.26 | 7.00 |
| 11 | `M46` Jurang Naik Boleh Beli (Buyabl | **54.3** | 57 | 74 | 50 | 68 | BELUM CUKUP | 14 | 37/27 | -1.01 | 32 | +5.51 | +1.12 | 1.7 | +0.23 | +0.53 | 0.36 |
| 12 | `M23` Breitstein Kapitulasi + Kesina | **53.9** | 58 | 56 | 61 | 46 | BELUM CUKUP | 26 | 134/110 | -0.62 | 32 | +0.26 | +0.04 | 3.4 | +0.72 | +0.38 | 2.44 |
| 13 | `N204X36` Undur RSI2, gap 2%, RSI silang | **53.3** | 66 | 90 | 46 | 70 | BELUM CUKUP | 5 | 13/1 | +0.88 | 7 | +3.26 | +1.58 | 1.0 | +1.53 | – | – |
| 14 | `N25X36` Supertrend + EMA + ADX>23 → ke | **53.1** | 53 | 65 | 49 | 70 | BELUM CUKUP | 17 | 151/66 | -0.96 | 19 | +3.43 | +0.77 | 1.8 | -0.12 | – | – |
| 15 | `M158` Doubly Adaptive Profit Targets | **53.1** | 62 | 47 | 60 | 50 | BELUM CUKUP | 28 | 409/225 | -0.31 | 32 | +2.03 | +0.19 | 4.7 | +0.52 | +1.40 | 1.07 |
| 16 | `M137` Livermore System | **52.6** | 45 | 64 | 56 | 63 | BELUM CUKUP | 29 | 197/102 | -1.47 | 32 | +5.71 | +0.97 | 2.3 | +0.09 | +0.95 | 0.15 |
| 17 | `M145` Yum-Yum Continuation | **51.3** | 43 | 61 | 55 | 57 | BELUM CUKUP | 26 | 315/113 | -1.44 | 32 | +3.50 | +0.91 | 1.6 | -0.02 | +0.65 | -0.02 |
| 18 | `M104` High Tight Flag / Power Play | **51.1** | 84 | 90 | 45 | 85 | BELUM CUKUP | 1 | 1/0 | +30.04 | 17 | +3.53 | +10.00 | 0.1 | +2.14 | – | 9.85 |
| 19 | `M51` O'Neil Cawan & Pemegang | **50.7** | 72 | 62 | 38 | 59 | BELUM CUKUP | 2 | 3/1 | +0.45 | 22 | +0.27 | +0.17 | 0.7 | +0.84 | – | 2.56 |
| 20 | `M93` Bollinger Kaedah II: %b + MFI | **50.7** | 62 | 42 | 58 | 36 | BELUM CUKUP | 27 | 277/127 | -0.10 | 32 | +0.88 | +0.09 | 4.3 | +0.36 | +1.86 | 0.48 |
| 21 | `M33` Supertrend + SMA10 | **50.6** | 37 | 57 | 57 | 87 | BELUM CUKUP | 25 | 226/127 | -1.86 | 32 | +6.09 | +0.84 | 2.8 | +0.24 | +0.51 | 1.11 |
| 22 | `M10` EMA3 + CCI + MACD | **50.1** | 41 | 59 | 53 | 56 | BELUM CUKUP | 25 | 136/78 | -1.92 | 32 | +11.30 | +1.72 | 2.6 | -0.06 | +0.26 | -0.17 |
| 23 | `M45` High 52 Minggu (George & Hwang | **50.0** | 54 | 51 | 37 | 85 | BELUM CUKUP | 1 | 2/1 | -0.20 | 21 | -0.09 | -0.05 | 0.8 | +0.89 | – | 2.12 |
| 24 | `N75X14` RSI14 < 40 tanpa penapis → kel | **49.8** | 63 | 48 | 46 | 30 | BELUM CUKUP | 17 | 404/148 | +0.77 | 19 | -2.69 | -0.28 | 4.9 | -0.65 | – | – |
| 25 | `M142` Pecahan volum dari dasar (底部放量 | **49.7** | 57 | 40 | 47 | 63 | BELUM CUKUP | 19 | 58/14 | +0.07 | 30 | +1.40 | +0.17 | 3.5 | +0.19 | – | 0.31 |
| 26 | `N75X17` RSI14 < 40 tanpa penapis → kel | **49.6** | 58 | 51 | 46 | 30 | BELUM CUKUP | 18 | 620/387 | +0.01 | 19 | +0.40 | +0.03 | 5.9 | -0.69 | – | – |
| 27 | `N201X36` MA20 silang MA50 atas MA50 x X | **49.6** | 53 | 56 | 40 | 38 | BELUM CUKUP | 10 | 33/8 | -0.19 | 12 | -0.80 | -0.11 | 3.8 | -0.07 | – | – |
| 28 | `M07` Qullamaggie Breakout | **49.3** | 31 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 32 | -0.25 | -0.21 | 0.9 | -0.22 | – | -1.12 |
| 29 | `M12` Parabolic SAR | **49.1** | 42 | 57 | 52 | 43 | BELUM CUKUP | 31 | 520/303 | -1.78 | 32 | +3.43 | +0.52 | 3.1 | -0.37 | -0.90 | -0.79 |
| 30 | `M13` Garis Trend Action/Safety Line | **49.1** | 37 | 64 | 49 | 53 | BELUM CUKUP | 31 | 1056/800 | -2.13 | 32 | +7.19 | +1.08 | 2.3 | -0.75 | -0.60 | -1.90 |
| 31 | `N53X36` Supertrend + ADX>25 → keluar s | **49.1** | 59 | 41 | 53 | 30 | BELUM CUKUP | 17 | 152/67 | -0.08 | 19 | -1.85 | -0.20 | 4.4 | +0.34 | – | – |
| 32 | `M84` Jarak purata bergerak MAD 21/2 | **48.7** | 23 | 16 | 38 | 15 | BELUM CUKUP | 1 | 58/43 | -3.52 | 21 | -6.22 | -0.71 | 7.0 | -0.19 | – | -0.44 |
| 33 | `N68X36` Bullish engulfing + EMA21 → ke | **48.6** | 51 | 50 | 48 | 30 | BELUM CUKUP | 17 | 159/50 | -0.71 | 19 | +2.06 | +0.23 | 4.5 | -0.17 | – | – |
| 34 | `M27` Price Action 4 Tiang | **48.5** | 39 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/520 | -1.30 | 32 | -4.16 | -0.81 | 3.4 | -0.26 | – | -0.92 |
| 35 | `N45X16` Undur EMA21 cerun positif → ke | **48.4** | 44 | 55 | 49 | 30 | BELUM CUKUP | 18 | 256/163 | -1.09 | 19 | +4.67 | +0.56 | 3.7 | -0.26 | – | – |
| 36 | `M131` Ross Hook (Joe Ross) | **48.3** | 49 | 50 | 56 | 22 | BELUM CUKUP | 28 | 284/163 | -1.18 | 32 | +1.47 | +0.17 | 4.4 | +0.08 | +0.50 | 0.18 |
| 37 | `M41` FW Penyatuan Mingguan | **48.1** | 53 | 31 | 46 | 46 | BELUM CUKUP | 7 | 70/14 | +0.24 | 31 | -4.77 | -0.41 | 6.2 | +0.49 | +1.98 | 0.77 |
| 38 | `M96` Momo India: Ranking Sharpe 3/6 | **48.1** | 17 | 6 | 9 | 15 | BELUM CUKUP | 1 | 6/6 | -13.71 | 21 | -8.21 | -1.00 | 7.5 | -5.92 | – | -15.55 |
| 39 | `M94` Pecutan Momentum (Chen, Yu & W | **48.1** | 5 | 9 | 19 | 15 | BELUM CUKUP | 1 | 33/0 | -10.87 | 21 | -12.16 | -0.56 | 12.4 | -0.86 | – | -2.57 |
| 40 | `M124` 'Last' Stochastic Technique (C | **48.0** | 37 | 54 | 53 | 49 | BELUM CUKUP | 30 | 469/338 | -2.07 | 32 | +4.22 | +0.48 | 3.9 | -0.24 | -0.52 | -0.59 |
| 41 | `M138` 直升机空中加油 (Helikopter isi minyak | **48.0** | 42 | 61 | 27 | 15 | BELUM CUKUP | 4 | 4/0 | -0.70 | 25 | -0.07 | -0.03 | 0.9 | -0.35 | – | -0.66 |
| 42 | `M37` Weinstein Peringkat 2 | **48.0** | 40 | 58 | 31 | 15 | BELUM CUKUP | 4 | 8/1 | -0.85 | 26 | +0.10 | +0.02 | 1.6 | -0.24 | – | -0.34 |
| 43 | `M35` Pocket Pivot Morales & Kacher | **47.9** | 57 | 42 | 55 | 20 | BELUM CUKUP | 29 | 375/327 | -0.47 | 32 | -2.55 | -0.28 | 5.9 | +0.02 | +0.73 | 0.08 |
| 44 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **47.8** | 40 | 47 | 43 | 70 | BELUM CUKUP | 18 | 744/612 | -0.74 | 19 | -1.90 | -0.23 | 3.5 | -0.95 | – | – |
| 45 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **47.8** | 40 | 50 | 38 | 37 | BELUM CUKUP | 7 | 15/3 | -0.97 | 12 | -0.33 | -0.03 | 5.2 | +0.10 | – | – |
| 46 | `M100` Bulkowski Segi Empat & Segi Ti | **47.6** | 51 | 48 | 51 | 18 | BELUM CUKUP | 20 | 71/45 | -0.71 | 32 | -0.22 | -0.03 | 3.5 | -0.05 | +0.93 | -0.22 |
| 47 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.5** | 19 | 18 | 41 | 15 | BELUM CUKUP | 2 | 73/47 | -2.60 | 31 | -8.85 | -0.79 | 8.7 | -0.11 | – | -0.30 |
| 48 | `M80` Radge Saluran Purata Bergerak  | **47.4** | 50 | 38 | 58 | 34 | BELUM CUKUP | 28 | 316/131 | -0.70 | 32 | -0.33 | -0.03 | 5.7 | +0.30 | +1.65 | 0.41 |
| 49 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **47.2** | 47 | 49 | 37 | 36 | BELUM CUKUP | 16 | 30/9 | -0.59 | 31 | -0.33 | -0.06 | 2.2 | -0.67 | – | -5.04 |
| 50 | `N64X17` Episodic pivot → keluar bila a | **47.1** | 44 | 39 | 41 | 48 | BELUM CUKUP | 11 | 57/19 | -0.89 | 19 | +1.98 | +0.24 | 3.7 | -0.40 | – | – |
| 51 | `M102` Stockbee SLTB | **47.0** | 53 | 47 | 53 | 15 | BELUM CUKUP | 30 | 483/367 | -1.07 | 32 | +0.99 | +0.08 | 6.4 | -0.25 | -0.01 | -0.58 |
| 52 | `M54` IBD Power Trend | **47.0** | 41 | 49 | 52 | 31 | BELUM CUKUP | 26 | 240/144 | -1.79 | 32 | +3.42 | +0.33 | 5.6 | -0.33 | +0.10 | -0.65 |
| 53 | `N124X15` Episodic pivot gap 8-10% → eko | **47.0** | 66 | 35 | 32 | 30 | BELUM CUKUP | 12 | 55/0 | +0.81 | 19 | +0.29 | +0.02 | 6.2 | -0.24 | – | – |
| 54 | `M30` BB Free Bar + Himpitan 50/2.5 | **46.7** | 47 | 34 | 57 | 35 | BELUM CUKUP | 22 | 231/126 | -0.97 | 32 | +0.55 | +0.05 | 6.0 | +0.34 | +0.25 | 0.64 |
| 55 | `M77` Undercut & Rally pada Purata B | **46.7** | 52 | 43 | 49 | 18 | BELUM CUKUP | 22 | 64/50 | -0.70 | 32 | -3.24 | -0.40 | 3.4 | -0.37 | +0.91 | -0.43 |
| 56 | `N25X16` Supertrend + EMA + ADX>23 → ke | **46.7** | 29 | 53 | 45 | 70 | BELUM CUKUP | 16 | 132/48 | -2.48 | 19 | +1.79 | +0.37 | 2.4 | -0.36 | – | – |
| 57 | `N65X36` Gap 4% + volum + hampir 52w →  | **46.7** | 39 | 35 | 34 | 47 | BELUM CUKUP | 7 | 34/6 | -1.26 | 19 | +0.76 | +0.10 | 3.6 | -0.53 | – | – |
| 58 | `M117` Landry Pullback (high 2 bulan) | **46.5** | 52 | 30 | 56 | 38 | BELUM CUKUP | 23 | 168/45 | -0.18 | 32 | -6.22 | -0.53 | 6.4 | +0.52 | +2.03 | 0.52 |
| 59 | `N36X36` Pocket pivot → keluar selepas  | **46.5** | 35 | 45 | 44 | 68 | BELUM CUKUP | 18 | 210/127 | -2.05 | 19 | +3.55 | +0.38 | 4.1 | -0.90 | – | – |
| 60 | `M39` Radge Pecahan Bollinger 100 ha | **46.3** | 33 | 48 | 52 | 54 | BELUM CUKUP | 26 | 256/71 | -2.44 | 32 | +2.74 | +0.42 | 2.3 | -0.19 | -0.36 | -0.36 |
| 61 | `M21` Marius 3 Persediaan (Pecahan+J | **46.3** | 31 | 49 | 39 | 19 | BELUM CUKUP | 7 | 9/5 | -1.48 | 24 | -0.98 | -0.37 | 1.9 | +0.11 | – | 0.14 |
| 62 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **46.0** | 44 | 39 | 47 | 30 | BELUM CUKUP | 18 | 692/553 | -0.38 | 19 | -5.38 | -0.41 | 5.8 | -0.53 | – | – |
| 63 | `M129` Wick Play | **46.0** | 35 | 45 | 45 | 34 | BELUM CUKUP | 13 | 33/13 | -1.93 | 32 | +1.44 | +0.25 | 2.5 | -0.09 | – | -0.26 |
| 64 | `N37X17` Gap and go → keluar bila adx14 | **45.9** | 36 | 40 | 43 | 55 | BELUM CUKUP | 15 | 96/43 | -1.65 | 19 | +2.60 | +0.31 | 3.8 | -0.56 | – | – |
| 65 | `N64X36` Episodic pivot → keluar selepa | **45.9** | 40 | 35 | 40 | 39 | BELUM CUKUP | 11 | 57/16 | -1.09 | 19 | +1.12 | +0.13 | 3.9 | -0.40 | – | – |
| 66 | `N48X36` Inside day pecah → keluar sele | **45.8** | 44 | 35 | 46 | 39 | BELUM CUKUP | 18 | 436/325 | -0.16 | 19 | -5.19 | -0.60 | 5.8 | -0.67 | – | – |
| 67 | `N119X13` 3 tutup turun berturut → kelua | **45.7** | 43 | 36 | 42 | 39 | BELUM CUKUP | 15 | 289/79 | -0.42 | 19 | -3.67 | -0.33 | 7.2 | -0.94 | – | – |
| 68 | `N06X36` Golden cross MA50/MA200 → kelu | **45.7** | 45 | 42 | 35 | 30 | BELUM CUKUP | 15 | 37/6 | -0.32 | 19 | -3.10 | -0.41 | 3.9 | -0.81 | – | – |
| 69 | `M157` Consolidation Pivot Breakout ( | **45.7** | 39 | 38 | 32 | 15 | BELUM CUKUP | 7 | 9/3 | -1.62 | 29 | -1.79 | -0.52 | 1.9 | -0.62 | – | -1.18 |
| 70 | `M128` Inventory Retracement Bar (IRB | **45.6** | 47 | 36 | 56 | 24 | BELUM CUKUP | 28 | 217/149 | -0.66 | 32 | -3.16 | -0.29 | 7.4 | +0.06 | +0.52 | 0.24 |
| 71 | `N16X13` RSI2<10 tanpa penapis → keluar | **45.6** | 48 | 37 | 37 | 30 | BELUM CUKUP | 16 | 314/10 | +0.04 | 19 | -5.30 | -0.39 | 8.3 | -0.70 | – | – |
| 72 | `M05` MACD Divergence + Pengesahan | **45.5** | 33 | 47 | 42 | 50 | BELUM CUKUP | 18 | 44/18 | -2.80 | 32 | +0.94 | +0.13 | 2.7 | -0.71 | -1.39 | -1.13 |
| 73 | `M115` Bow Tie (Landry) | **45.4** | 32 | 35 | 50 | 40 | BELUM CUKUP | 12 | 37/31 | -2.09 | 32 | -4.17 | -0.44 | 5.8 | +0.20 | -0.12 | 0.83 |
| 74 | `N42X14` Lonjakan volum 2x → keluar bil | **45.3** | 42 | 32 | 46 | 43 | BELUM CUKUP | 17 | 226/78 | -1.02 | 19 | -0.11 | -0.01 | 6.5 | -0.47 | – | – |
| 75 | `N64X16` Episodic pivot → keluar bila s | **45.3** | 37 | 33 | 41 | 37 | BELUM CUKUP | 11 | 57/22 | -1.24 | 19 | -0.02 | -0.00 | 3.3 | -0.38 | – | – |
| 76 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **45.2** | 47 | 38 | 30 | 30 | BELUM CUKUP | 13 | 146/0 | -0.16 | 19 | -3.20 | -0.41 | 4.5 | -0.48 | – | – |
| 77 | `M32` Momentum Burst | **45.1** | 48 | 29 | 52 | 26 | BELUM CUKUP | 19 | 75/50 | -0.95 | 32 | -3.60 | -0.25 | 8.8 | +0.14 | +0.76 | 0.27 |
| 78 | `N55X13` BB + RSI + ADX>20 → keluar bil | **44.9** | 55 | 37 | 29 | 30 | BELUM CUKUP | 18 | 157/0 | +0.45 | 19 | -4.87 | -0.54 | 5.8 | -0.79 | – | – |
| 79 | `M153` Range Leader | **44.8** | 49 | 38 | 52 | 17 | BELUM CUKUP | 31 | 1652/1523 | -0.48 | 32 | -3.04 | -0.23 | 8.4 | -0.42 | +0.62 | -2.50 |
| 80 | `N64X14` Episodic pivot → keluar bila r | **44.8** | 34 | 33 | 41 | 36 | BELUM CUKUP | 11 | 57/22 | -1.47 | 19 | -0.23 | -0.03 | 3.3 | -0.42 | – | – |
| 81 | `M87` IBD Tapak Menaik | **44.6** | 34 | 36 | 43 | 15 | BELUM CUKUP | 10 | 13/8 | -2.46 | 32 | -2.82 | -0.36 | 4.7 | -0.01 | – | -0.03 |
| 82 | `N65X14` Gap 4% + volum + hampir 52w →  | **44.6** | 26 | 28 | 36 | 30 | BELUM CUKUP | 7 | 34/13 | -2.13 | 19 | -1.71 | -0.20 | 3.8 | -0.65 | – | – |
| 83 | `N43X36` Undur EMA8 + penapis MA50 → ke | **44.5** | 35 | 41 | 45 | 30 | BELUM CUKUP | 18 | 331/124 | -1.34 | 19 | -1.46 | -0.20 | 3.5 | -0.77 | – | – |
| 84 | `N75X13` RSI14 < 40 tanpa penapis → kel | **44.3** | 50 | 33 | 33 | 30 | BELUM CUKUP | 17 | 216/1 | +0.14 | 19 | -5.91 | -0.51 | 6.0 | -0.56 | – | – |
| 85 | `N42X15` Lonjakan volum 2x → ekori Chan | **44.2** | 46 | 34 | 31 | 38 | BELUM CUKUP | 17 | 209/0 | -0.76 | 19 | +0.27 | +0.02 | 7.1 | -0.49 | – | – |
| 86 | `M15` Break & Retest + Henti ATR | **44.1** | 45 | 29 | 56 | 29 | BELUM CUKUP | 30 | 346/297 | -0.52 | 32 | -8.28 | -0.54 | 7.8 | +0.12 | +1.51 | 0.27 |
| 87 | `M38` Darvas Kotak | **44.1** | 19 | 23 | 35 | 32 | BELUM CUKUP | 6 | 31/1 | -2.51 | 31 | -5.67 | -0.49 | 7.2 | +0.17 | – | 0.57 |
| 88 | `M64` O'Neil Tiga Minggu Ketat | **44.1** | 19 | 21 | 27 | 15 | BELUM CUKUP | 5 | 7/3 | -5.79 | 32 | -3.85 | -0.82 | 3.3 | -1.27 | – | -13.27 |
| 89 | `M149` 3-Step Pullback | **43.9** | 40 | 39 | 56 | 17 | BELUM CUKUP | 29 | 281/113 | -1.35 | 32 | +0.42 | +0.04 | 6.7 | +0.11 | -0.08 | 0.09 |
| 90 | `N113X36` 80-20 bar (sisi beli) → keluar | **43.9** | 41 | 31 | 44 | 30 | BELUM CUKUP | 18 | 616/497 | -0.23 | 19 | -7.74 | -0.57 | 9.0 | -0.85 | – | – |
| 91 | `M120` Reversal New Highs | **43.8** | 39 | 33 | 45 | 15 | BELUM CUKUP | 14 | 20/13 | -1.41 | 32 | -3.33 | -0.51 | 3.8 | -0.06 | – | -0.28 |
| 92 | `N25X17` Supertrend + EMA + ADX>23 → ke | **43.7** | 27 | 42 | 44 | 30 | BELUM CUKUP | 15 | 125/42 | -2.60 | 19 | +0.15 | +0.02 | 3.4 | -0.46 | – | – |
| 93 | `N68X16` Bullish engulfing + EMA21 → ke | **43.6** | 34 | 34 | 47 | 30 | BELUM CUKUP | 17 | 158/68 | -1.21 | 19 | -1.96 | -0.17 | 6.8 | -0.36 | – | – |
| 94 | `N75X15` RSI14 < 40 tanpa penapis → eko | **43.6** | 48 | 32 | 30 | 30 | BELUM CUKUP | 17 | 210/0 | +0.06 | 19 | -5.91 | -0.51 | 6.0 | -0.56 | – | – |
| 95 | `M132` Ascending Scallop (Bulkowski) | **43.4** | 33 | 46 | 52 | 13 | BELUM CUKUP | 22 | 102/52 | -2.24 | 32 | +0.91 | +0.12 | 3.5 | -0.05 | -0.46 | -0.28 |
| 96 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **43.4** | 32 | 34 | 48 | 30 | BELUM CUKUP | 18 | 201/127 | -1.76 | 19 | -1.46 | -0.15 | 4.3 | -0.41 | – | – |
| 97 | `N53X17` Supertrend + ADX>25 → keluar b | **43.4** | 28 | 37 | 45 | 30 | BELUM CUKUP | 15 | 115/26 | -1.96 | 19 | -0.12 | -0.01 | 5.7 | -0.19 | – | – |
| 98 | `N113X16` 80-20 bar (sisi beli) → keluar | **43.3** | 42 | 27 | 45 | 30 | BELUM CUKUP | 18 | 656/555 | -0.03 | 19 | -8.75 | -0.61 | 9.8 | -0.77 | – | – |
| 99 | `N37X36` Gap and go → keluar selepas DU | **43.2** | 27 | 34 | 41 | 47 | BELUM CUKUP | 15 | 96/44 | -2.54 | 19 | +0.62 | +0.08 | 3.7 | -0.79 | – | – |
| 100 | `M106` DMI Wilder | **43.1** | 38 | 42 | 52 | 13 | BELUM CUKUP | 27 | 154/120 | -1.45 | 32 | -1.94 | -0.26 | 3.4 | -0.31 | -0.52 | -0.79 |
| 101 | `M150` Trend Bar Failure (Brooks) | **43.1** | 36 | 37 | 52 | 21 | BELUM CUKUP | 25 | 122/98 | -1.21 | 32 | -5.62 | -0.58 | 5.0 | -0.25 | +1.56 | -0.88 |
| 102 | `N40X16` OBV tinggi baharu + MA50 → kel | **43.1** | 44 | 21 | 51 | 30 | BELUM CUKUP | 18 | 121/61 | -0.19 | 19 | -7.34 | -0.45 | 8.6 | +0.14 | – | – |
| 103 | `N09X36` Undur EMA10 + penapis EMA50 →  | **42.9** | 29 | 37 | 44 | 30 | BELUM CUKUP | 18 | 340/141 | -1.59 | 19 | -2.49 | -0.33 | 3.6 | -0.86 | – | – |
| 104 | `M130` 多方炮 (dua lilin hijau mengapit  | **42.9** | 20 | 24 | 40 | 18 | BELUM CUKUP | 8 | 12/5 | -2.46 | 30 | -2.88 | -0.29 | 5.0 | +0.11 | – | 0.10 |
| 105 | `M49` Ichimoku (Tutup Atas Awan + Te | **42.8** | 38 | 44 | 49 | 13 | BELUM CUKUP | 31 | 397/273 | -1.94 | 32 | +1.32 | +0.12 | 4.9 | -0.76 | -0.62 | -1.07 |
| 106 | `M127` Slingshot Bullish | **42.8** | 33 | 38 | 49 | 19 | BELUM CUKUP | 21 | 115/94 | -1.78 | 32 | -5.67 | -0.59 | 5.2 | -0.55 | +1.06 | -0.66 |
| 107 | `M68` Kell Base n' Break | **42.8** | 31 | 46 | 48 | 12 | BELUM CUKUP | 19 | 66/20 | -2.14 | 32 | +0.78 | +0.10 | 3.2 | -0.04 | -0.88 | -0.19 |
| 108 | `N07X16` Tiga MA tersusun → keluar bila | **42.7** | 25 | 43 | 46 | 30 | BELUM CUKUP | 18 | 189/81 | -2.34 | 19 | -0.03 | -0.01 | 3.1 | -0.60 | – | – |
| 109 | `N42X36` Lonjakan volum 2x → keluar sel | **42.7** | 35 | 29 | 44 | 30 | BELUM CUKUP | 18 | 252/170 | -1.11 | 19 | -4.05 | -0.38 | 6.1 | -0.85 | – | – |
| 110 | `N42X17` Lonjakan volum 2x → keluar bil | **42.6** | 39 | 23 | 47 | 30 | BELUM CUKUP | 17 | 245/100 | -0.69 | 19 | -4.96 | -0.33 | 8.8 | -0.45 | – | – |
| 111 | `M04` BB Squeeze Breakout | **42.5** | 32 | 34 | 55 | 22 | BELUM CUKUP | 23 | 158/90 | -2.26 | 32 | +1.93 | +0.18 | 5.5 | +0.17 | -0.30 | 0.26 |
| 112 | `N66X36` 52w tinggi + pengesahan 1% → k | **42.5** | 23 | 28 | 36 | 42 | BELUM CUKUP | 11 | 45/7 | -2.03 | 18 | -1.57 | -0.19 | 4.2 | -0.52 | – | – |
| 113 | `M121` High 2 bull flag (Brooks) | **42.4** | 18 | 22 | 27 | 15 | BELUM CUKUP | 7 | 10/3 | -3.85 | 28 | -3.56 | -0.46 | 5.0 | -1.15 | – | -11.04 |
| 114 | `M116` 2/20 EMA Breakout (Landry) | **42.3** | 42 | 34 | 53 | 14 | BELUM CUKUP | 31 | 671/579 | -0.96 | 32 | -1.06 | -0.08 | 8.6 | -0.33 | -0.16 | -1.44 |
| 115 | `N73X13` Tutup bawah jalur bawah BB(20, | **42.3** | 40 | 29 | 33 | 30 | BELUM CUKUP | 18 | 234/1 | -0.35 | 19 | -6.98 | -0.61 | 6.8 | -0.59 | – | – |
| 116 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **42.3** | 26 | 37 | 44 | 30 | BELUM CUKUP | 17 | 330/244 | -1.88 | 19 | -3.50 | -0.40 | 4.9 | -0.89 | – | – |
| 117 | `M144` Screw Bar | **42.1** | 14 | 31 | 36 | 15 | BELUM CUKUP | 8 | 29/26 | -5.19 | 30 | -6.85 | -0.78 | 3.4 | -0.98 | – | -1.29 |
| 118 | `N08X36` tutup>EMA20 tidak terlalu jauh | **42.0** | 27 | 37 | 41 | 30 | BELUM CUKUP | 18 | 644/445 | -1.61 | 19 | -4.51 | -0.47 | 4.7 | -1.25 | – | – |
| 119 | `N76X16` Tutup > MA50 (penapis trend tu | **42.0** | 26 | 39 | 41 | 30 | BELUM CUKUP | 18 | 544/414 | -1.59 | 19 | -1.89 | -0.20 | 4.2 | -1.21 | – | – |
| 120 | `N27X16` Ichimoku atas awan → keluar bi | **41.7** | 28 | 31 | 44 | 30 | BELUM CUKUP | 18 | 239/154 | -1.43 | 19 | -4.12 | -0.43 | 5.1 | -0.86 | – | – |
| 121 | `N16X15` RSI2<10 tanpa penapis → ekori  | **41.7** | 38 | 27 | 29 | 30 | BELUM CUKUP | 16 | 286/0 | -0.20 | 19 | -9.05 | -0.58 | 10.6 | -0.75 | – | – |
| 122 | `M111` Sistem Volatiliti Wilder | **41.6** | 33 | 38 | 55 | 13 | BELUM CUKUP | 29 | 287/174 | -1.97 | 32 | +0.47 | +0.04 | 5.2 | +0.01 | -0.74 | 0.02 |
| 123 | `M105` Supertrend tulen | **41.6** | 32 | 37 | 55 | 15 | BELUM CUKUP | 27 | 396/231 | -2.14 | 32 | +0.09 | +0.01 | 6.1 | -0.01 | -0.04 | -0.03 |
| 124 | `N36X16` Pocket pivot → keluar bila sup | **41.6** | 26 | 34 | 44 | 30 | BELUM CUKUP | 18 | 218/141 | -2.24 | 19 | -0.17 | -0.02 | 4.9 | -0.81 | – | – |
| 125 | `N76X36` Tutup > MA50 (penapis trend tu | **41.5** | 26 | 33 | 44 | 30 | BELUM CUKUP | 18 | 302/159 | -1.74 | 19 | -5.19 | -0.44 | 6.6 | -0.87 | – | – |
| 126 | `M119` 180 Bullish (Cooper) | **41.4** | 35 | 31 | 51 | 19 | BELUM CUKUP | 27 | 208/113 | -1.30 | 32 | -5.56 | -0.51 | 6.4 | -0.49 | +0.99 | -1.30 |
| 127 | `M26` Garis Trend Undur 3 Sentuhan + | **41.4** | 34 | 33 | 48 | 17 | BELUM CUKUP | 25 | 105/68 | -0.90 | 32 | -5.91 | -0.58 | 5.2 | -0.59 | +0.54 | -0.80 |
| 128 | `N33X14` Donchian20 + penapis MA200 → k | **41.3** | 23 | 26 | 43 | 30 | BELUM CUKUP | 14 | 132/62 | -4.10 | 19 | -3.21 | -0.52 | 3.6 | -0.73 | – | – |
| 129 | `M44` Tapak Rata IBD | **41.3** | 19 | 36 | 32 | 15 | BELUM CUKUP | 11 | 12/8 | -3.82 | 32 | -4.62 | -0.81 | 3.9 | -1.31 | – | -20.89 |
| 130 | `M36` Turtle 55/20 | **41.1** | 33 | 33 | 54 | 16 | BELUM CUKUP | 28 | 365/231 | -1.86 | 32 | -1.70 | -0.12 | 7.9 | -0.12 | +0.26 | -0.25 |
| 131 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.1** | 31 | 41 | 49 | 12 | BELUM CUKUP | 27 | 124/63 | -3.01 | 32 | +2.20 | +0.20 | 5.4 | -0.50 | -0.71 | -1.60 |
| 132 | `N22X36` BB pecah atas + RSI → keluar s | **41.1** | 22 | 31 | 48 | 30 | BELUM CUKUP | 17 | 135/78 | -3.10 | 19 | -3.67 | -0.32 | 5.8 | -0.25 | – | – |
| 133 | `M135` 3rd Watch | **41.1** | 18 | 20 | 35 | 15 | BELUM CUKUP | 9 | 15/7 | -7.69 | 32 | -4.41 | -0.52 | 4.9 | -0.88 | – | -4.93 |
| 134 | `N45X36` Undur EMA21 cerun positif → ke | **41.0** | 22 | 32 | 46 | 30 | BELUM CUKUP | 17 | 185/106 | -2.26 | 19 | -2.27 | -0.19 | 6.0 | -0.67 | – | – |
| 135 | `N50X14` Mampat + pecah volum 1.5x → ke | **41.0** | 27 | 24 | 36 | 30 | BELUM CUKUP | 14 | 43/12 | -1.16 | 19 | -5.87 | -0.42 | 7.6 | -0.90 | – | – |
| 136 | `N124X36` Episodic pivot gap 8-10% → kel | **41.0** | 20 | 24 | 38 | 30 | BELUM CUKUP | 12 | 56/30 | -2.20 | 19 | -6.08 | -0.51 | 6.1 | -0.90 | – | – |
| 137 | `N54X16` Supertrend + RSI>50 → keluar b | **40.9** | 19 | 25 | 40 | 54 | BELUM CUKUP | 14 | 147/72 | -5.03 | 19 | -1.68 | -0.18 | 5.5 | -1.06 | – | – |
| 138 | `N74X16` MACD atas garis isyarat (keada | **40.8** | 25 | 30 | 42 | 30 | BELUM CUKUP | 18 | 1000/810 | -1.30 | 19 | -6.71 | -0.49 | 7.3 | -1.15 | – | – |
| 139 | `N33X36` Donchian20 + penapis MA200 → k | **40.8** | 19 | 26 | 42 | 30 | BELUM CUKUP | 13 | 109/54 | -3.66 | 19 | -3.98 | -0.46 | 4.4 | -0.75 | – | – |
| 140 | `N40X36` OBV tinggi baharu + MA50 → kel | **40.7** | 40 | 15 | 50 | 30 | BELUM CUKUP | 18 | 100/37 | -0.29 | 19 | -10.81 | -0.74 | 9.1 | +0.16 | – | – |
| 141 | `N37X14` Gap and go → keluar bila rsi14 | **40.7** | 23 | 23 | 42 | 30 | BELUM CUKUP | 14 | 94/42 | -2.99 | 19 | -2.79 | -0.21 | 6.2 | -0.63 | – | – |
| 142 | `N51X16` BB squeeze + Supertrend → kelu | **40.7** | 17 | 35 | 27 | 30 | BELUM CUKUP | 12 | 19/4 | -2.90 | 19 | -4.33 | -0.52 | 4.5 | -1.45 | – | – |
| 143 | `N119X15` 3 tutup turun berturut → ekori | **40.7** | 16 | 20 | 24 | 30 | BELUM CUKUP | 9 | 57/0 | -2.56 | 19 | -3.86 | -0.34 | 6.6 | -1.11 | – | – |
| 144 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **40.6** | 21 | 32 | 46 | 30 | BELUM CUKUP | 18 | 321/216 | -1.75 | 19 | -3.66 | -0.35 | 5.6 | -0.66 | – | – |
| 145 | `N56X36` RSI>50 + ADX>20 → keluar selep | **40.6** | 23 | 30 | 45 | 30 | BELUM CUKUP | 18 | 258/159 | -1.86 | 19 | -5.07 | -0.39 | 7.3 | -0.78 | – | – |
| 146 | `M91` Stochastic Pop (Bernstein/Stec | **40.6** | 29 | 20 | 51 | 25 | BELUM CUKUP | 17 | 40/34 | -3.57 | 32 | -1.79 | -0.11 | 8.8 | +0.13 | -1.32 | 0.49 |
| 147 | `M126` Hidden Smash Day (beli, Larry  | **40.6** | 21 | 30 | 37 | 15 | BELUM CUKUP | 13 | 21/11 | -2.86 | 31 | -5.21 | -0.65 | 5.3 | -0.64 | – | -0.75 |
| 148 | `M34` Carter TTM Squeeze | **40.4** | 34 | 28 | 52 | 15 | BELUM CUKUP | 25 | 111/68 | -1.55 | 32 | -3.92 | -0.31 | 6.6 | -0.13 | -0.10 | -0.32 |
| 149 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **40.4** | 23 | 28 | 44 | 30 | BELUM CUKUP | 18 | 299/93 | -1.91 | 19 | -2.51 | -0.15 | 8.0 | -0.79 | – | – |
| 150 | `N35X36` Pecah 52 minggu tinggi → kelua | **40.4** | 20 | 28 | 35 | 30 | BELUM CUKUP | 14 | 63/11 | -3.44 | 19 | -1.79 | -0.28 | 3.1 | -0.97 | – | – |
| 151 | `N33X16` Donchian20 + penapis MA200 → k | **40.4** | 18 | 24 | 41 | 30 | BELUM CUKUP | 13 | 115/58 | -4.87 | 19 | -3.77 | -0.53 | 3.6 | -0.81 | – | – |
| 152 | `M89` Chande 65sma-3cc | **40.3** | 30 | 36 | 52 | 13 | BELUM CUKUP | 27 | 226/155 | -2.43 | 32 | -1.96 | -0.18 | 6.3 | -0.29 | -0.61 | -0.87 |
| 153 | `N42X16` Lonjakan volum 2x → keluar bil | **40.3** | 28 | 22 | 44 | 30 | BELUM CUKUP | 18 | 257/179 | -1.34 | 19 | -6.29 | -0.59 | 6.6 | -0.88 | – | – |
| 154 | `N53X16` Supertrend + ADX>25 → keluar b | **40.3** | 19 | 28 | 47 | 30 | BELUM CUKUP | 16 | 127/50 | -2.54 | 19 | -4.70 | -0.44 | 6.7 | -0.23 | – | – |
| 155 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **40.2** | 20 | 27 | 43 | 30 | BELUM CUKUP | 16 | 143/66 | -3.68 | 19 | -3.05 | -0.31 | 4.5 | -0.73 | – | – |
| 156 | `N50X17` Mampat + pecah volum 1.5x → ke | **40.2** | 24 | 22 | 35 | 30 | BELUM CUKUP | 14 | 42/9 | -1.25 | 19 | -6.30 | -0.40 | 8.9 | -0.88 | – | – |
| 157 | `N38X36` VCP pecah → keluar selepas DUA | **40.1** | 21 | 33 | 38 | 30 | BELUM CUKUP | 18 | 67/27 | -1.98 | 19 | -4.75 | -0.58 | 4.0 | -1.10 | – | – |
| 158 | `M92` CCI-50 | **40.0** | 33 | 31 | 51 | 16 | BELUM CUKUP | 31 | 703/543 | -1.21 | 32 | -6.92 | -0.51 | 6.7 | -0.54 | +0.27 | -1.08 |
| 159 | `M88` O'Neil Shakeout +3 | **40.0** | 28 | 35 | 48 | 14 | BELUM CUKUP | 24 | 104/77 | -4.27 | 32 | -2.41 | -0.15 | 8.4 | -0.65 | -0.31 | -1.03 |
| 160 | `N37X16` Gap and go → keluar bila super | **40.0** | 21 | 23 | 42 | 30 | BELUM CUKUP | 15 | 96/52 | -2.79 | 19 | -3.25 | -0.46 | 3.9 | -0.76 | – | – |
| 161 | `M50` Elder Triple Screen | **39.9** | 35 | 28 | 52 | 16 | BELUM CUKUP | 31 | 694/528 | -1.35 | 32 | -8.81 | -0.63 | 8.0 | -0.43 | +0.26 | -0.71 |
| 162 | `N08X16` tutup>EMA20 tidak terlalu jauh | **39.9** | 20 | 32 | 41 | 30 | BELUM CUKUP | 18 | 764/578 | -1.64 | 19 | -5.99 | -0.51 | 5.9 | -1.23 | – | – |
| 163 | `M136` Short/Intermediate-term Low (L | **39.8** | 27 | 38 | 50 | 17 | BELUM CUKUP | 31 | 1091/542 | -2.63 | 32 | -2.89 | -0.27 | 4.6 | -0.65 | +0.42 | -0.39 |
| 164 | `N31X36` Turtle sistem 2 → keluar selep | **39.8** | 19 | 23 | 40 | 30 | BELUM CUKUP | 14 | 115/27 | -3.55 | 19 | -3.63 | -0.37 | 4.8 | -0.78 | – | – |
| 165 | `M156` Single Penetration (DiNapoli) | **39.7** | 37 | 25 | 51 | 15 | BELUM CUKUP | 30 | 318/249 | -0.94 | 32 | -6.55 | -0.45 | 8.7 | -0.51 | +0.10 | -1.52 |
| 166 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **39.7** | 20 | 27 | 43 | 30 | BELUM CUKUP | 17 | 174/80 | -3.55 | 19 | -3.41 | -0.37 | 4.5 | -0.91 | – | – |
| 167 | `M107` Golden Cross SMA50/200 | **39.6** | 25 | 31 | 47 | 18 | BELUM CUKUP | 22 | 47/14 | -1.49 | 32 | -4.50 | -0.43 | 4.7 | -0.12 | +0.77 | -0.17 |
| 168 | `M55` Guppy GMMA | **39.5** | 32 | 30 | 50 | 14 | BELUM CUKUP | 28 | 351/203 | -1.59 | 32 | -5.57 | -0.48 | 6.4 | -0.57 | -0.29 | -1.37 |
| 169 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **39.5** | 21 | 29 | 39 | 30 | BELUM CUKUP | 18 | 188/23 | -2.06 | 19 | -2.10 | -0.17 | 6.1 | -0.84 | – | – |
| 170 | `N36X14` Pocket pivot → keluar bila rsi | **39.5** | 23 | 24 | 43 | 30 | BELUM CUKUP | 18 | 215/97 | -2.90 | 19 | -2.71 | -0.27 | 5.4 | -0.96 | – | – |
| 171 | `N07X36` Tiga MA tersusun → keluar sele | **39.4** | 20 | 27 | 45 | 30 | BELUM CUKUP | 18 | 183/68 | -2.50 | 19 | -4.74 | -0.59 | 4.7 | -0.57 | – | – |
| 172 | `N80X36` Tinggi sepanjang masa → keluar | **39.4** | 16 | 22 | 35 | 30 | BELUM CUKUP | 13 | 50/9 | -3.73 | 19 | -3.49 | -0.50 | 3.8 | -0.86 | – | – |
| 173 | `M148` Natural Number Method | **39.3** | 29 | 40 | 47 | 9 | BELUM CUKUP | 30 | 266/225 | -2.44 | 32 | -1.99 | -0.19 | 5.5 | -1.02 | -1.58 | -3.98 |
| 174 | `M134` First Kiss After Daylight (Lan | **39.2** | 24 | 31 | 49 | 15 | BELUM CUKUP | 23 | 71/41 | -2.82 | 32 | -4.58 | -0.41 | 6.2 | -0.26 | +0.09 | -0.31 |
| 175 | `M67` Rayner Teo: Ujian Ketiga pada  | **39.2** | 32 | 32 | 44 | 5 | BELUM CUKUP | 21 | 37/28 | -2.33 | 32 | -4.27 | -0.36 | 7.6 | -0.63 | -2.68 | -2.34 |
| 176 | `M14` Walking with the Whales | **39.0** | 37 | 23 | 51 | 16 | BELUM CUKUP | 31 | 1191/916 | -0.94 | 32 | -11.80 | -0.72 | 9.8 | -0.52 | +0.21 | -0.89 |
| 177 | `M99` Three Line Break | **39.0** | 29 | 33 | 50 | 11 | BELUM CUKUP | 29 | 238/147 | -2.51 | 32 | -1.85 | -0.15 | 6.1 | -0.59 | -1.00 | -2.05 |
| 178 | `N57X36` ADX bangkit daripada <20 → kel | **39.0** | 17 | 23 | 39 | 30 | BELUM CUKUP | 15 | 83/27 | -4.50 | 19 | -3.29 | -0.40 | 4.5 | -0.84 | – | – |
| 179 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **38.9** | 16 | 30 | 43 | 30 | BELUM CUKUP | 18 | 398/307 | -2.29 | 19 | -4.26 | -0.43 | 5.5 | -1.00 | – | – |
| 180 | `M57` Landry Trend Knockout (TKO) | **38.8** | 31 | 34 | 46 | 11 | BELUM CUKUP | 31 | 210/158 | -2.08 | 32 | -4.28 | -0.49 | 4.8 | -1.07 | -1.03 | -2.74 |
| 181 | `N51X36` BB squeeze + Supertrend → kelu | **38.8** | 13 | 26 | 24 | 30 | BELUM CUKUP | 12 | 19/7 | -3.87 | 19 | -5.86 | -0.69 | 5.1 | -2.07 | – | – |
| 182 | `N27X36` Ichimoku atas awan → keluar se | **38.6** | 18 | 23 | 41 | 30 | BELUM CUKUP | 17 | 141/55 | -3.09 | 19 | -4.50 | -0.35 | 6.7 | -1.00 | – | – |
| 183 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **38.5** | 16 | 22 | 44 | 30 | BELUM CUKUP | 16 | 136/62 | -4.04 | 19 | -4.75 | -0.52 | 4.6 | -0.63 | – | – |
| 184 | `M11` NR7 Breakout + Volume | **38.3** | 31 | 24 | 49 | 14 | BELUM CUKUP | 27 | 143/107 | -0.84 | 32 | -9.84 | -0.57 | 10.3 | -0.66 | -0.30 | -0.65 |
| 185 | `N29X36` PSAR naik + tutup>MA50 → kelua | **38.3** | 17 | 23 | 41 | 30 | BELUM CUKUP | 17 | 234/129 | -2.76 | 19 | -7.70 | -0.53 | 9.9 | -1.20 | – | – |
| 186 | `M152` Spike & Ledge | **38.2** | 23 | 33 | 43 | 16 | BELUM CUKUP | 25 | 69/15 | -3.33 | 32 | -3.30 | -0.27 | 5.6 | -0.59 | +0.28 | -1.55 |
| 187 | `M29` EMA3 + RSI75 + Stokastik | **38.2** | 34 | 26 | 44 | 5 | BELUM CUKUP | 22 | 72/40 | -1.01 | 32 | -10.11 | -0.73 | 9.0 | -0.87 | -2.70 | -3.80 |
| 188 | `N22X14` BB pecah atas + RSI → keluar b | **38.1** | 17 | 19 | 45 | 30 | BELUM CUKUP | 17 | 150/77 | -4.04 | 19 | -7.86 | -0.65 | 6.9 | -0.59 | – | – |
| 189 | `M31` Band Walk (BB 20/2) | **38.0** | 33 | 17 | 55 | 20 | BELUM CUKUP | 27 | 408/211 | -1.43 | 32 | -4.88 | -0.30 | 9.7 | +0.05 | +0.79 | 0.08 |
| 190 | `M140` 猎豹出击 (Serangan Cheetah) | **38.0** | 20 | 21 | 38 | 14 | BELUM CUKUP | 16 | 48/26 | -3.08 | 32 | -7.99 | -0.85 | 5.6 | -1.18 | -0.23 | -1.19 |
| 191 | `M66` IBD Undur Pertama ke Purata 50 | **37.7** | 30 | 24 | 50 | 14 | BELUM CUKUP | 30 | 365/219 | -1.58 | 32 | -6.96 | -0.53 | 8.4 | -0.59 | -0.33 | -1.35 |
| 192 | `M06` Minervini VCP Breakout | **37.6** | 25 | 30 | 47 | 10 | BELUM CUKUP | 26 | 96/61 | -3.28 | 32 | -4.85 | -0.52 | 5.0 | -0.76 | -1.22 | -1.87 |
| 193 | `M59` Anjakan Julat RSI | **37.6** | 19 | 20 | 44 | 3 | BELUM CUKUP | 14 | 36/24 | -5.63 | 32 | -5.15 | -0.49 | 6.0 | -0.42 | -3.13 | -1.32 |
| 194 | `M95` Nisbah Kebaharuan High 52 Ming | **37.3** | 21 | 25 | 51 | 16 | BELUM CUKUP | 25 | 140/83 | -1.89 | 32 | -8.51 | -0.68 | 7.5 | -0.37 | +0.19 | -0.76 |
| 195 | `N57X16` ADX bangkit daripada <20 → kel | **37.2** | 14 | 17 | 41 | 30 | BELUM CUKUP | 16 | 82/42 | -4.83 | 19 | -5.51 | -0.62 | 5.2 | -0.81 | – | – |
| 196 | `M141` First Thrust (Landry) | **37.2** | 4 | 6 | 35 | 15 | BELUM CUKUP | 9 | 27/19 | -7.17 | 32 | -14.19 | -0.76 | 9.6 | -1.19 | – | -4.15 |
| 197 | `M01` Bollinger Band + RSI | **37.1** | 39 | 13 | 46 | 18 | BELUM CUKUP | 26 | 141/34 | -0.43 | 32 | -9.66 | -0.58 | 8.0 | -0.64 | +0.81 | -2.26 |
| 198 | `N22X16` BB pecah atas + RSI → keluar b | **37.0** | 14 | 15 | 46 | 30 | BELUM CUKUP | 16 | 136/81 | -4.93 | 19 | -7.05 | -0.67 | 6.4 | -0.47 | – | – |
| 199 | `M47` Holy Grail Raschke | **36.9** | 22 | 25 | 36 | 12 | BELUM CUKUP | 21 | 61/40 | -1.62 | 32 | -8.29 | -0.66 | 7.7 | -1.71 | -0.89 | -13.86 |
| 200 | `M125` 2-Bar Breakout | **36.8** | 25 | 27 | 49 | 12 | BELUM CUKUP | 31 | 1287/687 | -3.25 | 32 | -4.75 | -0.33 | 6.8 | -0.76 | -0.77 | -0.42 |
| 201 | `N39X36` NR7 kemudian pecah → keluar se | **36.5** | 2 | 4 | 31 | 30 | BELUM CUKUP | 9 | 36/12 | -5.19 | 18 | -12.92 | -0.85 | 9.7 | -1.27 | – | – |
| 202 | `M02` MACD + SMA200 | **36.2** | 27 | 22 | 46 | 14 | BELUM CUKUP | 31 | 174/130 | -3.18 | 32 | -3.46 | -0.22 | 8.1 | -1.05 | -0.33 | -6.55 |
| 203 | `M155` Market Cycle Strategy | **36.1** | 23 | 25 | 49 | 14 | BELUM CUKUP | 31 | 878/664 | -3.59 | 32 | -5.20 | -0.44 | 6.1 | -0.80 | -0.13 | -2.09 |
| 204 | `N54X36` Supertrend + RSI>50 → keluar s | **35.8** | 13 | 14 | 42 | 30 | BELUM CUKUP | 17 | 236/147 | -2.57 | 19 | -10.26 | -0.72 | 9.8 | -1.12 | – | – |
| 205 | `M101` Bulkowski: Tiga lembah menaik | **35.4** | 17 | 14 | 50 | 15 | BELUM CUKUP | 20 | 49/29 | -2.66 | 32 | -8.74 | -0.58 | 9.8 | +0.04 | -0.83 | 0.09 |
| 206 | `N29X16` PSAR naik + tutup>MA50 → kelua | **35.4** | 11 | 18 | 40 | 30 | BELUM CUKUP | 18 | 315/217 | -2.94 | 19 | -8.47 | -0.72 | 7.4 | -1.35 | – | – |
| 207 | `M79` Radge: 20% Flipper | **35.0** | 20 | 26 | 46 | 12 | BELUM CUKUP | 30 | 466/256 | -4.91 | 32 | -4.94 | -0.31 | 8.6 | -1.15 | -0.81 | -2.34 |
| 208 | `M154` HOLP (High of Low Period) | **34.8** | 16 | 20 | 44 | 13 | BELUM CUKUP | 23 | 144/53 | -2.48 | 32 | -9.79 | -0.64 | 9.0 | -0.95 | -0.55 | -3.68 |
| 209 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **34.5** | 8 | 17 | 44 | 30 | BELUM CUKUP | 18 | 264/112 | -2.41 | 19 | -11.42 | -0.83 | 8.6 | -0.88 | – | – |
| 210 | `M82` Arthur Hill Rotasi Sasaran 10% | **34.1** | 24 | 14 | 52 | 18 | BELUM CUKUP | 31 | 623/313 | -1.78 | 32 | -5.70 | -0.29 | 12.2 | -0.46 | +0.67 | -1.78 |
| 211 | `M81` Bensdorp Long Trend High Momen | **34.1** | 3 | 8 | 44 | 16 | BELUM CUKUP | 13 | 432/225 | -5.34 | 32 | -20.93 | -0.79 | 17.7 | -1.01 | +0.38 | -2.94 |
| 212 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **34.0** | 5 | 15 | 41 | 30 | BELUM CUKUP | 16 | 221/88 | -3.00 | 19 | -13.63 | -0.70 | 12.0 | -1.10 | – | – |
| 213 | `M161` EMA 10/21 + Supertrend (10,3) | **33.7** | 21 | 14 | 53 | 18 | BELUM CUKUP | 31 | 600/399 | -1.23 | 32 | -16.03 | -0.73 | 13.2 | -0.28 | +0.68 | -0.63 |
| 214 | `M122` Moving Momentum (ChartSchool) | **32.9** | 17 | 21 | 42 | 10 | BELUM CUKUP | 30 | 155/85 | -3.24 | 32 | -9.91 | -0.59 | 8.6 | -1.46 | -1.35 | -4.69 |
| 215 | `M147` Improved Three-Bar Pullback | **32.2** | 7 | 14 | 39 | 10 | BELUM CUKUP | 19 | 125/64 | -5.54 | 32 | -14.21 | -0.67 | 10.8 | -1.55 | -1.36 | -1.42 |
| 216 | `M123` CCI Correction (Lambert, Chart | **31.2** | 12 | 21 | 37 | 10 | BELUM CUKUP | 29 | 255/210 | -1.67 | 32 | -15.75 | -0.94 | 10.1 | -2.16 | -1.20 | -4.18 |
| 217 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 53 | 70 | 46 | 53 | GAGAL | 31 | 2538/2008 | -0.83 | 32 | +10.12 | +1.65 | 3.2 | -1.14 | -0.56 | -6.17 |
| 218 | `M08` SMA20 + SMA200 | **30.0**⌈ | 49 | 51 | 54 | 58 | GAGAL | 29 | 311/222 | -1.01 | 32 | -0.06 | -0.01 | 3.5 | -0.19 | +0.90 | -0.44 |
| 219 | `M18` EMA9/21 Pullback | **30.0**⌈ | 51 | 42 | 55 | 20 | GAGAL | 31 | 550/456 | -0.58 | 32 | -4.75 | -0.49 | 5.0 | -0.05 | +1.40 | -0.15 |
| 220 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 43 | 36 | 48 | 14 | GAGAL | 27 | 173/139 | -0.84 | 32 | -5.70 | -0.59 | 6.2 | -0.78 | -0.16 | -5.71 |
| 221 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **30.0**⌈ | 39 | 29 | 53 | 15 | GAGAL | 31 | 1331/1211 | -0.24 | 32 | -8.92 | -0.71 | 7.7 | -0.31 | +0.11 | -1.93 |
| 222 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 36 | 36 | 47 | 12 | GAGAL | 31 | 729/553 | -1.21 | 32 | -5.62 | -0.51 | 5.4 | -1.02 | -0.84 | -6.17 |
| 223 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 16 | 24 | 48 | 12 | GAGAL | 29 | 573/368 | -3.16 | 32 | -7.58 | -0.51 | 7.4 | -0.86 | -0.67 | -11.01 |
| 224 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 16 | 22 | 48 | 14 | GAGAL | 31 | 626/431 | -1.51 | 32 | -10.47 | -0.71 | 7.4 | -0.84 | -0.30 | -3.18 |
| 225 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 18 | 24 | 48 | 8 | GAGAL | 26 | 101/87 | -2.09 | 32 | -9.64 | -0.65 | 8.7 | -0.79 | -1.83 | -3.44 |
| 226 | `M90` Pring KST | **29.8** | 8 | 16 | 46 | 10 | BELUM CUKUP | 28 | 105/68 | -3.48 | 32 | -14.55 | -0.73 | 13.8 | -0.94 | -1.44 | -3.28 |
| 227 | `M09` Volumatic VIDYA Pivot Retest | **28.5** | 0 | 12 | 30 | 6 | BELUM CUKUP | 19 | 51/33 | -5.17 | 32 | -17.63 | -0.93 | 12.0 | -2.37 | -2.37 | -11.85 |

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

