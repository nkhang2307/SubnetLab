"""Khung ca kiểm thử ip; các ca hiện được bỏ qua.

Phụ trách: TV5. Đây là code khung, chưa triển khai.
"""

import unittest


@unittest.skip("Code khung: chưa viết nội dung kiểm thử.")
class TestIP(unittest.TestCase):
    def test_valid_ipv4(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho valid_ipv4."""
        pass

    def test_invalid_ipv4(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho invalid_ipv4."""
        pass

    def test_invalid_mask(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho invalid_mask."""
        pass

    def test_network_and_broadcast(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho network_and_broadcast."""
        pass

    def test_wildcard(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho wildcard."""
        pass

    def test_host_range(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho host_range."""
        pass

    def test_address_class(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho address_class."""
        pass

    def test_unsupported_lan_prefix(self):
        """TODO: Bổ sung dữ liệu đầu vào và kết quả kỳ vọng cho unsupported_lan_prefix."""
        pass
