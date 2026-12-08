# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-08 21:59 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-12-07):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 158 · GAGAL 71 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-08. **229 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 37 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M13` | 2026-10-16 | 37 | +12.78 | -6.63 | 1.00 | +12.78 | -8.05 | 1.93 | 2.71 | -3.85 |
| `M10` | 2026-10-16 | 37 | +11.90 | -6.59 | 1.00 | +11.90 | -8.05 | 1.81 | 2.71 | -4.07 |
| `M48` | 2026-10-16 | 37 | +11.08 | -5.73 | 1.00 | +11.08 | -8.05 | 1.93 | 2.71 | -4.24 |
| `N45X16` | 2026-11-04 | 24 | +9.39 | -8.36 | 1.00 | +9.39 | -7.49 | 1.12 | 1.16 | -3.27 |
| `M146` | 2026-10-16 | 37 | +7.90 | -7.02 | 1.00 | +7.90 | -8.05 | 1.13 | 2.71 | -5.15 |
| `M33` | 2026-10-16 | 37 | +7.84 | -7.28 | 1.00 | +7.84 | -8.05 | 1.08 | 2.71 | -5.17 |
| `M39` | 2026-10-16 | 37 | +7.40 | -6.53 | 1.00 | +7.40 | -8.05 | 1.13 | 2.71 | -5.31 |
| `M151` | 2026-10-16 | 37 | +6.98 | -4.00 | 1.00 | +6.98 | -8.05 | 1.74 | 2.71 | -5.42 |
| `M132` | 2026-10-16 | 37 | +6.79 | -7.69 | 1.00 | +6.79 | -8.05 | 0.88 | 2.71 | -5.47 |
| `M25` | 2026-10-16 | 37 | +6.74 | -7.99 | 1.00 | +6.74 | -8.05 | 0.84 | 2.71 | -5.49 |
| `N204X36` | 2026-11-20 | 12 | +6.61 | -2.52 | 1.00 | +6.61 | -0.83 | 2.62 | 6.19 | +1.40 |
| `M159` | 2026-10-16 | 37 | +6.50 | -6.13 | 1.00 | +6.50 | -8.05 | 1.06 | 2.71 | -5.46 |
| `M74` | 2026-10-16 | 37 | +5.40 | -7.35 | 1.00 | +5.40 | -8.05 | 0.73 | 2.71 | -5.87 |
| `M12` | 2026-10-16 | 37 | +5.13 | -6.57 | 1.00 | +5.13 | -8.05 | 0.78 | 2.71 | -5.90 |
| `M54` | 2026-10-16 | 37 | +5.03 | -10.41 | 0.96 | +4.83 | -8.05 | 0.48 | 2.71 | -5.96 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

