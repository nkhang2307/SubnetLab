"""Tự lập trình thuật toán cấp phát VLSM.

Phụ trách: TV2. Đây là code khung, chưa triển khai.
"""
import ipaddress
import math
from src.core.models import SubnetResult, HostRequirement, VLSMResult

def calculate_required_block_size(host_count):
    """Tính kích thước khối địa chỉ đáp ứng nhu cầu host LAN."""
    if host_count < 1:
        raise ValueError("Số host phải lớn hơn 0!")

    can = host_count + 2

    block_size = 1
    while block_size < can:
        block_size *= 2

    return block_size


def sort_host_requirements(requirements):
    """Sắp xếp HostRequirement theo nhu cầu host giảm dần."""
    return sorted(requirements, key=lambda r: r.hosts, reverse=True)


def check_capacity(base_network, requirements):
    """Kiểm tra mạng gốc đủ địa chỉ cho các khối cần cấp."""
    tong_can = sum(calculate_required_block_size(r.hosts) for r in requirements)
    tong_co = base_network.num_addresses

    if tong_can > tong_co:
        raise ValueError(f"Không đủ địa chỉ để cấp! Cần {tong_can} địa chỉ, mạng gốc chỉ có {tong_co}.")

def align_network_address(address, block_size):
    """Căn địa chỉ bắt đầu theo biên của khối subnet."""
    so = int(address)
    if so % block_size == 0:
        return address
    so_can = (so // block_size + 1) * block_size
    return ipaddress.IPv4Address(so_can)


def check_overlap(subnets):
    """Kiểm tra các mạng con có chồng lấn hay không."""
    for i in range(len(subnets)):
        for j in range(i + 1, len(subnets)):
            net_i = ipaddress.IPv4Network(f"{subnets[i].network}/{subnets[i].prefix}")
            net_j = ipaddress.IPv4Network(f"{subnets[j].network}/{subnets[j].prefix}")
            if net_i.overlaps(net_j):
                raise RuntimeError(f"Chồng lấn địa chỉ: {net_i} và {net_j}")


def find_remaining_networks(base_network, allocated_subnets):
    """Xác định các khối CIDR còn trống trong mạng gốc."""
    if not allocated_subnets:
        return [base_network]

    da_cap = sorted((ipaddress.IPv4Network(f"{s.network}/{s.prefix}") for s in allocated_subnets),key=lambda n: int(n.network_address),)
    
    con_tro = int(base_network.network_address)
    cuoi_mang = int(base_network.broadcast_address)
    con_trong = []

    for net in da_cap:
        bat_dau = int(net.network_address)
        if bat_dau > con_tro:
            con_trong.extend(
                ipaddress.summarize_address_range(
                    ipaddress.IPv4Address(con_tro),
                    ipaddress.IPv4Address(bat_dau - 1),
                )
            )
        con_tro = max(con_tro, int(net.broadcast_address) + 1)

    if con_tro <= cuoi_mang:
        con_trong.extend(
            ipaddress.summarize_address_range(
                ipaddress.IPv4Address(con_tro),
                ipaddress.IPv4Address(cuoi_mang),
            )
        )

    return con_trong


def allocate_vlsm(base_network, requirements):
    """Cấp phát từng subnet và trả VLSMResult; báo lỗi nếu thiếu địa chỉ."""
    if not requirements:
        raise ValueError("Chưa nhập nhu cầu host nào!")

    rq_da_sap_xep = sort_host_requirements(requirements)

    check_capacity(base_network, rq_da_sap_xep)

    con_tro = base_network.network_address
    cuoi_mang = int(base_network.broadcast_address)
    da_cap = []

    for r in rq_da_sap_xep:
        block_size = calculate_required_block_size(r.hosts)
        prefix = 32 - int(math.log2(block_size))
        
        if con_tro is None:
            raise ValueError(f"Không đủ địa chỉ để cấp!")

        try:
            con_tro = align_network_address(con_tro, block_size)
        except ipaddress.AddressValueError:
            raise ValueError(f"Không đủ địa chỉ để cấp!")

        if int(con_tro) + block_size - 1 > cuoi_mang:
            raise ValueError(f"Không đủ địa chỉ để cấp!")

        net = ipaddress.IPv4Network(f"{con_tro}/{prefix}")
        usable = net.num_addresses - 2

        da_cap.append(SubnetResult(
            name = r.name,
            prefix = prefix,
            mask = str(net.netmask),
            network = str(net.network_address),
            broadcast = str(net.broadcast_address),
            first_ip = str(net.network_address + 1),
            last_ip = str(net.broadcast_address - 1),
            usable_hosts = usable,
            wildcard = str(net.hostmask),
        ))

        tiep_theo = int(con_tro) + block_size
        if tiep_theo < 2**32:
            con_tro = ipaddress.IPv4Address(tiep_theo)
        else:
            con_tro = None

    mang_trong = find_remaining_networks(base_network, da_cap)

    con_trong = []
    for i, net in enumerate(mang_trong, start = 1):
        ten = "Còn trống" if len(mang_trong) == 1 else f"Còn trống {i}"
        co_host = net.prefixlen < 31
        con_trong.append(SubnetResult(
            name = ten,
            prefix = net.prefixlen,
            mask = str(net.netmask),
            network = str(net.network_address),
            broadcast = str(net.broadcast_address),
            first_ip = str(net.network_address + 1) if co_host else "N/A",
            last_ip = str(net.broadcast_address - 1) if co_host else "N/A",
            usable_hosts = net.num_addresses - 2 if co_host else 0,
            wildcard = str(net.hostmask),
        ))

    check_overlap(da_cap + con_trong)

    co_host = base_network.prefixlen < 31
    return VLSMResult(
        base_network = SubnetResult(
            name = "Mạng gốc",
            prefix = base_network.prefixlen,
            mask = str(base_network.netmask),
            network = str(base_network.network_address),
            broadcast = str(base_network.broadcast_address),
            first_ip = str(base_network.network_address + 1) if co_host else "N/A",
            last_ip = str(base_network.broadcast_address - 1) if co_host else "N/A",
            usable_hosts = base_network.num_addresses - 2 if co_host else 0,
            wildcard = str(base_network.hostmask),
        ),
        allocated_subnets = da_cap,
        remaining_networks = con_trong,
    )
