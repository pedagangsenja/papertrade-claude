# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-03 17:46 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **43,265 saham-hari** dengan ufuk 10 sesi lengkap, 24 hari beli, 226 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 23.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **103** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 53 | 15 | 6 | +0.88 | **+3.27** | +1.96 | 0.1074 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 77 | 19 | 6 | +1.20 | **+2.68** | +2.61 | 0.0479 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 55 | 17 | 5 | -1.32 | **+2.50** | +1.37 | 0.2428 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 155 | 20 | 6 | -0.63 | **+2.04** | +2.56 | 0.0505 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 67 | 5 | 5 | -2.14 | **+1.99** | +1.81 | 0.1446 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 270 | 23 | 6 | +0.72 | **+1.88** | +2.39 | 0.0624 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 308 | 24 | 6 | +0.00 | **+1.58** | +2.12 | 0.0873 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 313 | 24 | 6 | +0.08 | **+1.54** | +1.26 | 0.2619 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 384 | 23 | 6 | +0.19 | **+1.43** | +2.31 | 0.0685 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 421 | 24 | 6 | -0.70 | **+1.42** | +1.65 | 0.1602 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 85 | 20 | 5 | -1.62 | **+1.41** | +1.02 | 0.3643 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 195 | 22 | 6 | -0.81 | **+1.32** | +2.07 | 0.0929 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 108 | 21 | 6 | -0.17 | **+1.32** | +1.82 | 0.1284 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 108 | 19 | 6 | -1.01 | **+1.03** | +0.89 | 0.4152 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 59 | 16 | 6 | -1.05 | **+1.01** | +0.50 | 0.6370 | tidak | BELUM CUKUP |
| `M137` Livermore System | 177 | 23 | 6 | -1.10 | **+0.93** | +1.22 | 0.2752 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 60 | 16 | 6 | +0.24 | **+0.90** | +0.59 | 0.5814 | tidak | BELUM CUKUP |
| `M119` 180 Bullish (Cooper) | 163 | 21 | 6 | -1.09 | **+0.87** | +1.29 | 0.2545 | tidak | BELUM CUKUP |
| `M77` Undercut & Rally pada Purata B | 54 | 17 | 5 | -2.13 | **+0.86** | +0.58 | 0.5945 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 401 | 23 | 6 | -0.49 | **+0.81** | +0.69 | 0.5181 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 223 | 22 | 6 | -1.82 | **+0.80** | +1.01 | 0.3591 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 319 | 23 | 6 | -0.64 | **+0.73** | +1.25 | 0.2656 | tidak | BELUM CUKUP |
| `M145` Yum-Yum Continuation | 308 | 22 | 6 | -1.13 | **+0.66** | +1.03 | 0.3515 | tidak | BELUM CUKUP |
| `M153` Range Leader | 1364 | 24 | 6 | -1.97 | **+0.65** | +1.07 | 0.3321 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 496 | 24 | 6 | -0.88 | **+0.65** | +1.19 | 0.2880 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **125** (dikira semula setiap larian). Ada 24. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
