"""Màn hình nhập nhu cầu phòng ban và chia VLSM.

Phụ trách: TV3. Đây là code khung, chưa triển khai.
"""

class VLSMView:
    """Màn hình nhập nhu cầu phòng ban và chia VLSM."""

    def __init__(self, parent, app):
        """Nhận vùng chứa và ứng dụng chính."""
        pass

    def build_widgets(self):
        """Tạo ô nhập mạng gốc và danh sách phòng ban."""
        pass

    def add_requirement(self):
        """Thêm một nhu cầu phòng ban."""
        pass

    def remove_requirement(self):
        """Xóa nhu cầu được chọn."""
        pass

    def get_requirements(self):
        """Đọc danh sách nhu cầu thành các HostRequirement."""
        pass

    def calculate(self):
        """Gọi cấp phát VLSM và hiển thị mạng đã cấp, mạng còn trống."""
        pass

    def clear(self):
        """Xóa nhu cầu và kết quả."""
        pass
