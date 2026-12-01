# Lorong T4 satu-kaedah (jejak hadapan; rekod sahaja)

Dijana 2026-12-01 11:17 UTC oleh `standard/portfolio_t4.py` (Actions `analisis.yml`). Tiada order, tiada wang sebenar. Jangan ubah secara manual.

> **Status keputusan (kad skor, harga 2026-11-30):** TERBUKTI 0 · CALON 0 · BELUM CUKUP 218 · GAGAL 9 · NEGATIF 0. Rejim QQQ OFF sejak 2026-10-16. Hanya **TERBUKTI** layak untuk wang sebenar (`laporan/KAD_SKOR.md`); nombor dalam laporan ini BUKAN keputusan dan tidak boleh dibaca sebagai pangkat untuk wang sebenar.

Sesi terakhir 2026-11-30. **227 kaedah**, setiap satu dua lorong (L1 = keluar kaedah, L2 = Chandelier 4xATR14). Kawalan: 20 cabutan rawak 10 slot atas seluruh kolam Lejar, diasas semula pada tarikh mula setiap lorong. Penanda aras: SPUS, asas buka sesi pertama.

## Gate G6 (dikunci dalam `standard/kad_skor.py`)

Lorong L1 mesti (pindaan 7 Nov 2026): sesi >= 126; pulangan > 0; pulangan pada MDD -10% > SPUS pada MDD sama; nisbah pulangan/|MDD| > maksimum jalur rawak. 
**0 lulus.** Lorong paling lama ada 31 sesi; G6 tidak boleh lulus sebelum 126 sesi (anggaran 2027-04-12).

## 15 lorong L1 teratas ikut pulangan (BUKAN pangkat: semuanya BELUM CUKUP sehingga G6 dinilai)

| Kaedah | Mula | Sesi | Pul % | MDD % | Berat utk MDD -10% | Pul pada MDD -10% | SPUS pada MDD -10% | Nisbah pul/MDD | Maks jalur | T4 70/30 % |
|---|---|---|---|---|---|---|---|---|---|---|
| `M48` | 2026-10-16 | 31 | +10.79 | -5.73 | 1.00 | +10.79 | -6.06 | 1.88 | 1.06 | -2.40 |
| `M10` | 2026-10-16 | 31 | +10.40 | -6.59 | 1.00 | +10.40 | -6.06 | 1.58 | 1.06 | -2.55 |
| `M159` | 2026-10-16 | 31 | +9.76 | -6.13 | 1.00 | +9.76 | -6.06 | 1.59 | 1.06 | -2.68 |
| `M13` | 2026-10-16 | 31 | +7.29 | -6.63 | 1.00 | +7.29 | -6.06 | 1.10 | 1.06 | -3.43 |
| `M33` | 2026-10-16 | 31 | +6.93 | -7.28 | 1.00 | +6.93 | -6.06 | 0.95 | 1.06 | -3.53 |
| `M137` | 2026-10-16 | 31 | +6.43 | -5.91 | 1.00 | +6.43 | -6.06 | 1.09 | 1.06 | -3.67 |
| `M151` | 2026-10-16 | 31 | +6.32 | -4.00 | 1.00 | +6.32 | -6.06 | 1.58 | 1.06 | -3.71 |
| `M146` | 2026-10-16 | 31 | +6.31 | -7.02 | 1.00 | +6.31 | -6.06 | 0.90 | 1.06 | -3.70 |
| `M160` | 2026-10-16 | 31 | +5.79 | -5.75 | 1.00 | +5.79 | -6.06 | 1.01 | 1.06 | -3.86 |
| `M118` | 2026-10-16 | 31 | +5.33 | -8.32 | 1.00 | +5.33 | -6.06 | 0.64 | 1.06 | -3.99 |
| `M25` | 2026-10-16 | 31 | +5.10 | -7.99 | 1.00 | +5.10 | -6.06 | 0.64 | 1.06 | -4.06 |
| `M39` | 2026-10-16 | 31 | +4.91 | -6.53 | 1.00 | +4.91 | -6.06 | 0.75 | 1.06 | -4.12 |
| `M70` | 2026-10-16 | 31 | +4.83 | -5.77 | 1.00 | +4.83 | -6.06 | 0.84 | 1.06 | -4.13 |
| `M145` | 2026-10-16 | 31 | +4.45 | -3.87 | 1.00 | +4.45 | -6.06 | 1.15 | 1.06 | -4.23 |
| `M46` | 2026-10-16 | 31 | +4.22 | -4.93 | 1.00 | +4.22 | -6.06 | 0.86 | 1.06 | -4.28 |

## Cara membaca

- Pulangan beberapa sesi ialah hingar. `REVERSE/KEPEKATAN_BENIH.md`: SD pemilihan 4.15 mata/tahun pada 8 slot; kelebihan 20 mata/tahun perlu ~122 sesi untuk dilihat, 10 mata ~489 sesi (`laporan/BANDING_SPUS.md`).
- "Pada MDD -10%" = pulangan jika pendedahan dikecilkan (baki tunai) sehingga MDD tepat -10%, toleransi pengguna. Membanding pada MDD yang sama ialah satu-satunya bandingan adil dengan SPUS.
- Lajur T4 = teras SPUS + satelit kaedah, imbang bulanan. Nisbah CAGR/MDD SPUS+tunai hampir pemalar merentas berat (`REVERSE/SISTEM.md`), jadi berat ialah soalan toleransi drawdown, bukan soalan data.
- Kawalan rawak diambil daripada SELURUH kolam (Mxx + Nxx), jadi kaedah yang dibeli dalam tingkap menaik dibanding dengan pemilihan rawak dalam tingkap SAMA, bukan dengan sifar.

