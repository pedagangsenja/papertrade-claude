# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-02 11:30 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **42,364 saham-hari** dengan ufuk 10 sesi lengkap, 23 hari beli, 226 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 22.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **102** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 53 | 15 | 6 | +0.88 | **+3.26** | +1.94 | 0.1098 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 77 | 19 | 6 | +1.20 | **+2.68** | +2.61 | 0.0478 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 155 | 20 | 6 | -0.63 | **+2.04** | +2.56 | 0.0506 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 67 | 5 | 5 | -2.14 | **+1.98** | +1.80 | 0.1466 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 271 | 23 | 6 | +0.72 | **+1.87** | +2.40 | 0.0617 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 303 | 23 | 6 | +0.01 | **+1.66** | +2.22 | 0.0775 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 312 | 23 | 6 | +0.06 | **+1.58** | +1.30 | 0.2501 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 411 | 23 | 6 | -0.77 | **+1.46** | +1.69 | 0.1518 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 384 | 23 | 6 | +0.19 | **+1.43** | +2.30 | 0.0697 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 85 | 20 | 5 | -1.62 | **+1.40** | +1.02 | 0.3659 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 108 | 21 | 6 | -0.17 | **+1.32** | +1.82 | 0.1289 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 192 | 21 | 6 | -0.89 | **+1.29** | +2.01 | 0.1013 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 108 | 19 | 6 | -1.01 | **+1.04** | +0.89 | 0.4119 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 59 | 16 | 6 | -1.05 | **+1.01** | +0.50 | 0.6352 | tidak | BELUM CUKUP |
| `M137` Livermore System | 177 | 23 | 6 | -1.10 | **+0.93** | +1.22 | 0.2759 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 59 | 15 | 5 | +0.24 | **+0.93** | +0.59 | 0.5895 | tidak | BELUM CUKUP |
| `M77` Undercut & Rally pada Purata B | 54 | 17 | 5 | -2.13 | **+0.86** | +0.58 | 0.5950 | tidak | BELUM CUKUP |
| `M119` 180 Bullish (Cooper) | 162 | 20 | 6 | -1.11 | **+0.85** | +1.26 | 0.2649 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 218 | 21 | 6 | -1.88 | **+0.84** | +1.03 | 0.3488 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 400 | 22 | 6 | -0.49 | **+0.83** | +0.71 | 0.5093 | tidak | BELUM CUKUP |
| `M107` Golden Cross SMA50/200 | 43 | 20 | 6 | -1.81 | **+0.81** | +0.75 | 0.4864 | tidak | BELUM CUKUP |
| `M01` Bollinger Band + RSI | 112 | 20 | 5 | -2.48 | **+0.80** | +0.39 | 0.7196 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 315 | 22 | 6 | -0.64 | **+0.76** | +1.28 | 0.2572 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 491 | 23 | 6 | -0.92 | **+0.68** | +1.22 | 0.2770 | tidak | BELUM CUKUP |
| `M145` Yum-Yum Continuation | 308 | 22 | 6 | -1.13 | **+0.66** | +1.03 | 0.3495 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **123** (dikira semula setiap larian). Ada 23. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
