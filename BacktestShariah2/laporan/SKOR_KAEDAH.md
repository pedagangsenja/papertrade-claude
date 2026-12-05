# Skor Kaedah 0–100 (pangkat maklumat, BUKAN keputusan)

> **Status keputusan (kad skor, harga 2026-12-04):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 179 · GAGAL 50 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Dijana 2026-12-05 oleh `standard/skor_kaedah.py` (Actions `analisis.yml`, selepas kad skor). Harga pada tutup 2026-12-04; 229 kaedah; 35 hari beli langsung (rejim ON 1, OFF 34). Pradaftar 2026-11-09: `standard/SPEC_SKOR_KAEDAH.md` (berat dan sauh dikunci `ujian/test_skor_kaedah.py::TestKunci`). Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Cara membaca

- **Skor** = min geometri berberat empat tiang (Untung 35 · Tahan 30 · Bukti 25 · Konsisten 10), dikecut ke 50 mengikut data: berat data = hari beli ÷ (hari beli + 20). Kaedah dengan 2 hari beli tidak boleh menjauhi 50. 100 = unggul semua segi; 50 = neutral/tiada bukti; < 50 = lebih buruk daripada neutral.
- **Siling** ikut kad skor: NEGATIF ≤ 20, GANTUNG/BERSARA ≤ 30, GAGAL ≤ 40. Tanda ⌈ = siling terpakai.
- **Satu-satunya status yang membenarkan wang sebenar ialah TERBUKTI dalam `laporan/KAD_SKOR.md`.** Skor tinggi dengan status BELUM CUKUP bermaksud "paling menjanjikan setakat ini", bukan "selamat".
- Deflasi ujian berganda (López de Prado): sauh t Bukti C1 = maks(2.0, E[maks 229 normal]) = 2.81.
- **Semakan kebolehramalan:** skor pada 2026-11-27 lawan pulangan lorong T4 sejak itu, 227 kaedah: Spearman ρ = -0.141 (p = 0.034). Belum ada bukti skor meramal pangkat; jangan pilih kaedah dengannya.
- Metrik T4 (A2, B1, B2, D1) dikira atas lorong T4 L1 **dipotong pada sesi LANGSUNG pertama** kaedah itu (Mxx 2026-10-16, Nxx/GB 2026-11-03) dan diasas semula; sesi isian bina semula tidak dikira (pindaan 9 Nov 2026 (a)). Lajur "T4 sesi/pul" di bawah ialah potongan itu, bukan lorong penuh `T4_KAEDAH.md`.

## Semua kaedah, susun ikut Skor

| # | Kaedah | Skor | Untung | Tahan | Bukti | Konsisten | Status kad | Hari beli | Posisi/tutup | Jangkaan % | T4 sesi | T4 pul % | T4 pul/|MDD| | Ulcer | t buku | Lift | WFE |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | `M146` 3-Bar Momentum Pattern | **66.8** | 89 | 79 | 63 | 95 | BELUM CUKUP | 27 | 92/54 | +1.20 | 35 | +8.74 | +1.25 | 3.2 | +1.22 | +2.69 | 1.97 |
| 2 | `M151` Outside Bar Failure | **61.3** | 67 | 79 | 58 | 71 | BELUM CUKUP | 31 | 169/93 | -0.11 | 35 | +6.84 | +1.71 | 1.4 | +0.35 | -0.23 | 0.57 |
| 3 | `N202X36` RSI2<10 dalam trend naik x X36 | **61.2** | 96 | 96 | 52 | 70 | BELUM CUKUP | 12 | 129/24 | +3.02 | 15 | +2.29 | +0.92 | 1.3 | +0.85 | – | – |
| 4 | `M48` Cooper 1-2-3-4 | **61.0** | 78 | 67 | 58 | 83 | BELUM CUKUP | 25 | 92/34 | +0.90 | 35 | +11.48 | +2.00 | 2.2 | +0.78 | -0.49 | 1.42 |
| 5 | `M70` Pecahan Hari Dalam | **60.0** | 66 | 78 | 57 | 56 | BELUM CUKUP | 35 | 615/521 | -0.35 | 35 | +7.06 | +1.22 | 2.3 | +0.09 | -1.14 | 0.18 |
| 6 | `M74` Lulus Baharu Trend Template Mi | **59.2** | 66 | 68 | 58 | 66 | BELUM CUKUP | 35 | 132/90 | -0.35 | 35 | +5.26 | +0.72 | 3.1 | +0.25 | +0.12 | 0.37 |
| 7 | `M25` VWAP Wave (proksi harian) | **58.6** | 63 | 69 | 61 | 62 | BELUM CUKUP | 31 | 244/197 | -0.50 | 35 | +6.76 | +0.85 | 4.0 | +0.67 | +1.31 | 2.94 |
| 8 | `N204X36` Undur RSI2, gap 2%, RSI silang | **58.2** | 92 | 98 | 58 | 70 | BELUM CUKUP | 7 | 18/3 | +4.93 | 10 | +7.62 | +3.69 | 0.9 | +2.49 | – | – |
| 9 | `M118` Expansion Pivot (Cooper) | **58.2** | 69 | 58 | 58 | 90 | BELUM CUKUP | 26 | 116/56 | +0.02 | 35 | +4.28 | +0.51 | 3.9 | +0.66 | +1.41 | 1.78 |
| 10 | `M10` EMA3 + CCI + MACD | **57.1** | 64 | 61 | 57 | 74 | BELUM CUKUP | 29 | 162/85 | -0.48 | 35 | +12.85 | +1.95 | 2.5 | +0.25 | +0.25 | 0.62 |
| 11 | `M23` Breitstein Kapitulasi + Kesina | **56.9** | 68 | 60 | 64 | 46 | BELUM CUKUP | 29 | 143/115 | -0.26 | 35 | +1.24 | +0.18 | 3.4 | +0.99 | +0.24 | 2.99 |
| 12 | `M46` Jurang Naik Boleh Beli (Buyabl | **56.4** | 64 | 74 | 52 | 74 | BELUM CUKUP | 16 | 42/28 | -0.55 | 35 | +5.87 | +1.19 | 1.6 | +0.40 | +0.53 | 0.58 |
| 13 | `M133` Bull Hook (Crabel) | **56.3** | 60 | 65 | 60 | 70 | BELUM CUKUP | 20 | 63/55 | -0.49 | 35 | +3.44 | +0.57 | 3.0 | +1.02 | +3.20 | 6.44 |
| 14 | `N25X36` Supertrend + EMA + ADX>23 → ke | **56.3** | 66 | 65 | 52 | 70 | BELUM CUKUP | 21 | 178/78 | -0.18 | 22 | +3.29 | +0.74 | 1.6 | +0.10 | – | – |
| 15 | `N45X16` Undur EMA21 cerun positif → ke | **56.0** | 61 | 69 | 52 | 67 | BELUM CUKUP | 22 | 333/211 | -0.21 | 22 | +8.82 | +1.06 | 3.4 | +0.03 | – | – |
| 16 | `M137` Livermore System | **55.8** | 53 | 65 | 58 | 70 | BELUM CUKUP | 33 | 211/108 | -0.83 | 35 | +6.49 | +1.10 | 2.2 | +0.26 | +0.77 | 0.40 |
| 17 | `M93` Bollinger Kaedah II: %b + MFI | **55.7** | 75 | 50 | 60 | 42 | BELUM CUKUP | 31 | 288/136 | +0.57 | 35 | +4.23 | +0.44 | 4.2 | +0.57 | +1.87 | 0.68 |
| 18 | `M35` Pocket Pivot Morales & Kacher | **55.6** | 69 | 53 | 58 | 47 | BELUM CUKUP | 33 | 427/354 | -0.14 | 35 | +1.35 | +0.15 | 5.7 | +0.33 | +0.65 | 1.38 |
| 19 | `M158` Doubly Adaptive Profit Targets | **55.4** | 70 | 49 | 61 | 50 | BELUM CUKUP | 32 | 427/247 | +0.12 | 35 | +2.08 | +0.19 | 4.6 | +0.66 | +1.45 | 1.20 |
| 20 | `M145` Yum-Yum Continuation | **55.1** | 55 | 63 | 57 | 62 | BELUM CUKUP | 29 | 327/117 | -0.60 | 35 | +6.14 | +1.59 | 1.6 | +0.18 | +0.65 | 0.13 |
| 21 | `N68X36` Bullish engulfing + EMA21 → ke | **54.9** | 64 | 61 | 50 | 64 | BELUM CUKUP | 21 | 215/67 | -0.00 | 22 | +4.94 | +0.55 | 4.2 | -0.02 | – | – |
| 22 | `M142` Pecahan volum dari dasar (底部放量 | **54.8** | 80 | 46 | 49 | 80 | BELUM CUKUP | 19 | 58/16 | +1.20 | 33 | +2.04 | +0.25 | 3.5 | +0.38 | +2.32 | 0.55 |
| 23 | `M117` Landry Pullback (high 2 bulan) | **54.2** | 78 | 42 | 60 | 46 | BELUM CUKUP | 25 | 171/50 | +1.18 | 35 | -2.21 | -0.19 | 6.4 | +0.87 | +1.95 | 0.79 |
| 24 | `N124X15` Episodic pivot gap 8-10% → eko | **54.1** | 93 | 53 | 35 | 64 | BELUM CUKUP | 15 | 61/0 | +2.99 | 22 | +3.49 | +0.26 | 5.7 | +0.02 | – | – |
| 25 | `M131` Ross Hook (Joe Ross) | **53.6** | 63 | 52 | 59 | 39 | BELUM CUKUP | 31 | 299/174 | -0.41 | 35 | +2.13 | +0.24 | 4.3 | +0.38 | +0.57 | 0.74 |
| 26 | `M33` Supertrend + SMA10 | **53.2** | 44 | 60 | 58 | 87 | BELUM CUKUP | 29 | 244/133 | -1.48 | 35 | +7.89 | +1.08 | 2.8 | +0.31 | +0.50 | 1.28 |
| 27 | `M12` Parabolic SAR | **53.2** | 51 | 62 | 54 | 52 | BELUM CUKUP | 35 | 608/352 | -1.13 | 35 | +4.91 | +0.75 | 3.0 | -0.22 | -0.75 | -0.42 |
| 28 | `M104` High Tight Flag / Power Play | **52.6** | 88 | 97 | 50 | 85 | BELUM CUKUP | 2 | 2/0 | +19.31 | 20 | +3.91 | +10.00 | 0.1 | +2.56 | – | 9.46 |
| 29 | `N75X17` RSI14 < 40 tanpa penapis → kel | **52.3** | 69 | 51 | 49 | 38 | BELUM CUKUP | 22 | 660/449 | +0.53 | 22 | -0.45 | -0.03 | 5.6 | -0.41 | – | – |
| 30 | `M51` O'Neil Cawan & Pemegang | **52.2** | 99 | 79 | 44 | 85 | BELUM CUKUP | 2 | 3/1 | +5.66 | 25 | +1.74 | +1.06 | 0.7 | +1.51 | – | 5.38 |
| 31 | `N42X14` Lonjakan volum 2x → keluar bil | **51.9** | 68 | 39 | 51 | 70 | BELUM CUKUP | 21 | 266/119 | +0.37 | 22 | +1.26 | +0.10 | 6.0 | -0.16 | – | – |
| 32 | `N64X17` Episodic pivot → keluar bila a | **51.7** | 61 | 51 | 44 | 70 | BELUM CUKUP | 15 | 72/24 | -0.01 | 22 | +2.05 | +0.25 | 3.4 | -0.23 | – | – |
| 33 | `N53X36` Supertrend + ADX>25 → keluar s | **51.6** | 74 | 42 | 57 | 30 | BELUM CUKUP | 21 | 176/79 | +0.66 | 22 | -1.10 | -0.11 | 4.8 | +0.63 | – | – |
| 34 | `M124` 'Last' Stochastic Technique (C | **51.6** | 46 | 59 | 55 | 53 | BELUM CUKUP | 34 | 563/360 | -1.48 | 35 | +6.23 | +0.71 | 3.7 | -0.11 | -0.49 | -0.25 |
| 35 | `N37X17` Gap and go → keluar bila adx14 | **51.4** | 57 | 49 | 47 | 70 | BELUM CUKUP | 19 | 122/55 | -0.50 | 22 | +3.94 | +0.46 | 3.5 | -0.31 | – | – |
| 36 | `M54` IBD Power Trend | **51.4** | 51 | 54 | 54 | 46 | BELUM CUKUP | 29 | 251/149 | -1.14 | 35 | +5.65 | +0.54 | 5.4 | -0.08 | +0.05 | -0.15 |
| 37 | `M56` Gray & Vogel Momentum Lancar ( | **51.2** | 91 | 98 | 46 | 65 | BELUM CUKUP | 1 | 5/0 | +5.45 | 4 | +2.82 | +2.42 | 0.6 | +2.27 | – | 5.13 |
| 38 | `M24` Rotasi Momentum ROC12 + SMA200 | **51.1** | 84 | 90 | 51 | 65 | BELUM CUKUP | 1 | 1/0 | +19.88 | 4 | +2.01 | +10.00 | 0.1 | +3.81 | – | 10.70 |
| 39 | `M45` High 52 Minggu (George & Hwang | **51.1** | 77 | 64 | 39 | 85 | BELUM CUKUP | 2 | 6/1 | +1.28 | 24 | +0.87 | +0.48 | 0.8 | +1.02 | – | 2.10 |
| 40 | `M39` Radge Pecahan Bollinger 100 ha | **51.1** | 43 | 60 | 55 | 55 | BELUM CUKUP | 30 | 269/77 | -1.43 | 35 | +6.60 | +1.01 | 2.4 | +0.03 | -0.41 | 0.04 |
| 41 | `M80` Radge Saluran Purata Bergerak  | **50.9** | 64 | 38 | 60 | 40 | BELUM CUKUP | 31 | 337/137 | +0.12 | 35 | -1.43 | -0.13 | 5.9 | +0.51 | +1.55 | 0.64 |
| 42 | `N203X36` Gap 2% lalu MA20 silang MA50 x | **50.7** | 57 | 54 | 40 | 68 | BELUM CUKUP | 10 | 23/3 | -0.11 | 15 | -0.28 | -0.03 | 4.6 | +0.21 | – | – |
| 43 | `M100` Bulkowski Segi Empat & Segi Ti | **50.7** | 59 | 50 | 52 | 32 | BELUM CUKUP | 21 | 73/47 | -0.34 | 35 | +0.26 | +0.03 | 3.7 | +0.12 | +0.87 | 0.46 |
| 44 | `M30` BB Free Bar + Himpitan 50/2.5 | **50.7** | 59 | 41 | 59 | 44 | BELUM CUKUP | 26 | 236/134 | -0.49 | 35 | +4.37 | +0.39 | 5.8 | +0.48 | +0.35 | 0.80 |
| 45 | `M37` Weinstein Peringkat 2 | **50.6** | 79 | 68 | 34 | 22 | BELUM CUKUP | 4 | 8/1 | +0.93 | 29 | +0.89 | +0.18 | 1.6 | +0.17 | – | 0.24 |
| 46 | `M132` Ascending Scallop (Bulkowski) | **50.6** | 47 | 55 | 54 | 46 | BELUM CUKUP | 24 | 106/57 | -1.28 | 35 | +4.47 | +0.58 | 3.4 | +0.22 | -0.49 | 1.20 |
| 47 | `N42X15` Lonjakan volum 2x → ekori Chan | **50.5** | 75 | 41 | 34 | 70 | BELUM CUKUP | 21 | 240/0 | +0.87 | 22 | +0.64 | +0.05 | 6.6 | -0.23 | – | – |
| 48 | `M41` FW Penyatuan Mingguan | **50.4** | 72 | 38 | 47 | 50 | BELUM CUKUP | 7 | 70/15 | +1.03 | 34 | -2.28 | -0.19 | 6.2 | +0.66 | +1.99 | 0.90 |
| 49 | `M77` Undercut & Rally pada Purata B | **50.1** | 65 | 49 | 52 | 20 | BELUM CUKUP | 26 | 71/55 | -0.18 | 35 | -1.36 | -0.17 | 3.6 | -0.09 | +1.24 | -0.10 |
| 50 | `N36X36` Pocket pivot → keluar selepas  | **50.1** | 52 | 47 | 46 | 70 | BELUM CUKUP | 22 | 302/174 | -1.02 | 22 | +3.21 | +0.34 | 3.9 | -0.72 | – | – |
| 51 | `N65X36` Gap 4% + volum + hampir 52w →  | **49.9** | 66 | 39 | 38 | 70 | BELUM CUKUP | 10 | 39/6 | +0.46 | 22 | +0.63 | +0.08 | 3.3 | -0.28 | – | – |
| 52 | `N64X36` Episodic pivot → keluar selepa | **49.8** | 58 | 43 | 44 | 58 | BELUM CUKUP | 15 | 71/21 | +0.00 | 22 | +1.17 | +0.13 | 3.7 | -0.20 | – | – |
| 53 | `M102` Stockbee SLTB | **49.7** | 62 | 48 | 56 | 18 | BELUM CUKUP | 34 | 520/381 | -0.63 | 35 | +1.55 | +0.13 | 6.2 | -0.04 | +0.00 | -0.08 |
| 54 | `M129` Wick Play | **49.6** | 48 | 54 | 47 | 45 | BELUM CUKUP | 14 | 34/16 | -1.14 | 35 | +3.81 | +0.67 | 2.5 | +0.11 | – | 0.29 |
| 55 | `M84` Jarak purata bergerak MAD 21/2 | **49.6** | 61 | 32 | 44 | 56 | BELUM CUKUP | 2 | 111/46 | +0.28 | 24 | -1.99 | -0.23 | 6.7 | +0.28 | – | 0.62 |
| 56 | `N64X14` Episodic pivot → keluar bila r | **49.5** | 52 | 44 | 44 | 68 | BELUM CUKUP | 15 | 71/27 | -0.57 | 22 | +2.03 | +0.25 | 3.1 | -0.24 | – | – |
| 57 | `M07` Qullamaggie Breakout | **49.3** | 34 | 64 | 27 | 15 | BELUM CUKUP | 1 | 1/1 | -2.53 | 35 | -0.25 | -0.21 | 1.0 | -0.22 | – | -1.12 |
| 58 | `M128` Inventory Retracement Bar (IRB | **49.2** | 57 | 40 | 57 | 32 | BELUM CUKUP | 32 | 243/179 | -0.44 | 35 | -1.12 | -0.10 | 7.3 | +0.15 | +0.24 | 0.53 |
| 59 | `N119X13` 3 tutup turun berturut → kelua | **49.1** | 56 | 39 | 45 | 65 | BELUM CUKUP | 18 | 307/86 | +0.38 | 22 | -4.08 | -0.37 | 6.9 | -0.75 | – | – |
| 60 | `N28X36` ADX>25 + DI+ > DI- → keluar se | **48.8** | 55 | 46 | 50 | 30 | BELUM CUKUP | 22 | 903/769 | -0.10 | 22 | -2.99 | -0.22 | 5.7 | -0.32 | – | – |
| 61 | `M138` 直升机空中加油 (Helikopter isi minyak | **48.8** | 60 | 62 | 29 | 15 | BELUM CUKUP | 5 | 5/0 | -0.47 | 28 | -0.13 | -0.06 | 0.9 | -0.20 | – | -0.37 |
| 62 | `M27` Price Action 4 Tiang | **48.6** | 42 | 31 | 45 | 15 | BELUM CUKUP | 2 | 545/530 | -1.28 | 35 | -4.16 | -0.81 | 3.5 | -0.15 | – | -0.47 |
| 63 | `N51X16` BB squeeze + Supertrend → kelu | **48.4** | 62 | 48 | 35 | 30 | BELUM CUKUP | 15 | 29/5 | +0.20 | 22 | -1.46 | -0.18 | 4.4 | -0.69 | – | – |
| 64 | `M130` 多方炮 (dua lilin hijau mengapit  | **48.4** | 63 | 38 | 43 | 27 | BELUM CUKUP | 10 | 16/5 | +0.43 | 33 | +0.75 | +0.07 | 4.8 | +0.45 | – | 0.39 |
| 65 | `N42X17` Lonjakan volum 2x → keluar bil | **48.2** | 63 | 33 | 50 | 36 | BELUM CUKUP | 21 | 286/128 | +0.37 | 22 | -2.22 | -0.15 | 8.3 | -0.18 | – | – |
| 66 | `N50X14` Mampat + pecah volum 1.5x → ke | **47.9** | 61 | 40 | 41 | 30 | BELUM CUKUP | 18 | 62/21 | +0.66 | 22 | -5.66 | -0.40 | 7.3 | -0.58 | – | – |
| 67 | `N37X36` Gap and go → keluar selepas DU | **47.8** | 45 | 40 | 46 | 68 | BELUM CUKUP | 19 | 119/56 | -1.08 | 22 | +2.09 | +0.27 | 3.5 | -0.45 | – | – |
| 68 | `N64X16` Episodic pivot → keluar bila s | **47.8** | 47 | 40 | 44 | 57 | BELUM CUKUP | 15 | 72/25 | -0.64 | 22 | +0.59 | +0.07 | 3.1 | -0.28 | – | – |
| 69 | `M21` Marius 3 Persediaan (Pecahan+J | **47.8** | 49 | 50 | 42 | 20 | BELUM CUKUP | 10 | 14/9 | -0.92 | 27 | -1.19 | -0.44 | 1.9 | +0.14 | – | 0.15 |
| 70 | `M78` Alvarez Pecahan Mingguan DTAYS | **47.8** | 25 | 18 | 43 | 27 | BELUM CUKUP | 2 | 73/49 | -1.96 | 34 | -8.85 | -0.79 | 9.0 | +0.15 | – | 0.39 |
| 71 | `M111` Sistem Volatiliti Wilder | **47.7** | 50 | 46 | 57 | 22 | BELUM CUKUP | 33 | 367/183 | -1.15 | 35 | +3.41 | +0.32 | 5.2 | +0.14 | -0.61 | 0.32 |
| 72 | `N40X16` OBV tinggi baharu + MA50 → kel | **47.6** | 64 | 30 | 55 | 30 | BELUM CUKUP | 22 | 158/78 | +0.66 | 22 | -5.02 | -0.31 | 8.4 | +0.39 | – | – |
| 73 | `N68X16` Bullish engulfing + EMA21 → ke | **47.6** | 51 | 42 | 50 | 30 | BELUM CUKUP | 21 | 216/93 | -0.54 | 22 | +0.61 | +0.05 | 6.5 | -0.24 | – | – |
| 74 | `N65X14` Gap 4% + volum + hampir 52w →  | **47.6** | 48 | 36 | 39 | 61 | BELUM CUKUP | 10 | 39/13 | -0.99 | 22 | +1.40 | +0.17 | 3.6 | -0.45 | – | – |
| 75 | `N48X36` Inside day pecah → keluar sele | **47.5** | 51 | 40 | 46 | 42 | BELUM CUKUP | 22 | 520/373 | -0.13 | 22 | -3.63 | -0.42 | 5.8 | -0.67 | – | – |
| 76 | `N19X13` Bawah jalur BB + RSI<30 → kelu | **47.5** | 70 | 37 | 32 | 30 | BELUM CUKUP | 14 | 149/0 | +1.15 | 22 | -4.10 | -0.53 | 4.5 | -0.28 | – | – |
| 77 | `M149` 3-Step Pullback | **47.3** | 54 | 40 | 58 | 21 | BELUM CUKUP | 32 | 287/121 | -0.70 | 35 | +0.98 | +0.08 | 6.5 | +0.29 | -0.19 | 0.21 |
| 78 | `M68` Kell Base n' Break | **47.3** | 44 | 49 | 50 | 29 | BELUM CUKUP | 22 | 70/23 | -1.30 | 35 | +2.13 | +0.27 | 3.1 | +0.12 | -1.08 | 0.60 |
| 79 | `M96` Momo India: Ranking Sharpe 3/6 | **47.0** | 16 | 18 | 19 | 15 | BELUM CUKUP | 2 | 13/6 | -4.46 | 24 | -5.85 | -0.71 | 7.3 | -1.89 | – | -8.47 |
| 80 | `M49` Ichimoku (Tutup Atas Awan + Te | **46.8** | 53 | 50 | 52 | 13 | BELUM CUKUP | 35 | 419/286 | -1.29 | 35 | +4.19 | +0.37 | 4.7 | -0.41 | -0.63 | -0.55 |
| 81 | `M15` Break & Retest + Henti ATR | **46.7** | 53 | 31 | 58 | 38 | BELUM CUKUP | 34 | 401/314 | -0.35 | 35 | -7.33 | -0.48 | 8.1 | +0.28 | +1.52 | 0.57 |
| 82 | `N06X36` Golden cross MA50/MA200 → kelu | **46.7** | 51 | 47 | 36 | 30 | BELUM CUKUP | 19 | 48/7 | -0.12 | 22 | -3.00 | -0.40 | 3.8 | -0.78 | – | – |
| 83 | `M157` Consolidation Pivot Breakout ( | **46.7** | 45 | 44 | 34 | 15 | BELUM CUKUP | 7 | 9/4 | -1.04 | 32 | -0.85 | -0.25 | 1.9 | -0.49 | – | -0.84 |
| 84 | `M38` Darvas Kotak | **46.7** | 44 | 24 | 40 | 45 | BELUM CUKUP | 6 | 31/3 | -0.54 | 34 | -3.10 | -0.27 | 7.5 | +0.39 | – | 1.20 |
| 85 | `M94` Pecutan Momentum (Chen, Yu & W | **46.7** | 12 | 10 | 25 | 15 | BELUM CUKUP | 2 | 45/0 | -3.06 | 24 | -11.12 | -0.51 | 12.2 | -0.33 | – | -1.04 |
| 86 | `M36` Turtle 55/20 | **46.5** | 50 | 39 | 57 | 22 | BELUM CUKUP | 32 | 387/238 | -1.19 | 35 | +2.06 | +0.15 | 7.8 | +0.12 | +0.21 | 0.22 |
| 87 | `M119` 180 Bullish (Cooper) | **46.5** | 56 | 38 | 54 | 18 | BELUM CUKUP | 29 | 223/124 | -0.47 | 35 | -2.50 | -0.23 | 6.5 | -0.18 | +0.76 | -0.44 |
| 88 | `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | **46.5** | 48 | 45 | 39 | 29 | BELUM CUKUP | 17 | 31/14 | -0.70 | 34 | -0.65 | -0.12 | 2.3 | -0.67 | – | -4.42 |
| 89 | `N66X36` 52w tinggi + pengesahan 1% → k | **46.5** | 48 | 31 | 40 | 69 | BELUM CUKUP | 14 | 53/8 | -0.49 | 21 | -0.58 | -0.07 | 4.0 | -0.26 | – | – |
| 90 | `N50X17` Mampat + pecah volum 1.5x → ke | **46.4** | 56 | 37 | 39 | 30 | BELUM CUKUP | 18 | 61/12 | +0.22 | 22 | -4.78 | -0.30 | 8.7 | -0.68 | – | – |
| 91 | `M04` BB Squeeze Breakout | **46.3** | 45 | 37 | 58 | 31 | BELUM CUKUP | 27 | 166/92 | -1.40 | 35 | +3.07 | +0.29 | 5.3 | +0.37 | -0.19 | 0.52 |
| 92 | `M105` Supertrend tulen | **46.1** | 45 | 41 | 56 | 24 | BELUM CUKUP | 31 | 456/243 | -1.45 | 35 | +2.64 | +0.22 | 6.1 | +0.12 | +0.00 | 0.31 |
| 93 | `N53X17` Supertrend + ADX>25 → keluar b | **46.1** | 40 | 39 | 48 | 46 | BELUM CUKUP | 19 | 138/40 | -1.18 | 22 | -0.62 | -0.06 | 5.4 | -0.07 | – | – |
| 94 | `N25X17` Supertrend + EMA + ADX>23 → ke | **46.1** | 34 | 46 | 47 | 53 | BELUM CUKUP | 19 | 149/53 | -1.70 | 22 | +0.33 | +0.04 | 3.2 | -0.30 | – | – |
| 95 | `N51X36` BB squeeze + Supertrend → kelu | **45.9** | 51 | 39 | 34 | 30 | BELUM CUKUP | 15 | 30/7 | -0.40 | 22 | -2.42 | -0.28 | 4.9 | -0.91 | – | – |
| 96 | `M32` Momentum Burst | **45.7** | 54 | 29 | 54 | 28 | BELUM CUKUP | 23 | 84/53 | -0.66 | 35 | -4.29 | -0.30 | 8.9 | +0.19 | +0.74 | 0.33 |
| 97 | `N113X36` 80-20 bar (sisi beli) → keluar | **45.6** | 50 | 34 | 47 | 30 | BELUM CUKUP | 22 | 789/609 | +0.05 | 22 | -7.33 | -0.54 | 8.9 | -0.64 | – | – |
| 98 | `M87` IBD Tapak Menaik | **45.6** | 36 | 37 | 44 | 24 | BELUM CUKUP | 10 | 13/8 | -1.89 | 35 | -2.38 | -0.30 | 4.7 | +0.13 | – | 0.31 |
| 99 | `M34` Carter TTM Squeeze | **45.5** | 54 | 33 | 55 | 21 | BELUM CUKUP | 29 | 128/73 | -0.71 | 35 | -1.12 | -0.09 | 6.7 | +0.10 | -0.11 | 0.22 |
| 100 | `M153` Range Leader | **45.4** | 53 | 38 | 53 | 17 | BELUM CUKUP | 35 | 1944/1705 | -0.35 | 35 | -3.60 | -0.27 | 8.6 | -0.34 | +0.65 | -1.85 |
| 101 | `N24X36` Supertrend(10,3) + ADX>20 → ke | **45.4** | 44 | 33 | 51 | 38 | BELUM CUKUP | 22 | 241/146 | -0.96 | 22 | -3.00 | -0.31 | 4.2 | -0.18 | – | – |
| 102 | `N113X16` 80-20 bar (sisi beli) → keluar | **45.3** | 51 | 31 | 47 | 30 | BELUM CUKUP | 22 | 844/681 | +0.16 | 22 | -7.55 | -0.53 | 9.6 | -0.61 | – | – |
| 103 | `N42X36` Lonjakan volum 2x → keluar sel | **45.3** | 50 | 32 | 48 | 30 | BELUM CUKUP | 22 | 302/200 | -0.34 | 22 | -3.96 | -0.37 | 5.9 | -0.50 | – | – |
| 104 | `N36X14` Pocket pivot → keluar bila rsi | **45.2** | 40 | 33 | 46 | 58 | BELUM CUKUP | 22 | 314/129 | -1.29 | 22 | -0.93 | -0.09 | 5.1 | -0.69 | – | – |
| 105 | `N36X16` Pocket pivot → keluar bila sup | **45.2** | 44 | 37 | 47 | 30 | BELUM CUKUP | 22 | 322/199 | -1.04 | 22 | -0.54 | -0.05 | 4.8 | -0.58 | – | – |
| 106 | `N22X36` BB pecah atas + RSI → keluar s | **44.9** | 38 | 37 | 52 | 30 | BELUM CUKUP | 21 | 192/90 | -1.44 | 22 | -1.34 | -0.12 | 5.6 | +0.01 | – | – |
| 107 | `M120` Reversal New Highs | **44.9** | 44 | 36 | 46 | 15 | BELUM CUKUP | 14 | 20/14 | -1.41 | 35 | -2.14 | -0.32 | 3.9 | -0.04 | – | -0.18 |
| 108 | `M115` Bow Tie (Landry) | **44.8** | 36 | 36 | 48 | 20 | BELUM CUKUP | 12 | 37/31 | -2.30 | 35 | -3.98 | -0.42 | 6.0 | +0.05 | -0.26 | 0.19 |
| 109 | `M99` Three Line Break | **44.7** | 48 | 41 | 53 | 14 | BELUM CUKUP | 33 | 269/156 | -1.28 | 35 | +2.81 | +0.22 | 5.9 | -0.30 | -0.29 | -0.97 |
| 110 | `M05` MACD Divergence + Pengesahan | **44.7** | 35 | 44 | 42 | 43 | BELUM CUKUP | 21 | 48/20 | -2.76 | 35 | +0.04 | +0.01 | 3.0 | -0.79 | -1.47 | -1.11 |
| 111 | `N37X14` Gap and go → keluar bila rsi14 | **44.7** | 42 | 32 | 47 | 32 | BELUM CUKUP | 18 | 117/57 | -1.21 | 22 | +0.20 | +0.01 | 5.9 | -0.28 | – | – |
| 112 | `M64` O'Neil Tiga Minggu Ketat | **44.6** | 22 | 23 | 28 | 15 | BELUM CUKUP | 5 | 7/3 | -4.84 | 35 | -3.31 | -0.71 | 3.4 | -1.11 | – | -10.29 |
| 113 | `N40X36` OBV tinggi baharu + MA50 → kel | **44.4** | 59 | 21 | 52 | 30 | BELUM CUKUP | 22 | 129/39 | +0.65 | 22 | -8.93 | -0.61 | 9.5 | +0.37 | – | – |
| 114 | `N119X15` 3 tutup turun berturut → ekori | **44.4** | 40 | 25 | 26 | 52 | BELUM CUKUP | 9 | 57/0 | -0.96 | 22 | -1.66 | -0.15 | 6.2 | -0.82 | – | – |
| 115 | `M89` Chande 65sma-3cc | **44.2** | 41 | 46 | 54 | 12 | BELUM CUKUP | 31 | 244/161 | -1.88 | 35 | +3.70 | +0.34 | 6.3 | -0.13 | -0.68 | -0.36 |
| 116 | `M127` Slingshot Bullish | **44.1** | 40 | 39 | 51 | 19 | BELUM CUKUP | 23 | 118/98 | -1.60 | 35 | -4.77 | -0.49 | 5.4 | -0.39 | +0.98 | -0.44 |
| 117 | `M150` Trend Bar Failure (Brooks) | **44.0** | 42 | 38 | 53 | 19 | BELUM CUKUP | 29 | 134/109 | -1.14 | 35 | -4.47 | -0.46 | 5.1 | -0.29 | +1.11 | -0.89 |
| 118 | `M106` DMI Wilder | **43.9** | 43 | 43 | 52 | 13 | BELUM CUKUP | 31 | 199/140 | -1.36 | 35 | -1.63 | -0.21 | 3.4 | -0.45 | -0.65 | -1.01 |
| 119 | `N45X36` Undur EMA21 cerun positif → ke | **43.7** | 38 | 32 | 48 | 30 | BELUM CUKUP | 21 | 229/114 | -1.30 | 22 | -2.28 | -0.20 | 5.8 | -0.42 | – | – |
| 120 | `M107` Golden Cross SMA50/200 | **43.4** | 41 | 38 | 48 | 17 | BELUM CUKUP | 26 | 58/16 | -1.03 | 35 | -1.34 | -0.13 | 4.7 | -0.08 | +0.62 | -0.10 |
| 121 | `N124X36` Episodic pivot gap 8-10% → kel | **43.4** | 37 | 29 | 42 | 30 | BELUM CUKUP | 15 | 63/30 | -1.22 | 22 | -4.10 | -0.34 | 6.0 | -0.57 | – | – |
| 122 | `M121` High 2 bull flag (Brooks) | **43.4** | 27 | 31 | 29 | 15 | BELUM CUKUP | 8 | 12/3 | -1.82 | 31 | -2.17 | -0.28 | 4.9 | -0.93 | – | -8.44 |
| 123 | `M67` Rayner Teo: Ujian Ketiga pada  | **43.2** | 48 | 38 | 48 | 7 | BELUM CUKUP | 23 | 42/28 | -1.15 | 35 | -1.53 | -0.13 | 7.5 | -0.26 | -2.02 | -0.91 |
| 124 | `M116` 2/20 EMA Breakout (Landry) | **43.1** | 47 | 34 | 54 | 14 | BELUM CUKUP | 35 | 782/615 | -0.71 | 35 | -1.83 | -0.14 | 8.8 | -0.22 | -0.21 | -0.85 |
| 125 | `M26` Garis Trend Undur 3 Sentuhan + | **42.9** | 44 | 33 | 51 | 16 | BELUM CUKUP | 28 | 110/78 | -0.50 | 35 | -5.96 | -0.58 | 5.5 | -0.37 | +0.17 | -0.46 |
| 126 | `M136` Short/Intermediate-term Low (L | **42.6** | 37 | 41 | 52 | 17 | BELUM CUKUP | 35 | 1177/571 | -1.78 | 35 | -0.99 | -0.09 | 4.5 | -0.41 | +0.46 | -0.23 |
| 127 | `M92` CCI-50 | **42.6** | 44 | 34 | 53 | 16 | BELUM CUKUP | 35 | 786/588 | -0.90 | 35 | -4.55 | -0.34 | 7.0 | -0.40 | +0.37 | -0.72 |
| 128 | `N42X16` Lonjakan volum 2x → keluar bil | **42.5** | 43 | 24 | 48 | 30 | BELUM CUKUP | 22 | 309/212 | -0.56 | 22 | -6.35 | -0.60 | 6.6 | -0.52 | – | – |
| 129 | `N33X14` Donchian20 + penapis MA200 → k | **42.5** | 29 | 33 | 47 | 30 | BELUM CUKUP | 18 | 166/73 | -2.15 | 22 | -2.40 | -0.39 | 3.6 | -0.35 | – | – |
| 130 | `M14` Walking with the Whales | **42.3** | 50 | 28 | 53 | 15 | BELUM CUKUP | 35 | 1285/980 | -0.58 | 35 | -8.07 | -0.49 | 10.0 | -0.30 | +0.09 | -0.47 |
| 131 | `N37X16` Gap and go → keluar bila super | **42.3** | 34 | 28 | 46 | 30 | BELUM CUKUP | 19 | 118/62 | -1.42 | 22 | -1.91 | -0.27 | 3.8 | -0.42 | – | – |
| 132 | `M44` Tapak Rata IBD | **42.3** | 25 | 36 | 32 | 15 | BELUM CUKUP | 11 | 12/8 | -3.81 | 35 | -4.46 | -0.78 | 4.0 | -1.26 | – | -18.42 |
| 133 | `M135` 3rd Watch | **42.3** | 23 | 24 | 37 | 15 | BELUM CUKUP | 9 | 15/7 | -6.43 | 35 | -2.66 | -0.31 | 4.8 | -0.62 | – | -3.28 |
| 134 | `N56X17` RSI>50 + ADX>20 → keluar bila  | **42.0** | 27 | 37 | 46 | 30 | BELUM CUKUP | 21 | 274/115 | -1.90 | 22 | -2.17 | -0.23 | 4.3 | -0.67 | – | – |
| 135 | `M144` Screw Bar | **41.8** | 16 | 30 | 37 | 15 | BELUM CUKUP | 9 | 31/27 | -4.76 | 33 | -7.00 | -0.80 | 3.9 | -0.85 | – | -1.01 |
| 136 | `M50` Elder Triple Screen | **41.7** | 45 | 29 | 54 | 16 | BELUM CUKUP | 35 | 756/560 | -0.95 | 35 | -8.12 | -0.59 | 8.0 | -0.21 | +0.16 | -0.32 |
| 137 | `M01` Bollinger Band + RSI | **41.7** | 58 | 20 | 49 | 16 | BELUM CUKUP | 27 | 142/59 | +0.73 | 35 | -8.83 | -0.53 | 8.0 | -0.47 | +0.33 | -1.60 |
| 138 | `M31` Band Walk (BB 20/2) | **41.6** | 48 | 18 | 58 | 30 | BELUM CUKUP | 30 | 429/240 | -0.72 | 35 | -3.74 | -0.23 | 9.8 | +0.26 | +0.82 | 0.41 |
| 139 | `M57` Landry Trend Knockout (TKO) | **41.5** | 43 | 34 | 50 | 12 | BELUM CUKUP | 34 | 218/164 | -1.42 | 35 | -4.29 | -0.49 | 4.8 | -0.69 | -0.87 | -1.71 |
| 140 | `M55` Guppy GMMA | **41.5** | 45 | 29 | 53 | 13 | BELUM CUKUP | 32 | 361/223 | -0.90 | 35 | -5.84 | -0.51 | 6.5 | -0.34 | -0.51 | -0.75 |
| 141 | `M73` ADX(5) > 40 + Julat Terkecil 6 | **41.4** | 42 | 29 | 54 | 16 | BELUM CUKUP | 35 | 1413/1322 | -0.16 | 35 | -8.76 | -0.72 | 7.7 | -0.22 | +0.15 | -1.23 |
| 142 | `M126` Hidden Smash Day (beli, Larry  | **41.3** | 24 | 30 | 39 | 15 | BELUM CUKUP | 13 | 21/12 | -2.38 | 34 | -5.21 | -0.65 | 5.5 | -0.44 | – | -0.46 |
| 143 | `M139` 均线首次粘合向上发散 (MA berhimpun kali  | **41.2** | 32 | 41 | 51 | 13 | BELUM CUKUP | 31 | 163/69 | -2.16 | 35 | +1.74 | +0.16 | 5.4 | -0.41 | -0.44 | -1.24 |
| 144 | `M29` EMA3 + RSI75 + Stokastik | **41.2** | 46 | 30 | 45 | 8 | BELUM CUKUP | 23 | 73/51 | -0.88 | 35 | -6.80 | -0.49 | 9.1 | -0.83 | -1.93 | -3.21 |
| 145 | `N24X17` Supertrend(10,3) + ADX>20 → ke | **41.2** | 24 | 35 | 47 | 30 | BELUM CUKUP | 20 | 176/80 | -2.49 | 22 | -1.69 | -0.18 | 4.2 | -0.51 | – | – |
| 146 | `N33X16` Donchian20 + penapis MA200 → k | **41.2** | 26 | 27 | 46 | 30 | BELUM CUKUP | 17 | 139/60 | -2.91 | 22 | -3.23 | -0.45 | 3.7 | -0.42 | – | – |
| 147 | `M11` NR7 Breakout + Volume | **41.1** | 43 | 28 | 52 | 14 | BELUM CUKUP | 31 | 165/122 | -0.39 | 35 | -9.05 | -0.53 | 10.5 | -0.37 | -0.24 | -0.33 |
| 148 | `M88` O'Neil Shakeout +3 | **41.0** | 33 | 35 | 50 | 16 | BELUM CUKUP | 28 | 140/82 | -3.07 | 35 | -2.55 | -0.16 | 8.9 | -0.55 | +0.26 | -0.80 |
| 149 | `M152` Spike & Ledge | **41.0** | 33 | 38 | 46 | 15 | BELUM CUKUP | 28 | 81/16 | -1.75 | 35 | -0.09 | -0.01 | 5.6 | -0.38 | +0.07 | -0.90 |
| 150 | `N33X36` Donchian20 + penapis MA200 → k | **41.0** | 26 | 26 | 46 | 30 | BELUM CUKUP | 17 | 130/56 | -1.98 | 22 | -4.42 | -0.51 | 4.4 | -0.37 | – | – |
| 151 | `M95` Nisbah Kebaharuan High 52 Ming | **40.9** | 39 | 26 | 54 | 15 | BELUM CUKUP | 27 | 147/86 | -1.02 | 35 | -7.89 | -0.63 | 7.8 | -0.05 | +0.02 | -0.10 |
| 152 | `M91` Stochastic Pop (Bernstein/Stec | **40.8** | 33 | 21 | 52 | 32 | BELUM CUKUP | 21 | 44/36 | -3.07 | 35 | -0.70 | -0.04 | 9.3 | +0.23 | -1.65 | 0.78 |
| 153 | `N31X36` Turtle sistem 2 → keluar selep | **40.6** | 25 | 28 | 43 | 30 | BELUM CUKUP | 18 | 128/30 | -2.09 | 22 | -1.67 | -0.17 | 4.6 | -0.47 | – | – |
| 154 | `M101` Bulkowski: Tiga lembah menaik | **40.3** | 37 | 16 | 53 | 38 | BELUM CUKUP | 22 | 52/29 | -1.24 | 35 | -7.97 | -0.53 | 10.1 | +0.39 | -0.87 | 0.86 |
| 155 | `N57X36` ADX bangkit daripada <20 → kel | **40.3** | 24 | 28 | 43 | 30 | BELUM CUKUP | 18 | 86/30 | -3.37 | 22 | -1.32 | -0.16 | 4.5 | -0.54 | – | – |
| 156 | `M134` First Kiss After Daylight (Lan | **40.0** | 30 | 31 | 51 | 14 | BELUM CUKUP | 26 | 76/43 | -2.25 | 35 | -4.32 | -0.39 | 6.4 | -0.10 | -0.19 | -0.11 |
| 157 | `N53X16` Supertrend + ADX>25 → keluar b | **39.7** | 22 | 26 | 48 | 30 | BELUM CUKUP | 20 | 154/54 | -1.90 | 22 | -5.70 | -0.53 | 6.9 | -0.19 | – | – |
| 158 | `M82` Arthur Hill Rotasi Sasaran 10% | **39.5** | 45 | 20 | 54 | 18 | BELUM CUKUP | 35 | 643/344 | -0.97 | 35 | -0.50 | -0.03 | 12.1 | -0.17 | +0.67 | -0.63 |
| 159 | `M06` Minervini VCP Breakout | **39.5** | 30 | 35 | 50 | 10 | BELUM CUKUP | 29 | 103/63 | -2.15 | 35 | -2.48 | -0.27 | 5.3 | -0.39 | -1.36 | -0.92 |
| 160 | `M125` 2-Bar Breakout | **39.3** | 33 | 32 | 51 | 12 | BELUM CUKUP | 35 | 1504/709 | -2.33 | 35 | -1.34 | -0.09 | 6.7 | -0.58 | -0.68 | -0.31 |
| 161 | `N22X14` BB pecah atas + RSI → keluar b | **39.3** | 23 | 25 | 48 | 30 | BELUM CUKUP | 21 | 213/88 | -2.32 | 22 | -6.47 | -0.53 | 6.9 | -0.39 | – | – |
| 162 | `M155` Market Cycle Strategy | **39.2** | 31 | 32 | 51 | 14 | BELUM CUKUP | 35 | 1018/705 | -2.80 | 35 | -1.13 | -0.09 | 6.2 | -0.53 | -0.15 | -1.42 |
| 163 | `M66` IBD Undur Pertama ke Purata 50 | **39.0** | 39 | 24 | 52 | 13 | BELUM CUKUP | 34 | 391/258 | -1.17 | 35 | -7.05 | -0.54 | 8.7 | -0.46 | -0.52 | -0.94 |
| 164 | `M140` 猎豹出击 (Serangan Cheetah) | **38.7** | 25 | 25 | 42 | 14 | BELUM CUKUP | 19 | 51/30 | -2.41 | 35 | -6.49 | -0.69 | 5.9 | -0.93 | -0.31 | -0.91 |
| 165 | `M154` HOLP (High of Low Period) | **38.6** | 34 | 25 | 47 | 12 | BELUM CUKUP | 27 | 156/59 | -1.26 | 35 | -6.03 | -0.39 | 8.9 | -0.73 | -0.88 | -2.62 |
| 166 | `N57X16` ADX bangkit daripada <20 → kel | **38.4** | 21 | 21 | 44 | 30 | BELUM CUKUP | 19 | 86/44 | -3.96 | 22 | -3.60 | -0.40 | 5.4 | -0.56 | – | – |
| 167 | `M59` Anjakan Julat RSI | **38.3** | 26 | 24 | 46 | 3 | BELUM CUKUP | 16 | 39/24 | -4.72 | 35 | -3.10 | -0.30 | 6.1 | -0.23 | -3.13 | -0.67 |
| 168 | `M47` Holy Grail Raschke | **38.1** | 29 | 26 | 38 | 13 | BELUM CUKUP | 23 | 65/51 | -1.32 | 35 | -7.68 | -0.61 | 7.8 | -1.59 | -0.44 | -11.93 |
| 169 | `M02` MACD + SMA200 | **38.0** | 33 | 27 | 48 | 14 | BELUM CUKUP | 35 | 240/147 | -2.05 | 35 | -0.73 | -0.05 | 8.7 | -0.97 | -0.38 | -5.48 |
| 170 | `M79` Radge: 20% Flipper | **37.8** | 29 | 29 | 48 | 13 | BELUM CUKUP | 34 | 595/263 | -3.41 | 35 | -2.46 | -0.15 | 8.5 | -0.92 | -0.52 | -1.80 |
| 171 | `N22X16` BB pecah atas + RSI → keluar b | **37.8** | 20 | 19 | 50 | 30 | BELUM CUKUP | 20 | 197/94 | -2.70 | 22 | -6.45 | -0.61 | 6.6 | -0.20 | – | – |
| 172 | `M122` Moving Momentum (ChartSchool) | **36.2** | 29 | 26 | 45 | 11 | BELUM CUKUP | 34 | 227/97 | -1.76 | 35 | -6.83 | -0.41 | 8.6 | -1.30 | -1.16 | -3.93 |
| 173 | `M161` EMA 10/21 + Supertrend (10,3) | **36.1** | 33 | 16 | 55 | 18 | BELUM CUKUP | 35 | 633/431 | -0.75 | 35 | -14.96 | -0.68 | 13.5 | -0.07 | +0.67 | -0.14 |
| 174 | `M141` First Thrust (Landry) | **36.0** | 8 | 5 | 36 | 15 | BELUM CUKUP | 11 | 40/19 | -5.20 | 35 | -14.23 | -0.76 | 10.2 | -1.22 | – | -3.82 |
| 175 | `M81` Bensdorp Long Trend High Momen | **34.7** | 5 | 8 | 46 | 16 | BELUM CUKUP | 13 | 431/234 | -4.54 | 35 | -20.32 | -0.77 | 18.0 | -0.73 | +0.38 | -2.01 |
| 176 | `N39X36` NR7 kemudian pecah → keluar se | **34.5** | 9 | 4 | 35 | 30 | BELUM CUKUP | 13 | 54/13 | -2.61 | 21 | -12.45 | -0.82 | 10.2 | -0.97 | – | – |
| 177 | `M147` Improved Three-Bar Pullback | **32.2** | 10 | 14 | 41 | 11 | BELUM CUKUP | 22 | 134/65 | -4.91 | 35 | -13.74 | -0.65 | 11.5 | -1.37 | -1.10 | -1.18 |
| 178 | `M90` Pring KST | **31.6** | 14 | 18 | 48 | 11 | BELUM CUKUP | 32 | 122/76 | -2.52 | 35 | -14.11 | -0.70 | 14.1 | -0.75 | -1.16 | -2.41 |
| 179 | `M160` Measured Move Up | **30.0**⌈ | 57 | 74 | 63 | 85 | GAGAL | 32 | 205/159 | -0.69 | 35 | +5.18 | +0.90 | 2.4 | +0.83 | +0.00 | 4.35 |
| 180 | `N201X36` MA20 silang MA50 atas MA50 x X | **30.0**⌈ | 78 | 72 | 44 | 70 | GAGAL | 14 | 47/9 | +0.71 | 15 | +4.28 | +0.57 | 3.4 | +0.13 | – | – |
| 181 | `M159` Heikin-Ashi Trend | **30.0**⌈ | 58 | 72 | 48 | 53 | GAGAL | 35 | 2907/2426 | -0.54 | 35 | +11.68 | +1.90 | 3.1 | -0.92 | -0.50 | -4.70 |
| 182 | `N75X14` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 79 | 52 | 49 | 37 | GAGAL | 21 | 425/246 | +1.70 | 22 | -2.66 | -0.28 | 4.6 | -0.38 | – | – |
| 183 | `M08` SMA20 + SMA200 | **30.0**⌈ | 56 | 47 | 56 | 57 | GAGAL | 33 | 327/261 | -0.64 | 35 | -1.47 | -0.28 | 3.3 | -0.02 | +0.65 | -0.04 |
| 184 | `M13` Garis Trend Action/Safety Line | **30.0**⌈ | 44 | 66 | 51 | 54 | GAGAL | 35 | 1261/863 | -1.59 | 35 | +10.82 | +1.63 | 2.2 | -0.55 | -0.35 | -1.36 |
| 185 | `M18` EMA9/21 Pullback | **30.0**⌈ | 60 | 45 | 57 | 34 | GAGAL | 35 | 629/497 | -0.29 | 35 | -4.07 | -0.42 | 5.0 | +0.17 | +1.35 | 0.47 |
| 186 | `N09X36` Undur EMA10 + penapis EMA50 →  | **30.0**⌈ | 54 | 48 | 48 | 63 | GAGAL | 22 | 377/169 | -0.67 | 22 | +1.90 | +0.25 | 3.4 | -0.56 | – | – |
| 187 | `N28X16` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 48 | 51 | 45 | 70 | GAGAL | 22 | 972/834 | -0.48 | 22 | -1.40 | -0.16 | 3.5 | -0.80 | – | – |
| 188 | `N43X36` Undur EMA8 + penapis MA50 → ke | **30.0**⌈ | 53 | 45 | 48 | 54 | GAGAL | 22 | 360/146 | -0.53 | 22 | +0.61 | +0.08 | 3.3 | -0.51 | – | – |
| 189 | `N55X13` BB + RSI + ADX>20 → keluar bil | **30.0**⌈ | 76 | 39 | 37 | 30 | GAGAL | 22 | 180/4 | +1.55 | 22 | -5.21 | -0.57 | 5.7 | -0.52 | – | – |
| 190 | `N25X16` Supertrend + EMA + ADX>23 → ke | **30.0**⌈ | 38 | 53 | 48 | 70 | GAGAL | 20 | 162/51 | -1.61 | 22 | +1.61 | +0.34 | 2.2 | -0.25 | – | – |
| 191 | `N16X13` RSI2<10 tanpa penapis → keluar | **30.0**⌈ | 65 | 38 | 42 | 30 | GAGAL | 20 | 333/17 | +1.01 | 22 | -7.31 | -0.54 | 8.1 | -0.50 | – | – |
| 192 | `N41X36` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 48 | 42 | 48 | 30 | GAGAL | 21 | 451/310 | -0.77 | 22 | -2.22 | -0.26 | 4.7 | -0.47 | – | – |
| 193 | `N07X16` Tiga MA tersusun → keluar bila | **30.0**⌈ | 42 | 44 | 50 | 36 | GAGAL | 22 | 207/92 | -1.17 | 22 | +0.43 | +0.07 | 2.9 | -0.22 | – | – |
| 194 | `N75X13` RSI14 < 40 tanpa penapis → kel | **30.0**⌈ | 66 | 32 | 39 | 30 | GAGAL | 21 | 227/5 | +1.10 | 22 | -7.25 | -0.62 | 6.2 | -0.39 | – | – |
| 195 | `N56X16` RSI>50 + ADX>20 → keluar bila  | **30.0**⌈ | 41 | 42 | 48 | 40 | GAGAL | 22 | 513/362 | -0.89 | 22 | -1.43 | -0.14 | 5.2 | -0.53 | – | – |
| 196 | `N08X36` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 43 | 42 | 44 | 30 | GAGAL | 22 | 974/712 | -0.77 | 22 | -3.93 | -0.41 | 4.7 | -0.95 | – | – |
| 197 | `M28` VWAP Separator + Kiss Pivot | **30.0**⌈ | 51 | 38 | 51 | 15 | GAGAL | 30 | 180/164 | -0.44 | 35 | -5.86 | -0.58 | 6.3 | -0.53 | -0.09 | -3.79 |
| 198 | `N75X15` RSI14 < 40 tanpa penapis → eko | **30.0**⌈ | 66 | 31 | 33 | 30 | GAGAL | 21 | 220/0 | +1.10 | 22 | -7.25 | -0.62 | 6.2 | -0.37 | – | – |
| 199 | `N27X16` Ichimoku atas awan → keluar bi | **30.0**⌈ | 46 | 34 | 48 | 30 | GAGAL | 22 | 284/173 | -0.42 | 22 | -4.73 | -0.49 | 5.0 | -0.45 | – | – |
| 200 | `N73X13` Tutup bawah jalur bawah BB(20, | **30.0**⌈ | 57 | 33 | 38 | 30 | GAGAL | 21 | 253/4 | +0.48 | 22 | -6.53 | -0.57 | 6.9 | -0.42 | – | – |
| 201 | `N76X16` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 40 | 41 | 45 | 30 | GAGAL | 22 | 774/610 | -0.81 | 22 | -3.02 | -0.33 | 4.1 | -0.90 | – | – |
| 202 | `N76X36` Tutup > MA50 (penapis trend tu | **30.0**⌈ | 43 | 35 | 47 | 30 | GAGAL | 22 | 401/197 | -0.90 | 22 | -4.42 | -0.38 | 6.4 | -0.66 | – | – |
| 203 | `N74X16` MACD atas garis isyarat (keada | **30.0**⌈ | 39 | 38 | 44 | 30 | GAGAL | 22 | 1606/1330 | -0.73 | 22 | -5.43 | -0.40 | 7.0 | -0.95 | – | – |
| 204 | `N28X14` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 42 | 32 | 48 | 30 | GAGAL | 22 | 353/138 | -0.88 | 22 | -2.90 | -0.18 | 7.5 | -0.53 | – | – |
| 205 | `M20` EMA10/15 Crossover + Sudut | **30.0**⌈ | 45 | 37 | 50 | 12 | GAGAL | 35 | 782/647 | -0.83 | 35 | -5.74 | -0.52 | 5.6 | -0.75 | -0.79 | -4.23 |
| 206 | `N16X15` RSI2<10 tanpa penapis → ekori  | **30.0**⌈ | 57 | 29 | 31 | 30 | GAGAL | 20 | 301/0 | +0.73 | 22 | -9.59 | -0.61 | 10.4 | -0.58 | – | – |
| 207 | `N56X36` RSI>50 + ADX>20 → keluar selep | **30.0**⌈ | 39 | 32 | 47 | 30 | GAGAL | 22 | 415/275 | -0.89 | 22 | -5.63 | -0.43 | 7.2 | -0.62 | – | – |
| 208 | `N07X36` Tiga MA tersusun → keluar sele | **30.0**⌈ | 38 | 30 | 49 | 30 | GAGAL | 22 | 198/74 | -1.26 | 22 | -2.70 | -0.34 | 4.8 | -0.22 | – | – |
| 209 | `N28X17` ADX>25 + DI+ > DI- → keluar bi | **30.0**⌈ | 38 | 31 | 43 | 36 | GAGAL | 22 | 218/34 | -1.04 | 22 | -3.24 | -0.26 | 5.8 | -0.61 | – | – |
| 210 | `N08X16` tutup>EMA20 tidak terlalu jauh | **30.0**⌈ | 36 | 34 | 44 | 30 | GAGAL | 22 | 1185/959 | -0.78 | 22 | -7.16 | -0.61 | 6.0 | -0.92 | – | – |
| 211 | `M148` Natural Number Method | **30.0**⌈ | 35 | 43 | 48 | 10 | GAGAL | 34 | 290/243 | -2.11 | 35 | -0.39 | -0.04 | 5.8 | -0.87 | -1.45 | -3.11 |
| 212 | `N41X16` CMF20>0 + tutup>EMA20 → keluar | **30.0**⌈ | 32 | 32 | 46 | 30 | GAGAL | 22 | 550/412 | -1.30 | 22 | -4.30 | -0.43 | 5.6 | -0.68 | – | – |
| 213 | `M156` Single Penetration (DiNapoli) | **30.0**⌈ | 43 | 24 | 52 | 16 | GAGAL | 34 | 337/288 | -0.78 | 35 | -6.64 | -0.46 | 9.1 | -0.45 | +0.23 | -1.18 |
| 214 | `M03` BB Break + Divergence RSI | **30.0**⌈ | 38 | 28 | 51 | 14 | GAGAL | 35 | 720/510 | -0.74 | 35 | -7.80 | -0.53 | 7.7 | -0.58 | -0.20 | -2.19 |
| 215 | `N38X36` VCP pecah → keluar selepas DUA | **30.0**⌈ | 30 | 35 | 40 | 30 | GAGAL | 22 | 78/31 | -1.45 | 22 | -4.71 | -0.57 | 4.2 | -0.93 | – | – |
| 216 | `N29X36` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 31 | 26 | 44 | 37 | GAGAL | 21 | 347/153 | -1.51 | 22 | -5.96 | -0.41 | 9.5 | -0.98 | – | – |
| 217 | `N27X36` Ichimoku atas awan → keluar se | **30.0**⌈ | 31 | 24 | 46 | 30 | GAGAL | 21 | 160/64 | -1.53 | 22 | -4.77 | -0.37 | 6.5 | -0.58 | – | – |
| 218 | `N35X36` Pecah 52 minggu tinggi → kelua | **30.0**⌈ | 27 | 31 | 40 | 30 | GAGAL | 18 | 73/16 | -1.68 | 22 | -1.50 | -0.24 | 3.1 | -0.57 | – | – |
| 219 | `N54X16` Supertrend + RSI>50 → keluar b | **30.0**⌈ | 23 | 25 | 44 | 70 | GAGAL | 18 | 214/74 | -2.63 | 22 | -3.14 | -0.34 | 5.2 | -0.75 | – | – |
| 220 | `N29X16` PSAR naik + tutup>MA50 → kelua | **30.0**⌈ | 25 | 24 | 43 | 30 | GAGAL | 22 | 498/347 | -1.50 | 22 | -6.74 | -0.57 | 7.3 | -1.06 | – | – |
| 221 | `M19` Sneaky Pivot (proksi harian) | **30.0**⌈ | 24 | 28 | 49 | 13 | GAGAL | 33 | 649/405 | -2.74 | 35 | -4.56 | -0.31 | 7.7 | -0.80 | -0.51 | -9.60 |
| 222 | `N24X16` Supertrend(10,3) + ADX>20 → ke | **30.0**⌈ | 21 | 24 | 46 | 30 | GAGAL | 20 | 176/64 | -2.61 | 22 | -4.68 | -0.51 | 4.7 | -0.46 | – | – |
| 223 | `N80X36` Tinggi sepanjang masa → keluar | **30.0**⌈ | 20 | 23 | 40 | 30 | GAGAL | 17 | 61/14 | -1.94 | 22 | -3.35 | -0.48 | 3.8 | -0.53 | – | – |
| 224 | `N47X16` NR7 + EMA9>EMA21 → keluar bila | **30.0**⌈ | 22 | 17 | 47 | 30 | GAGAL | 22 | 317/181 | -1.49 | 22 | -10.63 | -0.77 | 9.1 | -0.63 | – | – |
| 225 | `M123` CCI Correction (Lambert, Chart | **30.0**⌈ | 23 | 23 | 39 | 11 | GAGAL | 33 | 311/267 | -1.32 | 35 | -14.61 | -0.85 | 10.8 | -1.99 | -1.10 | -3.65 |
| 226 | `N54X36` Supertrend + RSI>50 → keluar s | **30.0**⌈ | 25 | 13 | 46 | 30 | GAGAL | 21 | 308/171 | -1.33 | 22 | -11.77 | -0.81 | 10.2 | -0.74 | – | – |
| 227 | `M76` Undercut & Rally pada Low Pent | **30.0**⌈ | 20 | 23 | 47 | 9 | GAGAL | 27 | 103/92 | -2.24 | 35 | -9.21 | -0.63 | 8.8 | -0.92 | -1.61 | -3.40 |
| 228 | `N47X36` NR7 + EMA9>EMA21 → keluar sele | **30.0**⌈ | 11 | 15 | 44 | 30 | GAGAL | 20 | 262/103 | -2.04 | 22 | -13.06 | -0.67 | 12.2 | -0.88 | – | – |
| 229 | `M09` Volumatic VIDYA Pivot Retest | **27.9** | 0 | 11 | 33 | 6 | BELUM CUKUP | 20 | 56/37 | -4.28 | 35 | -19.26 | -0.97 | 13.1 | -2.09 | -2.30 | -9.90 |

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

