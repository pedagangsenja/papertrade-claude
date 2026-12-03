# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-03 17:47 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-01):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 220 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-02. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 33 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 33 | +12.49 | -6.59 | 1.00 | +12.49 | -5.56 | 1.90 | 2.33 | -1.52 |
| `M48` | 2026-10-16 | 33 | +11.06 | -5.73 | 1.00 | +11.06 | -5.56 | 1.93 | 2.33 | -1.85 |
| `M159` | 2026-10-16 | 33 | +9.82 | -6.13 | 1.00 | +9.82 | -5.56 | 1.60 | 2.33 | -2.19 |
| `N45X16` | 2026-11-04 | 20 | +8.00 | -8.36 | 1.00 | +8.00 | -4.57 | 0.96 | 0.96 | -1.28 |
| `M33` | 2026-10-16 | 33 | +7.92 | -7.28 | 1.00 | +7.92 | -5.56 | 1.09 | 2.33 | -2.78 |
| `M13` | 2026-10-16 | 33 | +7.53 | -6.63 | 1.00 | +7.53 | -5.56 | 1.14 | 2.33 | -2.89 |
| `M137` | 2026-10-16 | 33 | +7.23 | -5.91 | 1.00 | +7.23 | -5.56 | 1.22 | 2.33 | -2.98 |
| `M74` | 2026-10-16 | 33 | +6.22 | -7.35 | 1.00 | +6.22 | -5.56 | 0.85 | 2.33 | -3.30 |
| `M146` | 2026-10-16 | 33 | +6.16 | -7.02 | 1.00 | +6.16 | -5.56 | 0.88 | 2.33 | -3.26 |
| `M160` | 2026-10-16 | 33 | +6.07 | -5.75 | 1.00 | +6.07 | -5.56 | 1.06 | 2.33 | -3.31 |
| `M70` | 2026-10-16 | 33 | +6.00 | -5.77 | 1.00 | +6.00 | -5.56 | 1.04 | 2.33 | -3.33 |
| `M25` | 2026-10-16 | 33 | +5.56 | -7.99 | 1.00 | +5.56 | -5.56 | 0.69 | 2.33 | -3.46 |
| `M151` | 2026-10-16 | 33 | +5.54 | -4.00 | 1.00 | +5.54 | -5.56 | 1.38 | 2.33 | -3.45 |
| `M46` | 2026-10-16 | 33 | +5.18 | -4.93 | 1.00 | +5.18 | -5.56 | 1.05 | 2.33 | -3.54 |
| `M145` | 2026-10-16 | 33 | +5.14 | -3.87 | 1.00 | +5.14 | -5.56 | 1.33 | 2.33 | -3.56 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

