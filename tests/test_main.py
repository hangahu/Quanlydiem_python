
import sys
import unittest
from pathlib import Path

# Thêm thư mục src vào đường dẫn tìm kiếm
sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "src")
)

from main import tinh_diem_trung_binh, xep_loai


class TestQuanLyDiem(unittest.TestCase):

    # Kiểm thử hàm tính điểm trung bình
    def test_tinh_diem_trung_binh(self):
        self.assertEqual(
            tinh_diem_trung_binh(8.0, 7.0), 7.5
        )

    # Kiểm thử xếp loại Giỏi
    def test_xep_loai_gioi(self):
        self.assertEqual(xep_loai(8.5), "Giỏi")

    # Kiểm thử xếp loại Khá
    def test_xep_loai_kha(self):
        self.assertEqual(xep_loai(7.0), "Khá")

    # Kiểm thử xếp loại Trung bình
    def test_xep_loai_trung_binh(self):
        self.assertEqual(xep_loai(5.5), "Trung bình")

    # Kiểm thử xếp loại Yếu
    def test_xep_loai_yeu(self):
        self.assertEqual(xep_loai(4.0), "Yếu")


if __name__ == "__main__":
    unittest.main()

