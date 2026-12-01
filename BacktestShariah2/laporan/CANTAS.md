# CANTAS — calon berhenti direkod (label maklumat bulanan; bukan tindakan)

Dijana 2026-12-01 11:17 UTC oleh `standard/cantas.py` atas `kad_skor.json` harga 2026-11-30. Pradaftar `standard/SPEC_CANTAS.md`. **Tiada Lejar atau kad skor diubah**; cantas sebenar = keputusan pengguna dalam `koordinator/keputusan.csv`.

> **Status keputusan (kad skor, harga 2026-11-30):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 218 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

**Calon cantas: 20 daripada 227 kaedah.** Dicadangkan untuk keputusan (calon ≥ 2 bulan berturut): **0** — tiada.

| Peraturan | Bilangan |
|---|---|
| C1 | 12 |
| C2 | 9 |
| C3 | 0 |
| C4 | 9 |
| C5 | 0 |

| Kaedah | Status kad | Peraturan | Sebab | Bulan berturut |
|---|---|---|---|---|
| `M03` BB Break + Divergence RSI | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M102` Stockbee SLTB | BELUM CUKUP | C1 | henti hari-0 28% daripada 483 posisi | 1 |
| `M123` CCI Correction (Lambert, Chart | BELUM CUKUP | C1 | henti hari-0 31% daripada 255 posisi | 1 |
| `M127` Slingshot Bullish | BELUM CUKUP | C1 | henti hari-0 23% daripada 115 posisi | 1 |
| `M13` Garis Trend Action/Safety Line | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M14` Walking with the Whales | BELUM CUKUP | C1 | henti hari-0 22% daripada 1191 posisi | 1 |
| `M159` Heikin-Ashi Trend | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M18` EMA9/21 Pullback | GAGAL | C1, C2, C4 | henti hari-0 23% daripada 550 posisi; pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M19` Sneaky Pivot (proksi harian) | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M20` EMA10/15 Crossover + Sudut | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M23` Breitstein Kapitulasi + Kesina | BELUM CUKUP | C1 | henti hari-0 37% daripada 134 posisi | 1 |
| `M28` VWAP Separator + Kiss Pivot | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M29` EMA3 + RSI75 + Stokastik | BELUM CUKUP | C1 | henti hari-0 26% daripada 72 posisi | 1 |
| `M35` Pocket Pivot Morales & Kacher | BELUM CUKUP | C1 | henti hari-0 22% daripada 375 posisi | 1 |
| `M46` Jurang Naik Boleh Beli (Buyabl | BELUM CUKUP | C1 | henti hari-0 35% daripada 37 posisi | 1 |
| `M49` Ichimoku (Tutup Atas Awan + Te | BELUM CUKUP | C1 | henti hari-0 21% daripada 397 posisi | 1 |
| `M70` Pecahan Hari Dalam | BELUM CUKUP | C1 | henti hari-0 48% daripada 561 posisi | 1 |
| `M73` ADX(5) > 40 + Julat Terkecil 6 | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |
| `M74` Lulus Baharu Trend Template Mi | BELUM CUKUP | C1 | henti hari-0 23% daripada 119 posisi | 1 |
| `M76` Undercut & Rally pada Low Pent | GAGAL | C2, C4 | pantau BERSARA; GAGAL 2 larian berturut | 1 |

Peraturan: C1 henti hari-0 struktur (G4 pasti gagal) · C2 pantau BERSARA/GANTUNG · C3 NEGATIF · C4 GAGAL dua larian · C5 lorong T4 ≥ 63 sesi kalah SPUS ≥ 5 mata dengan MDD ≤ -10%. Nxx dikecualikan C1.
