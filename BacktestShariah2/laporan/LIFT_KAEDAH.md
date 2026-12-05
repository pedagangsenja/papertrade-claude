# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-05 18:59 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **45,793 saham-hari** dengan ufuk 10 sesi lengkap, 26 hari beli, 227 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 25.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **103** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 53 | 15 | 6 | +0.81 | **+3.20** | +1.86 | 0.1226 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 78 | 20 | 6 | +1.23 | **+2.69** | +2.65 | 0.0453 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 56 | 18 | 5 | -1.32 | **+2.32** | +1.29 | 0.2664 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 67 | 5 | 5 | -2.14 | **+1.99** | +1.81 | 0.1442 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 161 | 21 | 6 | -0.57 | **+1.95** | +2.52 | 0.0533 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 271 | 24 | 6 | +0.75 | **+1.87** | +2.39 | 0.0623 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 310 | 25 | 6 | +0.02 | **+1.55** | +2.05 | 0.0952 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 322 | 26 | 6 | +0.18 | **+1.52** | +1.28 | 0.2572 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 391 | 24 | 6 | +0.32 | **+1.45** | +2.43 | 0.0596 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 85 | 20 | 5 | -1.62 | **+1.41** | +1.03 | 0.3630 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 472 | 26 | 6 | -0.40 | **+1.35** | +1.70 | 0.1490 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 200 | 24 | 6 | -0.74 | **+1.31** | +2.09 | 0.0912 | tidak | BELUM CUKUP |
| `M77` Undercut & Rally pada Purata B | 55 | 18 | 6 | -1.69 | **+1.24** | +0.84 | 0.4417 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 112 | 22 | 6 | -0.23 | **+1.11** | +1.40 | 0.2215 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 112 | 20 | 6 | -0.97 | **+0.98** | +0.88 | 0.4208 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 61 | 17 | 6 | +0.23 | **+0.87** | +0.58 | 0.5846 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 404 | 25 | 6 | -0.47 | **+0.82** | +0.71 | 0.5114 | tidak | BELUM CUKUP |
| `M137` Livermore System | 183 | 24 | 6 | -1.13 | **+0.77** | +1.02 | 0.3549 | tidak | BELUM CUKUP |
| `M119` 180 Bullish (Cooper) | 166 | 23 | 6 | -1.10 | **+0.76** | +1.12 | 0.3132 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 67 | 17 | 6 | -0.85 | **+0.74** | +0.42 | 0.6935 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 521 | 26 | 6 | -0.72 | **+0.67** | +1.25 | 0.2682 | tidak | BELUM CUKUP |
| `M82` Arthur Hill Rotasi Sasaran 10% | 603 | 26 | 6 | -0.01 | **+0.67** | +1.60 | 0.1697 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 266 | 24 | 6 | -1.30 | **+0.65** | +0.96 | 0.3795 | tidak | BELUM CUKUP |
| `M153` Range Leader | 1433 | 26 | 6 | -1.76 | **+0.65** | +1.10 | 0.3197 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 333 | 25 | 6 | -0.59 | **+0.65** | +1.14 | 0.3074 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **137** (dikira semula setiap larian). Ada 26. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
