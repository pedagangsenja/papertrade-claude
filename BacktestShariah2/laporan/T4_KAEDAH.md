# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-11 11:13 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-10):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 129 · GAGAL 100 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-10. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 39 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 39 | +8.77 | -6.63 | 1.00 | +8.77 | -9.54 | 1.32 | 1.49 | -6.35 |
| `M10` | 2026-10-16 | 39 | +8.25 | -6.59 | 1.00 | +8.25 | -9.54 | 1.25 | 1.49 | -6.47 |
| `M48` | 2026-10-16 | 39 | +7.17 | -5.73 | 1.00 | +7.17 | -9.54 | 1.25 | 1.49 | -6.71 |
| `N45X16` | 2026-11-04 | 26 | +7.05 | -8.36 | 1.00 | +7.05 | -9.24 | 0.84 | 0.42 | -5.36 |
| `M146` | 2026-10-16 | 39 | +5.47 | -7.02 | 1.00 | +5.47 | -9.54 | 0.78 | 1.49 | -7.23 |
| `M33` | 2026-10-16 | 39 | +5.05 | -7.28 | 1.00 | +5.05 | -9.54 | 0.69 | 1.49 | -7.35 |
| `M132` | 2026-10-16 | 39 | +3.57 | -7.69 | 1.00 | +3.57 | -9.54 | 0.46 | 1.49 | -7.78 |
| `M39` | 2026-10-16 | 39 | +3.52 | -6.53 | 1.00 | +3.52 | -9.54 | 0.54 | 1.49 | -7.79 |
| `M104` | 2026-11-06 | 24 | +3.08 | -0.92 | 1.00 | +3.08 | -6.54 | 3.36 | 0.33 | -3.70 |
| `M151` | 2026-10-16 | 39 | +2.45 | -5.48 | 1.00 | +2.45 | -9.54 | 0.45 | 1.49 | -8.07 |
| `M46` | 2026-10-16 | 39 | +2.24 | -4.93 | 1.00 | +2.24 | -9.54 | 0.45 | 1.49 | -8.11 |
| `N68X36` | 2026-11-04 | 26 | +2.01 | -8.94 | 1.00 | +2.01 | -9.24 | 0.23 | 0.42 | -6.80 |
| `M145` | 2026-10-16 | 39 | +1.94 | -3.95 | 1.00 | +1.94 | -9.54 | 0.49 | 1.49 | -8.21 |
| `M74` | 2026-10-16 | 39 | +1.82 | -7.35 | 1.00 | +1.82 | -9.54 | 0.25 | 1.49 | -8.27 |
| `M137` | 2026-10-16 | 39 | +1.76 | -5.91 | 1.00 | +1.76 | -9.54 | 0.30 | 1.49 | -8.25 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

