"""Chia mạng thành các subnet cùng kích thước.

Phụ trách: TV1. Đây là code khung, chưa triển khai.
"""

def calculate_prefix_for_subnets(base_prefix, subnet_count):
    """Tính prefix đáp ứng số mạng con yêu cầu."""
    pass


def calculate_prefix_for_hosts(host_count):
    """Tính prefix đáp ứng số host của mỗi subnet LAN."""
    pass


def check_subnet_capacity(base_network, new_prefix, subnet_count):
    """Kiểm tra mạng gốc có đủ dung lượng để chia subnet."""
    pass


def split_by_subnet_count(base_network, subnet_count):
    """Chia mạng theo số subnet; trả danh sách SubnetResult."""
    pass


def split_by_host_count(base_network, host_count):
    """Chia mạng theo nhu cầu host mỗi subnet; trả danh sách SubnetResult."""
    pass
