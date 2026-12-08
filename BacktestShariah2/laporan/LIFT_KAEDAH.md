# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-08 18:34 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **46,548 saham-hari** dengan ufuk 10 sesi lengkap, 27 hari beli, 227 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 26.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **103** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 53 | 15 | 6 | +0.81 | **+3.20** | +1.86 | 0.1227 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 78 | 20 | 6 | +1.23 | **+2.69** | +2.65 | 0.0454 | tidak | BELUM CUKUP |
| `M142` Pecahan volum dari dasar (底部放量 | 56 | 18 | 5 | -1.32 | **+2.31** | +1.29 | 0.2669 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 68 | 6 | 6 | -1.99 | **+2.06** | +1.89 | 0.1167 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 161 | 21 | 6 | -0.57 | **+1.95** | +2.52 | 0.0535 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 272 | 25 | 7 | +0.73 | **+1.84** | +2.39 | 0.0537 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 312 | 26 | 7 | +0.02 | **+1.54** | +2.08 | 0.0830 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 322 | 26 | 6 | +0.18 | **+1.52** | +1.28 | 0.2580 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 391 | 24 | 6 | +0.32 | **+1.45** | +2.43 | 0.0597 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 85 | 20 | 5 | -1.62 | **+1.41** | +1.02 | 0.3640 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 201 | 25 | 7 | -0.69 | **+1.34** | +2.15 | 0.0751 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 476 | 27 | 7 | -0.40 | **+1.33** | +1.71 | 0.1380 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 112 | 22 | 6 | -0.23 | **+1.11** | +1.40 | 0.2214 | tidak | BELUM CUKUP |
| `M77` Undercut & Rally pada Purata B | 56 | 19 | 7 | -1.75 | **+1.08** | +0.76 | 0.4766 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 112 | 20 | 6 | -0.97 | **+0.98** | +0.88 | 0.4210 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 61 | 17 | 6 | +0.23 | **+0.88** | +0.58 | 0.5843 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 404 | 25 | 6 | -0.47 | **+0.82** | +0.71 | 0.5118 | tidak | BELUM CUKUP |
| `M137` Livermore System | 184 | 25 | 7 | -1.10 | **+0.77** | +1.03 | 0.3444 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 67 | 17 | 6 | -0.85 | **+0.74** | +0.42 | 0.6937 | tidak | BELUM CUKUP |
| `M119` 180 Bullish (Cooper) | 167 | 24 | 7 | -1.10 | **+0.74** | +1.11 | 0.3086 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 269 | 25 | 7 | -1.21 | **+0.70** | +1.04 | 0.3385 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 522 | 27 | 7 | -0.71 | **+0.67** | +1.24 | 0.2600 | tidak | BELUM CUKUP |
| `M82` Arthur Hill Rotasi Sasaran 10% | 606 | 27 | 7 | +0.00 | **+0.66** | +1.62 | 0.1566 | tidak | BELUM CUKUP |
| `M153` Range Leader | 1441 | 27 | 7 | -1.72 | **+0.65** | +1.13 | 0.3015 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 337 | 26 | 7 | -0.54 | **+0.65** | +1.15 | 0.2924 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **141** (dikira semula setiap larian). Ada 27. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
