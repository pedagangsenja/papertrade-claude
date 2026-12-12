# Analisis prestasi sebenar Papertrade C lawan jangkaan backtest

Dijana oleh `WFO/kod/analisis_sebenar.py`. Sumber: semua `papertrade/claude*.csv` (42069 posisi sah; 22502 tutup, 19567 terbuka; 2026-10-08 hingga 2026-12-11). Jangkaan = registry set 431 bagi varian modul (dalam sampel bagi M115–M161).

Ujian hanya atas posisi MATANG (dibeli >= 1.5 x hari pegang jangkaan dan >= 14 hari lalu; tutup = untung akhir, terbuka = untung semasa) untuk elak bias pemilihan (yang tutup awal kebanyakannya kena henti). Ambang: >= 10 posisi matang. AMARAN = kadar menang (z) atau purata (t) < −2 berbanding jangkaan.

**Ringkasan:** 41 AMARAN, 110 SELARI, 79 data belum cukup.

| Kaedah | Status | n | Matang | Menang matang | Menang jangka | Purata matang % | Purata jangka % | Hari jangka | Tutup (awal) | Purata tutup % | Terbuka purata % | z | t |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M14 Walking with the Whales | AMARAN | 415 | 214 | 11% | 21% | -1.40 | 1.52 | 15 | 347 | -2.34 | 5.28 | -3.6 | -5.5 |
| M18 EMA9/21 Pullback | AMARAN | 379 | 285 | 26% | 26% | -0.41 | 0.40 | 7 | 327 | -1.26 | 4.93 | -0.0 | -2.3 |
| M20 EMA10/15 Crossover + Sudut | AMARAN | 368 | 289 | 31% | 39% | -0.67 | 0.22 | 7 | 326 | -0.96 | -1.10 | -2.9 | -2.3 |
| M159 Heikin-Ashi Trend | AMARAN | 386 | 298 | 35% | 40% | -0.92 | 0.17 | 6 | 322 | -1.13 | -1.82 | -1.8 | -2.2 |
| M92 CCI-50 | AMARAN | 424 | 264 | 40% | 49% | -1.44 | 1.17 | 13 | 322 | -1.89 | -0.29 | -2.8 | -5.8 |
| M03 BB Break + Divergence RSI | AMARAN | 405 | 292 | 55% | 56% | -1.14 | 0.58 | 8 | 315 | -0.59 | -5.24 | -0.4 | -3.9 |
| M13 Garis Trend Action/Safety Line | AMARAN | 409 | 264 | 28% | 34% | -1.88 | 0.97 | 11 | 307 | -2.44 | 1.04 | -2.3 | -4.9 |
| M70 Pecahan Hari Dalam | AMARAN | 336 | 239 | 10% | 11% | -0.51 | 0.84 | 10 | 295 | -1.79 | 8.54 | -0.9 | -3.2 |
| M102 Stockbee SLTB | AMARAN | 368 | 185 | 14% | 18% | -1.80 | 1.34 | 16 | 287 | -3.34 | 5.01 | -1.4 | -5.7 |
| M116 2/20 EMA Breakout (Landry) | AMARAN | 353 | 242 | 41% | 50% | -1.94 | 0.40 | 9 | 279 | -2.08 | -1.66 | -2.9 | -4.9 |
| M15 Break & Retest + Henti ATR | AMARAN | 344 | 239 | 33% | 33% | -0.27 | 1.08 | 12 | 275 | -1.65 | 3.49 | -0.0 | -2.4 |
| M08 SMA20 + SMA200 | AMARAN | 296 | 178 | 22% | 32% | -1.65 | 1.07 | 12 | 255 | -2.34 | 6.20 | -2.8 | -4.4 |
| M19 Sneaky Pivot (proksi harian) | AMARAN | 312 | 208 | 29% | 44% | -2.70 | 0.27 | 11 | 239 | -2.34 | -1.35 | -4.4 | -4.7 |
| M155 Market Cycle Strategy | AMARAN | 379 | 138 | 27% | 49% | -4.54 | 1.56 | 17 | 231 | -6.21 | -1.54 | -5.2 | -5.2 |
| M156 Single Penetration (DiNapoli) | AMARAN | 289 | 204 | 41% | 52% | -1.24 | 0.69 | 9 | 229 | -0.95 | -2.51 | -3.2 | -2.8 |
| M161 EMA 10/21 + Supertrend (10,3) | AMARAN | 367 | 118 | 28% | 35% | -3.03 | 1.43 | 18 | 224 | -6.17 | 2.39 | -1.5 | -4.1 |
| M124 'Last' Stochastic Technique (ChartSchool) | AMARAN | 313 | 93 | 34% | 36% | -1.00 | 1.74 | 20 | 219 | -5.69 | 4.16 | -0.3 | -2.7 |
| M66 IBD Undur Pertama ke Purata 50 Hari | AMARAN | 304 | 129 | 22% | 28% | -2.07 | 1.71 | 19 | 216 | -4.44 | 3.85 | -1.6 | -5.6 |
| M123 CCI Correction (Lambert, ChartSchool) | AMARAN | 226 | 158 | 21% | 28% | -1.88 | 0.92 | 10 | 208 | -2.08 | 2.92 | -1.9 | -8.8 |
| M148 Natural Number Method | AMARAN | 229 | 165 | 20% | 35% | -2.79 | 0.50 | 10 | 208 | -3.10 | 1.77 | -4.1 | -6.5 |
| M153 Range Leader | AMARAN | 233 | 178 | 38% | 43% | -1.73 | 0.18 | 6 | 191 | -1.95 | -1.97 | -1.3 | -3.0 |
| M89 Chande 65sma-3cc | AMARAN | 249 | 39 | 33% | 34% | -1.89 | 1.83 | 26 | 178 | -5.98 | 4.17 | -0.1 | -3.0 |
| M106 DMI Wilder | AMARAN | 207 | 131 | 26% | 32% | -1.61 | 1.01 | 12 | 176 | -2.77 | 3.18 | -1.5 | -3.8 |
| M99 Three Line Break | AMARAN | 253 | 135 | 25% | 40% | -2.58 | 1.17 | 16 | 172 | -4.32 | 2.78 | -3.4 | -3.7 |
| M57 Landry Trend Knockout (TKO) | AMARAN | 219 | 112 | 12% | 21% | -2.83 | 1.55 | 18 | 171 | -4.58 | 6.72 | -2.5 | -5.7 |
| M02 MACD + SMA200 | AMARAN | 236 | 130 | 28% | 44% | -3.17 | 0.66 | 14 | 169 | -3.80 | -1.62 | -3.7 | -3.2 |
| M128 Inventory Retracement Bar (IRB, Rob Hoffman) | AMARAN | 207 | 121 | 27% | 34% | -1.93 | 0.55 | 12 | 163 | -2.57 | 1.97 | -1.5 | -4.1 |
| M28 VWAP Separator + Kiss Pivot | AMARAN | 150 | 138 | 30% | 43% | -0.86 | 0.22 | 5 | 145 | -0.86 | -0.64 | -3.1 | -1.9 |
| M160 Measured Move Up | AMARAN | 155 | 110 | 27% | 32% | -1.62 | 0.44 | 8 | 128 | -2.44 | 3.85 | -1.1 | -3.6 |
| M11 NR7 Breakout + Volume | AMARAN | 168 | 71 | 41% | 36% | -1.40 | 2.86 | 20 | 123 | -2.26 | 2.18 | 0.8 | -4.3 |
| M119 180 Bullish (Cooper) | AMARAN | 184 | 74 | 19% | 27% | -2.97 | 1.17 | 18 | 116 | -5.05 | 2.11 | -1.6 | -4.3 |
| M90 Pring KST | AMARAN | 172 | 37 | 11% | 30% | -3.91 | 1.95 | 26 | 112 | -6.35 | 1.90 | -2.5 | -3.9 |
| M74 Lulus Baharu Trend Template Minervini | AMARAN | 154 | 62 | 21% | 24% | 0.02 | 2.72 | 20 | 109 | -3.74 | 4.48 | -0.6 | -2.4 |
| M122 Moving Momentum (ChartSchool) | AMARAN | 190 | 24 | 12% | 35% | -4.25 | 1.79 | 24 | 107 | -8.32 | 0.80 | -2.3 | -6.9 |
| M150 Trend Bar Failure (Brooks) | AMARAN | 125 | 82 | 28% | 37% | -1.28 | 0.54 | 13 | 100 | -1.89 | -0.40 | -1.7 | -2.6 |
| M76 Undercut & Rally pada Low Penting | AMARAN | 105 | 87 | 22% | 37% | -2.78 | 0.67 | 9 | 97 | -2.68 | 3.18 | -2.9 | -6.2 |
| M139 均线首次粘合向上发散 (MA berhimpun kali pertama, berkipas naik) | AMARAN | 161 | 48 | 38% | 51% | -3.47 | 1.31 | 19 | 85 | -4.82 | -2.40 | -1.9 | -2.7 |
| M127 Slingshot Bullish | AMARAN | 97 | 67 | 13% | 19% | -2.22 | 2.60 | 16 | 81 | -3.31 | 4.89 | -1.2 | -8.4 |
| M50 Elder Triple Screen | AMARAN | 101 | 57 | 7% | 23% | -4.39 | 1.80 | 18 | 76 | -4.75 | 4.61 | -2.9 | -9.7 |
| M77 Undercut & Rally pada Purata Bergerak (MAU&R) | AMARAN | 84 | 55 | 15% | 25% | -2.09 | 2.69 | 15 | 68 | -3.19 | 6.39 | -1.7 | -5.9 |
| M115 Bow Tie (Landry) | AMARAN | 38 | 21 | 24% | 27% | -2.07 | 1.06 | 18 | 32 | -5.00 | 7.84 | -0.4 | -2.1 |
| M49 Ichimoku (Tutup Atas Awan + Tenkan Silang Kijun) | DATA BELUM CUKUP | 329 | 0 |  | 23% |  | 3.99 | 34 | 238 | -5.13 | 4.13 |  |  |
| M36 Turtle 55/20 | DATA BELUM CUKUP | 307 | 5 | 20% | 32% | -0.87 | 2.65 | 30 | 193 | -7.13 | 3.72 |  |  |
| M105 Supertrend tulen | DATA BELUM CUKUP | 334 | 0 |  | 39% |  | 2.44 | 32 | 184 | -7.78 | 3.43 |  |  |
| M111 Sistem Volatiliti Wilder | DATA BELUM CUKUP | 300 | 4 | 25% | 39% | -1.49 | 2.39 | 30 | 173 | -7.31 | 1.84 |  |  |
| M136 Short/Intermediate-term Low (Larry Williams) | DATA BELUM CUKUP | 353 | 0 |  | 24% |  | 112.90 | 343 | 165 | -10.32 | 1.23 |  |  |
| M82 Arthur Hill Rotasi Sasaran 10% | DATA BELUM CUKUP | 453 | 0 |  | 61% |  | 1.84 | 38 | 162 | 0.78 | -4.17 |  |  |
| M31 Band Walk (BB 20/2) | DATA BELUM CUKUP | 284 | 0 |  | 43% |  | 3.30 | 32 | 158 | -8.34 | 2.93 |  |  |
| M125 2-Bar Breakout | DATA BELUM CUKUP | 369 | 0 |  | 30% |  | 166.86 | 443 | 155 | -10.42 | 1.79 |  |  |
| M54 IBD Power Trend | DATA BELUM CUKUP | 235 | 0 |  | 30% |  | 3.37 | 37 | 147 | -6.64 | 4.31 |  |  |
| M79 Radge: 20% Flipper | DATA BELUM CUKUP | 296 | 0 |  | 40% |  | 6.25 | 60 | 136 | -10.93 | 0.72 |  |  |
| M80 Radge Saluran Purata Bergerak (MAC) | DATA BELUM CUKUP | 315 | 0 |  | 36% |  | 8.91 | 66 | 135 | -10.45 | 3.75 |  |  |
| M81 Bensdorp Long Trend High Momentum | DATA BELUM CUKUP | 175 | 0 |  | 32% |  | 8.56 | 105 | 134 | -12.17 | 3.98 |  |  |
| M158 Doubly Adaptive Profit Targets | DATA BELUM CUKUP | 279 | 0 |  | 34% |  | 2.94 | 30 | 132 | -6.96 | 1.64 |  |  |
| M93 Bollinger Kaedah II: %b + MFI | DATA BELUM CUKUP | 281 | 0 |  | 36% |  | 8.20 | 62 | 127 | -9.02 | 3.73 |  |  |
| M10 EMA3 + CCI + MACD | DATA BELUM CUKUP | 198 | 0 |  | 33% |  | 4.70 | 54 | 117 | -7.91 | 5.17 |  |  |
| M151 Outside Bar Failure | DATA BELUM CUKUP | 169 | 7 | 57% | 27% | 10.80 | 1.93 | 26 | 106 | -4.44 | 2.99 |  |  |
| M33 Supertrend + SMA10 | DATA BELUM CUKUP | 197 | 0 |  | 40% |  | 1.65 | 33 | 105 | -8.61 | 1.84 |  |  |
| M131 Ross Hook (Joe Ross) | DATA BELUM CUKUP | 203 | 0 |  | 30% |  | 2.35 | 30 | 103 | -6.82 | 3.56 |  |  |
| M137 Livermore System | DATA BELUM CUKUP | 194 | 0 |  | 35% |  | 4.22 | 37 | 103 | -7.84 | 3.14 |  |  |
| M95 Nisbah Kebaharuan High 52 Minggu (Bhootra & Hur) | DATA BELUM CUKUP | 162 | 2 | 0% | 32% | -5.99 | 2.68 | 29 | 101 | -6.35 | 3.12 |  |  |
| M88 O'Neil Shakeout +3 | DATA BELUM CUKUP | 136 | 0 |  | 32% |  | 5.56 | 32 | 91 | -7.70 | 3.77 |  |  |
| M30 BB Free Bar + Himpitan 50/2.5 | DATA BELUM CUKUP | 151 | 0 |  | 37% |  | 3.80 | 34 | 89 | -9.18 | 6.12 |  |  |
| M34 Carter TTM Squeeze | DATA BELUM CUKUP | 162 | 0 |  | 34% |  | 2.38 | 30 | 88 | -6.55 | 4.52 |  |  |
| M26 Garis Trend Undur 3 Sentuhan + Pecahan | DATA BELUM CUKUP | 116 | 0 |  | 50% |  | 5.17 | 39 | 87 | -2.05 | -0.89 |  |  |
| M145 Yum-Yum Continuation | DATA BELUM CUKUP | 233 | 0 |  | 25% |  | 80.48 | 356 | 80 | -13.36 | 0.99 |  |  |
| M04 BB Squeeze Breakout | DATA BELUM CUKUP | 138 | 0 |  | 36% |  | 4.96 | 32 | 79 | -8.68 | 5.85 |  |  |
| M149 3-Step Pullback | DATA BELUM CUKUP | 194 | 0 |  | 19% |  | 59.37 | 273 | 74 | -8.06 | 1.83 |  |  |
| M06 Minervini VCP Breakout | DATA BELUM CUKUP | 111 | 0 |  | 33% |  | 2.49 | 29 | 69 | -7.72 | 3.56 |  |  |
| M39 Radge Pecahan Bollinger 100 hari | DATA BELUM CUKUP | 243 | 0 |  | 37% |  | 9.11 | 96 | 69 | -16.38 | 0.78 |  |  |
| M118 Expansion Pivot (Cooper) | DATA BELUM CUKUP | 118 | 0 |  | 33% |  | 1.56 | 27 | 63 | -7.24 | 2.57 |  |  |
| M154 HOLP (High of Low Period) | DATA BELUM CUKUP | 154 | 6 | 17% | 39% | -5.03 | 1.93 | 27 | 61 | -10.75 | 0.82 |  |  |
| M132 Ascending Scallop (Bulkowski) | DATA BELUM CUKUP | 102 | 0 |  | 42% |  | 0.98 | 29 | 58 | -8.70 | 3.78 |  |  |
| M146 3-Bar Momentum Pattern | DATA BELUM CUKUP | 87 | 7 | 43% | 27% | 1.17 | 2.66 | 26 | 56 | -5.18 | 7.47 |  |  |
| M147 Improved Three-Bar Pullback | DATA BELUM CUKUP | 130 | 0 |  | 31% |  | 91.01 | 442 | 54 | -14.90 | -1.35 |  |  |
| M29 EMA3 + RSI75 + Stokastik | DATA BELUM CUKUP | 70 | 0 |  | 18% |  | 3.22 | 35 | 53 | -3.77 | 2.80 |  |  |
| M100 Bulkowski Segi Empat & Segi Tiga Menaik | DATA BELUM CUKUP | 78 | 0 |  | 46% |  | 1.32 | 29 | 52 | -0.86 | -2.44 |  |  |
| M134 First Kiss After Daylight (Landry) | DATA BELUM CUKUP | 93 | 0 |  | 34% |  | 5.41 | 35 | 49 | -7.21 | 2.15 |  |  |
| M09 Volumatic VIDYA Pivot Retest | DATA BELUM CUKUP | 61 | 0 |  | 23% |  | 1.85 | 30 | 46 | -7.21 | -0.75 |  |  |
| M48 Cooper 1-2-3-4 | DATA BELUM CUKUP | 93 | 0 |  | 34% |  | 2.79 | 30 | 41 | -7.96 | 4.32 |  |  |
| M101 Bulkowski: Tiga lembah menaik | DATA BELUM CUKUP | 60 | 0 |  | 35% |  | 3.46 | 33 | 38 | -9.01 | 6.37 |  |  |
| M117 Landry Pullback (high 2 bulan) | DATA BELUM CUKUP | 138 | 0 |  | 21% |  | 45.52 | 287 | 37 | -10.44 | 2.41 |  |  |
| M140 猎豹出击 (Serangan Cheetah) | DATA BELUM CUKUP | 57 | 1 | 0% | 36% | -7.20 | 5.31 | 25 | 31 | -8.78 | 4.90 |  |  |
| M46 Jurang Naik Boleh Beli (Buyable Gap Up) | DATA BELUM CUKUP | 40 | 4 | 25% | 23% | -4.12 | 2.81 | 22 | 28 | -4.48 | 6.32 |  |  |
| M59 Anjakan Julat RSI | DATA BELUM CUKUP | 42 | 0 |  | 34% |  | 3.10 | 37 | 27 | -11.29 | 2.86 |  |  |
| M68 Kell Base n' Break | DATA BELUM CUKUP | 71 | 0 |  | 36% |  | 1.35 | 35 | 27 | -8.71 | 0.41 |  |  |
| M05 MACD Divergence + Pengesahan | DATA BELUM CUKUP | 53 | 0 |  | 35% |  | 10.85 | 108 | 25 | -10.78 | 0.22 |  |  |
| M78 Alvarez Pecahan Mingguan DTAYS | DATA BELUM CUKUP | 33 | 0 |  | 32% |  | 3.17 | 40 | 25 | -9.03 | 8.30 |  |  |
| M141 First Thrust (Landry) | DATA BELUM CUKUP | 40 | 0 |  | 39% |  | 4.05 | 37 | 23 | -12.50 | 0.96 |  |  |
| M143 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke MA5 selepas lilin naik panjang) | DATA BELUM CUKUP | 31 | 6 | 33% | 52% | -2.13 | 0.83 | 18 | 21 | -4.22 | 0.22 |  |  |
| M142 Pecahan volum dari dasar (底部放量) | DATA BELUM CUKUP | 61 | 0 |  | 41% |  | 6.85 | 44 | 19 | -11.57 | 2.32 |  |  |
| M107 Golden Cross SMA50/200 | DATA BELUM CUKUP | 59 | 0 |  | 32% |  | 15.43 | 110 | 18 | -11.69 | -0.76 |  |  |
| M129 Wick Play | DATA BELUM CUKUP | 37 | 0 |  | 38% |  | 2.60 | 38 | 18 | -11.36 | 4.32 |  |  |
| M152 Spike & Ledge | DATA BELUM CUKUP | 85 | 0 |  | 52% |  | 3.20 | 36 | 16 | -15.26 | -1.73 |  |  |
| M120 Reversal New Highs | DATA BELUM CUKUP | 20 | 0 |  | 27% |  | 1.15 | 28 | 14 | -6.61 | 8.10 |  |  |
| M126 Hidden Smash Day (beli, Larry Williams) | DATA BELUM CUKUP | 26 | 0 |  | 35% |  | 5.15 | 33 | 13 | -7.86 | -0.76 |  |  |
| M21 Marius 3 Persediaan (Pecahan+Jurang+Kesinambungan) | DATA BELUM CUKUP | 16 | 6 | 33% | 26% | -2.28 | 2.57 | 8 | 12 | -2.29 | 1.23 |  |  |
| M44 Tapak Rata IBD | DATA BELUM CUKUP | 16 | 0 |  | 30% |  | 0.39 | 28 | 12 | -5.77 | -0.24 |  |  |
| M144 Screw Bar | DATA BELUM CUKUP | 14 | 1 | 100% | 41% | 4.10 | 7.68 | 23 | 11 | -3.32 | -2.38 |  |  |
| M84 Jarak purata bergerak MAD 21/200 | DATA BELUM CUKUP | 25 | 0 |  | 37% |  | 3.71 | 26 | 11 | -9.39 | 4.90 |  |  |
| M87 IBD Tapak Menaik | DATA BELUM CUKUP | 15 | 0 |  | 32% |  | 3.49 | 30 | 11 | -8.20 | 8.67 |  |  |
| M52 Radge Weekend Trend Trader | DATA BELUM CUKUP | 9 | 0 |  | 37% |  | 5.19 | 37 | 9 | -13.59 |  |  |  |
| M135 3rd Watch | DATA BELUM CUKUP | 15 | 0 |  | 39% |  | 2.05 | 35 | 8 | -19.92 | 4.31 |  |  |
| M41 FW Penyatuan Mingguan | DATA BELUM CUKUP | 27 | 0 |  | 36% |  | 15.03 | 117 | 7 | -13.64 | 0.41 |  |  |
| N204X36  | DATA BELUM CUKUP | 24 | 3 | 33% |  | -2.56 |  |  | 7 | -4.78 | 2.23 |  |  |
| M96 Momo India: Ranking Sharpe 3/6/12 bulan | DATA BELUM CUKUP | 13 | 0 |  | 43% |  | 12.18 | 54 | 6 | -13.20 | 1.00 |  |  |
| M130 多方炮 (dua lilin hijau mengapit satu merah) | DATA BELUM CUKUP | 17 | 0 |  | 25% |  | 92.22 | 261 | 5 | -15.15 | 2.87 |  |  |
| M157 Consolidation Pivot Breakout (versi angka) | DATA BELUM CUKUP | 10 | 0 |  | 14% |  | 32.05 | 179 | 5 | -7.52 | 2.69 |  |  |
| M121 High 2 bull flag (Brooks) | DATA BELUM CUKUP | 13 | 0 |  | 47% |  | 2.47 | 49 | 4 | -16.77 | 1.98 |  |  |
| M38 Darvas Kotak | DATA BELUM CUKUP | 30 | 0 |  | 49% |  | 18.79 | 210 | 3 | -19.39 | -2.52 |  |  |
| M45 High 52 Minggu (George & Hwang) | DATA BELUM CUKUP | 12 | 0 |  | 32% |  | 12.81 | 61 | 3 | -9.28 | 1.88 |  |  |
| M07 Qullamaggie Breakout | DATA BELUM CUKUP | 2 | 2 | 0% | 20% | -3.04 | 1.05 | 8 | 2 | -3.04 |  |  |  |
| M64 O'Neil Tiga Minggu Ketat | DATA BELUM CUKUP | 5 | 0 |  | 34% |  | 1.68 | 31 | 2 | -3.27 | 3.47 |  |  |
| M37 Weinstein Peringkat 2 | DATA BELUM CUKUP | 8 | 0 |  | 41% |  | 5.49 | 42 | 1 | -5.87 | -3.35 |  |  |
| M51 O'Neil Cawan & Pemegang | DATA BELUM CUKUP | 3 | 0 |  | 39% |  | 3.12 | 35 | 1 | -7.27 | 8.63 |  |  |
| M56 Gray & Vogel Momentum Lancar (FIP) | DATA BELUM CUKUP | 4 | 0 |  | 43% |  | 19.93 | 72 | 1 | -20.00 | -0.22 |  |  |
| M104 High Tight Flag / Power Play | DATA BELUM CUKUP | 2 | 0 |  | 35% |  | 5.62 | 33 | 0 |  | 15.46 |  |  |
| M138 直升机空中加油 (Helikopter isi minyak di udara) | DATA BELUM CUKUP | 5 | 0 |  | 45% |  | 4.60 | 46 | 0 |  | -3.13 |  |  |
| M24 Rotasi Momentum ROC12 + SMA200 | DATA BELUM CUKUP | 1 | 0 |  | 54% |  | 28.88 | 65 | 0 |  | 16.91 |  |  |
| M94 Pecutan Momentum (Chen, Yu & Wang) | DATA BELUM CUKUP | 23 | 0 |  | 63% |  | 24.04 | 121 | 0 |  | -6.09 |  |  |
| M73 ADX(5) > 40 + Julat Terkecil 6 Hari | SELARI | 424 | 334 | 62% | 63% | -0.17 | 0.18 | 5 | 379 | -0.13 | -4.24 | -0.5 | -1.0 |
| M35 Pocket Pivot Morales & Kacher | SELARI | 319 | 233 | 27% | 28% | 0.10 | 0.29 | 9 | 277 | -0.81 | 2.77 | -0.4 | -0.4 |
| N74X16  | SELARI | 280 | 150 | 41% |  | -1.71 |  |  | 244 | -1.81 | 3.12 |  |  |
| N28X36  | SELARI | 299 | 162 | 28% |  | -2.17 |  |  | 234 | -1.87 | -0.12 |  |  |
| N28X16  | SELARI | 293 | 160 | 27% |  | -1.46 |  |  | 231 | -1.87 | 1.30 |  |  |
| M12 Parabolic SAR | SELARI | 356 | 80 | 29% | 29% | 0.00 | 2.04 | 23 | 225 | -5.48 | 3.52 | -0.1 | -1.3 |
| N08X16  | SELARI | 312 | 169 | 30% |  | -1.77 |  |  | 225 | -2.62 | 2.63 |  |  |
| M55 Guppy GMMA | SELARI | 299 | 19 | 16% | 26% | -2.19 | 2.71 | 28 | 207 | -5.81 | 4.66 | -1.0 | -1.8 |
| N08X36  | SELARI | 311 | 169 | 26% |  | -2.27 |  |  | 207 | -3.36 | 1.38 |  |  |
| M25 VWAP Wave (proksi harian) | SELARI | 237 | 174 | 27% | 30% | -0.02 | 0.42 | 10 | 201 | -0.69 | 0.25 | -0.8 | -0.7 |
| N76X16  | SELARI | 280 | 150 | 33% |  | -2.08 |  |  | 199 | -2.13 | 1.22 |  |  |
| N113X16  | SELARI | 264 | 135 | 33% |  | -2.08 |  |  | 186 | -1.78 | -0.05 |  |  |
| N41X16  | SELARI | 301 | 163 | 27% |  | -2.52 |  |  | 182 | -2.68 | 0.29 |  |  |
| N56X16  | SELARI | 296 | 162 | 31% |  | -2.11 |  |  | 180 | -3.28 | 1.41 |  |  |
| N113X36  | SELARI | 264 | 135 | 32% |  | -1.65 |  |  | 178 | -1.82 | 0.37 |  |  |
| N29X16  | SELARI | 296 | 160 | 31% |  | -3.46 |  |  | 177 | -4.01 | 0.64 |  |  |
| N41X36  | SELARI | 299 | 163 | 26% |  | -2.18 |  |  | 158 | -4.03 | 0.85 |  |  |
| N56X36  | SELARI | 294 | 163 | 31% |  | -2.78 |  |  | 154 | -4.79 | 1.03 |  |  |
| N45X16  | SELARI | 285 | 152 | 31% |  | -2.48 |  |  | 153 | -3.04 | 1.27 |  |  |
| N48X36  | SELARI | 230 | 119 | 44% |  | -1.34 |  |  | 153 | -1.40 | -1.35 |  |  |
| N42X16  | SELARI | 241 | 132 | 39% |  | -1.40 |  |  | 146 | -2.72 | 0.11 |  |  |
| N42X36  | SELARI | 238 | 131 | 40% |  | -1.66 |  |  | 144 | -2.71 | 0.27 |  |  |
| N27X16  | SELARI | 279 | 150 | 29% |  | -2.46 |  |  | 136 | -3.16 | -0.66 |  |  |
| N24X36  | SELARI | 290 | 160 | 29% |  | -2.73 |  |  | 132 | -4.68 | 0.40 |  |  |
| N36X16  | SELARI | 269 | 149 | 35% |  | -2.84 |  |  | 130 | -4.50 | 0.12 |  |  |
| N76X36  | SELARI | 280 | 150 | 23% |  | -2.31 |  |  | 130 | -5.45 | 0.95 |  |  |
| N75X17  | SELARI | 279 | 149 | 31% |  | -4.78 |  |  | 128 | 1.65 | -6.64 |  |  |
| N09X36  | SELARI | 257 | 138 | 22% |  | -2.72 |  |  | 127 | -5.37 | 0.28 |  |  |
| N28X14  | SELARI | 292 | 162 | 32% |  | -3.87 |  |  | 127 | 0.61 | -4.77 |  |  |
| N29X36  | SELARI | 295 | 159 | 24% |  | -3.31 |  |  | 126 | -7.11 | 1.12 |  |  |
| N54X36  | SELARI | 290 | 157 | 25% |  | -3.69 |  |  | 126 | -6.75 | 0.91 |  |  |
| N36X36  | SELARI | 269 | 148 | 33% |  | -2.86 |  |  | 125 | -4.98 | 0.85 |  |  |
| N56X17  | SELARI | 294 | 162 | 35% |  | -2.65 |  |  | 125 | -2.33 | -1.77 |  |  |
| N75X14  | SELARI | 279 | 149 | 47% |  | -3.37 |  |  | 125 | 5.53 | -8.10 |  |  |
| N47X16  | SELARI | 270 | 141 | 29% |  | -3.12 |  |  | 116 | -5.78 | 0.34 |  |  |
| N43X36  | SELARI | 258 | 141 | 24% |  | -2.83 |  |  | 115 | -6.30 | 0.26 |  |  |
| N36X14  | SELARI | 270 | 148 | 31% |  | -3.63 |  |  | 113 | -2.36 | -2.78 |  |  |
| N42X17  | SELARI | 236 | 133 | 39% |  | -2.10 |  |  | 112 | 0.61 | -3.93 |  |  |
| N42X14  | SELARI | 230 | 131 | 44% |  | -1.64 |  |  | 104 | 1.87 | -3.64 |  |  |
| N40X16  | SELARI | 205 | 117 | 40% |  | -1.89 |  |  | 101 | -3.45 | 0.30 |  |  |
| N24X17  | SELARI | 290 | 160 | 36% |  | -2.61 |  |  | 100 | -2.63 | -1.91 |  |  |
| M23 Breitstein Kapitulasi + Kesinambungan | SELARI | 116 | 99 | 26% | 22% | -0.18 | 0.55 | 10 | 97 | -1.67 | 6.19 | 1.0 | -1.2 |
| N07X16  | SELARI | 226 | 133 | 28% |  | -4.17 |  |  | 96 | -6.95 | -0.43 |  |  |
| N53X36  | SELARI | 276 | 158 | 31% |  | -2.82 |  |  | 94 | -6.05 | -0.42 |  |  |
| N68X16  | SELARI | 203 | 102 | 32% |  | -2.09 |  |  | 94 | -4.55 | 0.59 |  |  |
| N24X16  | SELARI | 290 | 160 | 26% |  | -2.52 |  |  | 93 | -7.43 | 0.10 |  |  |
| N45X36  | SELARI | 283 | 152 | 36% |  | -2.52 |  |  | 92 | -6.63 | 0.42 |  |  |
| N54X16  | SELARI | 298 | 158 | 27% |  | -3.29 |  |  | 90 | -8.63 | 0.01 |  |  |
| N25X36  | SELARI | 279 | 153 | 31% |  | -2.69 |  |  | 89 | -6.62 | -0.13 |  |  |
| N53X16  | SELARI | 262 | 158 | 28% |  | -2.47 |  |  | 88 | -7.53 | -0.03 |  |  |
| N22X14  | SELARI | 213 | 117 | 22% |  | -4.15 |  |  | 87 | -4.84 | -2.19 |  |  |
| N07X36  | SELARI | 224 | 132 | 25% |  | -4.14 |  |  | 83 | -8.00 | -0.58 |  |  |
| N27X36  | SELARI | 280 | 150 | 31% |  | -3.00 |  |  | 82 | -6.82 | 0.13 |  |  |
| N47X36  | SELARI | 270 | 141 | 27% |  | -3.25 |  |  | 82 | -8.24 | -0.32 |  |  |
| N25X16  | SELARI | 270 | 153 | 32% |  | -2.15 |  |  | 81 | -7.56 | -0.02 |  |  |
| N22X16  | SELARI | 211 | 117 | 28% |  | -4.81 |  |  | 78 | -8.78 | -0.53 |  |  |
| N33X14  | SELARI | 207 | 121 | 26% |  | -3.31 |  |  | 76 | -5.13 | -1.76 |  |  |
| N68X36  | SELARI | 202 | 103 | 29% |  | -2.83 |  |  | 71 | -5.50 | -0.47 |  |  |
| N22X36  | SELARI | 211 | 117 | 27% |  | -4.06 |  |  | 70 | -8.70 | -0.30 |  |  |
| N25X17  | SELARI | 266 | 153 | 35% |  | -2.41 |  |  | 70 | -3.80 | -2.01 |  |  |
| N38X36  | SELARI | 134 | 77 | 19% |  | -4.30 |  |  | 68 | -7.35 | 0.25 |  |  |
| M47 Holy Grail Raschke | SELARI | 74 | 60 | 40% | 51% | -1.57 | 0.25 | 5 | 67 | -1.47 | -0.61 | -1.7 | -2.0 |
| N33X16  | SELARI | 207 | 122 | 31% |  | -4.30 |  |  | 67 | -10.25 | -0.66 |  |  |
| M01 Bollinger Band + RSI | SELARI | 135 | 34 | 71% | 67% | -0.11 | 2.22 | 22 | 65 | 8.26 | -8.95 | 0.5 | -0.8 |
| M27 Price Action 4 Tiang | SELARI | 65 | 65 | 31% | 35% | -0.22 | 0.36 | 7 | 65 | -0.22 |  | -0.8 | -0.6 |
| M133 Bull Hook (Crabel) | SELARI | 71 | 54 | 39% | 41% | -0.28 | 0.68 | 10 | 62 | -0.76 | -1.42 | -0.3 | -1.0 |
| N53X17  | SELARI | 256 | 158 | 35% |  | -2.59 |  |  | 62 | -4.02 | -2.21 |  |  |
| M32 Momentum Burst | SELARI | 90 | 25 | 20% | 25% | 0.80 | 3.57 | 22 | 61 | -5.96 | 5.58 | -0.5 | -0.9 |
| N40X36  | SELARI | 179 | 107 | 32% |  | -2.77 |  |  | 57 | -8.50 | 0.38 |  |  |
| N33X36  | SELARI | 203 | 121 | 32% |  | -3.59 |  |  | 55 | -9.96 | -0.76 |  |  |
| N28X17  | SELARI | 292 | 162 | 29% |  | -4.88 |  |  | 53 | -1.25 | -3.23 |  |  |
| N37X17  | SELARI | 104 | 62 | 44% |  | -1.11 |  |  | 50 | -0.95 | -1.20 |  |  |
| N57X16  | SELARI | 110 | 85 | 18% |  | -5.88 |  |  | 50 | -9.52 | -1.52 |  |  |
| N37X16  | SELARI | 102 | 62 | 37% |  | -2.24 |  |  | 48 | -5.56 | 0.58 |  |  |
| N37X36  | SELARI | 103 | 62 | 37% |  | -1.94 |  |  | 44 | -5.78 | 1.08 |  |  |
| N37X14  | SELARI | 100 | 62 | 29% |  | -3.29 |  |  | 42 | -1.59 | -2.92 |  |  |
| M91 Stochastic Pop (Bernstein/Steckler) | SELARI | 49 | 28 | 36% | 42% | -0.00 | 1.63 | 18 | 40 | -3.99 | -3.34 | -0.7 | -0.7 |
| N50X14  | SELARI | 78 | 33 | 39% |  | -1.91 |  |  | 35 | 1.33 | -2.41 |  |  |
| N57X36  | SELARI | 109 | 85 | 22% |  | -5.27 |  |  | 34 | -11.17 | -1.87 |  |  |
| M67 Rayner Teo: Ujian Ketiga pada Purata 50 | SELARI | 44 | 10 | 20% | 30% | 0.39 | 1.90 | 24 | 31 | -6.14 | 6.60 | -0.7 | -0.3 |
| N124X36  | SELARI | 71 | 45 | 38% |  | -0.84 |  |  | 31 | -7.14 | 2.46 |  |  |
| N31X36  | SELARI | 169 | 111 | 28% |  | -4.59 |  |  | 30 | -14.63 | -1.55 |  |  |
| N64X17  | SELARI | 74 | 48 | 50% |  | -0.53 |  |  | 30 | 0.39 | -1.71 |  |  |
| N80X36  | SELARI | 117 | 86 | 29% |  | -3.41 |  |  | 30 | -13.27 | -0.01 |  |  |
| N35X36  | SELARI | 132 | 94 | 33% |  | -3.13 |  |  | 29 | -13.31 | -0.18 |  |  |
| N39X36  | SELARI | 74 | 47 | 19% |  | -6.11 |  |  | 25 | -12.06 | -0.94 |  |  |
| N50X17  | SELARI | 78 | 33 | 33% |  | -4.03 |  |  | 25 | -0.79 | -2.58 |  |  |
| N64X16  | SELARI | 74 | 48 | 40% |  | -2.00 |  |  | 24 | -6.45 | -0.35 |  |  |
| N202X36  | SELARI | 121 | 59 | 51% |  | 1.02 |  |  | 21 | -4.40 | 0.87 |  |  |
| N64X14  | SELARI | 73 | 48 | 38% |  | -2.04 |  |  | 21 | -1.32 | -2.58 |  |  |
| N64X36  | SELARI | 74 | 48 | 44% |  | -1.44 |  |  | 21 | -6.16 | 0.29 |  |  |
| N201X36  | SELARI | 69 | 35 | 31% |  | -4.71 |  |  | 19 | -9.82 | -2.01 |  |  |
| N51X36  | SELARI | 51 | 25 | 20% |  | -2.99 |  |  | 19 | -7.67 | 1.19 |  |  |
| N119X13  | SELARI | 278 | 150 | 30% |  | -5.93 |  |  | 18 | 12.18 | -4.77 |  |  |
| N51X16  | SELARI | 48 | 24 | 21% |  | -2.95 |  |  | 14 | -8.97 | 0.69 |  |  |
| N06X36  | SELARI | 57 | 32 | 22% |  | -4.18 |  |  | 11 | -7.00 | -2.42 |  |  |
| N16X13  | SELARI | 263 | 149 | 31% |  | -4.83 |  |  | 11 | 21.95 | -4.16 |  |  |
| N66X36  | SELARI | 73 | 54 | 35% |  | -3.88 |  |  | 11 | -19.86 | -0.47 |  |  |
| N65X14  | SELARI | 37 | 28 | 25% |  | -4.63 |  |  | 10 | -6.11 | -2.61 |  |  |
| N203X36  | SELARI | 32 | 19 | 37% |  | -5.91 |  |  | 7 | -17.58 | -1.45 |  |  |
| N73X13  | SELARI | 237 | 140 | 30% |  | -4.33 |  |  | 6 | 26.00 | -3.81 |  |  |
| N19X13  | SELARI | 138 | 105 | 32% |  | -2.15 |  |  | 5 | 45.60 | -3.82 |  |  |
| N65X36  | SELARI | 37 | 28 | 32% |  | -3.61 |  |  | 5 | -22.78 | 0.34 |  |  |
| N55X13  | SELARI | 212 | 116 | 28% |  | -4.28 |  |  | 4 | 25.45 | -3.52 |  |  |
| N75X13  | SELARI | 279 | 149 | 27% |  | -6.32 |  |  | 4 | 35.12 | -4.57 |  |  |
| N119X15  | SELARI | 277 | 150 | 28% |  | -6.22 |  |  | 0 |  | -4.13 |  |  |
| N124X15  | SELARI | 68 | 44 | 41% |  | 0.43 |  |  | 0 |  | -0.10 |  |  |
| N16X15  | SELARI | 263 | 149 | 31% |  | -5.10 |  |  | 0 |  | -3.27 |  |  |
| N42X15  | SELARI | 217 | 130 | 36% |  | -1.97 |  |  | 0 |  | -2.19 |  |  |
| N75X15  | SELARI | 279 | 149 | 27% |  | -6.42 |  |  | 0 |  | -4.05 |  |  |

Nota: lajur "Tutup (awal)" dan "Purata tutup" ialah maklumat sahaja (berat sebelah ke arah kena henti), tidak dipakai dalam ujian.
