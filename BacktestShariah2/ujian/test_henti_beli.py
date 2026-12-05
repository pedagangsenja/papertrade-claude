import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'standard'))
import harian_c as H  # noqa: E402


class TestHentiBeli(unittest.TestCase):
    def test_senarai(self):
        self.assertTrue({'M50', 'M123'} <= H.kaedah_henti_beli())

    def test_mingguan_tidak_terjejas(self):
        self.assertNotIn('M37', H.kaedah_henti_beli())


if __name__ == '__main__':
    unittest.main()
