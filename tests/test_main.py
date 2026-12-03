import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from main import tinh_diem_trung_binh, xep_loai, tim_sinh_vien_cao_nhat


class TestQuanLyDiem(unittest.TestCase):
    def setUp(self):
        self.sv = {
            "ma_sv": "SV01", "ho_ten": "Nguyen Van A",
            "diem_python": 8.0, "diem_cSDL": 9.0
        }

    def test_tinh_diem_trung_binh(self):
        self.assertEqual(tinh_diem_trung_binh(self.sv), 8.5)

    def test_xep_loai(self):
        self.assertEqual(xep_loai(8.0), "Giỏi")
        self.assertEqual(xep_loai(7.0), "Khá")
        self.assertEqual(xep_loai(5.5), "Trung bình")
        self.assertEqual(xep_loai(4.0), "Yếu")

    def test_tim_sinh_vien_cao_nhat(self):
        ds = [self.sv, {
            "ma_sv": "SV02", "ho_ten": "Nguyen Van B",
            "diem_python": 7.0, "diem_cSDL": 8.0
        }]
        sv, avg = tim_sinh_vien_cao_nhat(ds)
        self.assertEqual(sv["ma_sv"], "SV01")
        self.assertEqual(avg, 8.5)

    def test_danh_sach_rong(self):
        self.assertEqual(tim_sinh_vien_cao_nhat([]), (None, None))


if __name__ == "__main__":
    unittest.main()
