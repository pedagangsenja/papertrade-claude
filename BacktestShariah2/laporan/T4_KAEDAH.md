# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-10 07:10 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-08):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 148 · GAGAL 81 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-09. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 38 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 38 | +11.95 | -6.59 | 1.00 | +11.95 | -7.66 | 1.81 | 2.77 | -3.68 |
| `M13` | 2026-10-16 | 38 | +10.43 | -6.63 | 1.00 | +10.43 | -7.66 | 1.57 | 2.77 | -4.11 |
| `M48` | 2026-10-16 | 38 | +9.82 | -5.73 | 1.00 | +9.82 | -7.66 | 1.71 | 2.77 | -4.20 |
| `N45X16` | 2026-11-04 | 25 | +9.60 | -8.36 | 1.00 | +9.60 | -7.03 | 1.15 | 1.05 | -2.84 |
| `M146` | 2026-10-16 | 38 | +7.12 | -7.02 | 1.00 | +7.12 | -7.66 | 1.01 | 2.77 | -5.00 |
| `M33` | 2026-10-16 | 38 | +7.07 | -7.28 | 1.00 | +7.07 | -7.66 | 0.97 | 2.77 | -5.01 |
| `M151` | 2026-10-16 | 38 | +6.24 | -4.00 | 1.00 | +6.24 | -7.66 | 1.56 | 2.77 | -5.25 |
| `M39` | 2026-10-16 | 38 | +6.00 | -6.53 | 1.00 | +6.00 | -7.66 | 0.92 | 2.77 | -5.33 |
| `M132` | 2026-10-16 | 38 | +5.87 | -7.69 | 1.00 | +5.87 | -7.66 | 0.76 | 2.77 | -5.37 |
| `N204X36` | 2026-11-20 | 13 | +5.26 | -2.52 | 1.00 | +5.26 | -0.28 | 2.08 | 3.48 | +1.38 |
| `M124` | 2026-10-16 | 38 | +4.77 | -8.82 | 1.00 | +4.77 | -7.66 | 0.54 | 2.77 | -5.66 |
| `M159` | 2026-10-16 | 38 | +4.36 | -6.55 | 1.00 | +4.36 | -7.66 | 0.67 | 2.77 | -5.66 |
| `M145` | 2026-10-16 | 38 | +4.16 | -3.87 | 1.00 | +4.16 | -7.66 | 1.08 | 2.77 | -5.82 |
| `M74` | 2026-10-16 | 38 | +4.06 | -7.35 | 1.00 | +4.06 | -7.66 | 0.55 | 2.77 | -5.88 |
| `N68X36` | 2026-11-04 | 25 | +3.80 | -8.94 | 1.00 | +3.80 | -7.03 | 0.42 | 1.05 | -4.50 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

