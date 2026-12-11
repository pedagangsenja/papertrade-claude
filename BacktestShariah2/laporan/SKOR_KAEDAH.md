# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-10):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 129 · GAGAL 100 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-11 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-10; 229 kaedah; 39 hari beli langsung (rejim ON 1, OFF 38). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-12-03 lawan pulangan lorong T4 sejak itu, 229 kaedah: Spearman ρ = +0.065 (p = 0.324). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **58.9** | 62 | 68 | 58 | 90 | BELUM CUKUP | 29 | 95/61 | -0.50 | 40 | +6.11 | +0.87 | 3.2 | +0.48 | +2.70 | 0.82 |
| 2 | `M74` Lulus Baharu Trend Template Mi | **52.6** | 51 | 56 | 55 | 55 | BELUM CUKUP | 39 | 142/99 | -1.41 | 40 | +1.27 | +0.17 | 3.1 | -0.19 | -0.01 | -0.27 |
| 3 | `M104` High Tight Flag / Power Play | **52.3** | 99 | 79 | 45 | 85 | BELUM CUKUP | 2 | 2/0 | +15.27 | 25 | +2.81 | +2.37 | 0.3 | +1.95 | – | 7.06 |
| 4 | `M23` Breitstein Kapitulasi + Kesina | **51.9** | 57 | 47 | 58 | 46 | BELUM CUKUP | 33 | 150/127 | -0.99 | 40 | -2.10 | -0.31 | 3.5 | +0.32 | +0.23 | 1.02 |
| 5 | `M51` O'Neil Cawan & Pemegang | **51.8** | 100 | 68 | 40 | 85 | BELUM CUKUP | 2 | 3/1 | +3.13 | 30 | +0.79 | +0.49 | 0.7 | +1.05 | – | 3.34 |
| 6 | `N204X36` Undur RSI2, gap 2%, RSI silang | **51.7** | 59 | 60 | 42 | 70 | BELUM CUKUP | 9 | 21/5 | -0.28 | 15 | +1.82 | +0.31 | 2.3 | +0.36 | – | – |
| 7 | `M133` Bull Hook (Crabel) | **51.3** | 50 | 50 | 58 | 56 | BELUM CUKUP | 23 | 70/61 | -1.13 | 40 | -0.60 | -0.07 | 3.7 | +0.63 | +2.95 | 3.83 |
| 8 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.2** | 89 | 89 | 44 | 85 | BELUM CUKUP | 1 | 1/0 | +16.71 | 9 | +1.92 | +2.68 | 0.3 | +2.04 | – | 4.63 |
| 9 | `M151` Outside Bar Failure | **51.0** | 39 | 70 | 52 | 55 | BELUM CUKUP | 35 | 185/117 | -2.08 | 40 | +3.79 | +0.69 | 1.8 | -0.51 | -0.05 | -0.97 |
| 10 | `M48` Cooper 1-2-3-4 | **50.7** | 41 | 63 | 53 | 56 | BELUM CUKUP | 27 | 96/42 | -1.79 | 40 | +7.35 | +1.28 | 2.3 | +0.06 | -0.66 | 0.13 |
| 11 | `M46` Jurang Naik Boleh Beli (Buyabl | **50.4** | 45 | 60 | 48 | 56 | BELUM CUKUP | 18 | 44/32 | -1.88 | 40 | +1.71 | +0.35 | 1.8 | -0.19 | +0.40 | -0.28 |
| 12 | `M10` EMA3 + CCI + MACD | **50.3** | 40 | 62 | 53 | 56 | BELUM CUKUP | 33 | 181/99 | -2.70 | 40 | +9.88 | +1.50 | 2.5 | -0.31 | +0.15 | -0.76 |
| 13 | `M25` VWAP Wave (proksi harian) | **49.4** | 52 | 54 | 56 | 22 | BELUM CUKUP | 35 | 273/234 | -1.36 | 40 | +1.06 | +0.13 | 4.2 | +0.01 | +1.24 | 0.04 |
| 14 | `M07` Qullamaggie Breakout | **49.4** | 36 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 40 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 15 | `M56` Gray & Vogel Momentum Lancar ( | **48.9** | 30 | 29 | 24 | 15 | BELUM CUKUP | 1 | 5/1 | -5.25 | 9 | -2.30 | -0.35 | 4.5 | -0.63 | – | -2.15 |
| 16 | `M45` High 52 Minggu (George & Hwang | **48.8** | 28 | 39 | 36 | 85 | BELUM CUKUP | 2 | 6/1 | -1.96 | 29 | -2.18 | -0.62 | 1.2 | +0.59 | – | 1.17 |
| 17 | `M27` Price Action 4 Tiang | **48.6** | 45 | 31 | 41 | 15 | BELUM CUKUP | 2 | 545/532 | -1.38 | 40 | -4.16 | -0.81 | 3.6 | -0.66 | – | -2.03 |
| 18 | `M84` Jarak purata bergerak MAD 21/2 | **48.2** | 30 | 20 | 39 | 55 | BELUM CUKUP | 2 | 111/50 | -3.00 | 29 | -5.91 | -0.67 | 6.4 | -0.39 | – | -0.81 |
| 19 | `M33` Supertrend + SMA10 | **48.1** | 35 | 55 | 54 | 57 | BELUM CUKUP | 33 | 261/141 | -3.43 | 40 | +5.34 | +0.73 | 2.9 | -0.24 | +0.46 | -1.00 |
| 20 | `M137` Livermore System | **47.8** | 37 | 50 | 53 | 58 | BELUM CUKUP | 36 | 219/122 | -2.84 | 40 | +2.00 | +0.34 | 2.7 | -0.36 | +0.78 | -0.57 |
| 21 | `M35` Pocket Pivot Morales & Kacher | **47.7** | 61 | 43 | 53 | 17 | BELUM CUKUP | 37 | 463/410 | -0.76 | 40 | -2.00 | -0.22 | 5.7 | -0.35 | +0.55 | -1.55 |
| 22 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.7** | 27 | 17 | 38 | 15 | BELUM CUKUP | 2 | 73/50 | -3.37 | 39 | -8.85 | -0.79 | 9.3 | -0.42 | – | -0.99 |
| 23 | `M145` Yum-Yum Continuation | **47.6** | 36 | 52 | 52 | 57 | BELUM CUKUP | 31 | 337/125 | -3.27 | 40 | +1.85 | +0.46 | 1.8 | -0.45 | +0.62 | -0.34 |
| 24 | `M158` Doubly Adaptive Profit Targets | **47.5** | 46 | 48 | 57 | 24 | BELUM CUKUP | 36 | 454/266 | -1.57 | 40 | +2.53 | +0.23 | 4.4 | +0.06 | +1.41 | 0.11 |
| 25 | `M132` Ascending Scallop (Bulkowski) | **47.4** | 36 | 55 | 51 | 44 | BELUM CUKUP | 27 | 109/60 | -2.78 | 40 | +4.13 | +0.54 | 3.3 | -0.24 | -0.41 | -1.24 |
| 26 | `M96` Momo India: Ranking Sharpe 3/6 | **47.0** | 19 | 14 | 20 | 15 | BELUM CUKUP | 2 | 13/6 | -5.90 | 29 | -7.35 | -0.94 | 6.9 | -1.81 | – | -6.97 |
| 27 | `M138` 直升机空中加油 (Helikopter isi minyak | **46.9** | 36 | 50 | 27 | 30 | BELUM CUKUP | 6 | 6/0 | -2.95 | 33 | -0.41 | -0.15 | 1.0 | -0.56 | – | -1.08 |
| 28 | `M12` Parabolic SAR | **46.7** | 39 | 47 | 49 | 51 | BELUM CUKUP | 39 | 649/416 | -2.80 | 40 | -0.06 | -0.01 | 3.0 | -0.82 | -0.98 | -1.59 |
| 29 | `M124` 'Last' Stochastic Technique (C | **46.7** | 38 | 46 | 51 | 53 | BELUM CUKUP | 38 | 607/423 | -2.89 | 40 | +0.81 | +0.09 | 3.7 | -0.63 | -0.55 | -1.41 |
| 30 | `M39` Radge Pecahan Bollinger 100 ha | **46.5** | 33 | 53 | 50 | 53 | BELUM CUKUP | 33 | 277/82 | -4.36 | 40 | +4.42 | +0.68 | 2.4 | -0.60 | -0.42 | -1.05 |
| 31 | `M54` IBD Power Trend | **46.3** | 38 | 45 | 50 | 50 | BELUM CUKUP | 33 | 260/160 | -2.76 | 40 | +0.80 | +0.08 | 5.3 | -0.69 | -0.03 | -1.21 |
| 32 | `M94` Pecutan Momentum (Chen, Yu & W | **46.3** | 8 | 6 | 22 | 15 | BELUM CUKUP | 2 | 45/0 | -9.21 | 29 | -15.73 | -0.72 | 12.6 | -0.75 | – | -2.03 |
| 33 | `N37X17` Gap and go → keluar bila adx14 | **45.6** | 36 | 39 | 45 | 70 | BELUM CUKUP | 21 | 130/69 | -2.31 | 27 | +1.50 | +0.18 | 3.3 | -0.71 | – | – |
| 34 | `M37` Weinstein Peringkat 2 | **45.6** | 25 | 39 | 28 | 15 | BELUM CUKUP | 5 | 11/1 | -3.46 | 34 | -3.26 | -0.65 | 1.9 | -0.58 | – | -0.83 |
| 35 | `N42X14` Lonjakan volum 2x → keluar bil | **45.5** | 39 | 35 | 48 | 70 | BELUM CUKUP | 25 | 292/138 | -1.76 | 27 | +1.85 | +0.15 | 5.5 | -0.61 | – | – |
| 36 | `M129` Wick Play | **45.4** | 38 | 43 | 43 | 27 | BELUM CUKUP | 15 | 36/17 | -3.34 | 40 | +0.91 | +0.16 | 2.7 | -0.45 | -0.02 | -1.19 |
| 37 | `M118` Expansion Pivot (Cooper) | **44.8** | 38 | 41 | 52 | 34 | BELUM CUKUP | 30 | 126/66 | -2.86 | 40 | -0.34 | -0.03 | 5.0 | -0.25 | +1.01 | -0.78 |
| 38 | `M100` Bulkowski Segi Empat & Segi Ti | **44.8** | 44 | 40 | 49 | 17 | BELUM CUKUP | 22 | 74/48 | -1.40 | 40 | -1.39 | -0.17 | 4.0 | -0.36 | +0.47 | -1.30 |
| 39 | `M87` IBD Tapak Menaik | **44.6** | 37 | 34 | 41 | 15 | BELUM CUKUP | 10 | 13/9 | -3.50 | 40 | -3.75 | -0.48 | 4.9 | -0.27 | – | -0.64 |
| 40 | `M64` O'Neil Tiga Minggu Ketat | **44.5** | 25 | 20 | 26 | 15 | BELUM CUKUP | 5 | 7/3 | -7.21 | 40 | -4.75 | -0.84 | 3.6 | -1.38 | – | -11.35 |
| 41 | `M93` Bollinger Kaedah II: %b + MFI | **44.4** | 38 | 42 | 54 | 26 | BELUM CUKUP | 35 | 324/145 | -2.10 | 40 | +1.30 | +0.14 | 4.1 | -0.20 | +1.76 | -0.26 |
| 42 | `M131` Ross Hook (Joe Ross) | **44.3** | 40 | 45 | 54 | 17 | BELUM CUKUP | 35 | 311/181 | -2.08 | 40 | -1.02 | -0.12 | 4.3 | -0.28 | +0.56 | -0.56 |
| 43 | `N65X14` Gap 4% + volum + hampir 52w →  | **44.2** | 32 | 27 | 35 | 70 | BELUM CUKUP | 11 | 42/14 | -3.94 | 27 | -2.43 | -0.29 | 3.4 | -0.94 | – | – |
| 44 | `M157` Consolidation Pivot Breakout ( | **44.2** | 32 | 38 | 32 | 15 | BELUM CUKUP | 9 | 11/5 | -2.77 | 37 | -2.62 | -0.74 | 2.1 | -0.82 | – | -1.25 |
| 45 | `N65X36` Gap 4% + volum + hampir 52w →  | **44.0** | 31 | 27 | 34 | 70 | BELUM CUKUP | 11 | 42/6 | -3.33 | 27 | -2.50 | -0.33 | 3.2 | -0.72 | – | – |
| 46 | `M41` FW Penyatuan Mingguan | **43.8** | 26 | 24 | 42 | 23 | BELUM CUKUP | 8 | 80/16 | -2.51 | 39 | -6.59 | -0.56 | 6.4 | -0.02 | +2.06 | -0.03 |
| 47 | `N124X15` Episodic pivot gap 8-10% → eko | **43.6** | 39 | 30 | 33 | 70 | BELUM CUKUP | 18 | 68/0 | -1.69 | 27 | +0.25 | +0.02 | 5.4 | -0.32 | – | – |
| 48 | `N64X17` Episodic pivot → keluar bila a | **43.5** | 32 | 30 | 42 | 68 | BELUM CUKUP | 18 | 79/35 | -2.34 | 27 | -1.78 | -0.22 | 3.3 | -0.68 | – | – |
| 49 | `M130` 多方炮 (dua lilin hijau mengapit  | **43.5** | 36 | 26 | 40 | 15 | BELUM CUKUP | 10 | 16/5 | -2.78 | 38 | -2.45 | -0.25 | 4.7 | +0.01 | – | 0.01 |
| 50 | `N48X36` Inside day pecah → keluar sele | **43.4** | 39 | 37 | 42 | 30 | BELUM CUKUP | 26 | 584/426 | -1.36 | 27 | -1.54 | -0.14 | 6.4 | -1.24 | – | – |
| 51 | `M38` Darvas Kotak | **43.4** | 29 | 17 | 36 | 15 | BELUM CUKUP | 7 | 35/3 | -4.35 | 39 | -5.28 | -0.45 | 7.9 | -0.05 | – | -0.16 |
| 52 | `N64X14` Episodic pivot → keluar bila r | **43.1** | 33 | 28 | 41 | 66 | BELUM CUKUP | 18 | 78/28 | -3.21 | 27 | -2.69 | -0.33 | 3.2 | -0.74 | – | – |
| 53 | `M115` Bow Tie (Landry) | **43.1** | 36 | 29 | 44 | 14 | BELUM CUKUP | 13 | 39/33 | -3.20 | 40 | -7.11 | -0.67 | 6.5 | -0.49 | -0.26 | -1.93 |
| 54 | `M30` BB Free Bar + Himpitan 50/2.5 | **43.0** | 37 | 35 | 54 | 23 | BELUM CUKUP | 28 | 241/141 | -2.30 | 40 | +0.61 | +0.05 | 5.8 | -0.10 | +0.37 | -0.17 |
| 55 | `M21` Marius 3 Persediaan (Pecahan+J | **43.0** | 27 | 40 | 40 | 15 | BELUM CUKUP | 12 | 17/13 | -2.73 | 32 | -4.03 | -0.74 | 2.5 | -0.37 | – | -0.38 |
| 56 | `N64X36` Episodic pivot → keluar selepa | **42.8** | 33 | 28 | 40 | 51 | BELUM CUKUP | 18 | 78/22 | -2.94 | 27 | -2.31 | -0.27 | 3.7 | -0.68 | – | – |
| 57 | `M121` High 2 bull flag (Brooks) | **42.8** | 25 | 26 | 28 | 15 | BELUM CUKUP | 8 | 12/3 | -3.12 | 36 | -4.17 | -0.54 | 4.8 | -1.04 | – | -8.42 |
| 58 | `M117` Landry Pullback (high 2 bulan) | **42.6** | 38 | 32 | 54 | 24 | BELUM CUKUP | 29 | 192/53 | -1.83 | 40 | -4.90 | -0.41 | 6.3 | +0.08 | +1.82 | 0.08 |
| 59 | `M128` Inventory Retracement Bar (IRB | **42.5** | 44 | 34 | 52 | 17 | BELUM CUKUP | 36 | 262/209 | -1.48 | 40 | -3.58 | -0.32 | 7.3 | -0.53 | +0.42 | -1.97 |
| 60 | `M77` Undercut & Rally pada Purata B | **42.4** | 42 | 34 | 47 | 17 | BELUM CUKUP | 29 | 79/62 | -1.54 | 40 | -7.54 | -0.78 | 4.2 | -0.77 | +0.51 | -0.80 |
| 61 | `M149` 3-Step Pullback | **42.3** | 37 | 40 | 53 | 15 | BELUM CUKUP | 34 | 298/134 | -3.10 | 40 | +1.29 | +0.11 | 6.3 | -0.37 | -0.10 | -0.28 |
| 62 | `M120` Reversal New Highs | **42.3** | 36 | 29 | 42 | 15 | BELUM CUKUP | 15 | 24/17 | -2.60 | 40 | -5.43 | -0.75 | 4.2 | -0.54 | – | -2.28 |
| 63 | `M144` Screw Bar | **42.1** | 20 | 28 | 33 | 15 | BELUM CUKUP | 9 | 31/27 | -5.38 | 38 | -7.45 | -0.81 | 4.8 | -1.31 | – | -1.34 |
| 64 | `M89` Chande 65sma-3cc | **41.9** | 41 | 37 | 50 | 13 | BELUM CUKUP | 35 | 259/174 | -3.35 | 40 | -1.12 | -0.10 | 6.4 | -0.69 | -0.48 | -1.85 |
| 65 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **41.9** | 30 | 39 | 36 | 24 | BELUM CUKUP | 18 | 33/22 | -2.92 | 39 | -1.94 | -0.36 | 2.6 | -1.26 | +2.54 | -7.62 |
| 66 | `N64X16` Episodic pivot → keluar bila s | **41.9** | 30 | 26 | 40 | 52 | BELUM CUKUP | 18 | 79/27 | -3.60 | 27 | -2.92 | -0.37 | 3.1 | -0.81 | – | – |
| 67 | `M28` VWAP Separator + Kiss Pivot | **41.8** | 48 | 29 | 48 | 16 | BELUM CUKUP | 34 | 184/179 | -0.74 | 40 | -9.33 | -0.93 | 6.5 | -0.86 | +0.26 | -5.64 |
| 68 | `M153` Range Leader | **41.6** | 47 | 30 | 48 | 16 | BELUM CUKUP | 39 | 2102/1906 | -0.88 | 40 | -5.87 | -0.45 | 8.9 | -0.94 | +0.32 | -5.42 |
| 69 | `M68` Kell Base n' Break | **41.5** | 35 | 39 | 46 | 10 | BELUM CUKUP | 23 | 72/27 | -3.72 | 40 | -1.95 | -0.24 | 3.3 | -0.42 | -1.24 | -1.97 |
| 70 | `M135` 3rd Watch | **41.4** | 24 | 17 | 34 | 15 | BELUM CUKUP | 9 | 15/8 | -8.81 | 40 | -5.68 | -0.67 | 4.9 | -1.02 | – | -4.87 |
| 71 | `M105` Supertrend tulen | **41.2** | 36 | 36 | 52 | 15 | BELUM CUKUP | 35 | 503/269 | -3.58 | 40 | -0.64 | -0.05 | 6.3 | -0.47 | -0.08 | -1.23 |
| 72 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.0** | 36 | 41 | 47 | 13 | BELUM CUKUP | 35 | 184/90 | -4.52 | 40 | +2.05 | +0.19 | 5.7 | -0.96 | -0.60 | -2.93 |
| 73 | `M15` Break & Retest + Henti ATR | **40.9** | 42 | 27 | 54 | 21 | BELUM CUKUP | 38 | 460/353 | -1.30 | 40 | -8.85 | -0.57 | 8.7 | -0.30 | +1.52 | -0.63 |
| 74 | `M04` BB Squeeze Breakout | **40.9** | 36 | 30 | 54 | 15 | BELUM CUKUP | 29 | 171/100 | -3.06 | 40 | -0.86 | -0.08 | 5.4 | -0.09 | -0.11 | -0.13 |
| 75 | `M142` Pecahan volum dari dasar (底部放量 | **40.9** | 32 | 27 | 45 | 27 | BELUM CUKUP | 22 | 67/19 | -2.23 | 38 | -2.24 | -0.26 | 4.3 | -0.18 | +2.32 | -0.27 |
| 76 | `N50X14` Mampat + pecah volum 1.5x → ke | **40.9** | 34 | 26 | 41 | 30 | BELUM CUKUP | 21 | 69/30 | -1.42 | 27 | -7.44 | -0.53 | 7.2 | -0.85 | – | – |
| 77 | `N124X36` Episodic pivot gap 8-10% → kel | **40.7** | 30 | 26 | 40 | 30 | BELUM CUKUP | 19 | 71/32 | -2.54 | 27 | -6.19 | -0.52 | 6.0 | -0.92 | – | – |
| 78 | `M99` Three Line Break | **40.5** | 37 | 34 | 50 | 14 | BELUM CUKUP | 37 | 286/177 | -2.97 | 40 | -1.82 | -0.14 | 5.9 | -0.76 | -0.22 | -2.30 |
| 79 | `M111` Sistem Volatiliti Wilder | **40.5** | 36 | 35 | 52 | 12 | BELUM CUKUP | 37 | 400/207 | -3.50 | 40 | -1.76 | -0.17 | 5.7 | -0.50 | -0.69 | -1.18 |
| 80 | `M80` Radge Saluran Purata Bergerak  | **40.5** | 35 | 29 | 55 | 21 | BELUM CUKUP | 35 | 413/146 | -2.51 | 40 | -4.11 | -0.38 | 6.2 | -0.13 | +1.54 | -0.17 |
| 81 | `M127` Slingshot Bullish | **40.5** | 32 | 32 | 47 | 19 | BELUM CUKUP | 26 | 126/107 | -2.36 | 40 | -8.65 | -0.80 | 6.0 | -0.97 | +0.96 | -1.09 |
| 82 | `M36` Turtle 55/20 | **40.4** | 37 | 32 | 51 | 16 | BELUM CUKUP | 36 | 403/257 | -2.91 | 40 | -2.75 | -0.20 | 7.7 | -0.54 | +0.18 | -1.03 |
| 83 | `M34` Carter TTM Squeeze | **40.3** | 39 | 29 | 51 | 15 | BELUM CUKUP | 33 | 147/77 | -2.53 | 40 | -3.60 | -0.28 | 7.1 | -0.49 | -0.09 | -1.08 |
| 84 | `M49` Ichimoku (Tutup Atas Awan + Te | **39.8** | 38 | 33 | 47 | 13 | BELUM CUKUP | 39 | 477/342 | -2.69 | 40 | -4.56 | -0.41 | 5.2 | -1.10 | -0.45 | -1.46 |
| 85 | `M32` Momentum Burst | **39.8** | 34 | 25 | 52 | 17 | BELUM CUKUP | 26 | 89/60 | -2.09 | 40 | -6.79 | -0.48 | 9.3 | -0.19 | +0.56 | -0.30 |
| 86 | `M67` Rayner Teo: Ujian Ketiga pada  | **39.8** | 34 | 33 | 46 | 8 | BELUM CUKUP | 25 | 46/31 | -2.43 | 40 | -4.57 | -0.38 | 7.5 | -0.58 | -1.75 | -1.88 |
| 87 | `M44` Tapak Rata IBD | **39.8** | 19 | 32 | 29 | 15 | BELUM CUKUP | 13 | 15/11 | -5.71 | 40 | -9.00 | -0.93 | 4.6 | -1.83 | – | -28.80 |
| 88 | `M125` 2-Bar Breakout | **39.4** | 37 | 33 | 47 | 12 | BELUM CUKUP | 39 | 1527/771 | -4.57 | 40 | -0.82 | -0.06 | 6.5 | -1.09 | -0.78 | -0.56 |
| 89 | `M55` Guppy GMMA | **39.4** | 37 | 29 | 49 | 14 | BELUM CUKUP | 36 | 390/250 | -2.54 | 40 | -5.58 | -0.49 | 6.7 | -0.84 | -0.30 | -1.75 |
| 90 | `M126` Hidden Smash Day (beli, Larry  | **39.2** | 23 | 24 | 34 | 15 | BELUM CUKUP | 15 | 25/13 | -4.38 | 39 | -9.40 | -0.84 | 6.2 | -1.14 | – | -1.26 |
| 91 | `M134` First Kiss After Daylight (Lan | **38.8** | 34 | 26 | 49 | 14 | BELUM CUKUP | 30 | 101/52 | -3.27 | 40 | -8.43 | -0.64 | 7.2 | -0.53 | -0.15 | -0.56 |
| 92 | `M136` Short/Intermediate-term Low (L | **38.6** | 32 | 31 | 48 | 16 | BELUM CUKUP | 39 | 1293/625 | -3.81 | 40 | -5.99 | -0.57 | 4.9 | -0.93 | +0.15 | -0.51 |
| 93 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **38.5** | 40 | 22 | 52 | 16 | BELUM CUKUP | 39 | 1481/1410 | -0.34 | 40 | -12.02 | -0.96 | 8.1 | -0.55 | +0.31 | -2.94 |
| 94 | `M06` Minervini VCP Breakout | **38.3** | 34 | 29 | 46 | 10 | BELUM CUKUP | 32 | 110/68 | -3.78 | 40 | -4.99 | -0.52 | 5.8 | -0.95 | -1.33 | -2.11 |
| 95 | `M107` Golden Cross SMA50/200 | **38.3** | 26 | 30 | 43 | 17 | BELUM CUKUP | 26 | 58/18 | -4.44 | 40 | -5.24 | -0.50 | 4.9 | -0.69 | +0.62 | -0.95 |
| 96 | `N42X36` Lonjakan volum 2x → keluar sel | **38.3** | 26 | 24 | 43 | 30 | BELUM CUKUP | 26 | 330/213 | -1.97 | 27 | -7.07 | -0.66 | 6.0 | -1.17 | – | – |
| 97 | `M05` MACD Divergence + Pengesahan | **38.2** | 30 | 28 | 37 | 9 | BELUM CUKUP | 22 | 50/23 | -5.33 | 40 | -6.60 | -0.60 | 4.3 | -1.45 | -1.48 | -2.19 |
| 98 | `M88` O'Neil Shakeout +3 | **38.1** | 32 | 28 | 47 | 11 | BELUM CUKUP | 31 | 151/104 | -4.80 | 40 | -7.06 | -0.41 | 9.9 | -1.04 | -0.98 | -1.49 |
| 99 | `M57` Landry Trend Knockout (TKO) | **37.8** | 35 | 26 | 46 | 13 | BELUM CUKUP | 37 | 241/188 | -2.48 | 40 | -7.46 | -0.85 | 5.0 | -1.19 | -0.65 | -2.76 |
| 100 | `M150` Trend Bar Failure (Brooks) | **37.6** | 27 | 27 | 47 | 18 | BELUM CUKUP | 32 | 158/127 | -2.03 | 40 | -10.48 | -0.89 | 5.8 | -1.02 | +0.86 | -3.59 |
| 101 | `M152` Spike & Ledge | **37.6** | 26 | 30 | 42 | 16 | BELUM CUKUP | 30 | 88/16 | -4.61 | 40 | -4.57 | -0.37 | 5.8 | -0.83 | +0.27 | -1.87 |
| 102 | `M140` 猎豹出击 (Serangan Cheetah) | **37.5** | 30 | 21 | 41 | 12 | BELUM CUKUP | 23 | 59/34 | -3.05 | 40 | -8.19 | -0.80 | 6.4 | -1.18 | -0.74 | -1.06 |
| 103 | `M95` Nisbah Kebaharuan High 52 Ming | **37.1** | 28 | 23 | 50 | 15 | BELUM CUKUP | 30 | 156/92 | -2.65 | 40 | -9.69 | -0.74 | 8.4 | -0.63 | -0.03 | -1.15 |
| 104 | `N40X16` OBV tinggi baharu + MA50 → kel | **37.1** | 21 | 22 | 48 | 30 | BELUM CUKUP | 26 | 188/95 | -2.56 | 27 | -8.33 | -0.51 | 8.4 | -0.49 | – | – |
| 105 | `M91` Stochastic Pop (Bernstein/Stec | **36.9** | 34 | 15 | 49 | 9 | BELUM CUKUP | 23 | 46/37 | -4.06 | 40 | -4.59 | -0.26 | 10.3 | -0.25 | -1.51 | -0.81 |
| 106 | `M116` 2/20 EMA Breakout (Landry) | **36.8** | 32 | 24 | 49 | 14 | BELUM CUKUP | 39 | 839/673 | -1.62 | 40 | -7.53 | -0.48 | 9.6 | -0.82 | -0.30 | -3.31 |
| 107 | `M29` EMA3 + RSI75 + Stokastik | **36.5** | 30 | 22 | 42 | 7 | BELUM CUKUP | 25 | 76/57 | -2.32 | 40 | -11.37 | -0.85 | 9.1 | -1.20 | -2.22 | -4.12 |
| 108 | `M50` Elder Triple Screen | **36.3** | 30 | 24 | 49 | 15 | BELUM CUKUP | 39 | 847/660 | -2.00 | 40 | -11.39 | -0.82 | 8.3 | -0.85 | +0.02 | -1.34 |
| 109 | `M156` Single Penetration (DiNapoli) | **36.2** | 33 | 20 | 48 | 16 | BELUM CUKUP | 38 | 396/319 | -1.46 | 40 | -10.49 | -0.62 | 10.1 | -0.97 | +0.32 | -2.56 |
| 110 | `M59` Anjakan Julat RSI | **36.1** | 24 | 15 | 42 | 3 | BELUM CUKUP | 17 | 40/26 | -6.52 | 40 | -7.64 | -0.69 | 6.7 | -0.75 | -3.12 | -2.06 |
| 111 | `M155` Market Cycle Strategy | **35.8** | 29 | 22 | 48 | 14 | BELUM CUKUP | 39 | 1176/758 | -4.03 | 40 | -7.25 | -0.59 | 6.4 | -0.99 | -0.17 | -2.56 |
| 112 | `M119` 180 Bullish (Cooper) | **35.8** | 24 | 22 | 48 | 17 | BELUM CUKUP | 33 | 253/158 | -2.73 | 40 | -12.31 | -0.81 | 7.8 | -0.93 | +0.47 | -2.37 |
| 113 | `M141` First Thrust (Landry) | **35.8** | 14 | 4 | 34 | 15 | BELUM CUKUP | 12 | 41/23 | -6.73 | 40 | -14.86 | -0.79 | 11.0 | -1.48 | – | -4.23 |
| 114 | `M154` HOLP (High of Low Period) | **35.1** | 25 | 22 | 44 | 11 | BELUM CUKUP | 31 | 175/69 | -3.96 | 40 | -8.90 | -0.58 | 8.8 | -1.19 | -1.16 | -3.93 |
| 115 | `N40X36` OBV tinggi baharu + MA50 → kel | **35.0** | 20 | 15 | 47 | 30 | BELUM CUKUP | 26 | 152/52 | -2.96 | 27 | -11.43 | -0.79 | 10.0 | -0.41 | – | – |
| 116 | `M82` Arthur Hill Rotasi Sasaran 10% | **34.9** | 32 | 16 | 50 | 17 | BELUM CUKUP | 39 | 673/365 | -2.55 | 40 | -4.43 | -0.23 | 12.0 | -0.70 | +0.63 | -2.48 |
| 117 | `M66` IBD Undur Pertama ke Purata 50 | **34.9** | 28 | 20 | 48 | 12 | BELUM CUKUP | 38 | 431/294 | -2.54 | 40 | -9.43 | -0.69 | 9.2 | -0.99 | -0.68 | -1.99 |
| 118 | `M31` Band Walk (BB 20/2) | **34.8** | 29 | 14 | 53 | 18 | BELUM CUKUP | 34 | 447/280 | -2.40 | 40 | -7.24 | -0.44 | 10.4 | -0.37 | +0.81 | -0.59 |
| 119 | `M11` NR7 Breakout + Volume | **34.7** | 26 | 19 | 47 | 14 | BELUM CUKUP | 35 | 175/129 | -1.42 | 40 | -12.48 | -0.73 | 11.1 | -1.03 | -0.19 | -0.97 |
| 120 | `M26` Garis Trend Undur 3 Sentuhan + | **34.7** | 21 | 21 | 46 | 16 | BELUM CUKUP | 31 | 119/87 | -1.88 | 40 | -11.27 | -0.92 | 6.3 | -1.02 | +0.38 | -1.32 |
| 121 | `M101` Bulkowski: Tiga lembah menaik | **34.7** | 24 | 12 | 50 | 11 | BELUM CUKUP | 24 | 56/31 | -3.09 | 40 | -11.92 | -0.71 | 10.9 | -0.08 | -1.11 | -0.16 |
| 122 | `M01` Bollinger Band + RSI | **34.1** | 31 | 10 | 47 | 17 | BELUM CUKUP | 29 | 144/67 | -1.31 | 40 | -11.05 | -0.66 | 8.3 | -0.78 | +0.51 | -2.43 |
| 123 | `M122` Moving Momentum (ChartSchool) | **33.8** | 26 | 21 | 41 | 13 | BELUM CUKUP | 38 | 247/121 | -3.93 | 40 | -10.94 | -0.65 | 8.7 | -1.75 | -0.60 | -4.88 |
| 124 | `M81` Bensdorp Long Trend High Momen | **33.8** | 4 | 5 | 42 | 16 | BELUM CUKUP | 13 | 431/244 | -6.50 | 40 | -23.88 | -0.90 | 18.7 | -1.21 | +0.39 | -3.13 |
| 125 | `M79` Radge: 20% Flipper | **32.2** | 22 | 18 | 44 | 12 | BELUM CUKUP | 38 | 637/299 | -5.93 | 40 | -11.15 | -0.70 | 8.8 | -1.45 | -0.80 | -2.80 |
| 126 | `M147` Improved Three-Bar Pullback | **30.5** | 10 | 11 | 38 | 11 | BELUM CUKUP | 25 | 197/67 | -5.92 | 40 | -18.96 | -0.84 | 12.8 | -1.85 | -0.95 | -1.56 |
| 127 | `M161` EMA 10/21 + Supertrend (10,3) | **30.1** | 15 | 13 | 50 | 17 | BELUM CUKUP | 39 | 688/470 | -2.09 | 40 | -18.25 | -0.83 | 14.2 | -0.69 | +0.65 | -1.42 |
| 128 | `N202X36` RSI2<10 dalam trend naik x X36 | **30.0**⌈ | 59 | 80 | 46 | 70 | GAGAL | 16 | 143/34 | -0.48 | 20 | +4.70 | +1.66 | 1.5 | -0.19 | – | – |
| 129 | `M70` Pecahan Hari Dalam | **30.0**⌈ | 57 | 56 | 51 | 40 | GAGAL | 39 | 669/597 | -1.02 | 40 | +0.82 | +0.11 | 3.0 | -0.57 | -1.00 | -1.20 |
| 130 | `M160` Measured Move Up | **30.0**⌈ | 42 | 56 | 59 | 84 | GAGAL | 36 | 218/180 | -1.61 | 40 | +0.92 | +0.16 | 2.7 | +0.35 | -0.41 | 1.79 |
| 131 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 39 | 66 | 48 | 54 | GAGAL | 39 | 1375/1001 | -2.79 | 40 | +8.99 | +1.36 | 2.2 | -1.02 | -0.35 | -2.44 |
| 132 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 50 | 51 | 43 | 53 | GAGAL | 39 | 3066/2792 | -1.11 | 40 | +1.60 | +0.18 | 3.9 | -1.52 | -0.65 | -8.41 |
| 133 | `N45X16` Undur EMA21 cerun positif → ke | **30.0**⌈ | 35 | 62 | 48 | 70 | GAGAL | 26 | 480/275 | -1.91 | 27 | +6.93 | +0.83 | 3.1 | -0.57 | – | – |
| 134 | `N25X36` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 38 | 56 | 47 | 70 | GAGAL | 25 | 206/107 | -2.74 | 27 | +1.91 | +0.43 | 1.7 | -0.68 | – | – |
| 135 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 44 | 46 | 41 | 70 | GAGAL | 26 | 1119/983 | -0.93 | 27 | -2.80 | -0.32 | 3.3 | -1.36 | – | – |
| 136 | `N68X36` Bullish engulfing + EMA21 → ke | **30.0**⌈ | 36 | 50 | 46 | 70 | GAGAL | 25 | 263/105 | -2.86 | 27 | +2.53 | +0.28 | 3.9 | -0.74 | – | – |
| 137 | `N36X36` Pocket pivot → keluar selepas  | **30.0**⌈ | 37 | 50 | 42 | 70 | GAGAL | 26 | 391/215 | -2.71 | 27 | +3.71 | +0.39 | 3.6 | -1.27 | – | – |
| 138 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 35 | 53 | 41 | 70 | GAGAL | 18 | 60/13 | -2.70 | 20 | +3.06 | +0.41 | 3.7 | -0.46 | – | – |
| 139 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 58 | 30 | 47 | 46 | GAGAL | 25 | 455/297 | +0.55 | 27 | -6.64 | -0.70 | 4.5 | -0.70 | – | – |
| 140 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **30.0**⌈ | 37 | 49 | 40 | 70 | GAGAL | 13 | 29/5 | -1.82 | 20 | -0.13 | -0.01 | 4.1 | -0.05 | – | – |
| 141 | `M102` Stockbee SLTB | **30.0**⌈ | 47 | 44 | 51 | 22 | GAGAL | 38 | 560/449 | -1.70 | 40 | -0.77 | -0.07 | 6.1 | -0.63 | -0.15 | -1.30 |
| 142 | `M08` SMA20 + SMA200 | **30.0**⌈ | 43 | 32 | 51 | 58 | GAGAL | 37 | 370/315 | -1.47 | 40 | -5.25 | -0.98 | 3.4 | -0.59 | +0.67 | -1.29 |
| 143 | `N75X17` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 49 | 33 | 46 | 32 | GAGAL | 26 | 710/532 | -0.47 | 27 | -5.74 | -0.44 | 5.8 | -0.81 | – | – |
| 144 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 34 | 40 | 44 | 70 | GAGAL | 24 | 178/55 | -4.09 | 27 | -1.15 | -0.24 | 2.3 | -0.81 | – | – |
| 145 | `N37X36` Gap and go → keluar selepas DU | **30.0**⌈ | 36 | 36 | 42 | 70 | GAGAL | 22 | 128/58 | -3.13 | 27 | +0.33 | +0.04 | 3.3 | -0.93 | – | – |
| 146 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 34 | 38 | 42 | 70 | GAGAL | 26 | 427/204 | -3.16 | 27 | -2.09 | -0.28 | 3.4 | -1.26 | – | – |
| 147 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **30.0**⌈ | 41 | 36 | 44 | 30 | GAGAL | 26 | 1045/925 | -0.77 | 27 | -8.12 | -0.60 | 5.9 | -1.03 | – | – |
| 148 | `M18` EMA9/21 Pullback | **30.0**⌈ | 47 | 29 | 53 | 20 | GAGAL | 39 | 683/607 | -0.88 | 40 | -10.63 | -1.00 | 5.7 | -0.40 | +1.45 | -1.14 |
| 149 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 33 | 36 | 42 | 52 | GAGAL | 26 | 402/177 | -3.25 | 27 | -2.62 | -0.36 | 3.2 | -1.21 | – | – |
| 150 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 29 | 39 | 44 | 60 | GAGAL | 26 | 599/443 | -1.93 | 27 | -2.12 | -0.20 | 4.9 | -1.06 | – | – |
| 151 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 34 | 41 | 40 | 30 | GAGAL | 26 | 1201/941 | -1.73 | 27 | -3.10 | -0.34 | 4.5 | -1.53 | – | – |
| 152 | `N22X36` BB pecah atas + RSI → keluar s | **30.0**⌈ | 34 | 35 | 48 | 30 | GAGAL | 25 | 223/113 | -3.57 | 27 | -2.41 | -0.21 | 5.6 | -0.53 | – | – |
| 153 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 33 | 39 | 44 | 30 | GAGAL | 25 | 570/405 | -2.04 | 27 | -3.26 | -0.38 | 4.7 | -1.05 | – | – |
| 154 | `N68X16` Bullish engulfing + EMA21 → ke | **30.0**⌈ | 34 | 34 | 46 | 30 | GAGAL | 25 | 270/126 | -2.41 | 27 | -1.59 | -0.13 | 6.4 | -0.78 | – | – |
| 155 | `N53X36` Supertrend + ADX>25 → keluar s | **30.0**⌈ | 32 | 32 | 50 | 30 | GAGAL | 25 | 194/104 | -2.04 | 27 | -4.84 | -0.49 | 5.1 | -0.27 | – | – |
| 156 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 34 | 33 | 46 | 33 | GAGAL | 26 | 288/183 | -2.90 | 27 | -2.89 | -0.30 | 4.2 | -0.85 | – | – |
| 157 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 34 | 35 | 42 | 30 | GAGAL | 26 | 468/275 | -2.79 | 27 | -4.17 | -0.36 | 6.2 | -1.23 | – | – |
| 158 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 35 | 34 | 41 | 30 | GAGAL | 26 | 2136/1836 | -1.24 | 27 | -6.36 | -0.47 | 7.0 | -1.43 | – | – |
| 159 | `M14` Walking with the Whales | **30.0**⌈ | 42 | 28 | 48 | 15 | GAGAL | 39 | 1387/1113 | -1.53 | 40 | -7.38 | -0.47 | 10.0 | -0.92 | +0.12 | -1.43 |
| 160 | `N45X36` Undur EMA21 cerun positif → ke | **30.0**⌈ | 32 | 33 | 44 | 30 | GAGAL | 25 | 331/151 | -3.06 | 27 | -2.87 | -0.25 | 5.9 | -0.96 | – | – |
| 161 | `N33X36` Donchian20 + penapis MA200 → k | **30.0**⌈ | 33 | 32 | 43 | 30 | GAGAL | 21 | 160/61 | -4.21 | 27 | -2.29 | -0.27 | 4.5 | -0.89 | – | – |
| 162 | `N53X17` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 30 | 29 | 45 | 49 | GAGAL | 23 | 147/51 | -3.37 | 27 | -2.94 | -0.27 | 5.2 | -0.59 | – | – |
| 163 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 31 | 34 | 40 | 30 | GAGAL | 26 | 1476/1202 | -1.50 | 27 | -5.67 | -0.51 | 5.7 | -1.45 | – | – |
| 164 | `N25X17` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 29 | 28 | 44 | 48 | GAGAL | 23 | 164/70 | -3.75 | 27 | -4.30 | -0.59 | 3.1 | -0.83 | – | – |
| 165 | `N113X36` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 35 | 26 | 43 | 30 | GAGAL | 26 | 970/714 | -1.12 | 27 | -8.58 | -0.64 | 8.9 | -1.15 | – | – |
| 166 | `M106` DMI Wilder | **30.0**⌈ | 33 | 32 | 47 | 14 | GAGAL | 35 | 213/176 | -2.41 | 40 | -5.53 | -0.73 | 3.7 | -1.03 | -0.22 | -2.41 |
| 167 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 29 | 26 | 40 | 59 | GAGAL | 25 | 410/225 | -3.36 | 27 | -6.65 | -0.46 | 9.2 | -1.49 | – | – |
| 168 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 28 | 30 | 45 | 30 | GAGAL | 26 | 279/124 | -3.37 | 27 | -3.51 | -0.59 | 3.1 | -0.93 | – | – |
| 169 | `N36X14` Pocket pivot → keluar bila rsi | **30.0**⌈ | 29 | 24 | 43 | 66 | GAGAL | 26 | 399/174 | -3.32 | 27 | -4.87 | -0.48 | 4.8 | -1.18 | – | – |
| 170 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 30 | 31 | 42 | 30 | GAGAL | 26 | 939/746 | -1.51 | 27 | -6.47 | -0.70 | 4.4 | -1.33 | – | – |
| 171 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 31 | 32 | 36 | 30 | GAGAL | 26 | 93/42 | -3.67 | 27 | -4.88 | -0.59 | 4.5 | -1.56 | – | – |
| 172 | `N33X14` Donchian20 + penapis MA200 → k | **30.0**⌈ | 31 | 26 | 44 | 30 | GAGAL | 22 | 201/82 | -4.32 | 27 | -4.33 | -0.71 | 3.7 | -0.89 | – | – |
| 173 | `N42X17` Lonjakan volum 2x → keluar bil | **30.0**⌈ | 30 | 22 | 47 | 53 | GAGAL | 25 | 312/164 | -1.80 | 27 | -5.52 | -0.37 | 7.8 | -0.67 | – | – |
| 174 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 30 | 27 | 42 | 30 | GAGAL | 25 | 210/70 | -3.74 | 27 | -4.09 | -0.32 | 6.3 | -1.08 | – | – |
| 175 | `N36X16` Pocket pivot → keluar bila sup | **30.0**⌈ | 27 | 30 | 42 | 30 | GAGAL | 26 | 417/233 | -2.91 | 27 | -4.09 | -0.37 | 5.2 | -1.23 | – | – |
| 176 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 29 | 26 | 45 | 30 | GAGAL | 24 | 205/106 | -3.79 | 27 | -4.56 | -0.47 | 4.2 | -0.91 | – | – |
| 177 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 36 | 27 | 45 | 12 | GAGAL | 39 | 862/749 | -1.47 | 40 | -10.92 | -0.83 | 6.6 | -1.29 | -0.80 | -6.79 |
| 178 | `N51X16` BB squeeze + Supertrend → kelu | **30.0**⌈ | 29 | 33 | 33 | 30 | GAGAL | 18 | 35/6 | -2.29 | 27 | -5.68 | -0.69 | 4.4 | -1.10 | – | – |
| 179 | `N113X16` 80-20 bar (sisi beli) → keluar | **30.0**⌈ | 33 | 22 | 44 | 30 | GAGAL | 26 | 1036/778 | -0.94 | 27 | -11.06 | -0.77 | 9.6 | -1.09 | – | – |
| 180 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 27 | 27 | 43 | 30 | GAGAL | 25 | 304/160 | -3.66 | 27 | -4.68 | -0.50 | 4.4 | -1.09 | – | – |
| 181 | `N37X14` Gap and go → keluar bila rsi14 | **30.0**⌈ | 30 | 22 | 44 | 37 | GAGAL | 21 | 125/60 | -3.35 | 27 | -4.41 | -0.33 | 5.8 | -0.73 | – | – |
| 182 | `N51X36` BB squeeze + Supertrend → kelu | **30.0**⌈ | 28 | 30 | 33 | 30 | GAGAL | 18 | 36/10 | -2.63 | 27 | -5.56 | -0.65 | 4.9 | -1.31 | – | – |
| 183 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 27 | 21 | 41 | 61 | GAGAL | 22 | 261/75 | -5.17 | 27 | -5.68 | -0.61 | 5.2 | -1.19 | – | – |
| 184 | `N66X36` 52w tinggi + pengesahan 1% → k | **30.0**⌈ | 26 | 22 | 36 | 66 | GAGAL | 17 | 56/9 | -3.93 | 26 | -4.31 | -0.52 | 3.9 | -0.79 | – | – |
| 185 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 24 | 28 | 42 | 30 | GAGAL | 26 | 494/369 | -2.27 | 27 | -7.16 | -0.54 | 7.3 | -1.26 | – | – |
| 186 | `N33X16` Donchian20 + penapis MA200 → k | **30.0**⌈ | 28 | 22 | 42 | 30 | GAGAL | 21 | 172/67 | -5.24 | 27 | -4.52 | -0.63 | 3.9 | -0.98 | – | – |
| 187 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 27 | 21 | 43 | 30 | GAGAL | 24 | 207/66 | -4.76 | 27 | -6.08 | -0.66 | 5.1 | -0.92 | – | – |
| 188 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 24 | 23 | 44 | 32 | GAGAL | 26 | 390/175 | -3.23 | 27 | -6.28 | -0.38 | 7.3 | -1.06 | – | – |
| 189 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 22 | 26 | 43 | 30 | GAGAL | 26 | 686/511 | -2.12 | 27 | -7.13 | -0.66 | 6.4 | -1.17 | – | – |
| 190 | `M02` MACD + SMA200 | **30.0**⌈ | 33 | 20 | 45 | 14 | GAGAL | 39 | 255/163 | -3.26 | 40 | -6.07 | -0.36 | 9.6 | -1.36 | -0.20 | -7.00 |
| 191 | `N31X36` Turtle sistem 2 → keluar selep | **30.0**⌈ | 26 | 21 | 39 | 32 | GAGAL | 21 | 140/36 | -5.25 | 27 | -4.81 | -0.49 | 4.5 | -1.07 | – | – |
| 192 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 25 | 20 | 45 | 30 | GAGAL | 26 | 256/90 | -3.84 | 27 | -7.10 | -0.79 | 5.3 | -0.89 | – | – |
| 193 | `N42X15` Lonjakan volum 2x → ekori Chan | **30.0**⌈ | 28 | 19 | 30 | 60 | GAGAL | 25 | 259/0 | -3.65 | 27 | -5.80 | -0.43 | 6.9 | -0.72 | – | – |
| 194 | `N37X16` Gap and go → keluar bila super | **30.0**⌈ | 27 | 18 | 43 | 30 | GAGAL | 22 | 126/64 | -3.41 | 27 | -5.15 | -0.73 | 4.0 | -0.91 | – | – |
| 195 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 25 | 22 | 37 | 30 | GAGAL | 21 | 78/18 | -4.48 | 27 | -3.65 | -0.57 | 3.5 | -1.12 | – | – |
| 196 | `N57X36` ADX bangkit daripada <20 → kel | **30.0**⌈ | 28 | 18 | 39 | 30 | GAGAL | 22 | 98/34 | -5.67 | 27 | -4.94 | -0.60 | 4.9 | -1.07 | – | – |
| 197 | `N57X16` ADX bangkit daripada <20 → kel | **30.0**⌈ | 26 | 18 | 40 | 30 | GAGAL | 23 | 100/44 | -5.60 | 27 | -5.11 | -0.56 | 5.9 | -1.09 | – | – |
| 198 | `N53X16` Supertrend + ADX>25 → keluar b | **30.0**⌈ | 22 | 19 | 44 | 30 | GAGAL | 24 | 166/59 | -3.88 | 27 | -9.14 | -0.78 | 7.7 | -0.73 | – | – |
| 199 | `M148` Natural Number Method | **30.0**⌈ | 23 | 27 | 43 | 10 | GAGAL | 38 | 309/278 | -2.89 | 40 | -11.30 | -0.63 | 7.9 | -1.57 | -1.39 | -5.71 |
| 200 | `M92` CCI-50 | **30.0**⌈ | 22 | 22 | 48 | 15 | GAGAL | 39 | 845/665 | -1.95 | 40 | -12.59 | -0.75 | 8.3 | -1.02 | +0.02 | -1.91 |
| 201 | `N22X14` BB pecah atas + RSI → keluar b | **30.0**⌈ | 24 | 17 | 44 | 30 | GAGAL | 25 | 246/110 | -4.74 | 27 | -9.04 | -0.74 | 7.3 | -0.96 | – | – |
| 202 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 22 | 22 | 48 | 14 | GAGAL | 39 | 765/557 | -2.03 | 40 | -9.23 | -0.62 | 7.9 | -0.97 | -0.33 | -3.49 |
| 203 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 26 | 18 | 36 | 30 | GAGAL | 20 | 67/15 | -4.87 | 27 | -4.98 | -0.71 | 4.0 | -1.10 | – | – |
| 204 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 19 | 19 | 44 | 30 | GAGAL | 26 | 356/193 | -2.28 | 27 | -9.78 | -1.00 | 5.5 | -1.00 | – | – |
| 205 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 22 | 17 | 41 | 30 | GAGAL | 26 | 225/42 | -4.40 | 27 | -7.24 | -0.59 | 6.1 | -1.08 | – | – |
| 206 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 19 | 19 | 40 | 30 | GAGAL | 26 | 660/458 | -2.47 | 27 | -9.69 | -0.82 | 7.7 | -1.48 | – | – |
| 207 | `N22X16` BB pecah atas + RSI → keluar b | **30.0**⌈ | 22 | 13 | 46 | 30 | GAGAL | 24 | 227/112 | -4.75 | 27 | -8.39 | -0.80 | 7.1 | -0.73 | – | – |
| 208 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 24 | 15 | 35 | 30 | GAGAL | 26 | 205/6 | -2.47 | 27 | -8.93 | -0.98 | 5.9 | -1.03 | – | – |
| 209 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 22 | 16 | 46 | 13 | GAGAL | 37 | 678/485 | -4.06 | 40 | -11.15 | -0.72 | 8.6 | -1.15 | -0.63 | -12.92 |
| 210 | `M47` Holy Grail Raschke | **30.0**⌈ | 20 | 21 | 37 | 12 | GAGAL | 26 | 75/68 | -2.01 | 40 | -10.46 | -0.83 | 8.0 | -1.95 | -0.73 | -13.23 |
| 211 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 20 | 14 | 42 | 30 | GAGAL | 25 | 379/216 | -3.12 | 27 | -12.13 | -0.80 | 10.8 | -1.28 | – | – |
| 212 | `N42X16` Lonjakan volum 2x → keluar bil | **30.0**⌈ | 17 | 15 | 42 | 30 | GAGAL | 26 | 337/225 | -2.40 | 27 | -10.98 | -0.90 | 7.3 | -1.28 | – | – |
| 213 | `N119X13` 3 tutup turun berturut → kelua | **30.0**⌈ | 16 | 13 | 42 | 58 | GAGAL | 22 | 320/100 | -2.20 | 27 | -10.55 | -0.95 | 6.9 | -1.22 | – | – |
| 214 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **30.0**⌈ | 20 | 15 | 34 | 30 | GAGAL | 17 | 152/3 | -2.96 | 27 | -9.33 | -0.91 | 5.1 | -0.68 | – | – |
| 215 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 20 | 12 | 37 | 30 | GAGAL | 24 | 276/8 | -2.84 | 27 | -10.00 | -0.87 | 7.3 | -0.86 | – | – |
| 216 | `N119X15` 3 tutup turun berturut → ekori | **30.0**⌈ | 20 | 14 | 23 | 58 | GAGAL | 10 | 58/0 | -4.96 | 27 | -8.13 | -0.72 | 6.0 | -1.22 | – | – |
| 217 | `N50X17` Mampat + pecah volum 1.5x → ke | **30.0**⌈ | 16 | 15 | 39 | 30 | GAGAL | 21 | 68/23 | -2.29 | 27 | -12.18 | -0.76 | 9.1 | -0.95 | – | – |
| 218 | `N06X36` Golden cross MA50/MA200 → kelu | **30.0**⌈ | 16 | 17 | 33 | 30 | GAGAL | 23 | 58/10 | -4.44 | 27 | -9.43 | -1.00 | 4.7 | -1.32 | – | – |
| 219 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 16 | 13 | 38 | 31 | GAGAL | 24 | 354/21 | -2.69 | 27 | -12.07 | -0.90 | 8.1 | -1.02 | – | – |
| 220 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 15 | 20 | 34 | 10 | GAGAL | 37 | 342/312 | -1.81 | 40 | -18.06 | -1.00 | 11.7 | -2.56 | -1.34 | -4.42 |
| 221 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 14 | 15 | 43 | 12 | GAGAL | 29 | 105/96 | -2.82 | 40 | -15.51 | -1.00 | 9.3 | -1.46 | -0.93 | -5.38 |
| 222 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 14 | 10 | 43 | 30 | GAGAL | 26 | 376/215 | -2.99 | 27 | -14.17 | -0.96 | 9.9 | -1.16 | – | – |
| 223 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 18 | 8 | 37 | 30 | GAGAL | 23 | 240/7 | -2.21 | 27 | -12.85 | -0.98 | 7.1 | -0.80 | – | – |
| 224 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 11 | 11 | 40 | 30 | GAGAL | 24 | 310/141 | -4.23 | 27 | -16.50 | -0.84 | 12.9 | -1.43 | – | – |
| 225 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 18 | 8 | 29 | 30 | GAGAL | 23 | 232/0 | -2.69 | 27 | -12.85 | -0.98 | 7.1 | -0.83 | – | – |
| 226 | `N39X36` NR7 kemudian pecah → keluar se | **30.0**⌈ | 14 | 2 | 34 | 30 | GAGAL | 17 | 67/18 | -4.83 | 26 | -13.84 | -0.91 | 10.9 | -1.38 | – | – |
| 227 | `M90` Pring KST | **29.9** | 14 | 16 | 45 | 10 | BELUM CUKUP | 36 | 155/90 | -4.03 | 40 | -17.84 | -0.85 | 14.9 | -1.25 | -1.23 | -3.74 |
| 228 | `N16X15` RSI2<10 tanpa penapis → ekori  | **29.7** | 10 | 7 | 27 | 30 | GAGAL | 24 | 314/0 | -3.48 | 27 | -15.22 | -0.97 | 10.5 | -1.11 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **26.8** | 1 | 8 | 28 | 3 | BELUM CUKUP | 21 | 57/44 | -6.31 | 40 | -23.27 | -1.00 | 14.4 | -2.72 | -3.20 | -11.62 |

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

