# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-11 23:36 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **52,433 saham-hari** dengan ufuk 10 sesi lengkap, 30 hari beli, 227 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 29.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **105** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 55 | 17 | 7 | +0.62 | **+2.95** | +1.75 | 0.1314 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 82 | 22 | 7 | +1.23 | **+2.70** | +2.77 | 0.0324 | tidak | BELUM CUKUP |
| `M143` 장대양봉 이후 눌림목 / 5일선 매매 (Undur ke | 30 | 16 | 6 | -1.30 | **+2.54** | +1.69 | 0.1522 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 56 | 18 | 5 | -1.32 | **+2.32** | +1.29 | 0.2660 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 68 | 6 | 6 | -1.99 | **+2.06** | +1.90 | 0.1163 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 167 | 23 | 7 | -0.52 | **+1.82** | +2.42 | 0.0518 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 276 | 27 | 7 | +0.70 | **+1.76** | +2.32 | 0.0597 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 316 | 28 | 7 | +0.07 | **+1.54** | +2.12 | 0.0784 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 338 | 29 | 7 | +0.32 | **+1.52** | +1.35 | 0.2250 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 544 | 30 | 7 | -0.21 | **+1.45** | +2.13 | 0.0772 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 398 | 27 | 7 | +0.29 | **+1.41** | +2.40 | 0.0535 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 209 | 26 | 7 | -0.83 | **+1.24** | +2.06 | 0.0855 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 97 | 22 | 6 | -1.96 | **+1.01** | +0.82 | 0.4470 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 112 | 20 | 6 | -0.99 | **+0.96** | +0.86 | 0.4291 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 120 | 24 | 7 | -0.21 | **+0.86** | +1.07 | 0.3247 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 405 | 26 | 7 | -0.46 | **+0.81** | +0.72 | 0.4992 | tidak | BELUM CUKUP |
| `M137` Livermore System | 191 | 28 | 7 | -1.05 | **+0.78** | +1.08 | 0.3232 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 307 | 28 | 7 | -0.70 | **+0.67** | +1.11 | 0.3086 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 590 | 30 | 7 | -0.49 | **+0.65** | +1.28 | 0.2464 | tidak | BELUM CUKUP |
| `M82` Arthur Hill Rotasi Sasaran 10% | 612 | 30 | 7 | -0.04 | **+0.63** | +1.51 | 0.1814 | tidak | BELUM CUKUP |
| `M145` Yum-Yum Continuation | 312 | 25 | 7 | -1.13 | **+0.62** | +0.98 | 0.3646 | tidak | BELUM CUKUP |
| `M107` Golden Cross SMA50/200 | 47 | 22 | 6 | -1.58 | **+0.62** | +0.63 | 0.5564 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 75 | 19 | 7 | -0.79 | **+0.56** | +0.35 | 0.7359 | tidak | BELUM CUKUP |
| `M131` Ross Hook (Joe Ross) | 279 | 27 | 7 | -0.89 | **+0.56** | +1.07 | 0.3243 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 376 | 29 | 7 | -0.45 | **+0.55** | +1.07 | 0.3240 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **136** (dikira semula setiap larian). Ada 30. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
