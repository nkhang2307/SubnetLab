"""Tự lập trình thuật toán cấp phát VLSM.

Phụ trách: TV2. Đây là code khung, chưa triển khai.
"""

def calculate_required_block_size(host_count):
    """Tính kích thước khối địa chỉ đáp ứng nhu cầu host LAN."""
    pass


def sort_host_requirements(requirements):
    """Sắp xếp HostRequirement theo nhu cầu host giảm dần."""
    pass


def check_capacity(base_network, requirements):
    """Kiểm tra mạng gốc đủ địa chỉ cho các khối cần cấp."""
    pass


def align_network_address(address, block_size):
    """Căn địa chỉ bắt đầu theo biên của khối subnet."""
    pass


def check_overlap(subnets):
    """Kiểm tra các mạng con có chồng lấn hay không."""
    pass


def find_remaining_networks(base_network, allocated_subnets):
    """Xác định các khối CIDR còn trống trong mạng gốc."""
    pass


def allocate_vlsm(base_network, requirements):
    """Cấp phát từng subnet và trả VLSMResult; báo lỗi nếu thiếu địa chỉ."""
    pass
