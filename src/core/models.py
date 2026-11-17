"""Cấu trúc dữ liệu dùng chung giữa thuật toán, giao diện và xuất file.

Phụ trách: TV1. Đây là code khung, chưa triển khai.
"""

class SubnetResult:
    """Kết quả mạng: tên, prefix, mask, network, broadcast, IP đầu/cuối, số host."""

    def __init__(self, name, prefix, mask, network, broadcast, first_ip, last_ip, usable_hosts, wildcard=""):
        """Khởi tạo thông tin một mạng con."""
        pass


class HostRequirement:
    """Nhu cầu cấp phát mạng của một phòng ban."""

    def __init__(self, name, hosts):
        """Khởi tạo tên phòng ban và số host yêu cầu."""
        pass


class VLSMResult:
    """Kết quả VLSM gồm mạng gốc, các mạng đã cấp và các mạng còn trống."""

    def __init__(self, base_network, allocated_subnets, remaining_networks):
        """Khởi tạo kết quả cấp phát VLSM."""
        pass
