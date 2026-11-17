"""Khung ca kiểm thử export; các ca hiện được bỏ qua.

Phụ trách: TV5. Đây là code khung, chưa triển khai.
"""

import unittest


@unittest.skip("Code khung: chưa viết nội dung kiểm thử.")
class TestExport(unittest.TestCase):
    def test_excel_content_matches_results(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho excel_content_matches_results."""
        pass

    def test_excel_can_open(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho excel_can_open."""
        pass

    def test_pdf_can_open(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho pdf_can_open."""
        pass

    def test_pdf_vietnamese_font(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho pdf_vietnamese_font."""
        pass

    def test_invalid_output_path(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho invalid_output_path."""
        pass
