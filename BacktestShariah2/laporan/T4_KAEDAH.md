# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-05 19:00 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-03):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 174 · GAGAL 55 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-04. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 35 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 35 | +12.85 | -6.59 | 1.00 | +12.85 | -6.81 | 1.95 | 3.41 | -2.62 |
| `M159` | 2026-10-16 | 35 | +11.68 | -6.13 | 1.00 | +11.68 | -6.81 | 1.90 | 3.41 | -2.89 |
| `M48` | 2026-10-16 | 35 | +11.48 | -5.73 | 1.00 | +11.48 | -6.81 | 2.00 | 3.41 | -2.94 |
| `M13` | 2026-10-16 | 35 | +10.82 | -6.63 | 1.00 | +10.82 | -6.81 | 1.63 | 3.41 | -3.20 |
| `N45X16` | 2026-11-04 | 22 | +8.82 | -8.36 | 1.00 | +8.82 | -6.03 | 1.06 | 1.46 | -2.25 |
| `M146` | 2026-10-16 | 35 | +8.74 | -7.02 | 1.00 | +8.74 | -6.81 | 1.24 | 3.41 | -3.75 |
| `M33` | 2026-10-16 | 35 | +7.89 | -7.28 | 1.00 | +7.89 | -6.81 | 1.08 | 3.41 | -3.98 |
| `N204X36` | 2026-11-20 | 10 | +7.62 | -2.07 | 1.00 | +7.62 | +0.95 | 3.69 | 6.95 | +2.95 |
| `M70` | 2026-10-16 | 35 | +7.06 | -5.77 | 1.00 | +7.06 | -6.81 | 1.22 | 3.41 | -4.22 |
| `M151` | 2026-10-16 | 35 | +6.84 | -4.00 | 1.00 | +6.84 | -6.81 | 1.71 | 3.41 | -4.28 |
| `M25` | 2026-10-16 | 35 | +6.76 | -7.99 | 1.00 | +6.76 | -6.81 | 0.85 | 3.41 | -4.31 |
| `M39` | 2026-10-16 | 35 | +6.60 | -6.53 | 1.00 | +6.60 | -6.81 | 1.01 | 3.41 | -4.36 |
| `M137` | 2026-10-16 | 35 | +6.49 | -5.91 | 1.00 | +6.49 | -6.81 | 1.10 | 3.41 | -4.36 |
| `M124` | 2026-10-16 | 35 | +6.23 | -8.82 | 1.00 | +6.23 | -6.81 | 0.71 | 3.41 | -4.46 |
| `M145` | 2026-10-16 | 35 | +6.14 | -3.87 | 1.00 | +6.14 | -6.81 | 1.59 | 3.41 | -4.47 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

