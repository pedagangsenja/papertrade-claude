# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-04 19:07 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-03):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 174 · GAGAL 55 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-03. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 34 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 34 | +12.17 | -6.59 | 1.00 | +12.17 | -5.22 | 1.85 | 2.07 | -1.28 |
| `M48` | 2026-10-16 | 34 | +10.29 | -5.73 | 1.00 | +10.29 | -5.22 | 1.79 | 2.07 | -1.73 |
| `M159` | 2026-10-16 | 34 | +9.35 | -6.13 | 1.00 | +9.35 | -5.22 | 1.53 | 2.07 | -1.99 |
| `N45X16` | 2026-11-04 | 21 | +8.16 | -8.36 | 1.00 | +8.16 | -4.17 | 0.98 | 0.72 | -0.91 |
| `M146` | 2026-10-16 | 34 | +7.90 | -7.02 | 1.00 | +7.90 | -5.22 | 1.13 | 2.07 | -2.47 |
| `M13` | 2026-10-16 | 34 | +7.58 | -6.63 | 1.00 | +7.58 | -5.22 | 1.14 | 2.07 | -2.56 |
| `M33` | 2026-10-16 | 34 | +7.00 | -7.28 | 1.00 | +7.00 | -5.22 | 0.96 | 2.07 | -2.71 |
| `M25` | 2026-10-16 | 34 | +6.56 | -7.99 | 1.00 | +6.56 | -5.22 | 0.82 | 2.07 | -2.86 |
| `N204X36` | 2026-11-20 | 9 | +6.20 | -2.07 | 1.00 | +6.20 | +3.23 | 3.00 | 6.71 | +4.12 |
| `M151` | 2026-10-16 | 34 | +5.74 | -4.00 | 1.00 | +5.74 | -5.22 | 1.43 | 2.07 | -3.07 |
| `M70` | 2026-10-16 | 34 | +5.62 | -5.77 | 1.00 | +5.62 | -5.22 | 0.97 | 2.07 | -3.12 |
| `M137` | 2026-10-16 | 34 | +5.53 | -5.91 | 1.00 | +5.53 | -5.22 | 0.94 | 2.07 | -3.12 |
| `M74` | 2026-10-16 | 34 | +5.04 | -7.35 | 1.00 | +5.04 | -5.22 | 0.69 | 2.07 | -3.31 |
| `M160` | 2026-10-16 | 34 | +4.87 | -5.75 | 1.00 | +4.87 | -5.22 | 0.85 | 2.07 | -3.32 |
| `M124` | 2026-10-16 | 34 | +4.82 | -8.82 | 1.00 | +4.82 | -5.22 | 0.55 | 2.07 | -3.35 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

