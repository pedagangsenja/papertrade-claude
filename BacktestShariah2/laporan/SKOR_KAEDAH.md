# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-02):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 220 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-03 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-02; 229 kaedah; 33 hari beli langsung (rejim ON 1, OFF 32). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-25 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = -0.286 (p = 0.000). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **63.7** | 82 | 73 | 61 | 95 | BELUM CUKUP | 25 | 88/52 | +0.74 | 33 | +6.16 | +0.88 | 3.3 | +1.03 | +2.68 | 1.77 |
| 2 | `M48` Cooper 1-2-3-4 | **60.2** | 78 | 66 | 57 | 83 | BELUM CUKUP | 24 | 89/30 | +0.80 | 33 | +11.06 | +1.93 | 2.3 | +0.75 | -0.45 | 1.45 |
| 3 | `M151` Outside Bar Failure | **59.5** | 64 | 78 | 57 | 65 | BELUM CUKUP | 30 | 165/88 | -0.40 | 33 | +5.54 | +1.38 | 1.4 | +0.21 | -0.20 | 0.36 |
| 4 | `N202X36` RSI2<10 dalam trend naik x X36 | **59.2** | 92 | 96 | 50 | 70 | BELUM CUKUP | 10 | 119/23 | +2.67 | 13 | +2.03 | +0.95 | 1.1 | +0.67 | – | – |
| 5 | `M74` Lulus Baharu Trend Template Mi | **59.2** | 68 | 70 | 58 | 59 | BELUM CUKUP | 33 | 126/86 | -0.25 | 33 | +6.22 | +0.85 | 3.2 | +0.30 | +0.15 | 0.46 |
| 6 | `M160` Measured Move Up | **59.0** | 54 | 75 | 62 | 87 | BELUM CUKUP | 31 | 202/150 | -0.83 | 33 | +6.07 | +1.06 | 2.4 | +0.79 | +0.52 | 4.36 |
| 7 | `M70` Pecahan Hari Dalam | **58.6** | 65 | 77 | 56 | 48 | BELUM CUKUP | 33 | 579/495 | -0.46 | 33 | +6.00 | +1.04 | 2.4 | +0.01 | -1.16 | 0.01 |
| 8 | `M133` Bull Hook (Crabel) | **57.2** | 62 | 68 | 61 | 74 | BELUM CUKUP | 19 | 61/52 | -0.31 | 33 | +4.30 | +0.71 | 2.9 | +1.10 | +3.27 | 7.28 |
| 9 | `N204X36` Undur RSI2, gap 2%, RSI silang | **56.7** | 79 | 97 | 55 | 70 | BELUM CUKUP | 7 | 18/3 | +2.21 | 8 | +3.74 | +1.81 | 1.0 | +2.12 | – | – |
| 10 | `M118` Expansion Pivot (Cooper) | **56.7** | 62 | 59 | 57 | 90 | BELUM CUKUP | 24 | 112/50 | -0.28 | 33 | +4.88 | +0.59 | 3.6 | +0.57 | +1.41 | 1.62 |
| 11 | `M25` VWAP Wave (proksi harian) | **56.3** | 60 | 65 | 60 | 53 | BELUM CUKUP | 29 | 225/187 | -0.68 | 33 | +5.56 | +0.69 | 4.0 | +0.57 | +1.32 | 2.65 |
| 12 | `M46` Jurang Naik Boleh Beli (Buyabl | **55.5** | 61 | 74 | 51 | 74 | BELUM CUKUP | 14 | 37/27 | -0.70 | 33 | +5.18 | +1.05 | 1.7 | +0.37 | +0.54 | 0.58 |
| 13 | `M23` Breitstein Kapitulasi + Kesina | **55.0** | 62 | 56 | 63 | 46 | BELUM CUKUP | 27 | 137/115 | -0.38 | 33 | +0.23 | +0.03 | 3.4 | +0.90 | +0.41 | 2.88 |
| 14 | `M158` Doubly Adaptive Profit Targets | **54.3** | 66 | 48 | 60 | 50 | BELUM CUKUP | 30 | 422/240 | -0.13 | 33 | +2.41 | +0.22 | 4.7 | +0.58 | +1.43 | 1.12 |
| 15 | `M142` Pecahan volum dari dasar (底部放量 | **54.1** | 75 | 46 | 48 | 80 | BELUM CUKUP | 19 | 58/14 | +1.01 | 31 | +2.85 | +0.34 | 3.5 | +0.35 | +2.50 | 0.54 |
| 16 | `M137` Livermore System | **54.0** | 48 | 64 | 57 | 66 | BELUM CUKUP | 31 | 201/104 | -1.20 | 33 | +7.23 | +1.22 | 2.2 | +0.16 | +0.93 | 0.26 |
| 17 | `N25X36` Supertrend + EMA + ADX>23 → ke | **53.6** | 55 | 63 | 50 | 70 | BELUM CUKUP | 19 | 157/68 | -0.74 | 20 | +2.99 | +0.67 | 1.7 | -0.05 | – | – |
| 18 | `M93` Bollinger Kaedah II: %b + MFI | **53.1** | 68 | 46 | 59 | 38 | BELUM CUKUP | 29 | 280/131 | +0.12 | 33 | +2.71 | +0.28 | 4.3 | +0.43 | +1.88 | 0.54 |
| 19 | `N75X14` RSI14 < 40 tanpa penapis → kel | **53.0** | 79 | 53 | 48 | 30 | BELUM CUKUP | 19 | 412/209 | +1.74 | 20 | -2.51 | -0.26 | 4.8 | -0.39 | – | – |
| 20 | `M145` Yum-Yum Continuation | **52.9** | 48 | 63 | 56 | 59 | BELUM CUKUP | 28 | 319/115 | -1.08 | 33 | +5.14 | +1.33 | 1.5 | +0.07 | +0.66 | 0.05 |
| 21 | `M35` Pocket Pivot Morales & Kacher | **52.9** | 63 | 48 | 57 | 44 | BELUM CUKUP | 31 | 412/347 | -0.27 | 33 | -0.59 | -0.06 | 5.9 | +0.20 | +0.73 | 0.89 |
| 22 | `N201X36` MA20 silang MA50 atas MA50 x X | **52.6** | 65 | 63 | 42 | 60 | BELUM CUKUP | 12 | 37/8 | +0.32 | 13 | +1.07 | +0.14 | 3.6 | +0.03 | – | – |
| 23 | `M104` High Tight Flag / Power Play | **52.5** | 85 | 99 | 50 | 85 | BELUM CUKUP | 2 | 2/0 | +18.30 | 18 | +3.71 | +10.00 | 0.1 | +2.51 | – | 10.23 |
| 24 | `M33` Supertrend + SMA10 | **52.5** | 42 | 61 | 57 | 87 | BELUM CUKUP | 27 | 232/130 | -1.64 | 33 | +7.92 | +1.09 | 2.8 | +0.29 | +0.50 | 1.27 |
| 25 | `N45X16` Undur EMA21 cerun positif → ke | **52.4** | 53 | 66 | 51 | 41 | BELUM CUKUP | 20 | 286/187 | -0.62 | 20 | +8.00 | +0.96 | 3.6 | -0.10 | – | – |
| 26 | `M10` EMA3 + CCI + MACD | **52.4** | 48 | 60 | 55 | 60 | BELUM CUKUP | 27 | 153/84 | -1.31 | 33 | +12.49 | +1.90 | 2.6 | +0.05 | +0.26 | 0.13 |
| 27 | `M51` O'Neil Cawan & Pemegang | **51.8** | 96 | 73 | 42 | 78 | BELUM CUKUP | 2 | 3/1 | +3.68 | 23 | +1.14 | +0.70 | 0.7 | +1.30 | – | 4.55 |
| 28 | `M45` High 52 Minggu (George & Hwang | **51.7** | 87 | 74 | 40 | 85 | BELUM CUKUP | 2 | 6/1 | +2.10 | 22 | +1.36 | +0.75 | 0.8 | +1.12 | – | 2.48 |
| 29 | `N124X15` Episodic pivot gap 8-10% → eko | **51.7** | 87 | 53 | 35 | 36 | BELUM CUKUP | 13 | 56/0 | +3.81 | 20 | +1.09 | +0.08 | 6.0 | +0.06 | – | – |
| 30 | `N75X17` RSI14 < 40 tanpa penapis → kel | **51.6** | 67 | 53 | 48 | 30 | BELUM CUKUP | 20 | 641/410 | +0.59 | 20 | -0.25 | -0.02 | 5.8 | -0.39 | – | – |
| 31 | `N68X36` Bullish engulfing + EMA21 → ke | **51.6** | 59 | 57 | 49 | 38 | BELUM CUKUP | 19 | 183/56 | -0.30 | 20 | +3.84 | +0.43 | 4.4 | -0.08 | – | – |
| 32 | `M131` Ross Hook (Joe Ross) | **51.5** | 57 | 53 | 57 | 31 | BELUM CUKUP | 30 | 294/169 | -0.81 | 33 | +2.54 | +0.29 | 4.4 | +0.22 | +0.57 | 0.45 |
| 33 | `M13` Garis Trend Action/Safety Line | **51.2** | 43 | 65 | 51 | 53 | BELUM CUKUP | 33 | 1166/824 | -1.61 | 33 | +7.53 | +1.14 | 2.3 | -0.53 | -0.43 | -1.36 |
| 34 | `M12` Parabolic SAR | **50.8** | 45 | 58 | 53 | 52 | BELUM CUKUP | 33 | 578/330 | -1.50 | 33 | +3.54 | +0.54 | 3.1 | -0.34 | -0.84 | -0.68 |
| 35 | `M24` Rotasi Momentum ROC12 + SMA200 | **50.5** | 79 | 90 | 27 | 65 | BELUM CUKUP | 1 | 1/0 | +4.22 | 2 | +0.44 | +2.73 | 0.1 | – | – | 5.01 |
| 36 | `M56` Gray & Vogel Momentum Lancar ( | **50.5** | 71 | 92 | 27 | 65 | BELUM CUKUP | 1 | 5/0 | +1.24 | 2 | +0.72 | +6.58 | 0.1 | – | – | 2.41 |
| 37 | `N53X36` Supertrend + ADX>25 → keluar s | **49.5** | 62 | 41 | 54 | 30 | BELUM CUKUP | 19 | 156/71 | +0.03 | 20 | -1.13 | -0.12 | 4.9 | +0.41 | – | – |
| 38 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **49.5** | 75 | 49 | 32 | 30 | BELUM CUKUP | 13 | 146/0 | +1.51 | 20 | -2.68 | -0.35 | 4.5 | -0.25 | – | – |
| 39 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **49.3** | 49 | 53 | 39 | 48 | BELUM CUKUP | 9 | 19/3 | -0.20 | 13 | -0.76 | -0.08 | 4.9 | +0.19 | – | – |
| 40 | `M37` Weinstein Peringkat 2 | **49.3** | 59 | 64 | 33 | 16 | BELUM CUKUP | 4 | 8/1 | +0.28 | 27 | +0.37 | +0.07 | 1.6 | +0.03 | – | 0.04 |
| 41 | `M07` Qullamaggie Breakout | **49.3** | 31 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 33 | -0.25 | -0.21 | 0.9 | -0.22 | – | -1.12 |
| 42 | `M124` 'Last' Stochastic Technique (C | **49.2** | 40 | 54 | 54 | 53 | BELUM CUKUP | 32 | 508/352 | -1.81 | 33 | +4.42 | +0.50 | 3.8 | -0.19 | -0.51 | -0.44 |
| 43 | `N42X14` Lonjakan volum 2x → keluar bil | **49.2** | 58 | 36 | 50 | 57 | BELUM CUKUP | 19 | 251/102 | +0.01 | 20 | +0.21 | +0.02 | 6.3 | -0.24 | – | – |
| 44 | `M138` 直升机空中加油 (Helikopter isi minyak | **49.2** | 64 | 62 | 29 | 15 | BELUM CUKUP | 4 | 4/0 | +0.18 | 26 | +0.15 | +0.07 | 0.9 | -0.14 | – | -0.27 |
| 45 | `M117` Landry Pullback (high 2 bulan) | **49.1** | 61 | 33 | 58 | 42 | BELUM CUKUP | 23 | 166/48 | +0.48 | 33 | -5.41 | -0.46 | 6.4 | +0.69 | +2.04 | 0.65 |
| 46 | `M100` Bulkowski Segi Empat & Segi Ti | **49.0** | 54 | 50 | 52 | 23 | BELUM CUKUP | 20 | 71/45 | -0.52 | 33 | +0.26 | +0.03 | 3.6 | +0.04 | +0.90 | 0.16 |
| 47 | `M54` IBD Power Trend | **48.9** | 46 | 51 | 53 | 36 | BELUM CUKUP | 27 | 241/146 | -1.52 | 33 | +4.32 | +0.41 | 5.5 | -0.22 | +0.16 | -0.40 |
| 48 | `M30` BB Free Bar + Himpitan 50/2.5 | **48.9** | 54 | 39 | 58 | 38 | BELUM CUKUP | 24 | 233/130 | -0.76 | 33 | +3.06 | +0.27 | 6.0 | +0.40 | +0.32 | 0.71 |
| 49 | `N42X15` Lonjakan volum 2x → ekori Chan | **48.9** | 69 | 41 | 33 | 51 | BELUM CUKUP | 19 | 227/0 | +0.68 | 20 | +1.01 | +0.08 | 6.9 | -0.27 | – | – |
| 50 | `M41` FW Penyatuan Mingguan | **48.9** | 60 | 33 | 46 | 46 | BELUM CUKUP | 7 | 70/15 | +0.50 | 32 | -3.74 | -0.32 | 6.2 | +0.55 | +1.99 | 0.80 |
| 51 | `N64X17` Episodic pivot → keluar bila a | **48.8** | 52 | 42 | 43 | 56 | BELUM CUKUP | 13 | 64/21 | -0.22 | 20 | +1.18 | +0.14 | 3.6 | -0.27 | – | – |
| 52 | `M27` Price Action 4 Tiang | **48.6** | 39 | 31 | 44 | 15 | BELUM CUKUP | 2 | 545/527 | -1.30 | 33 | -4.16 | -0.81 | 3.4 | -0.23 | – | -0.78 |
| 53 | `M102` Stockbee SLTB | **48.5** | 58 | 50 | 54 | 15 | BELUM CUKUP | 32 | 496/371 | -0.88 | 33 | +2.50 | +0.21 | 6.3 | -0.15 | -0.01 | -0.33 |
| 54 | `N55X13` BB + RSI + ADX>20 → keluar bil | **48.5** | 74 | 42 | 35 | 30 | BELUM CUKUP | 20 | 167/2 | +1.49 | 20 | -4.68 | -0.52 | 5.7 | -0.55 | – | – |
| 55 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **48.5** | 43 | 48 | 45 | 70 | BELUM CUKUP | 20 | 862/728 | -0.57 | 20 | -2.39 | -0.27 | 3.5 | -0.83 | – | – |
| 56 | `N37X17` Gap and go → keluar bila adx14 | **48.5** | 47 | 43 | 46 | 64 | BELUM CUKUP | 17 | 111/49 | -0.89 | 20 | +2.45 | +0.29 | 3.7 | -0.39 | – | – |
| 57 | `M80` Radge Saluran Purata Bergerak  | **48.4** | 54 | 37 | 59 | 37 | BELUM CUKUP | 29 | 317/133 | -0.33 | 33 | -0.93 | -0.09 | 5.7 | +0.40 | +1.58 | 0.52 |
| 58 | `N36X36` Pocket pivot → keluar selepas  | **48.4** | 42 | 48 | 45 | 70 | BELUM CUKUP | 20 | 267/142 | -1.50 | 20 | +3.89 | +0.41 | 4.0 | -0.83 | – | – |
| 59 | `M84` Jarak purata bergerak MAD 21/2 | **48.3** | 36 | 24 | 42 | 18 | BELUM CUKUP | 2 | 111/45 | -0.85 | 22 | -4.57 | -0.52 | 6.9 | +0.05 | – | 0.11 |
| 60 | `M21` Marius 3 Persediaan (Pecahan+J | **47.9** | 47 | 50 | 41 | 22 | BELUM CUKUP | 8 | 10/6 | -1.05 | 25 | -0.97 | -0.36 | 1.9 | +0.18 | – | 0.22 |
| 61 | `N50X14` Mampat + pecah volum 1.5x → ke | **47.7** | 60 | 40 | 40 | 30 | BELUM CUKUP | 16 | 56/17 | +0.75 | 20 | -5.36 | -0.38 | 7.5 | -0.59 | – | – |
| 62 | `N64X36` Episodic pivot → keluar selepa | **47.5** | 50 | 37 | 43 | 47 | BELUM CUKUP | 13 | 64/19 | -0.25 | 20 | +0.59 | +0.07 | 3.8 | -0.24 | – | – |
| 63 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.5** | 21 | 18 | 41 | 15 | BELUM CUKUP | 2 | 73/48 | -2.46 | 32 | -8.85 | -0.79 | 8.8 | -0.05 | – | -0.13 |
| 64 | `N16X13` RSI2<10 tanpa penapis → keluar | **47.3** | 59 | 40 | 39 | 30 | BELUM CUKUP | 18 | 320/12 | +0.57 | 20 | -4.79 | -0.36 | 8.1 | -0.58 | – | – |
| 65 | `M39` Radge Pecahan Bollinger 100 ha | **47.2** | 33 | 53 | 53 | 54 | BELUM CUKUP | 28 | 260/75 | -2.01 | 33 | +4.42 | +0.68 | 2.4 | -0.09 | -0.34 | -0.17 |
| 66 | `N119X13` 3 tutup turun berturut → kelua | **47.2** | 48 | 38 | 43 | 52 | BELUM CUKUP | 17 | 304/81 | -0.19 | 20 | -3.05 | -0.28 | 7.1 | -0.88 | – | – |
| 67 | `N65X36` Gap 4% + volum + hampir 52w →  | **47.2** | 46 | 34 | 36 | 59 | BELUM CUKUP | 8 | 35/6 | -0.58 | 20 | +0.32 | +0.04 | 3.5 | -0.41 | – | – |
| 68 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **46.8** | 47 | 42 | 48 | 30 | BELUM CUKUP | 20 | 797/663 | -0.23 | 20 | -4.94 | -0.36 | 5.8 | -0.42 | – | – |
| 69 | `M96` Momo India: Ranking Sharpe 3/6 | **46.8** | 14 | 18 | 11 | 15 | BELUM CUKUP | 2 | 13/6 | -4.56 | 22 | -5.97 | -0.73 | 7.4 | -2.76 | – | -10.45 |
| 70 | `N68X16` Bullish engulfing + EMA21 → ke | **46.6** | 46 | 41 | 48 | 30 | BELUM CUKUP | 19 | 182/71 | -0.71 | 20 | +0.63 | +0.05 | 6.7 | -0.26 | – | – |
| 71 | `N64X14` Episodic pivot → keluar bila r | **46.6** | 45 | 35 | 43 | 45 | BELUM CUKUP | 13 | 64/25 | -0.63 | 20 | -0.38 | -0.05 | 3.2 | -0.25 | – | – |
| 72 | `N25X16` Supertrend + EMA + ADX>23 → ke | **46.5** | 30 | 50 | 46 | 70 | BELUM CUKUP | 18 | 141/48 | -2.14 | 20 | +1.06 | +0.22 | 2.3 | -0.31 | – | – |
| 73 | `M129` Wick Play | **46.5** | 37 | 48 | 45 | 32 | BELUM CUKUP | 14 | 34/13 | -1.92 | 33 | +2.38 | +0.42 | 2.5 | -0.10 | – | -0.27 |
| 74 | `N64X16` Episodic pivot → keluar bila s | **46.5** | 44 | 35 | 44 | 44 | BELUM CUKUP | 13 | 64/25 | -0.52 | 20 | -0.48 | -0.06 | 3.2 | -0.24 | – | – |
| 75 | `M94` Pecutan Momentum (Chen, Yu & W | **46.4** | 6 | 9 | 24 | 15 | BELUM CUKUP | 2 | 45/0 | -5.47 | 22 | -11.82 | -0.54 | 12.4 | -0.55 | – | -1.71 |
| 76 | `N75X13` RSI14 < 40 tanpa penapis → kel | **46.3** | 60 | 36 | 37 | 30 | BELUM CUKUP | 19 | 220/3 | +0.79 | 20 | -6.45 | -0.55 | 6.1 | -0.44 | – | – |
| 77 | `N50X17` Mampat + pecah volum 1.5x → ke | **46.2** | 54 | 36 | 38 | 30 | BELUM CUKUP | 16 | 55/10 | +0.41 | 20 | -5.98 | -0.38 | 8.8 | -0.66 | – | – |
| 78 | `M149` 3-Step Pullback | **46.0** | 47 | 42 | 57 | 19 | BELUM CUKUP | 30 | 282/120 | -1.10 | 33 | +2.16 | +0.18 | 6.6 | +0.18 | -0.05 | 0.14 |
| 79 | `M132` Ascending Scallop (Bulkowski) | **46.0** | 38 | 50 | 53 | 22 | BELUM CUKUP | 23 | 103/55 | -1.90 | 33 | +2.65 | +0.34 | 3.5 | +0.05 | -0.46 | 0.28 |
| 80 | `M68` Kell Base n' Break | **46.0** | 40 | 50 | 49 | 21 | BELUM CUKUP | 21 | 68/20 | -1.65 | 33 | +2.17 | +0.27 | 3.1 | +0.06 | -0.79 | 0.29 |
| 81 | `N43X36` Undur EMA8 + penapis MA50 → ke | **45.9** | 41 | 42 | 46 | 34 | BELUM CUKUP | 20 | 338/135 | -1.05 | 20 | -1.07 | -0.15 | 3.4 | -0.66 | – | – |
| 82 | `N42X17` Lonjakan volum 2x → keluar bil | **45.9** | 54 | 29 | 50 | 30 | BELUM CUKUP | 19 | 268/115 | +0.15 | 20 | -3.86 | -0.26 | 8.6 | -0.24 | – | – |
| 83 | `M128` Inventory Retracement Bar (IRB | **45.7** | 50 | 37 | 56 | 20 | BELUM CUKUP | 30 | 230/166 | -0.66 | 33 | -2.29 | -0.21 | 7.3 | +0.03 | +0.39 | 0.12 |
| 84 | `M32` Momentum Burst | **45.7** | 50 | 31 | 53 | 28 | BELUM CUKUP | 21 | 80/51 | -0.78 | 33 | -2.52 | -0.18 | 8.8 | +0.17 | +1.01 | 0.30 |
| 85 | `M15` Break & Retest + Henti ATR | **45.6** | 48 | 31 | 58 | 36 | BELUM CUKUP | 32 | 355/305 | -0.38 | 33 | -7.81 | -0.51 | 7.9 | +0.24 | +1.54 | 0.52 |
| 86 | `N75X15` RSI14 < 40 tanpa penapis → eko | **45.6** | 61 | 35 | 32 | 30 | BELUM CUKUP | 19 | 214/0 | +0.83 | 20 | -6.45 | -0.55 | 6.1 | -0.42 | – | – |
| 87 | `M87` IBD Tapak Menaik | **45.6** | 36 | 37 | 44 | 24 | BELUM CUKUP | 10 | 13/8 | -1.94 | 33 | -2.46 | -0.31 | 4.7 | +0.11 | – | 0.30 |
| 88 | `M77` Undercut & Rally pada Purata B | **45.5** | 48 | 42 | 48 | 18 | BELUM CUKUP | 24 | 67/53 | -0.98 | 33 | -3.68 | -0.45 | 3.5 | -0.57 | +0.86 | -0.60 |
| 89 | `N73X13` Tutup bawah jalur bawah BB(20, | **45.5** | 55 | 34 | 38 | 30 | BELUM CUKUP | 19 | 241/4 | +0.45 | 20 | -6.54 | -0.57 | 6.8 | -0.43 | – | – |
| 90 | `M115` Bow Tie (Landry) | **45.2** | 33 | 35 | 49 | 34 | BELUM CUKUP | 12 | 37/31 | -2.14 | 33 | -4.21 | -0.44 | 5.9 | +0.17 | -0.27 | 0.67 |
| 91 | `N48X36` Inside day pecah → keluar sele | **45.1** | 44 | 33 | 46 | 38 | BELUM CUKUP | 20 | 468/344 | -0.18 | 20 | -6.07 | -0.70 | 5.8 | -0.68 | – | – |
| 92 | `N06X36` Golden cross MA50/MA200 → kelu | **45.1** | 44 | 41 | 35 | 30 | BELUM CUKUP | 17 | 44/6 | -0.36 | 20 | -3.98 | -0.53 | 3.9 | -0.81 | – | – |
| 93 | `M05` MACD Divergence + Pengesahan | **45.0** | 34 | 44 | 41 | 50 | BELUM CUKUP | 19 | 45/19 | -3.19 | 33 | +0.28 | +0.04 | 2.8 | -0.87 | -1.37 | -1.30 |
| 94 | `M38` Darvas Kotak | **45.0** | 24 | 23 | 38 | 42 | BELUM CUKUP | 6 | 31/2 | -1.56 | 32 | -4.94 | -0.43 | 7.4 | +0.27 | – | 0.89 |
| 95 | `M157` Consolidation Pivot Breakout ( | **44.7** | 26 | 40 | 32 | 15 | BELUM CUKUP | 7 | 9/4 | -1.85 | 30 | -1.56 | -0.46 | 1.9 | -0.65 | – | -1.16 |
| 96 | `M153` Range Leader | **44.6** | 49 | 36 | 53 | 17 | BELUM CUKUP | 33 | 1868/1610 | -0.35 | 33 | -4.52 | -0.35 | 8.5 | -0.32 | +0.65 | -1.83 |
| 97 | `M04` BB Squeeze Breakout | **44.6** | 38 | 37 | 57 | 26 | BELUM CUKUP | 25 | 161/91 | -1.85 | 33 | +3.30 | +0.31 | 5.4 | +0.26 | -0.19 | 0.39 |
| 98 | `M130` 多方炮 (dua lilin hijau mengapit  | **44.6** | 36 | 27 | 41 | 22 | BELUM CUKUP | 9 | 15/5 | -0.97 | 31 | -1.44 | -0.14 | 4.9 | +0.25 | – | 0.23 |
| 99 | `N113X36` 80-20 bar (sisi beli) → keluar | **44.5** | 44 | 33 | 46 | 30 | BELUM CUKUP | 20 | 707/537 | -0.08 | 20 | -7.60 | -0.56 | 8.9 | -0.72 | – | – |
| 100 | `N40X16` OBV tinggi baharu + MA50 → kel | **44.5** | 50 | 25 | 52 | 30 | BELUM CUKUP | 20 | 141/67 | +0.16 | 20 | -6.88 | -0.42 | 8.6 | +0.24 | – | – |
| 101 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **44.4** | 36 | 40 | 46 | 30 | BELUM CUKUP | 19 | 389/265 | -1.33 | 20 | -2.79 | -0.32 | 4.9 | -0.68 | – | – |
| 102 | `N65X14` Gap 4% + volum + hampir 52w →  | **44.4** | 27 | 29 | 36 | 34 | BELUM CUKUP | 8 | 35/13 | -1.94 | 20 | -1.51 | -0.18 | 3.7 | -0.61 | – | – |
| 103 | `N53X17` Supertrend + ADX>25 → keluar b | **44.3** | 33 | 38 | 46 | 33 | BELUM CUKUP | 17 | 120/32 | -1.56 | 20 | -0.22 | -0.02 | 5.6 | -0.11 | – | – |
| 104 | `M49` Ichimoku (Tutup Atas Awan + Te | **44.2** | 44 | 46 | 50 | 13 | BELUM CUKUP | 33 | 404/280 | -1.80 | 33 | +2.25 | +0.20 | 4.8 | -0.69 | -0.65 | -0.93 |
| 105 | `N09X36` Undur EMA10 + penapis EMA50 →  | **44.2** | 36 | 39 | 46 | 30 | BELUM CUKUP | 20 | 354/153 | -1.28 | 20 | -2.16 | -0.29 | 3.6 | -0.75 | – | – |
| 106 | `M64` O'Neil Tiga Minggu Ketat | **44.2** | 19 | 21 | 27 | 15 | BELUM CUKUP | 5 | 7/3 | -5.70 | 33 | -3.89 | -0.83 | 3.4 | -1.25 | – | -12.14 |
| 107 | `N07X16` Tiga MA tersusun → keluar bila | **44.1** | 31 | 44 | 48 | 30 | BELUM CUKUP | 20 | 194/85 | -1.77 | 20 | +0.27 | +0.04 | 3.1 | -0.39 | – | – |
| 108 | `N37X36` Gap and go → keluar selepas DU | **44.1** | 31 | 36 | 44 | 54 | BELUM CUKUP | 17 | 111/52 | -1.68 | 20 | +0.71 | +0.09 | 3.6 | -0.60 | – | – |
| 109 | `N113X16` 80-20 bar (sisi beli) → keluar | **44.0** | 45 | 29 | 46 | 30 | BELUM CUKUP | 20 | 748/591 | +0.07 | 20 | -8.32 | -0.58 | 9.7 | -0.68 | – | – |
| 110 | `N08X36` tutup>EMA20 tidak terlalu jauh | **44.0** | 36 | 40 | 43 | 30 | BELUM CUKUP | 20 | 831/557 | -1.06 | 20 | -4.03 | -0.42 | 4.7 | -1.05 | – | – |
| 111 | `M120` Reversal New Highs | **43.9** | 38 | 36 | 45 | 15 | BELUM CUKUP | 14 | 20/13 | -1.59 | 33 | -2.47 | -0.37 | 3.8 | -0.13 | – | -0.61 |
| 112 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **43.8** | 36 | 34 | 49 | 33 | BELUM CUKUP | 20 | 212/131 | -1.42 | 20 | -2.06 | -0.22 | 4.3 | -0.29 | – | – |
| 113 | `N66X36` 52w tinggi + pengesahan 1% → k | **43.8** | 32 | 27 | 38 | 51 | BELUM CUKUP | 12 | 46/8 | -1.30 | 19 | -1.81 | -0.22 | 4.1 | -0.37 | – | – |
| 114 | `N27X16` Ichimoku atas awan → keluar bi | **43.7** | 37 | 34 | 46 | 30 | BELUM CUKUP | 20 | 262/169 | -0.94 | 20 | -3.31 | -0.34 | 5.0 | -0.66 | – | – |
| 115 | `M105` Supertrend tulen | **43.6** | 37 | 40 | 56 | 19 | BELUM CUKUP | 29 | 415/236 | -1.86 | 33 | +1.64 | +0.13 | 6.1 | +0.05 | -0.01 | 0.13 |
| 116 | `N25X17` Supertrend + EMA + ADX>23 → ke | **43.6** | 27 | 42 | 46 | 36 | BELUM CUKUP | 17 | 132/47 | -2.17 | 20 | -0.56 | -0.08 | 3.3 | -0.36 | – | – |
| 117 | `N42X36` Lonjakan volum 2x → keluar sel | **43.5** | 41 | 29 | 46 | 30 | BELUM CUKUP | 20 | 282/185 | -0.73 | 20 | -4.11 | -0.39 | 6.0 | -0.67 | – | – |
| 118 | `M36` Turtle 55/20 | **43.4** | 42 | 36 | 55 | 16 | BELUM CUKUP | 30 | 371/233 | -1.54 | 33 | +0.13 | +0.01 | 7.9 | +0.00 | +0.24 | 0.00 |
| 119 | `N36X16` Pocket pivot → keluar bila sup | **43.4** | 34 | 37 | 46 | 30 | BELUM CUKUP | 20 | 281/164 | -1.49 | 20 | -0.16 | -0.01 | 4.9 | -0.70 | – | – |
| 120 | `N76X16` Tutup > MA50 (penapis trend tu | **43.4** | 32 | 40 | 43 | 30 | BELUM CUKUP | 20 | 645/521 | -1.15 | 20 | -2.54 | -0.27 | 4.1 | -1.02 | – | – |
| 121 | `M150` Trend Bar Failure (Brooks) | **43.3** | 38 | 38 | 52 | 20 | BELUM CUKUP | 27 | 126/101 | -1.23 | 33 | -4.68 | -0.48 | 5.0 | -0.31 | +1.32 | -1.02 |
| 122 | `N16X15` RSI2<10 tanpa penapis → ekori  | **43.3** | 50 | 30 | 30 | 30 | BELUM CUKUP | 18 | 291/0 | +0.36 | 20 | -8.44 | -0.54 | 10.4 | -0.64 | – | – |
| 123 | `M121` High 2 bull flag (Brooks) | **43.3** | 26 | 31 | 30 | 15 | BELUM CUKUP | 8 | 12/3 | -1.64 | 29 | -1.96 | -0.25 | 5.0 | -0.92 | – | -8.86 |
| 124 | `M111` Sistem Volatiliti Wilder | **43.2** | 38 | 41 | 56 | 14 | BELUM CUKUP | 31 | 314/180 | -1.75 | 33 | +1.55 | +0.15 | 5.3 | +0.02 | -0.72 | 0.06 |
| 125 | `M127` Slingshot Bullish | **43.2** | 35 | 38 | 50 | 19 | BELUM CUKUP | 22 | 116/95 | -1.68 | 33 | -5.61 | -0.58 | 5.3 | -0.45 | +1.03 | -0.53 |
| 126 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **43.2** | 37 | 31 | 47 | 30 | BELUM CUKUP | 20 | 327/111 | -1.15 | 20 | -2.43 | -0.15 | 7.8 | -0.58 | – | – |
| 127 | `N74X16` MACD atas garis isyarat (keada | **43.2** | 35 | 35 | 44 | 30 | BELUM CUKUP | 20 | 1296/1059 | -0.82 | 20 | -5.87 | -0.43 | 7.2 | -0.93 | – | – |
| 128 | `M106` DMI Wilder | **43.1** | 39 | 43 | 52 | 13 | BELUM CUKUP | 29 | 165/127 | -1.46 | 33 | -1.47 | -0.19 | 3.4 | -0.40 | -0.60 | -0.94 |
| 129 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **43.0** | 32 | 36 | 47 | 30 | BELUM CUKUP | 20 | 421/276 | -1.16 | 20 | -3.11 | -0.30 | 5.4 | -0.57 | – | – |
| 130 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **43.0** | 28 | 41 | 37 | 33 | BELUM CUKUP | 16 | 30/11 | -1.64 | 32 | -1.30 | -0.24 | 2.2 | -0.82 | – | -5.75 |
| 131 | `N76X36` Tutup > MA50 (penapis trend tu | **42.7** | 33 | 33 | 45 | 30 | BELUM CUKUP | 20 | 353/179 | -1.29 | 20 | -5.04 | -0.43 | 6.5 | -0.76 | – | – |
| 132 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **42.6** | 36 | 31 | 42 | 30 | BELUM CUKUP | 20 | 205/29 | -1.04 | 20 | -2.78 | -0.23 | 6.0 | -0.61 | – | – |
| 133 | `M144` Screw Bar | **42.6** | 18 | 29 | 36 | 15 | BELUM CUKUP | 8 | 29/26 | -5.17 | 31 | -7.22 | -0.82 | 3.6 | -0.93 | – | -1.15 |
| 134 | `N124X36` Episodic pivot gap 8-10% → kel | **42.5** | 29 | 27 | 41 | 30 | BELUM CUKUP | 13 | 57/30 | -1.57 | 20 | -4.59 | -0.39 | 6.1 | -0.63 | – | – |
| 135 | `N45X36` Undur EMA21 cerun positif → ke | **42.4** | 29 | 33 | 47 | 30 | BELUM CUKUP | 19 | 200/110 | -1.74 | 20 | -1.72 | -0.15 | 6.0 | -0.50 | – | – |
| 136 | `N119X15` 3 tutup turun berturut → ekori | **42.4** | 29 | 21 | 25 | 30 | BELUM CUKUP | 9 | 57/0 | -1.47 | 20 | -3.54 | -0.31 | 6.4 | -0.90 | – | – |
| 137 | `M116` 2/20 EMA Breakout (Landry) | **42.3** | 43 | 33 | 53 | 15 | BELUM CUKUP | 33 | 721/600 | -0.87 | 33 | -1.64 | -0.12 | 8.7 | -0.29 | -0.12 | -1.23 |
| 138 | `M119` 180 Bullish (Cooper) | **42.3** | 39 | 32 | 52 | 18 | BELUM CUKUP | 27 | 207/117 | -1.09 | 33 | -5.28 | -0.49 | 6.5 | -0.40 | +0.87 | -1.01 |
| 139 | `N51X16` BB squeeze + Supertrend → kelu | **42.2** | 25 | 36 | 31 | 30 | BELUM CUKUP | 13 | 20/5 | -1.72 | 20 | -3.85 | -0.47 | 4.6 | -1.06 | – | – |
| 140 | `M44` Tapak Rata IBD | **42.2** | 23 | 37 | 33 | 15 | BELUM CUKUP | 11 | 12/8 | -3.56 | 33 | -4.17 | -0.73 | 3.9 | -1.15 | – | -18.00 |
| 141 | `N56X36` RSI>50 + ADX>20 → keluar selep | **42.0** | 31 | 31 | 46 | 30 | BELUM CUKUP | 20 | 340/190 | -1.24 | 20 | -5.30 | -0.40 | 7.2 | -0.67 | – | – |
| 142 | `M01` Bollinger Band + RSI | **41.9** | 58 | 21 | 48 | 16 | BELUM CUKUP | 26 | 141/48 | +0.78 | 33 | -8.79 | -0.52 | 8.0 | -0.46 | +0.30 | -1.63 |
| 143 | `N40X36` OBV tinggi baharu + MA50 → kel | **41.9** | 45 | 18 | 50 | 30 | BELUM CUKUP | 20 | 117/37 | +0.01 | 20 | -9.85 | -0.68 | 9.2 | +0.22 | – | – |
| 144 | `M34` Carter TTM Squeeze | **41.7** | 41 | 29 | 53 | 15 | BELUM CUKUP | 27 | 117/69 | -1.39 | 33 | -2.90 | -0.23 | 6.7 | -0.10 | -0.11 | -0.22 |
| 145 | `M107` Golden Cross SMA50/200 | **41.7** | 33 | 36 | 47 | 17 | BELUM CUKUP | 24 | 54/15 | -1.34 | 33 | -2.51 | -0.24 | 4.7 | -0.12 | +0.59 | -0.17 |
| 146 | `N08X16` tutup>EMA20 tidak terlalu jauh | **41.7** | 29 | 33 | 43 | 30 | BELUM CUKUP | 20 | 982/755 | -1.08 | 20 | -6.55 | -0.56 | 5.9 | -1.03 | – | – |
| 147 | `M135` 3rd Watch | **41.7** | 20 | 22 | 36 | 15 | BELUM CUKUP | 9 | 15/7 | -6.86 | 33 | -3.38 | -0.40 | 4.9 | -0.70 | – | -3.87 |
| 148 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.6** | 32 | 42 | 51 | 14 | BELUM CUKUP | 29 | 148/65 | -2.15 | 33 | +2.71 | +0.25 | 5.4 | -0.37 | -0.36 | -1.17 |
| 149 | `N22X36` BB pecah atas + RSI → keluar s | **41.5** | 24 | 33 | 50 | 30 | BELUM CUKUP | 19 | 149/80 | -2.36 | 20 | -2.68 | -0.23 | 5.8 | -0.10 | – | – |
| 150 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **41.4** | 41 | 30 | 54 | 16 | BELUM CUKUP | 33 | 1383/1286 | -0.17 | 33 | -8.35 | -0.67 | 7.8 | -0.23 | +0.15 | -1.39 |
| 151 | `N38X36` VCP pecah → keluar selepas DUA | **41.4** | 27 | 37 | 40 | 30 | BELUM CUKUP | 20 | 71/29 | -1.57 | 20 | -4.11 | -0.50 | 4.1 | -0.93 | – | – |
| 152 | `N33X14` Donchian20 + penapis MA200 → k | **41.3** | 24 | 29 | 45 | 30 | BELUM CUKUP | 16 | 141/65 | -3.35 | 20 | -2.85 | -0.47 | 3.6 | -0.55 | – | – |
| 153 | `N37X14` Gap and go → keluar bila rsi14 | **41.3** | 26 | 26 | 45 | 30 | BELUM CUKUP | 16 | 109/49 | -1.79 | 20 | -2.51 | -0.19 | 6.1 | -0.40 | – | – |
| 154 | `M26` Garis Trend Undur 3 Sentuhan + | **41.1** | 36 | 31 | 49 | 17 | BELUM CUKUP | 26 | 106/74 | -0.78 | 33 | -6.47 | -0.63 | 5.3 | -0.52 | +0.46 | -0.67 |
| 155 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **41.1** | 22 | 34 | 46 | 30 | BELUM CUKUP | 18 | 153/74 | -2.81 | 20 | -1.59 | -0.16 | 4.4 | -0.50 | – | – |
| 156 | `M134` First Kiss After Daylight (Lan | **41.0** | 30 | 35 | 50 | 15 | BELUM CUKUP | 24 | 72/41 | -2.43 | 33 | -2.62 | -0.24 | 6.2 | -0.12 | -0.01 | -0.14 |
| 157 | `M67` Rayner Teo: Ujian Ketiga pada  | **41.0** | 38 | 35 | 46 | 6 | BELUM CUKUP | 21 | 37/28 | -1.80 | 33 | -2.56 | -0.21 | 7.6 | -0.40 | -2.40 | -1.45 |
| 158 | `N42X16` Lonjakan volum 2x → keluar bil | **41.0** | 33 | 23 | 46 | 30 | BELUM CUKUP | 20 | 288/198 | -0.96 | 20 | -6.33 | -0.59 | 6.6 | -0.71 | – | – |
| 159 | `M50` Elder Triple Screen | **40.9** | 39 | 29 | 53 | 16 | BELUM CUKUP | 33 | 710/540 | -1.17 | 33 | -7.93 | -0.57 | 8.0 | -0.31 | +0.24 | -0.50 |
| 160 | `M91` Stochastic Pop (Bernstein/Stec | **40.9** | 29 | 21 | 52 | 36 | BELUM CUKUP | 19 | 42/35 | -3.19 | 33 | -0.72 | -0.04 | 9.0 | +0.24 | -1.32 | 0.86 |
| 161 | `M89` Chande 65sma-3cc | **40.8** | 32 | 36 | 53 | 12 | BELUM CUKUP | 29 | 240/158 | -2.32 | 33 | -1.48 | -0.13 | 6.4 | -0.30 | -0.69 | -0.85 |
| 162 | `N33X36` Donchian20 + penapis MA200 → k | **40.8** | 21 | 27 | 44 | 30 | BELUM CUKUP | 15 | 114/54 | -2.91 | 20 | -3.83 | -0.44 | 4.4 | -0.52 | – | – |
| 163 | `N36X14` Pocket pivot → keluar bila rsi | **40.7** | 26 | 28 | 45 | 34 | BELUM CUKUP | 20 | 279/108 | -1.78 | 20 | -2.57 | -0.25 | 5.3 | -0.78 | – | – |
| 164 | `M88` O'Neil Shakeout +3 | **40.6** | 30 | 36 | 50 | 14 | BELUM CUKUP | 26 | 132/80 | -3.09 | 33 | -1.84 | -0.12 | 8.6 | -0.52 | -0.34 | -0.81 |
| 165 | `M99` Three Line Break | **40.5** | 34 | 36 | 52 | 11 | BELUM CUKUP | 31 | 257/148 | -1.89 | 33 | +0.06 | +0.01 | 6.0 | -0.45 | -0.99 | -1.51 |
| 166 | `N54X16` Supertrend + RSI>50 → keluar b | **40.5** | 20 | 24 | 42 | 62 | BELUM CUKUP | 16 | 173/72 | -3.73 | 20 | -2.81 | -0.30 | 5.4 | -0.87 | – | – |
| 167 | `M136` Short/Intermediate-term Low (L | **40.4** | 29 | 39 | 51 | 16 | BELUM CUKUP | 33 | 1119/553 | -2.17 | 33 | -2.03 | -0.19 | 4.6 | -0.50 | +0.41 | -0.30 |
| 168 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **40.4** | 23 | 32 | 45 | 30 | BELUM CUKUP | 20 | 466/343 | -1.74 | 20 | -3.64 | -0.36 | 5.5 | -0.81 | – | – |
| 169 | `N37X16` Gap and go → keluar bila super | **40.4** | 24 | 25 | 45 | 30 | BELUM CUKUP | 17 | 110/60 | -1.80 | 20 | -2.56 | -0.36 | 3.9 | -0.52 | – | – |
| 170 | `M126` Hidden Smash Day (beli, Larry  | **40.4** | 20 | 30 | 38 | 15 | BELUM CUKUP | 13 | 21/12 | -2.67 | 32 | -5.33 | -0.66 | 5.4 | -0.56 | – | -0.62 |
| 171 | `M57` Landry Trend Knockout (TKO) | **40.3** | 36 | 35 | 48 | 11 | BELUM CUKUP | 32 | 211/159 | -1.81 | 33 | -3.72 | -0.43 | 4.8 | -0.89 | -0.95 | -2.24 |
| 172 | `N33X16` Donchian20 + penapis MA200 → k | **40.2** | 20 | 25 | 44 | 30 | BELUM CUKUP | 15 | 122/58 | -3.99 | 20 | -3.60 | -0.51 | 3.6 | -0.59 | – | – |
| 173 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **40.1** | 20 | 33 | 46 | 30 | BELUM CUKUP | 19 | 234/95 | -2.02 | 20 | -2.74 | -0.29 | 4.4 | -0.66 | – | – |
| 174 | `N51X36` BB squeeze + Supertrend → kelu | **40.1** | 18 | 29 | 30 | 30 | BELUM CUKUP | 13 | 20/7 | -2.28 | 20 | -4.66 | -0.55 | 5.1 | -1.30 | – | – |
| 175 | `M92` CCI-50 | **40.0** | 34 | 30 | 52 | 16 | BELUM CUKUP | 33 | 740/567 | -1.07 | 33 | -7.21 | -0.53 | 6.9 | -0.48 | +0.22 | -0.91 |
| 176 | `M14` Walking with the Whales | **39.9** | 41 | 24 | 52 | 16 | BELUM CUKUP | 33 | 1230/950 | -0.81 | 33 | -10.63 | -0.65 | 9.9 | -0.45 | +0.16 | -0.73 |
| 177 | `N07X36` Tiga MA tersusun → keluar sele | **39.9** | 23 | 28 | 47 | 30 | BELUM CUKUP | 20 | 188/71 | -1.94 | 20 | -4.18 | -0.52 | 4.8 | -0.39 | – | – |
| 178 | `N31X36` Turtle sistem 2 → keluar selep | **39.9** | 21 | 25 | 42 | 30 | BELUM CUKUP | 16 | 119/28 | -2.76 | 20 | -2.61 | -0.27 | 4.7 | -0.58 | – | – |
| 179 | `N35X36` Pecah 52 minggu tinggi → kelua | **39.8** | 20 | 28 | 38 | 30 | BELUM CUKUP | 16 | 66/15 | -2.74 | 20 | -1.79 | -0.28 | 3.1 | -0.79 | – | – |
| 180 | `M95` Nisbah Kebaharuan High 52 Ming | **39.6** | 31 | 26 | 52 | 16 | BELUM CUKUP | 25 | 140/84 | -1.45 | 33 | -7.76 | -0.62 | 7.6 | -0.19 | +0.14 | -0.38 |
| 181 | `N53X16` Supertrend + ADX>25 → keluar b | **39.6** | 20 | 27 | 47 | 30 | BELUM CUKUP | 18 | 134/51 | -2.40 | 20 | -5.35 | -0.50 | 6.8 | -0.23 | – | – |
| 182 | `M11` NR7 Breakout + Volume | **39.4** | 35 | 26 | 50 | 14 | BELUM CUKUP | 29 | 157/116 | -0.66 | 33 | -9.32 | -0.54 | 10.4 | -0.58 | -0.30 | -0.54 |
| 183 | `M55` Guppy GMMA | **39.2** | 34 | 27 | 51 | 14 | BELUM CUKUP | 30 | 357/212 | -1.41 | 33 | -6.75 | -0.59 | 6.5 | -0.51 | -0.34 | -1.18 |
| 184 | `M31` Band Walk (BB 20/2) | **39.1** | 37 | 18 | 56 | 23 | BELUM CUKUP | 28 | 415/220 | -1.25 | 33 | -4.30 | -0.26 | 9.8 | +0.10 | +0.81 | 0.16 |
| 185 | `N57X36` ADX bangkit daripada <20 → kel | **39.0** | 18 | 24 | 41 | 30 | BELUM CUKUP | 16 | 84/28 | -3.99 | 20 | -2.85 | -0.35 | 4.5 | -0.68 | – | – |
| 186 | `N27X36` Ichimoku atas awan → keluar se | **38.9** | 21 | 24 | 43 | 30 | BELUM CUKUP | 19 | 148/60 | -2.34 | 20 | -3.79 | -0.30 | 6.6 | -0.77 | – | – |
| 187 | `M152` Spike & Ledge | **38.8** | 24 | 35 | 44 | 16 | BELUM CUKUP | 26 | 72/16 | -2.72 | 33 | -1.89 | -0.15 | 5.6 | -0.50 | +0.20 | -1.24 |
| 188 | `N80X36` Tinggi sepanjang masa → keluar | **38.8** | 17 | 22 | 38 | 30 | BELUM CUKUP | 15 | 53/13 | -2.99 | 20 | -3.50 | -0.50 | 3.8 | -0.70 | – | – |
| 189 | `M148` Natural Number Method | **38.6** | 28 | 38 | 46 | 9 | BELUM CUKUP | 32 | 278/238 | -2.38 | 33 | -2.91 | -0.27 | 5.6 | -1.06 | -1.53 | -3.91 |
| 190 | `M29` EMA3 + RSI75 + Stokastik | **38.4** | 34 | 27 | 44 | 5 | BELUM CUKUP | 22 | 71/48 | -1.22 | 33 | -9.04 | -0.65 | 9.1 | -0.91 | -2.70 | -3.71 |
| 191 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **38.2** | 17 | 22 | 45 | 30 | BELUM CUKUP | 18 | 150/62 | -3.29 | 20 | -5.08 | -0.55 | 4.7 | -0.51 | – | – |
| 192 | `M06` Minervini VCP Breakout | **38.1** | 25 | 33 | 49 | 10 | BELUM CUKUP | 28 | 101/62 | -2.62 | 33 | -3.65 | -0.39 | 5.1 | -0.55 | -1.19 | -1.33 |
| 193 | `M140` 猎豹出击 (Serangan Cheetah) | **38.1** | 22 | 21 | 40 | 14 | BELUM CUKUP | 17 | 49/30 | -2.79 | 33 | -7.69 | -0.82 | 5.7 | -1.06 | -0.23 | -1.06 |
| 194 | `M59` Anjakan Julat RSI | **38.0** | 21 | 20 | 45 | 3 | BELUM CUKUP | 14 | 36/24 | -5.50 | 33 | -4.76 | -0.46 | 6.1 | -0.37 | -3.12 | -1.10 |
| 195 | `M66` IBD Undur Pertama ke Purata 50 | **37.9** | 32 | 24 | 51 | 13 | BELUM CUKUP | 32 | 383/244 | -1.48 | 33 | -6.89 | -0.53 | 8.5 | -0.58 | -0.46 | -1.25 |
| 196 | `N29X36` PSAR naik + tutup>MA50 → kelua | **37.9** | 17 | 24 | 42 | 30 | BELUM CUKUP | 19 | 294/138 | -2.05 | 20 | -7.47 | -0.51 | 9.8 | -1.09 | – | – |
| 197 | `M125` 2-Bar Breakout | **37.8** | 28 | 30 | 51 | 12 | BELUM CUKUP | 33 | 1472/693 | -2.40 | 33 | -2.78 | -0.19 | 6.8 | -0.60 | -0.76 | -0.33 |
| 198 | `N22X14` BB pecah atas + RSI → keluar b | **37.8** | 17 | 22 | 47 | 30 | BELUM CUKUP | 19 | 167/80 | -3.41 | 20 | -7.01 | -0.58 | 6.9 | -0.51 | – | – |
| 199 | `M47` Holy Grail Raschke | **37.5** | 25 | 24 | 38 | 12 | BELUM CUKUP | 21 | 61/48 | -1.41 | 33 | -8.38 | -0.67 | 7.8 | -1.61 | -0.90 | -12.65 |
| 200 | `N57X16` ADX bangkit daripada <20 → kel | **37.1** | 15 | 18 | 42 | 30 | BELUM CUKUP | 17 | 84/43 | -4.59 | 20 | -4.94 | -0.55 | 5.3 | -0.74 | – | – |
| 201 | `M141` First Thrust (Landry) | **37.1** | 4 | 5 | 35 | 15 | BELUM CUKUP | 9 | 27/19 | -7.21 | 33 | -14.49 | -0.77 | 9.8 | -1.19 | – | -3.93 |
| 202 | `M02` MACD + SMA200 | **36.7** | 29 | 24 | 47 | 14 | BELUM CUKUP | 33 | 214/136 | -2.63 | 33 | -2.83 | -0.18 | 8.4 | -1.07 | -0.32 | -6.31 |
| 203 | `N22X16` BB pecah atas + RSI → keluar b | **36.7** | 15 | 16 | 48 | 30 | BELUM CUKUP | 18 | 150/82 | -4.02 | 20 | -6.79 | -0.65 | 6.4 | -0.31 | – | – |
| 204 | `M101` Bulkowski: Tiga lembah menaik | **36.5** | 20 | 14 | 51 | 22 | BELUM CUKUP | 20 | 49/29 | -2.27 | 33 | -8.63 | -0.58 | 9.9 | +0.16 | -0.87 | 0.35 |
| 205 | `M155` Market Cycle Strategy | **36.4** | 24 | 26 | 51 | 14 | BELUM CUKUP | 33 | 959/681 | -2.84 | 33 | -4.58 | -0.37 | 6.3 | -0.51 | -0.18 | -1.41 |
| 206 | `N29X16` PSAR naik + tutup>MA50 → kelua | **36.2** | 13 | 22 | 42 | 30 | BELUM CUKUP | 20 | 401/269 | -1.99 | 20 | -7.32 | -0.62 | 7.4 | -1.13 | – | – |
| 207 | `M82` Arthur Hill Rotasi Sasaran 10% | **35.5** | 30 | 15 | 53 | 17 | BELUM CUKUP | 33 | 632/323 | -1.47 | 33 | -4.52 | -0.23 | 12.2 | -0.35 | +0.63 | -1.31 |
| 208 | `N39X36` NR7 kemudian pecah → keluar se | **35.5** | 5 | 4 | 34 | 30 | BELUM CUKUP | 11 | 46/12 | -3.22 | 19 | -12.27 | -0.81 | 9.9 | -1.03 | – | – |
| 209 | `M161` EMA 10/21 + Supertrend (10,3) | **35.4** | 28 | 16 | 54 | 17 | BELUM CUKUP | 33 | 616/413 | -1.02 | 33 | -14.16 | -0.64 | 13.3 | -0.20 | +0.65 | -0.42 |
| 210 | `N54X36` Supertrend + RSI>50 → keluar s | **35.3** | 14 | 14 | 44 | 30 | BELUM CUKUP | 19 | 261/158 | -2.05 | 20 | -10.75 | -0.74 | 10.0 | -0.93 | – | – |
| 211 | `M79` Radge: 20% Flipper | **34.6** | 20 | 25 | 47 | 12 | BELUM CUKUP | 32 | 550/258 | -3.77 | 33 | -5.93 | -0.37 | 8.6 | -0.98 | -0.75 | -1.97 |
| 212 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **34.4** | 10 | 16 | 46 | 30 | BELUM CUKUP | 20 | 277/155 | -2.00 | 20 | -11.67 | -0.84 | 8.8 | -0.72 | – | – |
| 213 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **34.1** | 7 | 16 | 43 | 30 | BELUM CUKUP | 18 | 233/92 | -2.58 | 20 | -13.02 | -0.67 | 12.1 | -0.97 | – | – |
| 214 | `M81` Bensdorp Long Trend High Momen | **33.8** | 3 | 8 | 45 | 16 | BELUM CUKUP | 13 | 431/228 | -5.01 | 33 | -20.29 | -0.77 | 17.8 | -0.88 | +0.37 | -2.50 |
| 215 | `M154` HOLP (High of Low Period) | **33.7** | 14 | 20 | 45 | 12 | BELUM CUKUP | 25 | 146/56 | -2.27 | 33 | -9.60 | -0.62 | 9.0 | -0.90 | -0.87 | -3.34 |
| 216 | `M147` Improved Three-Bar Pullback | **33.3** | 11 | 15 | 40 | 11 | BELUM CUKUP | 20 | 126/64 | -5.33 | 33 | -13.23 | -0.62 | 11.0 | -1.44 | -1.11 | -1.28 |
| 217 | `M122` Moving Momentum (ChartSchool) | **32.9** | 18 | 22 | 42 | 10 | BELUM CUKUP | 32 | 196/91 | -2.74 | 33 | -9.64 | -0.57 | 8.6 | -1.51 | -1.45 | -4.60 |
| 218 | `M123` CCI Correction (Lambert, Chart | **32.2** | 16 | 22 | 37 | 11 | BELUM CUKUP | 31 | 287/241 | -1.54 | 33 | -15.53 | -0.91 | 10.5 | -2.18 | -1.17 | -4.07 |
| 219 | `M90` Pring KST | **30.2** | 10 | 16 | 46 | 10 | BELUM CUKUP | 30 | 110/72 | -3.37 | 33 | -14.23 | -0.71 | 13.9 | -0.96 | -1.41 | -3.14 |
| 220 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 57 | 72 | 48 | 53 | GAGAL | 33 | 2721/2309 | -0.56 | 33 | +9.82 | +1.60 | 3.2 | -0.92 | -0.58 | -4.89 |
| 221 | `M08` SMA20 + SMA200 | **30.0**⌈ | 53 | 50 | 55 | 58 | GAGAL | 31 | 321/239 | -0.74 | 33 | -0.53 | -0.10 | 3.4 | -0.07 | +0.80 | -0.15 |
| 222 | `M18` EMA9/21 Pullback | **30.0**⌈ | 56 | 45 | 56 | 28 | GAGAL | 33 | 578/476 | -0.40 | 33 | -3.86 | -0.40 | 5.0 | +0.09 | +1.42 | 0.26 |
| 223 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 49 | 39 | 50 | 15 | GAGAL | 28 | 176/155 | -0.50 | 33 | -5.07 | -0.52 | 6.1 | -0.58 | +0.02 | -4.25 |
| 224 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 41 | 38 | 48 | 12 | GAGAL | 33 | 754/606 | -1.08 | 33 | -4.43 | -0.40 | 5.4 | -0.95 | -0.82 | -5.45 |
| 225 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 39 | 26 | 52 | 16 | GAGAL | 32 | 329/261 | -0.85 | 33 | -6.30 | -0.44 | 8.9 | -0.48 | +0.23 | -1.34 |
| 226 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 33 | 27 | 51 | 14 | GAGAL | 33 | 694/462 | -0.63 | 33 | -9.16 | -0.62 | 7.5 | -0.52 | -0.33 | -2.08 |
| 227 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 18 | 24 | 50 | 12 | GAGAL | 31 | 635/384 | -2.34 | 33 | -7.08 | -0.48 | 7.6 | -0.70 | -0.66 | -8.85 |
| 228 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 16 | 21 | 45 | 8 | GAGAL | 26 | 101/91 | -2.43 | 33 | -10.64 | -0.72 | 8.7 | -1.11 | -1.82 | -4.22 |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **28.2** | 1 | 12 | 32 | 6 | BELUM CUKUP | 20 | 53/36 | -4.48 | 33 | -18.18 | -0.92 | 12.7 | -2.11 | -2.48 | -11.58 |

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

