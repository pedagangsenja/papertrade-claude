# Ujian standard/posisi_f3.py: baris lejar F -> baris bentuk Papertrade C (11 Dis 2026).
import csv, os, sys, tempfile, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'standard'))
import posisi_f3 as P  # noqa: E402

LAJUR = ['id', 'saham', 'tarikh_isyarat', 'lewat', 'diambil', 'tarikh_beli', 'harga_beli', 'stop', 'status_B', 'sebab_B',
         'tarikh_jual_B', 'harga_jual_B', 'sesi_B', 'untung_B', 'status_50', 'sebab_50', 'tarikh_jual_50', 'harga_jual_50',
         'sesi_50', 'untung_50', 'harga_terkini']


def baris(**k):
    r = dict.fromkeys(LAJUR, '')
    r.update(id='F1', saham='AAA', tarikh_isyarat='20261204', lewat='0', diambil='1', tarikh_beli='20261207',
             harga_beli='10', stop='8', status_B='TERBUKA', sesi_B='4', status_50='TERBUKA', sesi_50='4', harga_terkini='11')
    r.update(k)
    return r


class TestPosisiF3(unittest.TestCase):
    def jalan(self, rows):
        with tempfile.TemporaryDirectory() as d:
            lj, kl = os.path.join(d, 'lejar.csv'), os.path.join(d, 'posisi.csv')
            with open(lj, 'w', newline='') as fh:
                w = csv.DictWriter(fh, LAJUR); w.writeheader(); w.writerows(rows)
            P.main(['--lejar', lj, '--keluar', kl, '--tanpa-gred'])
            return list(csv.DictReader(open(kl)))

    def test_dipegang_tutup_dan_tapis(self):
        R = self.jalan([
            baris(),
            baris(id='F2', status_B='TUTUP', sebab_B='stop loss', tarikh_jual_B='20261210', harga_jual_B='7.5', untung_B='-25.5',
                  status_50='TUTUP', sebab_50='stop loss', tarikh_jual_50='20261210', harga_jual_50='7.5', untung_50='-25.5'),
            baris(id='F3', status_B='TUNGGU_BELI', tarikh_beli=''),   # belum dibeli: tiada posisi
            baris(id='F4', diambil='0'),                              # tidak diambil: tiada posisi
        ])
        self.assertEqual([r['kaedah'] for r in R], ['F1', 'F2'])
        a, b = R
        self.assertEqual((a['tarikh_beli'], a['keluar'], a['untung_pct'], a['isyarat_keluar']),
                         ('2026-12-07', 'False', '10.0', 'Pegang (henti 8.00)'))
        self.assertEqual(a['tutup_semua'], 'False')
        # untung tanpa kos (sama dengan Papertrade C), bukan untung_B lejar yang menolak kos 0.5%
        self.assertEqual((b['keluar'], b['untung_akhir_pct'], b['tutup_semua']), ('True', '-25.0', 'True'))
        self.assertTrue(b['isyarat_keluar'].startswith('Keluar: henti rugi'))   # halaman: jenisKeluar -> 'henti'
        self.assertTrue(b['status_henti'].startswith('Keluar: henti rugi'))

    def test_teks_keluar(self):
        self.assertTrue(P.teks_keluar('trend tamat', '20261210', '5', 'x').startswith('Keluar: isyarat jual kaedah'))
        self.assertTrue(P.teks_keluar('had masa', '20261210', '5', 'x').startswith('Keluar: had masa'))


if __name__ == '__main__':
    unittest.main()
