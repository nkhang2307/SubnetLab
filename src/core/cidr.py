"""Phân tích CIDR và chuyển đổi prefix/subnet mask.

Phụ trách: TV2. Đây là code khung, chưa triển khai.
"""
import ipaddress
from src.core.models import SubnetResult

def parse_cidr(cidr_text):
    """Đọc chuỗi IP/prefix thành địa chỉ IP và prefix."""
    cidr_text = cidr_text.strip()

    if "/" not in cidr_text:
        raise ValueError("Thiếu prefix!")

    phan = cidr_text.split("/")
    if len(phan) != 2:
        raise ValueError("Định dạng CIDR không hợp lệ!")

    ip_text = phan[0]
    prefix_text = phan[1]

    try:
        ip = ipaddress.IPv4Address(ip_text)
    except ValueError:
        raise ValueError("Địa chỉ IP không hợp lệ!")

    if not prefix_text.isdigit():
        raise ValueError("Prefix không hợp lệ!")

    prefix = int(prefix_text)
    if prefix < 0 or prefix > 32:
        raise ValueError("Prefix phải từ 0 -> 32!")

    return ip, prefix


def prefix_to_mask(prefix):
    """Chuyển prefix sang subnet mask dạng thập phân có dấu chấm."""
    if prefix < 0 or prefix > 32:
        raise ValueError("Prefix phải từ 0 -> 32!")
    return str(ipaddress.IPv4Network(f"0.0.0.0/{prefix}").netmask)


def mask_to_prefix(mask):
    """Chuyển subnet mask hợp lệ sang prefix."""
    try:
        so = int(ipaddress.IPv4Address(mask.strip()))
    except ValueError:
        raise ValueError("Subnet mask không hợp lệ!")

    nhi_phan = format(so, "032b")
    if "01" in nhi_phan:
        raise ValueError("Subnet mask không hợp lệ!")

    return nhi_phan.count("1")


def normalize_network(cidr_text):
    """Chuẩn hóa CIDR về địa chỉ network/prefix."""
    ip, prefix = parse_cidr(cidr_text)
    mask = prefix_to_mask(prefix)

    ip_part = str(ip).split(".")
    mask_part = mask.split(".")

    network_part = []
    for i in range(4):
        ket_qua = int(ip_part[i]) & int(mask_part[i])
        network_part.append(str(ket_qua))

    network = ".".join(network_part)
    return f"{network}/{prefix}"


def analyze_cidr(cidr_text, name = "Còn trống"):
    """Phân tích CIDR và trả thông tin mạng dùng chung."""
    cidr_chuan = normalize_network(cidr_text)

    try:
        net = ipaddress.IPv4Network(cidr_chuan, strict=False)

        if net.prefixlen >= 31:
            first_ip = str(net.network_address)
            last_ip = str(net.broadcast_address)
            usable_hosts = net.num_addresses
        else:
            first_ip = str(net.network_address + 1)
            last_ip = str(net.broadcast_address - 1)
            usable_hosts = net.num_addresses - 2
        return SubnetResult(
            name = name,
            prefix = net.prefixlen,
            mask = str(net.netmask),
            network = str(net.network_address),
            broadcast = str(net.broadcast_address),
            first_ip = first_ip,
            last_ip = last_ip,
            usable_hosts = usable_hosts,
            wildcard = str(net.hostmask)
        )
    except ValueError:
        raise ValueError("Lỗi phân tích CIDR!")
