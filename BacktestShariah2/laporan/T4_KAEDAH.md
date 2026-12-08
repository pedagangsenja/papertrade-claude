# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-08 07:00 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-04):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 179 · GAGAL 50 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-07. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 36 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 36 | +11.61 | -6.59 | 1.00 | +11.61 | -7.98 | 1.76 | 3.19 | -4.08 |
| `M13` | 2026-10-16 | 36 | +11.27 | -6.63 | 1.00 | +11.27 | -7.98 | 1.70 | 3.19 | -4.19 |
| `M48` | 2026-10-16 | 36 | +10.48 | -5.73 | 1.00 | +10.48 | -7.98 | 1.83 | 3.19 | -4.34 |
| `N45X16` | 2026-11-04 | 23 | +8.28 | -8.36 | 1.00 | +8.28 | -7.41 | 0.99 | 1.26 | -3.52 |
| `M146` | 2026-10-16 | 36 | +7.40 | -7.02 | 1.00 | +7.40 | -7.98 | 1.05 | 3.19 | -5.23 |
| `M33` | 2026-10-16 | 36 | +7.37 | -7.28 | 1.00 | +7.37 | -7.98 | 1.01 | 3.19 | -5.24 |
| `M151` | 2026-10-16 | 36 | +6.83 | -4.00 | 1.00 | +6.83 | -7.98 | 1.71 | 3.19 | -5.40 |
| `M39` | 2026-10-16 | 36 | +6.28 | -6.53 | 1.00 | +6.28 | -7.98 | 0.96 | 3.19 | -5.56 |
| `M159` | 2026-10-16 | 36 | +6.27 | -6.13 | 1.00 | +6.27 | -7.98 | 1.02 | 3.19 | -5.46 |
| `M25` | 2026-10-16 | 36 | +5.56 | -7.99 | 1.00 | +5.56 | -7.98 | 0.70 | 3.19 | -5.75 |
| `M132` | 2026-10-16 | 36 | +5.27 | -7.69 | 1.00 | +5.27 | -7.98 | 0.69 | 3.19 | -5.84 |
| `M46` | 2026-10-16 | 36 | +5.00 | -4.93 | 1.00 | +5.00 | -7.98 | 1.01 | 3.19 | -5.88 |
| `N204X36` | 2026-11-20 | 11 | +4.90 | -2.52 | 1.00 | +4.90 | -0.74 | 1.94 | 5.64 | +0.95 |
| `M145` | 2026-10-16 | 36 | +4.68 | -3.87 | 1.00 | +4.68 | -7.98 | 1.21 | 3.19 | -5.98 |
| `M137` | 2026-10-16 | 36 | +4.62 | -5.91 | 1.00 | +4.62 | -7.98 | 0.78 | 3.19 | -5.99 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

