"""Tính thông tin địa chỉ IPv4.

Phụ trách: TV1. Đây là code khung, chưa triển khai.
"""

def ipv4_to_int(ip):
    """Chuyển địa chỉ IPv4 sang số nguyên 32 bit."""
    pass


def int_to_ipv4(value):
    """Chuyển số nguyên 32 bit sang địa chỉ IPv4."""
    pass


def get_address_class(ip):
    """Xác định lớp địa chỉ IPv4 truyền thống."""
    pass


def calculate_network(ip, prefix):
    """Tính địa chỉ network."""
    pass


def calculate_broadcast(ip, prefix):
    """Tính địa chỉ broadcast."""
    pass


def calculate_wildcard(mask):
    """Tính wildcard mask."""
    pass


def calculate_host_range(network, prefix):
    """Tính IP host đầu tiên và cuối cùng của mạng LAN."""
    pass


def calculate_usable_hosts(prefix):
    """Tính số host dùng được; xử lý phạm vi prefix được hỗ trợ."""
    pass


def calculate_ip_info(ip, prefix):
    """Tổng hợp thông tin IPv4 thành SubnetResult."""
    pass
