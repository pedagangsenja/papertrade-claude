# Lift MASUK setiap kaedah (gate G3)

Dijana 2026-12-01 07:09 UTC oleh `standard/lift_kaedah.py` (Actions `analisis.yml`). Pradaftar: `standard/SPEC_KAD_SKOR.md` pindaan 7 Nov 2026. Rekod analisis sahaja: tiada order, tiada wang sebenar.

## Apa yang diukur

Adakah kaedah ini memilih saham yang lebih baik daripada saham lain yang dibeli Lejar **pada hari yang sama dan tahap turun-naik (tercile ATR) yang sama**? Pulangan diukur pada ufuk TETAP 10 sesi (buka hari beli → tutup sesi ke-10, kos 0.2%), jadi peraturan keluar TIDAK mempengaruhi nombor ini. Nilai keluar diukur oleh G2 (buku harian) dan G6 (portfolio).

Versi lama (padanan baldi hari pegang, SE ikut hari beli) dibuang kerana ia meluluskan belian RAWAK: henti + sasaran rawak mendapat lift +2.17 mata, dan SE lama meluluskan plasebo sehingga 51% masa. Reka bentuk ini lulus plasebo pada kadar 1.9–3.4% (`laporan/PLASEBO_GATE.md`).

## Data

Hari beli LANGSUNG sahaja (Mxx sejak isyarat 2026-10-15, Nxx/GB sejak 2026-11-03). **41,482 saham-hari** dengan ufuk 10 sesi lengkap, 22 hari beli, 226 kaedah. Rejim (QQQ > SMA50 dan SMA10 > SMA20) pada hari beli ini: ON 1 · OFF 21.

## Keputusan

Diuji (≥ 30 saham-hari, ≥ 5 minggu): **102** kaedah. Lift positif lulus BH-FDR: **0**. Lift negatif lulus BH-FDR: **0**.

| Kaedah | Saham-hari | Hari beli | Minggu | Pulangan 10 sesi % | **Lift mata** | t | p | BH | Status |
|---|---|---|---|---|---|---|---|---|---|
| `M133` Bull Hook (Crabel) | 53 | 15 | 6 | +0.88 | **+3.26** | +1.94 | 0.1102 | tidak | BELUM CUKUP |
| `M146` 3-Bar Momentum Pattern | 77 | 19 | 6 | +1.20 | **+2.69** | +2.62 | 0.0473 | tidak | BELUM CUKUP |
| `M117` Landry Pullback (high 2 bulan) | 153 | 19 | 6 | -0.66 | **+2.03** | +2.52 | 0.0534 | tidak | BELUM CUKUP |
| `M41` FW Penyatuan Mingguan | 67 | 5 | 5 | -2.14 | **+1.98** | +1.80 | 0.1470 | tidak | BELUM CUKUP |
| `M93` Bollinger Kaedah II: %b + MFI | 270 | 22 | 6 | +0.71 | **+1.86** | +2.38 | 0.0629 | tidak | BELUM CUKUP |
| `M80` Radge Saluran Purata Bergerak  | 298 | 22 | 6 | -0.02 | **+1.65** | +2.16 | 0.0832 | tidak | BELUM CUKUP |
| `M150` Trend Bar Failure (Brooks) | 105 | 20 | 6 | -0.00 | **+1.56** | +2.22 | 0.0774 | tidak | BELUM CUKUP |
| `M15` Break & Retest + Henti ATR | 307 | 22 | 6 | -0.04 | **+1.51** | +1.22 | 0.2766 | tidak | BELUM CUKUP |
| `M158` Doubly Adaptive Profit Targets | 379 | 22 | 6 | +0.15 | **+1.40** | +2.20 | 0.0792 | tidak | BELUM CUKUP |
| `M118` Expansion Pivot (Cooper) | 85 | 20 | 5 | -1.62 | **+1.40** | +1.02 | 0.3673 | tidak | BELUM CUKUP |
| `M18` EMA9/21 Pullback | 404 | 22 | 6 | -0.88 | **+1.40** | +1.55 | 0.1824 | tidak | BELUM CUKUP |
| `M25` VWAP Wave (proksi harian) | 187 | 20 | 6 | -1.00 | **+1.27** | +1.93 | 0.1114 | tidak | BELUM CUKUP |
| `M127` Slingshot Bullish | 107 | 18 | 5 | -1.01 | **+1.06** | +0.88 | 0.4272 | tidak | BELUM CUKUP |
| `M119` 180 Bullish (Cooper) | 153 | 19 | 5 | -1.11 | **+0.99** | +1.42 | 0.2282 | tidak | BELUM CUKUP |
| `M137` Livermore System | 176 | 22 | 6 | -1.09 | **+0.94** | +1.24 | 0.2715 | tidak | BELUM CUKUP |
| `M100` Bulkowski Segi Empat & Segi Ti | 59 | 15 | 5 | +0.24 | **+0.93** | +0.59 | 0.5896 | tidak | BELUM CUKUP |
| `M77` Undercut & Rally pada Purata B | 54 | 17 | 5 | -2.13 | **+0.91** | +0.62 | 0.5689 | tidak | BELUM CUKUP |
| `M08` SMA20 + SMA200 | 214 | 20 | 6 | -1.88 | **+0.90** | +1.10 | 0.3222 | tidak | BELUM CUKUP |
| `M01` Bollinger Band + RSI | 112 | 20 | 5 | -2.48 | **+0.81** | +0.39 | 0.7187 | tidak | BELUM CUKUP |
| `M31` Band Walk (BB 20/2) | 399 | 21 | 5 | -0.53 | **+0.79** | +0.66 | 0.5450 | tidak | BELUM CUKUP |
| `M107` Golden Cross SMA50/200 | 41 | 19 | 6 | -1.95 | **+0.77** | +0.69 | 0.5209 | tidak | BELUM CUKUP |
| `M32` Momentum Burst | 58 | 15 | 6 | -1.32 | **+0.75** | +0.37 | 0.7267 | tidak | BELUM CUKUP |
| `M35` Pocket Pivot Morales & Kacher | 311 | 21 | 5 | -0.69 | **+0.73** | +1.24 | 0.2842 | tidak | BELUM CUKUP |
| `M161` EMA 10/21 + Supertrend (10,3) | 484 | 22 | 6 | -0.93 | **+0.68** | +1.22 | 0.2786 | tidak | BELUM CUKUP |
| `M82` Arthur Hill Rotasi Sasaran 10% | 585 | 22 | 6 | -0.11 | **+0.67** | +1.59 | 0.1721 | tidak | BELUM CUKUP |

## Bila jadual ini boleh dipercayai

Hari beli diperlukan untuk melihat lift 2 mata merentas kaedah diuji: **120** (dikira semula setiap larian). Ada 22. Kad skor juga mewajibkan ≥ 10 hari beli dalam setiap rejim (G1), supaya keputusan tidak datang daripada satu fasa pasaran.

## Had

- Lift ialah kemahiran MASUK relatif kepada saham lain yang Lejar beli, bukan pulangan akaun.
- Kolam ialah alam Lejar (saham patuh Syariah ≥ USD10), bukan seluruh pasaran.
- Sasaran +10%/bulan tidak boleh dibaca daripada jadual ini (`REVERSE/SASARAN.md`).
