"""Khung ca kiểm thử cidr; các ca hiện được bỏ qua.

Phụ trách: TV5. Đây là code khung, chưa triển khai.
"""

import unittest


@unittest.skip("Code khung: chưa viết nội dung kiểm thử.")
class TestCIDR(unittest.TestCase):
    def test_parse_cidr(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho parse_cidr."""
        pass

    def test_normalize_network(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho normalize_network."""
        pass

    def test_prefix_to_mask(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho prefix_to_mask."""
        pass

    def test_mask_to_prefix(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho mask_to_prefix."""
        pass

    def test_invalid_cidr(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho invalid_cidr."""
        pass
