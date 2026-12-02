# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-02 02:40 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-11-30):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 218 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-12-01. **227 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 32 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M10` | 2026-10-16 | 32 | +11.30 | -6.59 | 1.00 | +11.30 | -5.29 | 1.72 | 0.85 | -1.57 |
| `M48` | 2026-10-16 | 32 | +10.86 | -5.73 | 1.00 | +10.86 | -5.29 | 1.90 | 0.85 | -1.64 |
| `M159` | 2026-10-16 | 32 | +10.12 | -6.13 | 1.00 | +10.12 | -5.29 | 1.65 | 0.85 | -1.85 |
| `M13` | 2026-10-16 | 32 | +7.19 | -6.63 | 1.00 | +7.19 | -5.29 | 1.08 | 0.85 | -2.73 |
| `M33` | 2026-10-16 | 32 | +6.09 | -7.28 | 1.00 | +6.09 | -5.29 | 0.84 | 0.85 | -3.02 |
| `M70` | 2026-10-16 | 32 | +6.05 | -5.77 | 1.00 | +6.05 | -5.29 | 1.05 | 0.85 | -3.06 |
| `M137` | 2026-10-16 | 32 | +5.71 | -5.91 | 1.00 | +5.71 | -5.29 | 0.97 | 0.85 | -3.13 |
| `M118` | 2026-10-16 | 32 | +5.64 | -8.32 | 1.00 | +5.64 | -5.29 | 0.68 | 0.85 | -3.17 |
| `M160` | 2026-10-16 | 32 | +5.62 | -5.75 | 1.00 | +5.62 | -5.29 | 0.98 | 0.85 | -3.17 |
| `M46` | 2026-10-16 | 32 | +5.51 | -4.93 | 1.00 | +5.51 | -5.29 | 1.12 | 0.85 | -3.19 |
| `M25` | 2026-10-16 | 32 | +5.43 | -7.99 | 1.00 | +5.43 | -5.29 | 0.68 | 0.85 | -3.23 |
| `M146` | 2026-10-16 | 32 | +4.79 | -7.02 | 1.00 | +4.79 | -5.29 | 0.68 | 0.85 | -3.38 |
| `M151` | 2026-10-16 | 32 | +4.68 | -4.00 | 1.00 | +4.68 | -5.29 | 1.17 | 0.85 | -3.42 |
| `N45X16` | 2026-11-04 | 19 | +4.67 | -8.36 | 1.00 | +4.67 | -4.25 | 0.56 | 0.47 | -1.95 |
| `M124` | 2026-10-16 | 32 | +4.22 | -8.82 | 1.00 | +4.22 | -5.29 | 0.48 | 0.85 | -3.58 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

