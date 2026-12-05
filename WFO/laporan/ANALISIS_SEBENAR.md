# Analisis prestasi sebenar Papertrade C lawan jangkaan backtest

Dijana oleh `WFO/kod/analisis_sebenar.py`. Sumber: semua `papertrade/claude*.csv` (37896 posisi sah; 19167 tutup, 18729 terbuka; 2026-10-08 hingga 2026-12-04). Jangkaan = registry set 431 bagi varian modul (dalam sampel bagi M115–M161).

Ujian hanya atas posisi MATANG (dibeli >= 1.5 x hari pegang jangkaan dan >= 14 hari lalu; tutup = untung akhir, terbuka = untung semasa) untuk elak bias pemilihan (yang tutup awal kebanyakannya kena henti). Ambang: >= 10 posisi matang. AMARAN = kadar menang (z) atau purata (t) < −2 berbanding jangkaan.

**Ringkasan:** 31 AMARAN, 115 SELARI, 84 data belum cukup.

| Kaedah | Status | n | Matang | Menang matang | Menang jangka | Purata matang % | Purata jangka % | Hari jangka | Tutup (awal) | Purata tutup % | Terbuka purata % | z | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M14 Walking with the Whales | AMARAN | 373 | 166 | 10% | 21% | -0.48 | 1.52 | 15 | 298 | -2.46 | 7.27 | -3.5 | -3.5 |
| M03 BB Break + Divergence RSI | AMARAN | 372 | 264 | 56% | 56% | -1.19 | 0.58 | 8 | 293 | -0.78 | 1.96 | 0.1 | -3.9 |
| M92 CCI-50 | AMARAN | 389 | 216 | 44% | 49% | -0.79 | 1.17 | 13 | 287 | -1.88 | 2.58 | -1.2 | -3.7 |
| M20 EMA10/15 Crossover + Sudut | AMARAN | 338 | 256 | 32% | 39% | -0.61 | 0.22 | 7 | 281 | -0.90 | 1.22 | -2.2 | -2.0 |
| M159 Heikin-Ashi Trend | AMARAN | 347 | 258 | 33% | 40% | -1.59 | 0.17 | 6 | 276 | -1.80 | 2.98 | -2.4 | -3.4 |
| M13 Garis Trend Action/Safety Line | AMARAN | 371 | 217 | 30% | 34% | -1.44 | 0.97 | 11 | 274 | -2.79 | 5.13 | -1.4 | -3.7 |
| M18 EMA9/21 Pullback | AMARAN | 340 | 246 | 22% | 26% | -0.48 | 0.40 | 7 | 274 | -1.16 | 4.57 | -1.2 | -2.1 |
| M116 2/20 EMA Breakout (Landry) | AMARAN | 322 | 204 | 40% | 50% | -2.24 | 0.40 | 9 | 242 | -2.04 | 0.89 | -3.0 | -5.0 |
| M102 Stockbee SLTB | AMARAN | 340 | 147 | 14% | 18% | -1.65 | 1.34 | 16 | 236 | -3.44 | 5.93 | -1.4 | -4.7 |
| M19 Sneaky Pivot (proksi harian) | AMARAN | 292 | 183 | 31% | 44% | -2.28 | 0.27 | 11 | 209 | -2.29 | 1.81 | -3.5 | -3.7 |
| M155 Market Cycle Strategy | AMARAN | 339 | 88 | 22% | 49% | -4.77 | 1.56 | 17 | 202 | -7.57 | 4.05 | -5.2 | -5.3 |
| M161 EMA 10/21 + Supertrend (10,3) | AMARAN | 332 | 68 | 28% | 35% | -2.83 | 1.43 | 18 | 199 | -6.46 | 5.91 | -1.2 | -2.4 |
| M08 SMA20 + SMA200 | AMARAN | 270 | 134 | 23% | 32% | -1.21 | 1.07 | 12 | 195 | -3.17 | 6.34 | -2.1 | -2.8 |
| M156 Single Penetration (DiNapoli) | AMARAN | 249 | 166 | 34% | 52% | -2.19 | 0.69 | 9 | 194 | -1.61 | 2.77 | -4.6 | -3.6 |
| M66 IBD Undur Pertama ke Purata 50 Hari | AMARAN | 284 | 87 | 25% | 28% | -0.64 | 1.71 | 19 | 194 | -4.61 | 6.17 | -0.6 | -2.4 |
| M123 CCI Correction (Lambert, ChartSchool) | AMARAN | 226 | 148 | 23% | 28% | -1.94 | 0.92 | 10 | 190 | -2.16 | 2.95 | -1.3 | -8.7 |
| M148 Natural Number Method | AMARAN | 218 | 156 | 21% | 35% | -2.46 | 0.50 | 10 | 175 | -3.11 | 3.24 | -3.8 | -5.1 |
| M153 Range Leader | AMARAN | 216 | 158 | 37% | 43% | -1.88 | 0.18 | 6 | 175 | -1.97 | 1.38 | -1.5 | -2.9 |
| M99 Three Line Break | AMARAN | 246 | 115 | 29% | 40% | -1.94 | 1.17 | 16 | 158 | -4.55 | 5.06 | -2.4 | -2.6 |
| M02 MACD + SMA200 | AMARAN | 223 | 112 | 29% | 44% | -2.66 | 0.66 | 14 | 155 | -3.86 | 1.13 | -3.2 | -2.5 |
| M57 Landry Trend Knockout (TKO) | AMARAN | 205 | 76 | 13% | 21% | -2.35 | 1.55 | 18 | 153 | -4.71 | 8.62 | -1.7 | -3.9 |
| M106 DMI Wilder | AMARAN | 197 | 104 | 29% | 32% | -1.38 | 1.01 | 12 | 136 | -2.96 | 4.09 | -0.7 | -2.8 |
| M128 Inventory Retracement Bar (IRB, Rob Hoffman) | AMARAN | 193 | 101 | 30% | 34% | -1.87 | 0.55 | 12 | 134 | -2.71 | 4.10 | -0.8 | -3.6 |
| M28 VWAP Separator + Kiss Pivot | AMARAN | 147 | 113 | 24% | 43% | -1.67 | 0.22 | 5 | 128 | -1.02 | 2.22 | -4.1 | -3.1 |
| M160 Measured Move Up | AMARAN | 149 | 93 | 26% | 32% | -1.65 | 0.44 | 8 | 113 | -2.65 | 5.26 | -1.3 | -3.0 |
| M119 180 Bullish (Cooper) | AMARAN | 169 | 53 | 19% | 27% | -3.05 | 1.17 | 18 | 96 | -5.07 | 4.56 | -1.4 | -3.1 |
| M76 Undercut & Rally pada Low Penting | AMARAN | 104 | 79 | 23% | 37% | -2.67 | 0.67 | 9 | 93 | -2.89 | 9.49 | -2.6 | -5.7 |
| M127 Slingshot Bullish | AMARAN | 93 | 48 | 17% | 19% | -1.11 | 2.60 | 16 | 75 | -3.29 | 7.46 | -0.4 | -4.4 |
| M50 Elder Triple Screen | AMARAN | 101 | 46 | 4% | 23% | -4.83 | 1.80 | 18 | 74 | -4.75 | 6.23 | -3.0 | -12.1 |
| M77 Undercut & Rally pada Purata Bergerak (MAU&R) | AMARAN | 78 | 35 | 14% | 25% | -1.49 | 2.69 | 15 | 60 | -3.39 | 9.54 | -1.4 | -3.7 |
| M47 Holy Grail Raschke | AMARAN | 69 | 41 | 39% | 51% | -2.12 | 0.25 | 5 | 53 | -1.34 | 0.37 | -1.6 | -2.0 |
| M49 Ichimoku (Tutup Atas Awan + Tenkan Silang Kijun) | DATA BELUM CUKUP | 309 | 0 |  | 23% |  | 3.99 | 34 | 212 | -5.15 | 6.35 |  |  |
| M55 Guppy GMMA | DATA BELUM CUKUP | 278 | 0 |  | 26% |  | 2.71 | 28 | 187 | -6.02 | 6.82 |  |  |
| M36 Turtle 55/20 | DATA BELUM CUKUP | 294 | 0 |  | 32% |  | 2.65 | 30 | 173 | -7.28 | 6.61 |  |  |
| M105 Supertrend tulen | DATA BELUM CUKUP | 303 | 0 |  | 39% |  | 2.44 | 32 | 165 | -7.82 | 6.72 |  |  |
| M89 Chande 65sma-3cc | DATA BELUM CUKUP | 236 | 1 | 100% | 34% | 1.31 | 1.83 | 26 | 164 | -6.04 | 6.27 |  |  |
| M111 Sistem Volatiliti Wilder | DATA BELUM CUKUP | 278 | 0 |  | 39% |  | 2.39 | 30 | 159 | -7.52 | 5.73 |  |  |
| M136 Short/Intermediate-term Low (Larry Williams) | DATA BELUM CUKUP | 318 | 0 |  | 24% |  | 112.90 | 343 | 149 | -10.42 | 4.11 |  |  |
| M82 Arthur Hill Rotasi Sasaran 10% | DATA BELUM CUKUP | 413 | 0 |  | 61% |  | 1.84 | 38 | 137 | 0.02 | -1.46 |  |  |
| M125 2-Bar Breakout | DATA BELUM CUKUP | 331 | 0 |  | 30% |  | 166.86 | 443 | 136 | -10.69 | 4.98 |  |  |
| M54 IBD Power Trend | DATA BELUM CUKUP | 229 | 0 |  | 30% |  | 3.37 | 37 | 136 | -6.61 | 6.30 |  |  |
| M81 Bensdorp Long Trend High Momentum | DATA BELUM CUKUP | 175 | 0 |  | 32% |  | 8.56 | 105 | 133 | -12.16 | 5.63 |  |  |
| M31 Band Walk (BB 20/2) | DATA BELUM CUKUP | 271 | 0 |  | 43% |  | 3.30 | 32 | 128 | -10.19 | 5.49 |  |  |
| M80 Radge Saluran Purata Bergerak (MAC) | DATA BELUM CUKUP | 281 | 0 |  | 36% |  | 8.91 | 66 | 128 | -10.49 | 7.60 |  |  |
| M79 Radge: 20% Flipper | DATA BELUM CUKUP | 276 | 0 |  | 40% |  | 6.25 | 60 | 119 | -10.91 | 3.90 |  |  |
| M93 Bollinger Kaedah II: %b + MFI | DATA BELUM CUKUP | 253 | 0 |  | 36% |  | 8.20 | 62 | 119 | -9.83 | 8.36 |  |  |
| M158 Doubly Adaptive Profit Targets | DATA BELUM CUKUP | 255 | 0 |  | 34% |  | 2.94 | 30 | 114 | -7.25 | 4.32 |  |  |
| M10 EMA3 + CCI + MACD | DATA BELUM CUKUP | 185 | 0 |  | 33% |  | 4.70 | 54 | 102 | -8.21 | 7.97 |  |  |
| M90 Pring KST | DATA BELUM CUKUP | 151 | 0 |  | 30% |  | 1.95 | 26 | 100 | -6.45 | 5.53 |  |  |
| M95 Nisbah Kebaharuan High 52 Minggu (Bhootra & Hur) | DATA BELUM CUKUP | 157 | 0 |  | 32% |  | 2.68 | 29 | 96 | -6.47 | 5.86 |  |  |
| M33 Supertrend + SMA10 | DATA BELUM CUKUP | 181 | 0 |  | 40% |  | 1.65 | 33 | 95 | -8.89 | 5.45 |  |  |
| M131 Ross Hook (Joe Ross) | DATA BELUM CUKUP | 192 | 0 |  | 30% |  | 2.35 | 30 | 94 | -6.88 | 6.15 |  |  |
| M122 Moving Momentum (ChartSchool) | DATA BELUM CUKUP | 179 | 0 |  | 35% |  | 1.79 | 24 | 91 | -8.62 | 3.55 |  |  |
| M137 Livermore System | DATA BELUM CUKUP | 185 | 0 |  | 35% |  | 4.22 | 37 | 87 | -8.08 | 5.44 |  |  |
| M151 Outside Bar Failure | DATA BELUM CUKUP | 158 | 0 |  | 27% |  | 1.93 | 26 | 87 | -4.24 | 5.05 |  |  |
| M30 BB Free Bar + Himpitan 50/2.5 | DATA BELUM CUKUP | 149 | 0 |  | 37% |  | 3.80 | 34 | 84 | -9.38 | 8.81 |  |  |
| M34 Carter TTM Squeeze | DATA BELUM CUKUP | 146 | 0 |  | 34% |  | 2.38 | 30 | 82 | -6.98 | 8.56 |  |  |
| M26 Garis Trend Undur 3 Sentuhan + Pecahan | DATA BELUM CUKUP | 112 | 0 |  | 50% |  | 5.17 | 39 | 78 | -2.10 | 2.03 |  |  |
| M145 Yum-Yum Continuation | DATA BELUM CUKUP | 223 | 0 |  | 25% |  | 80.48 | 356 | 77 | -13.29 | 4.20 |  |  |
| M04 BB Squeeze Breakout | DATA BELUM CUKUP | 135 | 0 |  | 36% |  | 4.96 | 32 | 73 | -9.13 | 7.90 |  |  |
| M88 O'Neil Shakeout +3 | DATA BELUM CUKUP | 123 | 0 |  | 32% |  | 5.56 | 32 | 71 | -7.99 | 6.25 |  |  |
| M39 Radge Pecahan Bollinger 100 hari | DATA BELUM CUKUP | 237 | 0 |  | 37% |  | 9.11 | 96 | 66 | -16.56 | 3.98 |  |  |
| M149 3-Step Pullback | DATA BELUM CUKUP | 184 | 0 |  | 19% |  | 59.37 | 273 | 64 | -7.89 | 4.33 |  |  |
| M06 Minervini VCP Breakout | DATA BELUM CUKUP | 105 | 0 |  | 33% |  | 2.49 | 29 | 62 | -8.05 | 6.43 |  |  |
| M118 Expansion Pivot (Cooper) | DATA BELUM CUKUP | 112 | 0 |  | 33% |  | 1.56 | 27 | 55 | -7.12 | 6.08 |  |  |
| M132 Ascending Scallop (Bulkowski) | DATA BELUM CUKUP | 99 | 0 |  | 42% |  | 0.98 | 29 | 54 | -8.93 | 5.28 |  |  |
| M147 Improved Three-Bar Pullback | DATA BELUM CUKUP | 111 | 0 |  | 31% |  | 91.01 | 442 | 53 | -14.89 | 3.56 |  |  |
| M154 HOLP (High of Low Period) | DATA BELUM CUKUP | 144 | 0 |  | 39% |  | 1.93 | 27 | 53 | -11.12 | 3.50 |  |  |
| M100 Bulkowski Segi Empat & Segi Tiga Menaik | DATA BELUM CUKUP | 78 | 0 |  | 46% |  | 1.32 | 29 | 51 | -0.74 | -0.26 |  |  |
| M146 3-Bar Momentum Pattern | DATA BELUM CUKUP | 85 | 0 |  | 27% |  | 2.66 | 26 | 48 | -5.44 | 8.91 |  |  |
| M29 EMA3 + RSI75 + Stokastik | DATA BELUM CUKUP | 68 | 0 |  | 18% |  | 3.22 | 35 | 48 | -3.74 | 4.78 |  |  |
| M134 First Kiss After Daylight (Landry) | DATA BELUM CUKUP | 73 | 0 |  | 34% |  | 5.41 | 35 | 41 | -7.23 | 4.71 |  |  |
| M09 Volumatic VIDYA Pivot Retest | DATA BELUM CUKUP | 60 | 0 |  | 23% |  | 1.85 | 30 | 38 | -7.28 | 1.27 |  |  |
| M101 Bulkowski: Tiga lembah menaik | DATA BELUM CUKUP | 59 | 0 |  | 35% |  | 3.46 | 33 | 36 | -9.16 | 8.16 |  |  |
| M117 Landry Pullback (high 2 bulan) | DATA BELUM CUKUP | 122 | 0 |  | 21% |  | 45.52 | 287 | 34 | -10.41 | 5.10 |  |  |
| M48 Cooper 1-2-3-4 | DATA BELUM CUKUP | 92 | 0 |  | 34% |  | 2.79 | 30 | 32 | -8.68 | 5.93 |  |  |
| M67 Rayner Teo: Ujian Ketiga pada Purata 50 | DATA BELUM CUKUP | 43 | 0 |  | 30% |  | 1.90 | 24 | 29 | -6.15 | 8.30 |  |  |
| M140 猎豹出击 (Serangan Cheetah) | DATA BELUM CUKUP | 48 | 0 |  | 36% |  | 5.31 | 25 | 27 | -9.32 | 7.44 |  |  |
| M59 Anjakan Julat RSI | DATA BELUM CUKUP | 41 | 0 |  | 34% |  | 3.10 | 37 | 26 | -11.29 | 6.87 |  |  |
| M78 Alvarez Pecahan Mingguan DTAYS | DATA BELUM CUKUP | 33 | 0 |  | 32% |  | 3.17 | 40 | 25 | -9.03 | 11.00 |  |  |
| M46 Jurang Naik Boleh Beli (Buyable Gap Up) | DATA BELUM CUKUP | 39 | 1 | 0% | 23% | -3.17 | 2.81 | 22 | 24 | -4.60 | 7.24 |  |  |
| M68 Kell Base n' Break | DATA BELUM CUKUP | 69 | 0 |  | 36% |  | 1.35 | 35 | 23 | -8.48 | 2.34 |  |  |
| M05 MACD Divergence + Pengesahan | DATA BELUM CUKUP | 51 | 0 |  | 35% |  | 10.85 | 108 | 22 | -10.82 | 2.76 |  |  |
| M141 First Thrust (Landry) | DATA BELUM CUKUP | 39 | 0 |  | 39% |  | 4.05 | 37 | 20 | -12.14 | 2.48 |  |  |
| M129 Wick Play | DATA BELUM CUKUP | 35 | 0 |  | 38% |  | 2.60 | 38 | 17 | -11.86 | 7.93 |  |  |
| M107 Golden Cross SMA50/200 | DATA BELUM CUKUP | 59 | 0 |  | 32% |  | 15.43 | 110 | 16 | -11.63 | 2.85 |  |  |
| M152 Spike & Ledge | DATA BELUM CUKUP | 81 | 0 |  | 52% |  | 3.20 | 36 | 16 | -15.26 | 1.19 |  |  |
| M142 Pecahan volum dari dasar (底部放量) | DATA BELUM CUKUP | 55 | 0 |  | 41% |  | 6.85 | 44 | 15 | -12.67 | 5.75 |  |  |
| M120 Reversal New Highs | DATA BELUM CUKUP | 20 | 0 |  | 27% |  | 1.15 | 28 | 14 | -6.61 | 10.49 |  |  |
| M143 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke MA5 selepas lilin naik panjang) | DATA BELUM CUKUP | 29 | 2 | 0% | 52% | -11.37 | 0.83 | 18 | 14 | -6.23 | 3.42 |  |  |
| M126 Hidden Smash Day (beli, Larry Williams) | DATA BELUM CUKUP | 22 | 0 |  | 35% |  | 5.15 | 33 | 12 | -7.38 | 3.85 |  |  |
| M144 Screw Bar | DATA BELUM CUKUP | 14 | 0 |  | 41% |  | 7.68 | 23 | 10 | -3.92 | 4.06 |  |  |
| M44 Tapak Rata IBD | DATA BELUM CUKUP | 15 | 0 |  | 30% |  | 0.39 | 28 | 10 | -6.31 | 3.14 |  |  |
| M84 Jarak purata bergerak MAD 21/200 | DATA BELUM CUKUP | 25 | 0 |  | 37% |  | 3.71 | 26 | 10 | -9.31 | 6.46 |  |  |
| M87 IBD Tapak Menaik | DATA BELUM CUKUP | 15 | 0 |  | 32% |  | 3.49 | 30 | 10 | -8.22 | 9.75 |  |  |
| M52 Radge Weekend Trend Trader | DATA BELUM CUKUP | 9 | 0 |  | 37% |  | 5.19 | 37 | 9 | -13.59 |  |  |  |
| M21 Marius 3 Persediaan (Pecahan+Jurang+Kesinambungan) | DATA BELUM CUKUP | 15 | 6 | 33% | 26% | -1.75 | 2.57 | 8 | 8 | -2.95 | 1.68 |  |  |
| M135 3rd Watch | DATA BELUM CUKUP | 15 | 0 |  | 39% |  | 2.05 | 35 | 7 | -21.42 | 5.90 |  |  |
| M41 FW Penyatuan Mingguan | DATA BELUM CUKUP | 27 | 0 |  | 36% |  | 15.03 | 117 | 7 | -13.64 | 3.90 |  |  |
| M96 Momo India: Ranking Sharpe 3/6/12 bulan | DATA BELUM CUKUP | 13 | 0 |  | 43% |  | 12.18 | 54 | 6 | -13.20 | 1.98 |  |  |
| M130 多方炮 (dua lilin hijau mengapit satu merah) | DATA BELUM CUKUP | 16 | 0 |  | 25% |  | 92.22 | 261 | 5 | -15.15 | 7.75 |  |  |
| N204X36  | DATA BELUM CUKUP | 21 | 2 | 0% |  | -7.04 |  |  | 5 | -6.06 | 7.53 |  |  |
| M121 High 2 bull flag (Brooks) | DATA BELUM CUKUP | 13 | 0 |  | 47% |  | 2.47 | 49 | 4 | -16.77 | 3.57 |  |  |
| M157 Consolidation Pivot Breakout (versi angka) | DATA BELUM CUKUP | 9 | 0 |  | 14% |  | 32.05 | 179 | 4 | -7.86 | 3.99 |  |  |
| M38 Darvas Kotak | DATA BELUM CUKUP | 30 | 0 |  | 49% |  | 18.79 | 210 | 3 | -19.39 | 0.91 |  |  |
| M45 High 52 Minggu (George & Hwang) | DATA BELUM CUKUP | 12 | 0 |  | 32% |  | 12.81 | 61 | 3 | -9.28 | 4.67 |  |  |
| M07 Qullamaggie Breakout | DATA BELUM CUKUP | 2 | 2 | 0% | 20% | -3.04 | 1.05 | 8 | 2 | -3.04 |  |  |  |
| M64 O'Neil Tiga Minggu Ketat | DATA BELUM CUKUP | 5 | 0 |  | 34% |  | 1.68 | 31 | 2 | -3.27 | 7.51 |  |  |
| M37 Weinstein Peringkat 2 | DATA BELUM CUKUP | 8 | 0 |  | 41% |  | 5.49 | 42 | 1 | -5.87 | 0.28 |  |  |
| M51 O'Neil Cawan & Pemegang | DATA BELUM CUKUP | 3 | 0 |  | 39% |  | 3.12 | 35 | 1 | -7.27 | 10.38 |  |  |
| M104 High Tight Flag / Power Play | DATA BELUM CUKUP | 2 | 0 |  | 35% |  | 5.62 | 33 | 0 |  | 17.52 |  |  |
| M138 直升机空中加油 (Helikopter isi minyak di udara) | DATA BELUM CUKUP | 5 | 0 |  | 45% |  | 4.60 | 46 | 0 |  | 1.31 |  |  |
| M24 Rotasi Momentum ROC12 + SMA200 | DATA BELUM CUKUP | 1 | 0 |  | 54% |  | 28.88 | 65 | 0 |  | 11.82 |  |  |
| M56 Gray & Vogel Momentum Lancar (FIP) | DATA BELUM CUKUP | 4 | 0 |  | 43% |  | 19.93 | 72 | 0 |  | 6.87 |  |  |
| M94 Pecutan Momentum (Chen, Yu & Wang) | DATA BELUM CUKUP | 23 | 0 |  | 63% |  | 24.04 | 121 | 0 |  | -1.77 |  |  |
| M73 ADX(5) > 40 + Julat Terkecil 6 Hari | SELARI | 384 | 294 | 60% | 63% | -0.46 | 0.18 | 5 | 340 | 0.02 | -2.71 | -1.3 | -1.8 |
| M15 Break & Retest + Henti ATR | SELARI | 316 | 197 | 38% | 33% | 0.55 | 1.08 | 12 | 254 | -2.06 | 8.43 | 1.5 | -0.8 |
| M70 Pecahan Hari Dalam | SELARI | 306 | 203 | 11% | 11% | 0.17 | 0.84 | 10 | 252 | -1.84 | 9.20 | -0.1 | -1.2 |
| M35 Pocket Pivot Morales & Kacher | SELARI | 296 | 204 | 27% | 28% | 0.16 | 0.29 | 9 | 237 | -0.75 | 4.17 | -0.2 | -0.2 |
| N74X16  | SELARI | 240 | 100 | 33% |  | -2.33 |  |  | 204 | -1.88 | 5.97 |  |  |
| N28X36  | SELARI | 259 | 110 | 31% |  | -1.87 |  |  | 202 | -2.05 | 2.63 |  |  |
| M12 Parabolic SAR | SELARI | 334 | 43 | 33% | 29% | 0.98 | 2.04 | 23 | 200 | -5.69 | 6.25 | 0.4 | -0.6 |
| N28X16  | SELARI | 253 | 109 | 28% |  | -1.83 |  |  | 198 | -1.95 | 2.63 |  |  |
| M124 'Last' Stochastic Technique (ChartSchool) | SELARI | 286 | 44 | 50% | 36% | 2.95 | 1.74 | 20 | 191 | -5.59 | 5.89 | 2.0 | 0.7 |
| N08X16  | SELARI | 270 | 115 | 31% |  | -2.04 |  |  | 186 | -2.60 | 4.14 |  |  |
| M25 VWAP Wave (proksi harian) | SELARI | 218 | 157 | 27% | 30% | 0.07 | 0.42 | 10 | 171 | -0.51 | 3.47 | -0.6 | -0.5 |
| N76X16  | SELARI | 240 | 100 | 37% |  | -1.66 |  |  | 168 | -2.38 | 4.11 |  |  |
| N08X36  | SELARI | 270 | 115 | 23% |  | -2.76 |  |  | 164 | -3.42 | 3.65 |  |  |
| N41X16  | SELARI | 260 | 113 | 27% |  | -2.56 |  |  | 153 | -2.87 | 3.50 |  |  |
| N113X16  | SELARI | 225 | 96 | 40% |  | -1.58 |  |  | 151 | -1.90 | 2.93 |  |  |
| N113X36  | SELARI | 225 | 96 | 39% |  | -1.23 |  |  | 149 | -1.73 | 3.65 |  |  |
| N56X16  | SELARI | 254 | 112 | 35% |  | -2.57 |  |  | 148 | -3.39 | 3.70 |  |  |
| N29X16  | SELARI | 256 | 110 | 31% |  | -3.79 |  |  | 140 | -4.62 | 3.24 |  |  |
| N42X16  | SELARI | 209 | 101 | 48% |  | -1.31 |  |  | 128 | -2.77 | 2.29 |  |  |
| N41X36  | SELARI | 258 | 113 | 24% |  | -2.83 |  |  | 127 | -4.24 | 3.79 |  |  |
| N45X16  | SELARI | 243 | 101 | 38% |  | -2.31 |  |  | 126 | -3.39 | 3.61 |  |  |
| N42X36  | SELARI | 206 | 101 | 50% |  | -0.96 |  |  | 125 | -2.67 | 2.55 |  |  |
| N48X36  | SELARI | 204 | 85 | 55% |  | -0.19 |  |  | 125 | -0.96 | 0.75 |  |  |
| N27X16  | SELARI | 240 | 100 | 31% |  | -2.36 |  |  | 124 | -3.25 | 2.43 |  |  |
| M11 NR7 Breakout + Volume | SELARI | 159 | 44 | 50% | 36% | 1.00 | 2.86 | 20 | 114 | -2.17 | 4.86 | 1.9 | -1.2 |
| N56X36  | SELARI | 254 | 113 | 35% |  | -2.33 |  |  | 112 | -5.27 | 3.19 |  |  |
| N36X16  | SELARI | 230 | 100 | 33% |  | -2.87 |  |  | 105 | -5.13 | 3.15 |  |  |
| N09X36  | SELARI | 225 | 94 | 26% |  | -2.56 |  |  | 103 | -5.26 | 2.70 |  |  |
| M74 Lulus Baharu Trend Template Minervini | SELARI | 146 | 38 | 29% | 24% | 2.29 | 2.72 | 20 | 102 | -3.71 | 6.87 | 0.7 | -0.2 |
| N36X36  | SELARI | 230 | 100 | 33% |  | -3.13 |  |  | 102 | -5.51 | 3.71 |  |  |
| N76X36  | SELARI | 240 | 100 | 22% |  | -2.66 |  |  | 102 | -5.75 | 3.75 |  |  |
| N54X36  | SELARI | 249 | 106 | 31% |  | -3.29 |  |  | 101 | -7.26 | 3.39 |  |  |
| N24X36  | SELARI | 250 | 110 | 35% |  | -2.17 |  |  | 97 | -5.12 | 2.56 |  |  |
| N29X36  | SELARI | 255 | 109 | 26% |  | -3.35 |  |  | 95 | -7.78 | 3.19 |  |  |
| N43X36  | SELARI | 226 | 96 | 26% |  | -2.54 |  |  | 92 | -6.30 | 2.96 |  |  |
| N56X17  | SELARI | 254 | 112 | 36% |  | -2.71 |  |  | 91 | -2.13 | 0.82 |  |  |
| N28X14  | SELARI | 252 | 110 | 26% |  | -3.98 |  |  | 89 | 0.71 | -0.82 |  |  |
| N47X16  | SELARI | 230 | 90 | 26% |  | -3.86 |  |  | 88 | -6.12 | 2.40 |  |  |
| M150 Trend Bar Failure (Brooks) | SELARI | 113 | 66 | 32% | 37% | -0.93 | 0.54 | 13 | 86 | -2.03 | 1.59 | -0.9 | -1.9 |
| M23 Breitstein Kapitulasi + Kesinambungan | SELARI | 112 | 95 | 27% | 22% | 0.25 | 0.55 | 10 | 86 | -1.85 | 7.48 | 1.2 | -0.4 |
| N40X16  | SELARI | 181 | 87 | 48% |  | -0.60 |  |  | 83 | -4.09 | 3.87 |  |  |
| N42X17  | SELARI | 205 | 100 | 53% |  | 0.01 |  |  | 83 | -0.25 | 1.25 |  |  |
| N24X16  | SELARI | 250 | 110 | 32% |  | -2.69 |  |  | 82 | -7.47 | 2.78 |  |  |
| N07X16  | SELARI | 188 | 100 | 35% |  | -3.86 |  |  | 80 | -7.12 | 2.86 |  |  |
| N36X14  | SELARI | 230 | 100 | 27% |  | -4.53 |  |  | 79 | -2.36 | -0.20 |  |  |
| N42X14  | SELARI | 201 | 101 | 50% |  | -0.18 |  |  | 79 | 2.15 | 0.05 |  |  |
| N54X16  | SELARI | 255 | 106 | 29% |  | -4.04 |  |  | 79 | -8.79 | 3.12 |  |  |
| N75X17  | SELARI | 239 | 99 | 37% |  | -2.34 |  |  | 79 | 1.26 | 0.04 |  |  |
| N27X36  | SELARI | 240 | 100 | 32% |  | -2.69 |  |  | 77 | -6.89 | 3.12 |  |  |
| N75X14  | SELARI | 239 | 99 | 41% |  | -2.12 |  |  | 76 | 6.05 | -1.69 |  |  |
| N24X17  | SELARI | 250 | 109 | 36% |  | -2.67 |  |  | 74 | -2.21 | 0.27 |  |  |
| N53X16  | SELARI | 245 | 108 | 38% |  | -1.85 |  |  | 74 | -7.11 | 2.20 |  |  |
| N07X36  | SELARI | 187 | 100 | 30% |  | -4.00 |  |  | 73 | -8.30 | 3.06 |  |  |
| N45X36  | SELARI | 242 | 101 | 40% |  | -2.10 |  |  | 73 | -6.81 | 2.94 |  |  |
| N68X16  | SELARI | 177 | 72 | 39% |  | -1.89 |  |  | 70 | -4.30 | 2.18 |  |  |
| N25X16  | SELARI | 243 | 103 | 39% |  | -2.43 |  |  | 68 | -7.64 | 2.47 |  |  |
| M139 均线首次粘合向上发散 (MA berhimpun kali pertama, berkipas naik) | SELARI | 138 | 30 | 47% | 51% | -1.10 | 1.31 | 19 | 66 | -5.92 | 1.22 | -0.5 | -1.0 |
| N22X14  | SELARI | 181 | 102 | 25% |  | -3.64 |  |  | 66 | -4.69 | 0.15 |  |  |
| N53X36  | SELARI | 246 | 108 | 40% |  | -1.61 |  |  | 65 | -7.20 | 2.04 |  |  |
| M27 Price Action 4 Tiang | SELARI | 65 | 65 | 31% | 35% | -0.11 | 0.36 | 7 | 64 | -0.82 | 44.93 | -0.8 | -0.5 |
| N47X36  | SELARI | 230 | 90 | 27% |  | -3.44 |  |  | 64 | -8.36 | 2.20 |  |  |
| N33X14  | SELARI | 181 | 99 | 28% |  | -2.64 |  |  | 63 | -5.12 | 1.08 |  |  |
| N22X16  | SELARI | 180 | 102 | 36% |  | -3.85 |  |  | 62 | -9.53 | 2.33 |  |  |
| N25X36  | SELARI | 243 | 103 | 43% |  | -2.09 |  |  | 60 | -7.88 | 2.25 |  |  |
| M133 Bull Hook (Crabel) | SELARI | 65 | 49 | 41% | 41% | 0.33 | 0.68 | 10 | 57 | -0.65 | 2.61 | -0.0 | -0.3 |
| M32 Momentum Burst | SELARI | 86 | 15 | 27% | 25% | 2.40 | 3.57 | 22 | 56 | -5.96 | 8.39 | 0.2 | -0.2 |
| M01 Bollinger Band + RSI | SELARI | 131 | 13 | 85% | 67% | 0.44 | 2.22 | 22 | 55 | 8.41 | -3.14 | 1.4 | -0.4 |
| N68X36  | SELARI | 177 | 73 | 36% |  | -1.62 |  |  | 55 | -5.94 | 2.52 |  |  |
| N22X36  | SELARI | 180 | 102 | 38% |  | -3.11 |  |  | 54 | -9.93 | 2.44 |  |  |
| N33X16  | SELARI | 181 | 100 | 36% |  | -3.07 |  |  | 54 | -11.00 | 2.65 |  |  |
| N38X36  | SELARI | 115 | 62 | 21% |  | -4.60 |  |  | 53 | -7.11 | 1.54 |  |  |
| N33X36  | SELARI | 178 | 99 | 40% |  | -2.33 |  |  | 49 | -10.46 | 2.61 |  |  |
| N57X16  | SELARI | 96 | 79 | 32% |  | -4.62 |  |  | 48 | -9.49 | 1.96 |  |  |
| N25X17  | SELARI | 243 | 103 | 40% |  | -2.13 |  |  | 47 | -3.55 | 0.53 |  |  |
| N37X16  | SELARI | 95 | 58 | 48% |  | -1.11 |  |  | 45 | -6.03 | 4.87 |  |  |
| N40X36  | SELARI | 158 | 84 | 40% |  | -0.86 |  |  | 44 | -9.57 | 3.68 |  |  |
| N37X36  | SELARI | 95 | 58 | 53% |  | -0.91 |  |  | 41 | -5.84 | 4.39 |  |  |
| N53X17  | SELARI | 241 | 108 | 38% |  | -1.54 |  |  | 41 | -3.99 | 0.45 |  |  |
| M91 Stochastic Pop (Bernstein/Steckler) | SELARI | 47 | 22 | 36% | 42% | 1.05 | 1.63 | 18 | 39 | -4.61 | 5.12 | -0.5 | -0.2 |
| N37X14  | SELARI | 93 | 58 | 40% |  | -1.99 |  |  | 35 | -1.39 | 1.79 |  |  |
| N37X17  | SELARI | 97 | 58 | 55% |  | -0.18 |  |  | 35 | -1.19 | 1.92 |  |  |
| N28X17  | SELARI | 252 | 110 | 31% |  | -3.66 |  |  | 34 | -1.12 | 0.60 |  |  |
| M115 Bow Tie (Landry) | SELARI | 36 | 15 | 20% | 27% | -0.63 | 1.06 | 18 | 30 | -5.01 | 13.40 | -0.6 | -0.9 |
| N57X36  | SELARI | 96 | 79 | 41% |  | -3.75 |  |  | 30 | -11.65 | 1.51 |  |  |
| N124X36  | SELARI | 64 | 43 | 49% |  | 0.20 |  |  | 29 | -7.19 | 4.01 |  |  |
| N80X36  | SELARI | 111 | 77 | 45% |  | -1.85 |  |  | 28 | -13.21 | 2.89 |  |  |
| N31X36  | SELARI | 159 | 90 | 46% |  | -2.39 |  |  | 26 | -15.08 | 1.61 |  |  |
| N35X36  | SELARI | 125 | 82 | 46% |  | -1.47 |  |  | 26 | -13.49 | 2.66 |  |  |
| N50X14  | SELARI | 71 | 23 | 39% |  | -1.28 |  |  | 23 | 0.87 | 1.40 |  |  |
| N64X16  | SELARI | 68 | 45 | 53% |  | -0.54 |  |  | 22 | -7.42 | 4.15 |  |  |
| N64X36  | SELARI | 68 | 45 | 60% |  | -0.04 |  |  | 20 | -5.96 | 3.53 |  |  |
| N39X36  | SELARI | 68 | 37 | 24% |  | -5.24 |  |  | 19 | -14.06 | 2.09 |  |  |
| N64X14  | SELARI | 67 | 45 | 51% |  | -0.28 |  |  | 19 | -1.68 | 1.87 |  |  |
| N64X17  | SELARI | 68 | 45 | 62% |  | 0.63 |  |  | 19 | 1.04 | 1.13 |  |  |
| N201X36  | SELARI | 58 | 17 | 29% |  | -7.36 |  |  | 16 | -9.90 | 1.85 |  |  |
| N51X36  | SELARI | 40 | 18 | 17% |  | -4.63 |  |  | 16 | -7.91 | 3.27 |  |  |
| N202X36  | SELARI | 94 | 11 | 64% |  | 0.75 |  |  | 14 | -4.66 | 3.78 |  |  |
| N51X16  | SELARI | 38 | 17 | 18% |  | -4.24 |  |  | 13 | -9.03 | 3.22 |  |  |
| N50X17  | SELARI | 71 | 23 | 39% |  | -1.63 |  |  | 12 | -1.32 | 1.33 |  |  |
| N119X13  | SELARI | 238 | 100 | 37% |  | -2.62 |  |  | 10 | 7.34 | 0.44 |  |  |
| N65X14  | SELARI | 37 | 28 | 36% |  | -2.57 |  |  | 10 | -6.11 | 0.90 |  |  |
| N66X36  | SELARI | 71 | 49 | 51% |  | -1.34 |  |  | 9 | -20.96 | 2.36 |  |  |
| N06X36  | SELARI | 51 | 22 | 41% |  | -1.31 |  |  | 8 | -7.25 | 1.23 |  |  |
| N203X36  | SELARI | 28 | 10 | 30% |  | -10.42 |  |  | 5 | -21.03 | 0.63 |  |  |
| N65X36  | SELARI | 37 | 28 | 50% |  | -1.44 |  |  | 5 | -22.78 | 3.40 |  |  |
| N16X13  | SELARI | 223 | 99 | 34% |  | -1.90 |  |  | 3 | 14.05 | 0.81 |  |  |
| N55X13  | SELARI | 180 | 79 | 38% |  | -2.47 |  |  | 2 | 19.73 | 0.80 |  |  |
| N73X13  | SELARI | 202 | 97 | 46% |  | -1.36 |  |  | 2 | 23.27 | 0.59 |  |  |
| N19X13  | SELARI | 126 | 77 | 52% |  | 2.41 |  |  | 1 | 52.25 | 1.85 |  |  |
| N75X13  | SELARI | 239 | 99 | 39% |  | -1.71 |  |  | 1 | 31.30 | 1.14 |  |  |
| N119X15  | SELARI | 237 | 100 | 34% |  | -2.83 |  |  | 0 |  | 0.74 |  |  |
| N124X15  | SELARI | 62 | 42 | 64% |  | 2.87 |  |  | 0 |  | 4.47 |  |  |
| N16X15  | SELARI | 223 | 99 | 34% |  | -1.94 |  |  | 0 |  | 0.99 |  |  |
| N42X15  | SELARI | 195 | 100 | 57% |  | 1.00 |  |  | 0 |  | 1.70 |  |  |
| N75X15  | SELARI | 239 | 99 | 39% |  | -1.71 |  |  | 0 |  | 1.25 |  |  |

Nota: lajur "Tutup (awal)" dan "Purata tutup" ialah maklumat sahaja (berat sebelah ke arah kena henti), tidak dipakai dalam ujian.
