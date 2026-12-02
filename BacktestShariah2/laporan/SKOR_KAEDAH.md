# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-01):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 220 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-02 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-01; 229 kaedah; 32 hari beli langsung (rejim ON 1, OFF 31). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-24 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = -0.322 (p = 0.000). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **62.2** | 79 | 69 | 61 | 95 | BELUM CUKUP | 24 | 85/50 | +0.66 | 32 | +4.79 | +0.68 | 3.2 | +0.99 | +2.68 | 1.77 |
| 2 | `M48` Cooper 1-2-3-4 | **58.9** | 72 | 64 | 56 | 83 | BELUM CUKUP | 24 | 89/28 | +0.46 | 32 | +10.86 | +1.90 | 2.3 | +0.68 | -0.46 | 1.34 |
| 3 | `M151` Outside Bar Failure | **58.5** | 61 | 77 | 56 | 63 | BELUM CUKUP | 29 | 161/87 | -0.50 | 32 | +4.68 | +1.17 | 1.3 | +0.16 | -0.20 | 0.29 |
| 4 | `N202X36` RSI2<10 dalam trend naik x X36 | **58.2** | 91 | 95 | 48 | 70 | BELUM CUKUP | 9 | 115/20 | +2.13 | 12 | +3.09 | +1.46 | 1.0 | +0.47 | – | – |
| 5 | `M160` Measured Move Up | **57.9** | 52 | 74 | 62 | 87 | BELUM CUKUP | 30 | 202/141 | -1.04 | 32 | +5.62 | +0.98 | 2.5 | +0.71 | +0.51 | 4.09 |
| 6 | `M70` Pecahan Hari Dalam | **57.4** | 64 | 77 | 55 | 39 | BELUM CUKUP | 32 | 563/486 | -0.52 | 32 | +6.05 | +1.05 | 2.4 | -0.04 | -1.15 | -0.08 |
| 7 | `M133` Bull Hook (Crabel) | **56.6** | 60 | 68 | 60 | 74 | BELUM CUKUP | 18 | 57/47 | -0.44 | 32 | +4.17 | +0.69 | 2.9 | +1.07 | +3.26 | 7.31 |
| 8 | `M118` Expansion Pivot (Cooper) | **56.3** | 60 | 60 | 56 | 90 | BELUM CUKUP | 23 | 111/48 | -0.46 | 32 | +5.64 | +0.68 | 3.5 | +0.51 | +1.40 | 1.50 |
| 9 | `M74` Lulus Baharu Trend Template Mi | **56.2** | 65 | 63 | 57 | 46 | BELUM CUKUP | 32 | 122/86 | -0.48 | 32 | +3.98 | +0.54 | 3.3 | +0.21 | +0.12 | 0.32 |
| 10 | `N204X36` Undur RSI2, gap 2%, RSI silang | **55.7** | 79 | 97 | 51 | 70 | BELUM CUKUP | 6 | 16/1 | +2.42 | 7 | +3.26 | +1.58 | 1.0 | +1.97 | – | – |
| 11 | `M46` Jurang Naik Boleh Beli (Buyabl | **55.4** | 61 | 74 | 51 | 75 | BELUM CUKUP | 14 | 37/27 | -0.71 | 32 | +5.41 | +1.10 | 1.7 | +0.37 | +0.54 | 0.59 |
| 12 | `M25` VWAP Wave (proksi harian) | **55.4** | 58 | 64 | 59 | 50 | BELUM CUKUP | 28 | 215/182 | -0.82 | 32 | +5.49 | +0.69 | 4.1 | +0.49 | +1.29 | 2.35 |
| 13 | `M23` Breitstein Kapitulasi + Kesina | **54.1** | 59 | 56 | 61 | 46 | BELUM CUKUP | 26 | 134/110 | -0.56 | 32 | +0.26 | +0.04 | 3.4 | +0.77 | +0.39 | 2.53 |
| 14 | `N25X36` Supertrend + EMA + ADX>23 → ke | **53.7** | 55 | 66 | 49 | 70 | BELUM CUKUP | 18 | 152/67 | -0.84 | 19 | +3.63 | +0.81 | 1.8 | -0.08 | – | – |
| 15 | `M158` Doubly Adaptive Profit Targets | **53.1** | 62 | 47 | 60 | 50 | BELUM CUKUP | 29 | 418/233 | -0.32 | 32 | +2.03 | +0.19 | 4.7 | +0.51 | +1.43 | 1.02 |
| 16 | `N75X14` RSI14 < 40 tanpa penapis → kel | **52.3** | 75 | 52 | 48 | 30 | BELUM CUKUP | 18 | 405/169 | +1.59 | 19 | -2.89 | -0.30 | 4.9 | -0.43 | – | – |
| 17 | `M137` Livermore System | **52.2** | 43 | 64 | 56 | 62 | BELUM CUKUP | 30 | 198/102 | -1.54 | 32 | +5.71 | +0.97 | 2.3 | +0.06 | +0.93 | 0.10 |
| 18 | `M142` Pecahan volum dari dasar (底部放量 | **51.6** | 67 | 42 | 47 | 67 | BELUM CUKUP | 19 | 58/14 | +0.58 | 30 | +1.40 | +0.17 | 3.5 | +0.28 | – | 0.44 |
| 19 | `M104` High Tight Flag / Power Play | **51.2** | 84 | 90 | 48 | 85 | BELUM CUKUP | 1 | 1/0 | +35.12 | 17 | +3.53 | +10.00 | 0.1 | +2.44 | – | 10.60 |
| 20 | `N75X17` RSI14 < 40 tanpa penapis → kel | **51.2** | 65 | 53 | 48 | 30 | BELUM CUKUP | 19 | 624/400 | +0.46 | 19 | +0.07 | +0.01 | 5.9 | -0.46 | – | – |
| 21 | `M10` EMA3 + CCI + MACD | **51.0** | 44 | 59 | 54 | 56 | BELUM CUKUP | 26 | 141/80 | -1.73 | 32 | +11.30 | +1.72 | 2.6 | -0.03 | +0.26 | -0.08 |
| 22 | `M33` Supertrend + SMA10 | **51.0** | 38 | 57 | 57 | 87 | BELUM CUKUP | 26 | 227/127 | -1.85 | 32 | +6.09 | +0.84 | 2.8 | +0.24 | +0.52 | 1.08 |
| 23 | `M45` High 52 Minggu (George & Hwang | **50.9** | 68 | 64 | 39 | 85 | BELUM CUKUP | 2 | 6/1 | +0.99 | 21 | +0.70 | +0.39 | 0.8 | +1.01 | – | 2.32 |
| 24 | `M145` Yum-Yum Continuation | **50.9** | 41 | 61 | 55 | 58 | BELUM CUKUP | 27 | 316/115 | -1.51 | 32 | +3.50 | +0.91 | 1.6 | -0.04 | +0.66 | -0.03 |
| 25 | `M51` O'Neil Cawan & Pemegang | **50.8** | 77 | 62 | 38 | 59 | BELUM CUKUP | 2 | 3/1 | +0.78 | 22 | +0.27 | +0.17 | 0.7 | +0.91 | – | 2.68 |
| 26 | `N124X15` Episodic pivot gap 8-10% → eko | **50.8** | 84 | 51 | 35 | 30 | BELUM CUKUP | 12 | 55/0 | +4.13 | 19 | +0.29 | +0.02 | 6.2 | +0.08 | – | – |
| 27 | `M13` Garis Trend Action/Safety Line | **50.7** | 42 | 64 | 51 | 53 | BELUM CUKUP | 32 | 1110/816 | -1.71 | 32 | +7.17 | +1.08 | 2.3 | -0.55 | -0.45 | -1.44 |
| 28 | `M56` Gray & Vogel Momentum Lancar ( | **50.4** | 79 | 82 | 27 | 50 | BELUM CUKUP | 1 | 5/0 | +1.46 | 1 | +0.83 | +10.00 | – | – | – | – |
| 29 | `M93` Bollinger Kaedah II: %b + MFI | **50.3** | 60 | 42 | 58 | 35 | BELUM CUKUP | 28 | 279/130 | -0.22 | 32 | +0.86 | +0.09 | 4.3 | +0.33 | +1.87 | 0.42 |
| 30 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **49.9** | 77 | 51 | 32 | 30 | BELUM CUKUP | 13 | 146/0 | +1.71 | 19 | -3.18 | -0.41 | 4.5 | -0.23 | – | – |
| 31 | `N201X36` MA20 silang MA50 atas MA50 x X | **49.6** | 53 | 56 | 41 | 38 | BELUM CUKUP | 11 | 35/8 | -0.10 | 12 | -0.80 | -0.11 | 3.8 | -0.05 | – | – |
| 32 | `M12` Parabolic SAR | **49.4** | 43 | 57 | 52 | 43 | BELUM CUKUP | 32 | 546/317 | -1.75 | 32 | +3.43 | +0.52 | 3.1 | -0.39 | -0.87 | -0.81 |
| 33 | `N45X16` Undur EMA21 cerun positif → ke | **49.3** | 48 | 57 | 50 | 30 | BELUM CUKUP | 19 | 270/176 | -0.93 | 19 | +5.09 | +0.61 | 3.7 | -0.21 | – | – |
| 34 | `M07` Qullamaggie Breakout | **49.3** | 31 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 32 | -0.25 | -0.21 | 0.9 | -0.22 | – | -1.12 |
| 35 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **49.2** | 52 | 54 | 39 | 37 | BELUM CUKUP | 8 | 16/3 | -0.15 | 12 | -0.33 | -0.03 | 5.2 | +0.20 | – | – |
| 36 | `N53X36` Supertrend + ADX>25 → keluar s | **49.1** | 60 | 40 | 53 | 30 | BELUM CUKUP | 18 | 153/68 | -0.08 | 19 | -2.00 | -0.22 | 4.4 | +0.35 | – | – |
| 37 | `M37` Weinstein Peringkat 2 | **49.1** | 57 | 61 | 32 | 15 | BELUM CUKUP | 4 | 8/1 | -0.04 | 26 | +0.10 | +0.02 | 1.6 | -0.04 | – | -0.06 |
| 38 | `M24` Rotasi Momentum ROC12 + SMA200 | **49.1** | 23 | 40 | 27 | 50 | BELUM CUKUP | 1 | 1/0 | -1.82 | 1 | -0.16 | -1.00 | – | – | – | – |
| 39 | `M138` 直升机空中加油 (Helikopter isi minyak | **48.9** | 61 | 58 | 28 | 15 | BELUM CUKUP | 4 | 4/0 | -0.35 | 25 | -0.07 | -0.03 | 0.9 | -0.26 | – | -0.49 |
| 40 | `N68X36` Bullish engulfing + EMA21 → ke | **48.8** | 52 | 50 | 48 | 30 | BELUM CUKUP | 18 | 166/50 | -0.58 | 19 | +1.81 | +0.20 | 4.5 | -0.14 | – | – |
| 41 | `M131` Ross Hook (Joe Ross) | **48.7** | 50 | 50 | 56 | 24 | BELUM CUKUP | 29 | 287/168 | -1.11 | 32 | +1.47 | +0.17 | 4.4 | +0.11 | +0.57 | 0.22 |
| 42 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **48.5** | 42 | 49 | 44 | 70 | BELUM CUKUP | 19 | 807/670 | -0.65 | 19 | -1.54 | -0.18 | 3.6 | -0.88 | – | – |
| 43 | `M27` Price Action 4 Tiang | **48.5** | 38 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/522 | -1.31 | 32 | -4.16 | -0.81 | 3.4 | -0.29 | – | -0.99 |
| 44 | `N42X14` Lonjakan volum 2x → keluar bil | **48.2** | 57 | 36 | 49 | 44 | BELUM CUKUP | 18 | 242/82 | -0.06 | 19 | +0.22 | +0.02 | 6.5 | -0.25 | – | – |
| 45 | `M124` 'Last' Stochastic Technique (C | **47.9** | 38 | 53 | 54 | 48 | BELUM CUKUP | 31 | 478/344 | -2.01 | 32 | +3.81 | +0.43 | 3.9 | -0.23 | -0.53 | -0.56 |
| 46 | `M84` Jarak purata bergerak MAD 21/2 | **47.9** | 27 | 23 | 41 | 15 | BELUM CUKUP | 2 | 111/43 | -1.50 | 21 | -5.29 | -0.60 | 7.0 | -0.10 | – | -0.22 |
| 47 | `M35` Pocket Pivot Morales & Kacher | **47.8** | 57 | 43 | 55 | 18 | BELUM CUKUP | 30 | 401/340 | -0.47 | 32 | -2.23 | -0.24 | 5.9 | -0.01 | +0.76 | -0.06 |
| 48 | `N64X17` Episodic pivot → keluar bila a | **47.8** | 48 | 42 | 42 | 48 | BELUM CUKUP | 12 | 61/19 | -0.55 | 19 | +1.98 | +0.24 | 3.7 | -0.33 | – | – |
| 49 | `N37X17` Gap and go → keluar bila adx14 | **47.7** | 45 | 41 | 45 | 55 | BELUM CUKUP | 16 | 107/44 | -0.92 | 19 | +2.60 | +0.31 | 3.8 | -0.39 | – | – |
| 50 | `M80` Radge Saluran Purata Bergerak  | **47.5** | 50 | 37 | 58 | 34 | BELUM CUKUP | 28 | 316/132 | -0.67 | 32 | -0.33 | -0.03 | 5.7 | +0.31 | +1.66 | 0.41 |
| 51 | `N42X15` Lonjakan volum 2x → ekori Chan | **47.5** | 66 | 39 | 33 | 38 | BELUM CUKUP | 18 | 220/0 | +0.51 | 19 | +0.27 | +0.02 | 7.1 | -0.29 | – | – |
| 52 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.5** | 19 | 18 | 40 | 15 | BELUM CUKUP | 2 | 73/47 | -2.91 | 31 | -8.85 | -0.79 | 8.7 | -0.23 | – | -0.62 |
| 53 | `M41` FW Penyatuan Mingguan | **47.4** | 48 | 28 | 45 | 41 | BELUM CUKUP | 7 | 70/14 | -0.14 | 31 | -4.77 | -0.41 | 6.2 | +0.42 | +1.98 | 0.63 |
| 54 | `M54` IBD Power Trend | **47.1** | 42 | 49 | 52 | 31 | BELUM CUKUP | 26 | 240/145 | -1.81 | 32 | +3.42 | +0.33 | 5.6 | -0.34 | +0.15 | -0.64 |
| 55 | `N65X36` Gap 4% + volum + hampir 52w →  | **47.1** | 46 | 35 | 36 | 47 | BELUM CUKUP | 8 | 35/6 | -0.66 | 19 | +0.76 | +0.10 | 3.6 | -0.43 | – | – |
| 56 | `M102` Stockbee SLTB | **47.0** | 53 | 47 | 53 | 15 | BELUM CUKUP | 31 | 487/368 | -1.07 | 32 | +0.99 | +0.08 | 6.4 | -0.26 | +0.01 | -0.57 |
| 57 | `M117` Landry Pullback (high 2 bulan) | **47.0** | 53 | 30 | 57 | 39 | BELUM CUKUP | 23 | 167/46 | +0.03 | 32 | -6.22 | -0.53 | 6.4 | +0.57 | +2.04 | 0.55 |
| 58 | `M100` Bulkowski Segi Empat & Segi Ti | **47.0** | 48 | 47 | 50 | 18 | BELUM CUKUP | 20 | 71/45 | -0.82 | 32 | -0.22 | -0.03 | 3.5 | -0.10 | +0.93 | -0.41 |
| 59 | `N55X13` BB + RSI + ADX>20 → keluar bil | **47.0** | 67 | 39 | 33 | 30 | BELUM CUKUP | 19 | 161/1 | +1.07 | 19 | -4.87 | -0.54 | 5.8 | -0.64 | – | – |
| 60 | `N36X36` Pocket pivot → keluar selepas  | **46.8** | 36 | 46 | 44 | 68 | BELUM CUKUP | 19 | 244/127 | -1.85 | 19 | +3.55 | +0.38 | 4.1 | -0.91 | – | – |
| 61 | `N25X16` Supertrend + EMA + ADX>23 → ke | **46.8** | 31 | 53 | 45 | 70 | BELUM CUKUP | 17 | 134/48 | -2.58 | 19 | +1.79 | +0.37 | 2.4 | -0.40 | – | – |
| 62 | `N50X14` Mampat + pecah volum 1.5x → ke | **46.8** | 54 | 39 | 38 | 30 | BELUM CUKUP | 15 | 52/13 | +0.50 | 19 | -5.86 | -0.42 | 7.6 | -0.64 | – | – |
| 63 | `N64X36` Episodic pivot → keluar selepa | **46.8** | 46 | 37 | 41 | 39 | BELUM CUKUP | 12 | 61/16 | -0.49 | 19 | +1.12 | +0.13 | 3.9 | -0.28 | – | – |
| 64 | `M30` BB Free Bar + Himpitan 50/2.5 | **46.7** | 48 | 34 | 57 | 35 | BELUM CUKUP | 23 | 232/128 | -0.96 | 32 | +0.72 | +0.06 | 6.0 | +0.34 | +0.32 | 0.62 |
| 65 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **46.6** | 46 | 41 | 48 | 30 | BELUM CUKUP | 19 | 746/611 | -0.26 | 19 | -5.05 | -0.37 | 5.9 | -0.43 | – | – |
| 66 | `M96` Momo India: Ranking Sharpe 3/6 | **46.6** | 12 | 14 | 11 | 15 | BELUM CUKUP | 2 | 13/6 | -5.64 | 21 | -7.26 | -0.88 | 7.4 | -5.13 | – | -12.84 |
| 67 | `M39` Radge Pecahan Bollinger 100 ha | **46.3** | 33 | 48 | 52 | 54 | BELUM CUKUP | 27 | 259/72 | -2.41 | 32 | +2.74 | +0.42 | 2.3 | -0.19 | -0.35 | -0.35 |
| 68 | `M77` Undercut & Rally pada Purata B | **46.3** | 50 | 43 | 48 | 18 | BELUM CUKUP | 23 | 65/50 | -0.82 | 32 | -3.28 | -0.40 | 3.4 | -0.46 | +0.86 | -0.51 |
| 69 | `M94` Pecutan Momentum (Chen, Yu & W | **46.3** | 4 | 9 | 23 | 15 | BELUM CUKUP | 2 | 45/0 | -6.08 | 21 | -12.16 | -0.56 | 12.4 | -0.61 | – | -1.95 |
| 70 | `N16X13` RSI2<10 tanpa penapis → keluar | **46.1** | 52 | 38 | 39 | 30 | BELUM CUKUP | 17 | 316/12 | +0.22 | 19 | -5.26 | -0.39 | 8.3 | -0.65 | – | – |
| 71 | `M21` Marius 3 Persediaan (Pecahan+J | **46.1** | 33 | 46 | 40 | 18 | BELUM CUKUP | 8 | 10/6 | -1.41 | 24 | -1.33 | -0.50 | 1.9 | +0.09 | – | 0.11 |
| 72 | `M129` Wick Play | **46.0** | 34 | 45 | 44 | 34 | BELUM CUKUP | 13 | 33/13 | -2.06 | 32 | +1.44 | +0.25 | 2.5 | -0.12 | – | -0.34 |
| 73 | `N75X13` RSI14 < 40 tanpa penapis → kel | **45.8** | 56 | 36 | 35 | 30 | BELUM CUKUP | 18 | 217/2 | +0.54 | 19 | -5.91 | -0.51 | 6.0 | -0.49 | – | – |
| 74 | `N119X13` 3 tutup turun berturut → kelua | **45.8** | 44 | 36 | 42 | 40 | BELUM CUKUP | 16 | 295/81 | -0.40 | 19 | -3.46 | -0.31 | 7.2 | -0.93 | – | – |
| 75 | `N64X16` Episodic pivot → keluar bila s | **45.8** | 40 | 36 | 42 | 37 | BELUM CUKUP | 12 | 61/22 | -0.87 | 19 | -0.02 | -0.00 | 3.3 | -0.31 | – | – |
| 76 | `N48X36` Inside day pecah → keluar sele | **45.5** | 44 | 35 | 46 | 39 | BELUM CUKUP | 19 | 446/329 | -0.21 | 19 | -5.19 | -0.60 | 5.8 | -0.70 | – | – |
| 77 | `N06X36` Golden cross MA50/MA200 → kelu | **45.5** | 44 | 44 | 35 | 30 | BELUM CUKUP | 16 | 42/6 | -0.36 | 19 | -3.23 | -0.43 | 3.9 | -0.81 | – | – |
| 78 | `M05` MACD Divergence + Pengesahan | **45.3** | 33 | 46 | 40 | 50 | BELUM CUKUP | 18 | 44/18 | -3.33 | 32 | +0.94 | +0.13 | 2.7 | -0.89 | -1.37 | -1.37 |
| 79 | `N64X14` Episodic pivot → keluar bila r | **45.3** | 37 | 35 | 42 | 37 | BELUM CUKUP | 12 | 61/23 | -1.17 | 19 | +0.09 | +0.01 | 3.3 | -0.37 | – | – |
| 80 | `N75X15` RSI14 < 40 tanpa penapis → eko | **45.1** | 56 | 35 | 31 | 30 | BELUM CUKUP | 18 | 211/0 | +0.53 | 19 | -5.91 | -0.51 | 6.0 | -0.47 | – | – |
| 81 | `M115` Bow Tie (Landry) | **45.1** | 32 | 35 | 49 | 33 | BELUM CUKUP | 12 | 37/31 | -2.16 | 32 | -4.17 | -0.44 | 5.8 | +0.15 | -0.25 | 0.63 |
| 82 | `N73X13` Tutup bawah jalur bawah BB(20, | **45.0** | 52 | 34 | 35 | 30 | BELUM CUKUP | 18 | 234/2 | +0.33 | 19 | -6.98 | -0.61 | 6.8 | -0.46 | – | – |
| 83 | `N50X17` Mampat + pecah volum 1.5x → ke | **45.0** | 47 | 34 | 37 | 30 | BELUM CUKUP | 15 | 51/9 | +0.02 | 19 | -6.02 | -0.38 | 8.9 | -0.71 | – | – |
| 84 | `M87` IBD Tapak Menaik | **44.9** | 34 | 36 | 43 | 19 | BELUM CUKUP | 10 | 13/8 | -2.22 | 32 | -2.82 | -0.36 | 4.7 | +0.05 | – | 0.13 |
| 85 | `N42X17` Lonjakan volum 2x → keluar bil | **44.8** | 50 | 26 | 49 | 30 | BELUM CUKUP | 18 | 260/103 | -0.00 | 19 | -4.96 | -0.33 | 8.8 | -0.27 | – | – |
| 86 | `M157` Consolidation Pivot Breakout ( | **44.8** | 28 | 39 | 32 | 15 | BELUM CUKUP | 7 | 9/4 | -2.07 | 29 | -1.75 | -0.51 | 1.9 | -0.69 | – | -1.27 |
| 87 | `M153` Range Leader | **44.7** | 49 | 37 | 53 | 17 | BELUM CUKUP | 32 | 1761/1546 | -0.40 | 32 | -3.83 | -0.29 | 8.4 | -0.35 | +0.63 | -2.03 |
| 88 | `N43X36` Undur EMA8 + penapis MA50 → ke | **44.7** | 37 | 41 | 45 | 30 | BELUM CUKUP | 19 | 338/126 | -1.29 | 19 | -1.46 | -0.20 | 3.5 | -0.75 | – | – |
| 89 | `N113X36` 80-20 bar (sisi beli) → keluar | **44.5** | 43 | 33 | 45 | 30 | BELUM CUKUP | 19 | 641/508 | -0.17 | 19 | -6.79 | -0.50 | 9.0 | -0.78 | – | – |
| 90 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **44.4** | 33 | 45 | 36 | 36 | BELUM CUKUP | 16 | 30/9 | -1.33 | 31 | -0.33 | -0.06 | 2.2 | -0.78 | – | -5.62 |
| 91 | `M32` Momentum Burst | **44.3** | 45 | 29 | 52 | 24 | BELUM CUKUP | 20 | 77/51 | -1.08 | 32 | -3.60 | -0.25 | 8.8 | +0.10 | +1.01 | 0.18 |
| 92 | `M128` Inventory Retracement Bar (IRB | **44.2** | 46 | 35 | 55 | 17 | BELUM CUKUP | 29 | 219/154 | -0.76 | 32 | -3.10 | -0.28 | 7.4 | -0.00 | +0.47 | -0.01 |
| 93 | `M64` O'Neil Tiga Minggu Ketat | **44.2** | 19 | 21 | 27 | 15 | BELUM CUKUP | 5 | 7/3 | -5.65 | 32 | -3.85 | -0.82 | 3.3 | -1.25 | – | -12.56 |
| 94 | `M15` Break & Retest + Henti ATR | **44.0** | 45 | 29 | 56 | 29 | BELUM CUKUP | 31 | 348/304 | -0.52 | 32 | -8.35 | -0.54 | 7.8 | +0.12 | +1.58 | 0.26 |
| 95 | `N53X17` Supertrend + ADX>25 → keluar b | **44.0** | 32 | 38 | 46 | 30 | BELUM CUKUP | 16 | 116/29 | -1.75 | 19 | -0.12 | -0.01 | 5.7 | -0.14 | – | – |
| 96 | `N65X14` Gap 4% + volum + hampir 52w →  | **44.0** | 25 | 28 | 36 | 30 | BELUM CUKUP | 8 | 35/13 | -2.10 | 19 | -1.63 | -0.19 | 3.8 | -0.65 | – | – |
| 97 | `M38` Darvas Kotak | **44.0** | 17 | 22 | 37 | 35 | BELUM CUKUP | 6 | 31/2 | -2.21 | 31 | -5.86 | -0.50 | 7.3 | +0.20 | – | 0.67 |
| 98 | `N68X16` Bullish engulfing + EMA21 → ke | **43.9** | 36 | 34 | 47 | 30 | BELUM CUKUP | 18 | 165/68 | -1.05 | 19 | -2.34 | -0.20 | 6.9 | -0.32 | – | – |
| 99 | `N25X17` Supertrend + EMA + ADX>23 → ke | **43.9** | 28 | 43 | 45 | 30 | BELUM CUKUP | 16 | 126/45 | -2.41 | 19 | +0.15 | +0.02 | 3.4 | -0.40 | – | – |
| 100 | `N113X16` 80-20 bar (sisi beli) → keluar | **43.7** | 43 | 28 | 45 | 30 | BELUM CUKUP | 19 | 679/570 | -0.03 | 19 | -7.86 | -0.55 | 9.7 | -0.75 | – | – |
| 101 | `M149` 3-Step Pullback | **43.6** | 39 | 39 | 56 | 17 | BELUM CUKUP | 30 | 282/116 | -1.44 | 32 | +0.42 | +0.04 | 6.7 | +0.08 | -0.05 | 0.06 |
| 102 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **43.6** | 34 | 35 | 48 | 30 | BELUM CUKUP | 19 | 205/130 | -1.66 | 19 | -1.26 | -0.13 | 4.3 | -0.37 | – | – |
| 103 | `M130` 多方炮 (dua lilin hijau mengapit  | **43.6** | 28 | 26 | 41 | 20 | BELUM CUKUP | 9 | 15/5 | -1.39 | 30 | -2.09 | -0.21 | 5.0 | +0.19 | – | 0.18 |
| 104 | `M132` Ascending Scallop (Bulkowski) | **43.4** | 34 | 46 | 51 | 13 | BELUM CUKUP | 22 | 102/53 | -2.36 | 32 | +1.10 | +0.14 | 3.5 | -0.09 | -0.46 | -0.49 |
| 105 | `N42X36` Lonjakan volum 2x → keluar sel | **43.3** | 39 | 29 | 46 | 30 | BELUM CUKUP | 19 | 273/170 | -0.81 | 19 | -4.24 | -0.40 | 6.1 | -0.71 | – | – |
| 106 | `N40X16` OBV tinggi baharu + MA50 → kel | **43.2** | 46 | 21 | 52 | 30 | BELUM CUKUP | 19 | 130/64 | -0.12 | 19 | -7.28 | -0.45 | 8.6 | +0.16 | – | – |
| 107 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **43.2** | 30 | 38 | 45 | 30 | BELUM CUKUP | 18 | 349/252 | -1.68 | 19 | -3.15 | -0.36 | 4.9 | -0.80 | – | – |
| 108 | `N37X36` Gap and go → keluar selepas DU | **43.2** | 28 | 34 | 43 | 47 | BELUM CUKUP | 16 | 107/45 | -1.84 | 19 | +0.62 | +0.08 | 3.7 | -0.63 | – | – |
| 109 | `M127` Slingshot Bullish | **43.1** | 34 | 38 | 50 | 19 | BELUM CUKUP | 21 | 115/94 | -1.71 | 32 | -5.67 | -0.59 | 5.2 | -0.47 | +1.04 | -0.56 |
| 110 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **43.1** | 38 | 31 | 42 | 30 | BELUM CUKUP | 19 | 197/26 | -0.98 | 19 | -2.10 | -0.17 | 6.1 | -0.60 | – | – |
| 111 | `N08X36` tutup>EMA20 tidak terlalu jauh | **43.0** | 31 | 39 | 42 | 30 | BELUM CUKUP | 19 | 716/495 | -1.32 | 19 | -4.01 | -0.42 | 4.7 | -1.13 | – | – |
| 112 | `N09X36` Undur EMA10 + penapis EMA50 →  | **43.0** | 31 | 37 | 44 | 30 | BELUM CUKUP | 19 | 350/144 | -1.58 | 19 | -2.49 | -0.33 | 3.6 | -0.85 | – | – |
| 113 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **43.0** | 35 | 31 | 46 | 30 | BELUM CUKUP | 19 | 315/98 | -1.28 | 19 | -1.99 | -0.12 | 8.0 | -0.61 | – | – |
| 114 | `N74X16` MACD atas garis isyarat (keada | **42.9** | 33 | 35 | 44 | 30 | BELUM CUKUP | 19 | 1145/926 | -0.94 | 19 | -5.07 | -0.37 | 7.2 | -0.96 | – | – |
| 115 | `N66X36` 52w tinggi + pengesahan 1% → k | **42.9** | 25 | 28 | 37 | 42 | BELUM CUKUP | 11 | 45/7 | -1.72 | 18 | -1.57 | -0.19 | 4.2 | -0.45 | – | – |
| 116 | `M49` Ichimoku (Tutup Atas Awan + Te | **42.8** | 39 | 44 | 49 | 13 | BELUM CUKUP | 32 | 400/278 | -1.95 | 32 | +1.32 | +0.12 | 4.9 | -0.77 | -0.60 | -1.06 |
| 117 | `M04` BB Squeeze Breakout | **42.8** | 34 | 34 | 56 | 23 | BELUM CUKUP | 24 | 159/90 | -2.19 | 32 | +1.93 | +0.18 | 5.5 | +0.18 | -0.20 | 0.28 |
| 118 | `M68` Kell Base n' Break | **42.8** | 32 | 46 | 48 | 12 | BELUM CUKUP | 20 | 67/20 | -2.07 | 32 | +0.78 | +0.10 | 3.2 | -0.03 | -0.79 | -0.15 |
| 119 | `N76X16` Tutup > MA50 (penapis trend tu | **42.8** | 29 | 40 | 42 | 30 | BELUM CUKUP | 19 | 600/472 | -1.37 | 19 | -1.75 | -0.19 | 4.2 | -1.13 | – | – |
| 120 | `M150` Trend Bar Failure (Brooks) | **42.7** | 35 | 37 | 52 | 20 | BELUM CUKUP | 26 | 123/99 | -1.28 | 32 | -5.62 | -0.58 | 5.0 | -0.33 | +1.32 | -1.11 |
| 121 | `N07X16` Tiga MA tersusun → keluar bila | **42.6** | 25 | 43 | 46 | 30 | BELUM CUKUP | 19 | 192/84 | -2.29 | 19 | -0.13 | -0.02 | 3.1 | -0.59 | – | – |
| 122 | `M120` Reversal New Highs | **42.6** | 31 | 33 | 43 | 15 | BELUM CUKUP | 14 | 20/13 | -2.03 | 32 | -3.33 | -0.51 | 3.8 | -0.31 | – | -1.51 |
| 123 | `M144` Screw Bar | **42.5** | 16 | 31 | 37 | 15 | BELUM CUKUP | 8 | 29/26 | -5.04 | 30 | -6.85 | -0.78 | 3.4 | -0.79 | – | -1.05 |
| 124 | `M106` DMI Wilder | **42.4** | 36 | 40 | 52 | 13 | BELUM CUKUP | 28 | 157/124 | -1.53 | 32 | -2.41 | -0.32 | 3.5 | -0.39 | -0.58 | -0.94 |
| 125 | `N16X15` RSI2<10 tanpa penapis → ekori  | **42.4** | 43 | 29 | 29 | 30 | BELUM CUKUP | 17 | 288/0 | +0.01 | 19 | -8.51 | -0.54 | 10.5 | -0.71 | – | – |
| 126 | `M116` 2/20 EMA Breakout (Landry) | **42.3** | 42 | 34 | 53 | 15 | BELUM CUKUP | 32 | 682/594 | -0.94 | 32 | -1.08 | -0.08 | 8.6 | -0.31 | -0.12 | -1.35 |
| 127 | `M44` Tapak Rata IBD | **42.1** | 24 | 36 | 32 | 15 | BELUM CUKUP | 11 | 12/8 | -3.95 | 32 | -4.62 | -0.81 | 3.9 | -1.38 | – | -21.10 |
| 128 | `M121` High 2 bull flag (Brooks) | **42.1** | 18 | 27 | 28 | 15 | BELUM CUKUP | 8 | 12/3 | -2.90 | 28 | -3.40 | -0.44 | 5.0 | -1.09 | – | -10.35 |
| 129 | `M01` Bollinger Band + RSI | **42.0** | 57 | 21 | 48 | 18 | BELUM CUKUP | 26 | 141/42 | +0.86 | 32 | -9.66 | -0.58 | 8.0 | -0.45 | +0.80 | -1.64 |
| 130 | `N27X16` Ichimoku atas awan → keluar bi | **42.0** | 30 | 32 | 45 | 30 | BELUM CUKUP | 19 | 253/159 | -1.27 | 19 | -4.16 | -0.43 | 5.1 | -0.80 | – | – |
| 131 | `N76X36` Tutup > MA50 (penapis trend tu | **41.9** | 28 | 33 | 45 | 30 | BELUM CUKUP | 19 | 320/162 | -1.57 | 19 | -5.19 | -0.44 | 6.6 | -0.82 | – | – |
| 132 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **41.8** | 26 | 35 | 46 | 30 | BELUM CUKUP | 19 | 356/247 | -1.54 | 19 | -2.58 | -0.25 | 5.5 | -0.64 | – | – |
| 133 | `M105` Supertrend tulen | **41.6** | 33 | 37 | 55 | 15 | BELUM CUKUP | 28 | 403/231 | -2.14 | 32 | +0.09 | +0.01 | 6.1 | -0.02 | -0.04 | -0.07 |
| 134 | `N36X16` Pocket pivot → keluar bila sup | **41.6** | 25 | 35 | 45 | 30 | BELUM CUKUP | 19 | 253/141 | -1.99 | 19 | -0.41 | -0.04 | 5.0 | -0.82 | – | – |
| 135 | `N56X36` RSI>50 + ADX>20 → keluar selep | **41.4** | 27 | 31 | 45 | 30 | BELUM CUKUP | 19 | 282/174 | -1.65 | 19 | -4.59 | -0.35 | 7.3 | -0.74 | – | – |
| 136 | `N119X15` 3 tutup turun berturut → ekori | **41.4** | 21 | 20 | 25 | 30 | BELUM CUKUP | 9 | 57/0 | -1.84 | 19 | -3.86 | -0.34 | 6.6 | -0.97 | – | – |
| 137 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.3** | 32 | 42 | 50 | 12 | BELUM CUKUP | 28 | 132/63 | -2.59 | 32 | +2.50 | +0.23 | 5.4 | -0.42 | -0.70 | -1.33 |
| 138 | `N51X16` BB squeeze + Supertrend → kelu | **41.3** | 20 | 33 | 29 | 30 | BELUM CUKUP | 12 | 19/5 | -2.47 | 19 | -4.83 | -0.58 | 4.6 | -1.28 | – | – |
| 139 | `M111` Sistem Volatiliti Wilder | **41.2** | 33 | 38 | 55 | 12 | BELUM CUKUP | 30 | 294/175 | -2.02 | 32 | +0.27 | +0.03 | 5.2 | -0.02 | -0.75 | -0.06 |
| 140 | `M36` Turtle 55/20 | **41.2** | 34 | 33 | 54 | 16 | BELUM CUKUP | 29 | 369/232 | -1.80 | 32 | -1.70 | -0.12 | 7.9 | -0.10 | +0.24 | -0.21 |
| 141 | `N124X36` Episodic pivot gap 8-10% → kel | **41.2** | 21 | 24 | 40 | 30 | BELUM CUKUP | 12 | 56/30 | -1.90 | 19 | -6.08 | -0.51 | 6.1 | -0.75 | – | – |
| 142 | `N54X16` Supertrend + RSI>50 → keluar b | **41.1** | 22 | 25 | 41 | 54 | BELUM CUKUP | 15 | 155/72 | -4.75 | 19 | -1.68 | -0.18 | 5.5 | -1.02 | – | – |
| 143 | `M135` 3rd Watch | **41.1** | 18 | 20 | 35 | 15 | BELUM CUKUP | 9 | 15/7 | -7.74 | 32 | -4.41 | -0.52 | 4.9 | -0.89 | – | -4.83 |
| 144 | `M26` Garis Trend Undur 3 Sentuhan + | **40.9** | 34 | 32 | 48 | 17 | BELUM CUKUP | 25 | 105/72 | -0.95 | 32 | -6.07 | -0.59 | 5.2 | -0.62 | +0.46 | -0.81 |
| 145 | `N45X36` Undur EMA21 cerun positif → ke | **40.9** | 22 | 32 | 46 | 30 | BELUM CUKUP | 18 | 192/107 | -2.01 | 19 | -2.27 | -0.19 | 6.0 | -0.58 | – | – |
| 146 | `N22X36` BB pecah atas + RSI → keluar s | **40.9** | 22 | 31 | 49 | 30 | BELUM CUKUP | 18 | 138/79 | -2.85 | 19 | -3.67 | -0.32 | 5.8 | -0.18 | – | – |
| 147 | `M89` Chande 65sma-3cc | **40.8** | 32 | 36 | 53 | 12 | BELUM CUKUP | 28 | 230/155 | -2.41 | 32 | -1.57 | -0.14 | 6.2 | -0.29 | -0.68 | -0.86 |
| 148 | `N08X16` tutup>EMA20 tidak terlalu jauh | **40.8** | 25 | 33 | 42 | 30 | BELUM CUKUP | 19 | 851/675 | -1.39 | 19 | -5.76 | -0.49 | 5.8 | -1.13 | – | – |
| 149 | `N33X14` Donchian20 + penapis MA200 → k | **40.8** | 22 | 26 | 44 | 30 | BELUM CUKUP | 15 | 136/63 | -3.84 | 19 | -3.21 | -0.52 | 3.6 | -0.67 | – | – |
| 150 | `M119` 180 Bullish (Cooper) | **40.7** | 33 | 31 | 50 | 18 | BELUM CUKUP | 27 | 208/116 | -1.43 | 32 | -5.81 | -0.54 | 6.5 | -0.55 | +0.85 | -1.38 |
| 151 | `N42X16` Lonjakan volum 2x → keluar bil | **40.6** | 31 | 23 | 45 | 30 | BELUM CUKUP | 19 | 279/180 | -1.11 | 19 | -6.52 | -0.61 | 6.6 | -0.78 | – | – |
| 152 | `N33X36` Donchian20 + penapis MA200 → k | **40.6** | 19 | 27 | 43 | 30 | BELUM CUKUP | 14 | 111/54 | -3.20 | 19 | -3.98 | -0.46 | 4.4 | -0.59 | – | – |
| 153 | `N40X36` OBV tinggi baharu + MA50 → kel | **40.5** | 38 | 16 | 49 | 30 | BELUM CUKUP | 19 | 107/37 | -0.41 | 19 | -10.81 | -0.74 | 9.1 | +0.13 | – | – |
| 154 | `M34` Carter TTM Squeeze | **40.4** | 35 | 28 | 52 | 15 | BELUM CUKUP | 26 | 113/69 | -1.59 | 32 | -3.91 | -0.31 | 6.6 | -0.15 | -0.10 | -0.37 |
| 155 | `N53X16` Supertrend + ADX>25 → keluar b | **40.4** | 22 | 28 | 46 | 30 | BELUM CUKUP | 17 | 129/50 | -2.72 | 19 | -4.70 | -0.44 | 6.7 | -0.30 | – | – |
| 156 | `N37X14` Gap and go → keluar bila rsi14 | **40.4** | 22 | 24 | 44 | 30 | BELUM CUKUP | 15 | 105/43 | -2.10 | 19 | -2.83 | -0.21 | 6.2 | -0.46 | – | – |
| 157 | `M88` O'Neil Shakeout +3 | **40.3** | 29 | 36 | 49 | 14 | BELUM CUKUP | 25 | 115/78 | -3.57 | 32 | -2.29 | -0.15 | 8.4 | -0.53 | -0.31 | -0.84 |
| 158 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **40.3** | 21 | 29 | 44 | 30 | BELUM CUKUP | 17 | 146/71 | -3.41 | 19 | -2.73 | -0.28 | 4.5 | -0.65 | – | – |
| 159 | `M126` Hidden Smash Day (beli, Larry  | **40.3** | 19 | 30 | 38 | 15 | BELUM CUKUP | 13 | 21/12 | -2.76 | 31 | -5.21 | -0.65 | 5.3 | -0.60 | – | -0.68 |
| 160 | `N38X36` VCP pecah → keluar selepas DUA | **40.2** | 23 | 34 | 38 | 30 | BELUM CUKUP | 19 | 70/27 | -1.99 | 19 | -4.75 | -0.58 | 4.0 | -1.12 | – | – |
| 161 | `N51X36` BB squeeze + Supertrend → kelu | **40.1** | 18 | 27 | 28 | 30 | BELUM CUKUP | 12 | 19/7 | -3.02 | 19 | -5.62 | -0.66 | 5.1 | -1.58 | – | – |
| 162 | `M92` CCI-50 | **40.0** | 34 | 31 | 51 | 16 | BELUM CUKUP | 32 | 713/552 | -1.18 | 32 | -6.88 | -0.51 | 6.7 | -0.53 | +0.20 | -1.03 |
| 163 | `N33X16` Donchian20 + penapis MA200 → k | **40.0** | 18 | 24 | 43 | 30 | BELUM CUKUP | 14 | 118/58 | -4.50 | 19 | -3.77 | -0.53 | 3.6 | -0.71 | – | – |
| 164 | `N36X14` Pocket pivot → keluar bila rsi | **39.9** | 24 | 27 | 44 | 30 | BELUM CUKUP | 19 | 251/102 | -2.39 | 19 | -2.68 | -0.26 | 5.4 | -0.90 | – | – |
| 165 | `M91` Stochastic Pop (Bernstein/Stec | **39.9** | 27 | 20 | 51 | 24 | BELUM CUKUP | 18 | 41/35 | -3.49 | 32 | -1.70 | -0.10 | 8.8 | +0.12 | -1.32 | 0.45 |
| 166 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **39.9** | 20 | 29 | 45 | 30 | BELUM CUKUP | 18 | 188/89 | -2.90 | 19 | -3.10 | -0.33 | 4.5 | -0.75 | – | – |
| 167 | `M50` Elder Triple Screen | **39.8** | 35 | 28 | 52 | 16 | BELUM CUKUP | 32 | 695/537 | -1.32 | 32 | -8.90 | -0.64 | 8.0 | -0.40 | +0.23 | -0.66 |
| 168 | `M107` Golden Cross SMA50/200 | **39.8** | 26 | 32 | 47 | 18 | BELUM CUKUP | 23 | 52/15 | -1.44 | 32 | -4.42 | -0.43 | 4.7 | -0.13 | +0.81 | -0.19 |
| 169 | `N35X36` Pecah 52 minggu tinggi → kelua | **39.7** | 19 | 28 | 36 | 30 | BELUM CUKUP | 15 | 65/11 | -3.23 | 19 | -1.79 | -0.28 | 3.1 | -0.92 | – | – |
| 170 | `M136` Short/Intermediate-term Low (L | **39.6** | 27 | 38 | 51 | 16 | BELUM CUKUP | 32 | 1102/549 | -2.36 | 32 | -2.89 | -0.27 | 4.6 | -0.56 | +0.38 | -0.33 |
| 171 | `M55` Guppy GMMA | **39.6** | 33 | 30 | 50 | 14 | BELUM CUKUP | 29 | 354/209 | -1.59 | 32 | -5.57 | -0.48 | 6.4 | -0.57 | -0.34 | -1.34 |
| 172 | `M67` Rayner Teo: Ujian Ketiga pada  | **39.4** | 31 | 32 | 44 | 6 | BELUM CUKUP | 21 | 37/28 | -2.35 | 32 | -4.27 | -0.36 | 7.6 | -0.64 | -2.42 | -2.29 |
| 173 | `N37X16` Gap and go → keluar bila super | **39.4** | 19 | 23 | 44 | 30 | BELUM CUKUP | 16 | 106/53 | -2.16 | 19 | -3.23 | -0.46 | 3.9 | -0.61 | – | – |
| 174 | `M156` Single Penetration (DiNapoli) | **39.3** | 36 | 25 | 51 | 15 | BELUM CUKUP | 31 | 319/251 | -1.00 | 32 | -6.63 | -0.46 | 8.7 | -0.56 | +0.12 | -1.58 |
| 175 | `N31X36` Turtle sistem 2 → keluar selep | **39.3** | 18 | 23 | 41 | 30 | BELUM CUKUP | 15 | 118/27 | -3.09 | 19 | -3.63 | -0.37 | 4.8 | -0.66 | – | – |
| 176 | `M148` Natural Number Method | **39.2** | 29 | 40 | 46 | 9 | BELUM CUKUP | 31 | 267/230 | -2.47 | 32 | -1.89 | -0.18 | 5.5 | -1.06 | -1.55 | -4.00 |
| 177 | `N07X36` Tiga MA tersusun → keluar sele | **39.1** | 20 | 26 | 46 | 30 | BELUM CUKUP | 19 | 185/68 | -2.28 | 19 | -4.83 | -0.61 | 4.7 | -0.49 | – | – |
| 178 | `M57` Landry Trend Knockout (TKO) | **39.0** | 31 | 34 | 47 | 11 | BELUM CUKUP | 31 | 210/158 | -2.00 | 32 | -4.28 | -0.49 | 4.8 | -1.01 | -0.95 | -2.55 |
| 179 | `M134` First Kiss After Daylight (Lan | **39.0** | 24 | 31 | 50 | 15 | BELUM CUKUP | 24 | 72/41 | -2.73 | 32 | -4.58 | -0.41 | 6.2 | -0.24 | -0.08 | -0.27 |
| 180 | `N80X36` Tinggi sepanjang masa → keluar | **39.0** | 17 | 22 | 36 | 30 | BELUM CUKUP | 14 | 52/9 | -3.39 | 19 | -3.49 | -0.50 | 3.8 | -0.79 | – | – |
| 181 | `M14` Walking with the Whales | **38.8** | 36 | 23 | 51 | 16 | BELUM CUKUP | 32 | 1217/938 | -0.94 | 32 | -11.89 | -0.72 | 9.8 | -0.54 | +0.17 | -0.89 |
| 182 | `M99` Three Line Break | **38.8** | 28 | 33 | 50 | 11 | BELUM CUKUP | 30 | 249/148 | -2.36 | 32 | -1.85 | -0.15 | 6.1 | -0.58 | -1.00 | -1.95 |
| 183 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **38.8** | 17 | 30 | 44 | 30 | BELUM CUKUP | 19 | 417/326 | -2.17 | 19 | -4.31 | -0.43 | 5.5 | -0.96 | – | – |
| 184 | `N27X36` Ichimoku atas awan → keluar se | **38.6** | 19 | 23 | 42 | 30 | BELUM CUKUP | 18 | 142/56 | -2.79 | 19 | -4.50 | -0.35 | 6.7 | -0.88 | – | – |
| 185 | `M140` 猎豹出击 (Serangan Cheetah) | **38.5** | 22 | 22 | 40 | 14 | BELUM CUKUP | 16 | 48/27 | -2.80 | 32 | -7.67 | -0.81 | 5.6 | -1.05 | -0.24 | -1.07 |
| 186 | `N57X36` ADX bangkit daripada <20 → kel | **38.5** | 16 | 23 | 40 | 30 | BELUM CUKUP | 16 | 84/27 | -4.39 | 19 | -3.29 | -0.40 | 4.5 | -0.80 | – | – |
| 187 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **38.4** | 17 | 22 | 44 | 30 | BELUM CUKUP | 17 | 140/62 | -3.94 | 19 | -4.75 | -0.52 | 4.6 | -0.62 | – | – |
| 188 | `M152` Spike & Ledge | **38.1** | 22 | 32 | 43 | 16 | BELUM CUKUP | 25 | 69/16 | -3.39 | 32 | -3.30 | -0.27 | 5.6 | -0.60 | +0.16 | -1.53 |
| 189 | `N29X36` PSAR naik + tutup>MA50 → kelua | **38.1** | 17 | 23 | 42 | 30 | BELUM CUKUP | 18 | 251/129 | -2.56 | 19 | -7.70 | -0.53 | 9.9 | -1.16 | – | – |
| 190 | `N22X14` BB pecah atas + RSI → keluar b | **38.0** | 18 | 20 | 46 | 30 | BELUM CUKUP | 18 | 154/78 | -3.98 | 19 | -7.45 | -0.61 | 6.9 | -0.59 | – | – |
| 191 | `M11` NR7 Breakout + Volume | **37.9** | 29 | 24 | 49 | 14 | BELUM CUKUP | 28 | 152/110 | -0.89 | 32 | -9.69 | -0.56 | 10.3 | -0.74 | -0.29 | -0.70 |
| 192 | `M31` Band Walk (BB 20/2) | **37.9** | 32 | 17 | 55 | 20 | BELUM CUKUP | 27 | 408/215 | -1.45 | 32 | -4.88 | -0.30 | 9.7 | +0.04 | +0.83 | 0.06 |
| 193 | `M95` Nisbah Kebaharuan High 52 Ming | **37.7** | 23 | 25 | 51 | 16 | BELUM CUKUP | 25 | 140/83 | -1.79 | 32 | -8.51 | -0.68 | 7.5 | -0.33 | +0.14 | -0.65 |
| 194 | `M29` EMA3 + RSI75 + Stokastik | **37.7** | 31 | 26 | 44 | 5 | BELUM CUKUP | 22 | 71/45 | -1.28 | 32 | -10.24 | -0.74 | 9.0 | -0.92 | -2.70 | -3.88 |
| 195 | `M66` IBD Undur Pertama ke Purata 50 | **37.6** | 30 | 24 | 50 | 13 | BELUM CUKUP | 31 | 377/229 | -1.56 | 32 | -6.96 | -0.53 | 8.4 | -0.60 | -0.47 | -1.33 |
| 196 | `M06` Minervini VCP Breakout | **37.6** | 25 | 30 | 47 | 10 | BELUM CUKUP | 27 | 100/61 | -3.12 | 32 | -4.85 | -0.52 | 5.0 | -0.74 | -1.19 | -1.79 |
| 197 | `M59` Anjakan Julat RSI | **37.6** | 19 | 20 | 44 | 3 | BELUM CUKUP | 14 | 36/24 | -5.76 | 32 | -5.15 | -0.49 | 6.0 | -0.46 | -3.13 | -1.41 |
| 198 | `M47` Holy Grail Raschke | **37.4** | 25 | 24 | 38 | 12 | BELUM CUKUP | 21 | 61/45 | -1.40 | 32 | -8.54 | -0.68 | 7.7 | -1.62 | -0.90 | -13.00 |
| 199 | `M141` First Thrust (Landry) | **37.2** | 4 | 6 | 35 | 15 | BELUM CUKUP | 9 | 27/19 | -7.19 | 32 | -14.19 | -0.76 | 9.6 | -1.19 | – | -4.03 |
| 200 | `N22X16` BB pecah atas + RSI → keluar b | **36.6** | 14 | 15 | 47 | 30 | BELUM CUKUP | 17 | 139/82 | -4.73 | 19 | -7.05 | -0.67 | 6.4 | -0.43 | – | – |
| 201 | `M125` 2-Bar Breakout | **36.5** | 24 | 28 | 50 | 12 | BELUM CUKUP | 32 | 1392/690 | -2.76 | 32 | -4.46 | -0.31 | 6.8 | -0.67 | -0.77 | -0.37 |
| 202 | `N57X16` ADX bangkit daripada <20 → kel | **36.3** | 13 | 16 | 41 | 30 | BELUM CUKUP | 17 | 84/43 | -4.80 | 19 | -5.89 | -0.66 | 5.2 | -0.83 | – | – |
| 203 | `M155` Market Cycle Strategy | **36.1** | 22 | 25 | 51 | 14 | BELUM CUKUP | 32 | 924/672 | -2.92 | 32 | -5.16 | -0.42 | 6.2 | -0.50 | -0.14 | -1.44 |
| 204 | `M02` MACD + SMA200 | **36.0** | 27 | 23 | 46 | 14 | BELUM CUKUP | 32 | 189/133 | -3.04 | 32 | -3.46 | -0.22 | 8.1 | -1.10 | -0.40 | -6.62 |
| 205 | `M101` Bulkowski: Tiga lembah menaik | **36.0** | 19 | 14 | 50 | 18 | BELUM CUKUP | 20 | 49/29 | -2.51 | 32 | -8.73 | -0.58 | 9.8 | +0.08 | -0.86 | 0.19 |
| 206 | `N29X16` PSAR naik + tutup>MA50 → kelua | **35.8** | 12 | 20 | 41 | 30 | BELUM CUKUP | 19 | 349/245 | -2.54 | 19 | -7.72 | -0.65 | 7.4 | -1.26 | – | – |
| 207 | `N54X36` Supertrend + RSI>50 → keluar s | **35.7** | 14 | 14 | 43 | 30 | BELUM CUKUP | 18 | 245/153 | -2.39 | 19 | -10.48 | -0.73 | 9.8 | -1.04 | – | – |
| 208 | `N39X36` NR7 kemudian pecah → keluar se | **35.5** | 2 | 4 | 31 | 30 | BELUM CUKUP | 10 | 41/12 | -4.76 | 18 | -12.92 | -0.85 | 9.7 | -1.29 | – | – |
| 209 | `M79` Radge: 20% Flipper | **35.1** | 20 | 26 | 46 | 12 | BELUM CUKUP | 31 | 500/256 | -4.42 | 32 | -4.94 | -0.31 | 8.6 | -1.07 | -0.78 | -2.17 |
| 210 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **34.2** | 8 | 17 | 44 | 30 | BELUM CUKUP | 19 | 274/151 | -2.27 | 19 | -11.42 | -0.83 | 8.6 | -0.85 | – | – |
| 211 | `M82` Arthur Hill Rotasi Sasaran 10% | **33.9** | 24 | 14 | 52 | 17 | BELUM CUKUP | 32 | 629/317 | -1.77 | 32 | -5.70 | -0.29 | 12.2 | -0.46 | +0.64 | -1.73 |
| 212 | `M154` HOLP (High of Low Period) | **33.9** | 14 | 20 | 44 | 12 | BELUM CUKUP | 24 | 145/54 | -2.54 | 32 | -9.79 | -0.64 | 9.0 | -0.96 | -0.88 | -3.61 |
| 213 | `M81` Bensdorp Long Trend High Momen | **33.9** | 3 | 8 | 44 | 16 | BELUM CUKUP | 13 | 431/227 | -5.27 | 32 | -20.93 | -0.79 | 17.7 | -0.97 | +0.37 | -2.78 |
| 214 | `M161` EMA 10/21 + Supertrend (10,3) | **33.8** | 22 | 15 | 53 | 18 | BELUM CUKUP | 32 | 608/399 | -1.21 | 32 | -16.03 | -0.73 | 13.2 | -0.28 | +0.68 | -0.60 |
| 215 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **33.5** | 5 | 15 | 42 | 30 | BELUM CUKUP | 17 | 228/89 | -2.78 | 19 | -13.63 | -0.70 | 12.0 | -1.03 | – | – |
| 216 | `M147` Improved Three-Bar Pullback | **32.8** | 8 | 14 | 39 | 10 | BELUM CUKUP | 19 | 125/64 | -5.64 | 32 | -14.21 | -0.67 | 10.8 | -1.57 | -1.36 | -1.40 |
| 217 | `M122` Moving Momentum (ChartSchool) | **32.5** | 16 | 21 | 42 | 10 | BELUM CUKUP | 31 | 173/88 | -3.28 | 32 | -9.91 | -0.59 | 8.6 | -1.58 | -1.46 | -4.87 |
| 218 | `M123` CCI Correction (Lambert, Chart | **30.9** | 12 | 21 | 36 | 10 | BELUM CUKUP | 30 | 270/227 | -1.66 | 32 | -16.27 | -0.95 | 10.3 | -2.23 | -1.24 | -4.22 |
| 219 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 57 | 72 | 48 | 53 | GAGAL | 32 | 2692/2231 | -0.57 | 32 | +10.03 | +1.64 | 3.2 | -0.94 | -0.57 | -5.10 |
| 220 | `M08` SMA20 + SMA200 | **30.0**⌈ | 51 | 51 | 54 | 58 | GAGAL | 30 | 315/225 | -0.87 | 32 | -0.06 | -0.01 | 3.5 | -0.12 | +0.84 | -0.28 |
| 221 | `M18` EMA9/21 Pullback | **30.0**⌈ | 54 | 44 | 56 | 22 | GAGAL | 32 | 556/463 | -0.50 | 32 | -4.36 | -0.45 | 5.0 | +0.02 | +1.46 | 0.06 |
| 222 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 46 | 38 | 50 | 14 | GAGAL | 28 | 176/145 | -0.63 | 32 | -5.27 | -0.54 | 6.2 | -0.66 | -0.13 | -4.85 |
| 223 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **30.0**⌈ | 39 | 29 | 54 | 16 | GAGAL | 32 | 1374/1248 | -0.17 | 32 | -9.14 | -0.73 | 7.7 | -0.23 | +0.16 | -1.44 |
| 224 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 36 | 36 | 47 | 12 | GAGAL | 32 | 741/583 | -1.24 | 32 | -5.66 | -0.51 | 5.4 | -1.05 | -0.84 | -6.15 |
| 225 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 32 | 27 | 51 | 14 | GAGAL | 32 | 657/446 | -0.58 | 32 | -9.64 | -0.65 | 7.4 | -0.50 | -0.32 | -2.03 |
| 226 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 16 | 24 | 50 | 12 | GAGAL | 30 | 634/375 | -2.32 | 32 | -7.64 | -0.52 | 7.4 | -0.69 | -0.67 | -9.03 |
| 227 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 18 | 23 | 46 | 8 | GAGAL | 26 | 101/87 | -2.33 | 32 | -9.44 | -0.64 | 8.7 | -1.01 | -1.83 | -4.02 |
| 228 | `M90` Pring KST | **30.0** | 9 | 16 | 45 | 10 | BELUM CUKUP | 29 | 107/71 | -3.65 | 32 | -14.55 | -0.73 | 13.8 | -1.03 | -1.44 | -3.45 |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **28.6** | 0 | 12 | 31 | 7 | BELUM CUKUP | 19 | 52/34 | -4.76 | 32 | -17.90 | -0.93 | 12.2 | -2.20 | -2.09 | -10.93 |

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

