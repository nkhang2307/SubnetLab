"""Cấu trúc dữ liệu dùng chung giữa thuật toán, giao diện và xuất file.

Phụ trách: TV1. Chỉ dùng thư viện chuẩn của Python.

Các model lưu dữ liệu đã được kiểm tra và tính toán ở các module core khác.
Địa chỉ IPv4 và subnet mask được lưu dưới dạng chuỗi có dấu chấm;
mạng CIDR được lưu dưới dạng chuỗi như "192.168.1.0/24".
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SubnetResult:
    """Thông tin một mạng, dùng chung cho bảng kết quả và bộ xuất file.

    name: Tên mạng hoặc phòng ban.
    prefix: Độ dài prefix, ví dụ 24 tương ứng /24.
    mask: Subnet mask, ví dụ "255.255.255.0".
    network: Địa chỉ mạng, không kèm prefix.
    broadcast: Địa chỉ quảng bá của mạng.
    first_ip, last_ip: Địa chỉ host đầu tiên và cuối cùng dùng được.
    usable_hosts: Sức chứa host của subnet, không phải nhu cầu host yêu cầu.
    wildcard: Wildcard mask; để trống nếu chưa được tính.
    """

    name: str
    prefix: int
    mask: str
    network: str
    broadcast: str
    first_ip: str
    last_ip: str
    usable_hosts: int
    wildcard: str = ""


@dataclass
class HostRequirement:
    """Đầu vào VLSM: tên phòng ban và số host cần cấp.

    hosts là nhu cầu thực tế; phần thuật toán sẽ tính thêm địa chỉ network,
    broadcast và làm tròn lên kích thước khối địa chỉ phù hợp.
    """

    name: str
    hosts: int


@dataclass
class VLSMResult:
    """Kết quả cấp phát VLSM.

    base_network: Mạng gốc đã chuẩn hóa theo dạng CIDR.
    allocated_subnets: Các mạng đã cấp phát, mỗi mạng là một SubnetResult.
    remaining_networks: Các khối CIDR còn trống, ví dụ "192.168.1.224/27".
    """

    base_network: str
    allocated_subnets: list[SubnetResult] = field(default_factory=list)
    remaining_networks: list[str] = field(default_factory=list)
