"""
Pengujian (testing) fungsi statistik pada Bagian 01 (nilai_ulangan.py).
Jalankan:  python test_statistik.py
"""

import os
import sys
import unittest

# Agar modul Bagian 01 dapat di-import dari folder ini
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bagian01_list"))

from nilai_ulangan import (  # noqa: E402
    hitung_jumlah, hitung_rata_rata, cari_maksimum, cari_minimum,
    hitung_median, hitung_tuntas,
)

DATA_KELAS = [78, 85, 92, 64, 70, 88, 95, 73, 81, 67]


class TestStatistik(unittest.TestCase):
    # ---------- Kasus normal ----------
    def test_TC01_jumlah_normal(self):
        self.assertEqual(hitung_jumlah(DATA_KELAS), 793)

    def test_TC02_rata_rata_normal(self):
        self.assertAlmostEqual(hitung_rata_rata(DATA_KELAS), 79.3)

    def test_TC03_maks_min_normal(self):
        self.assertEqual(cari_maksimum(DATA_KELAS), 95)
        self.assertEqual(cari_minimum(DATA_KELAS), 64)

    def test_TC04_median_genap(self):
        # urut: 64 67 70 73 78 81 85 88 92 95 -> (78 + 81) / 2
        self.assertEqual(hitung_median(DATA_KELAS), 79.5)

    def test_TC05_median_ganjil(self):
        self.assertEqual(hitung_median([90, 60, 75]), 75)

    # ---------- Kasus batas ----------
    def test_TC06_satu_data(self):
        self.assertEqual(hitung_rata_rata([88]), 88)
        self.assertEqual(hitung_median([88]), 88)
        self.assertEqual(cari_maksimum([88]), 88)

    def test_TC07_nilai_ekstrem_0_dan_100(self):
        self.assertEqual(cari_minimum([0, 100, 50]), 0)
        self.assertEqual(cari_maksimum([0, 100, 50]), 100)

    def test_TC08_nilai_tepat_kkm(self):
        # 75 tepat KKM dihitung tuntas, 74.9 belum
        self.assertEqual(hitung_tuntas([75, 74.9, 100]), 2)

    def test_TC09_semua_nilai_sama(self):
        self.assertEqual(hitung_median([80, 80, 80, 80]), 80)

    def test_TC10_list_kosong(self):
        with self.assertRaises(ValueError):
            hitung_rata_rata([])
        with self.assertRaises(ValueError):
            hitung_median([])

    # ---------- Masukan tidak valid ----------
    def test_TC11_data_berisi_teks(self):
        with self.assertRaises(ValueError):
            hitung_jumlah([80, "90", 70])

    def test_TC12_data_berisi_none(self):
        with self.assertRaises(ValueError):
            cari_maksimum([80, None, 70])

    def test_TC13_list_asli_tidak_berubah(self):
        data = [92, 64, 78]
        hitung_median(data)
        self.assertEqual(data, [92, 64, 78])


if __name__ == "__main__":
    unittest.main(verbosity=2)
