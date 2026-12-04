# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-04 10:30 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **45,005 saham-hari** dengan ufuk 10 sesi lengkap, 25 hari beli, 226 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 24.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **103** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 53 | 15 | 6 | +0.88 | **+3.27** | +1.96 | 0.1074 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 78 | 20 | 6 | +1.23 | **+2.69** | +2.65 | 0.0455 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 55 | 17 | 5 | -1.32 | **+2.50** | +1.37 | 0.2428 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 67 | 5 | 5 | -2.14 | **+1.99** | +1.81 | 0.1446 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 161 | 21 | 6 | -0.57 | **+1.95** | +2.52 | 0.0534 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 270 | 23 | 6 | +0.72 | **+1.88** | +2.39 | 0.0624 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 308 | 24 | 6 | +0.00 | **+1.58** | +2.12 | 0.0873 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 320 | 25 | 6 | +0.14 | **+1.52** | +1.27 | 0.2595 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 384 | 23 | 6 | +0.19 | **+1.43** | +2.31 | 0.0685 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 85 | 20 | 5 | -1.62 | **+1.41** | +1.02 | 0.3643 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 199 | 23 | 6 | -0.73 | **+1.34** | +2.15 | 0.0847 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 468 | 25 | 6 | -0.51 | **+1.29** | +1.58 | 0.1758 | tidak | BELUM CUKUP |
| `M77` Undercut & Rally pada Purata B | 55 | 18 | 6 | -1.69 | **+1.18** | +0.79 | 0.4658 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 112 | 22 | 6 | -0.23 | **+1.11** | +1.40 | 0.2205 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 112 | 20 | 6 | -0.97 | **+0.98** | +0.88 | 0.4192 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 61 | 17 | 6 | +0.23 | **+0.87** | +0.58 | 0.5874 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 403 | 24 | 6 | -0.46 | **+0.83** | +0.72 | 0.5040 | tidak | BELUM CUKUP |
| `M119` 180 Bullish (Cooper) | 165 | 22 | 6 | -1.10 | **+0.82** | +1.22 | 0.2774 | tidak | BELUM CUKUP |
| `M137` Livermore System | 183 | 24 | 6 | -1.13 | **+0.77** | +1.01 | 0.3574 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 67 | 17 | 6 | -0.85 | **+0.74** | +0.42 | 0.6920 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 263 | 23 | 6 | -1.30 | **+0.72** | +1.05 | 0.3417 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 330 | 24 | 6 | -0.58 | **+0.70** | +1.23 | 0.2736 | tidak | BELUM CUKUP |
| `M82` Arthur Hill Rotasi Sasaran 10% | 601 | 25 | 6 | -0.02 | **+0.67** | +1.62 | 0.1670 | tidak | BELUM CUKUP |
| `M153` Range Leader | 1433 | 25 | 6 | -1.75 | **+0.66** | +1.15 | 0.3034 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 519 | 25 | 6 | -0.76 | **+0.65** | +1.23 | 0.2731 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **137** (dikira semula setiap larian). Ada 25. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
