"""Split an IPv4 network into equal-sized LAN subnets (FLSM)."""

from ipaddress import IPv4Network
from itertools import islice

from src.core.ip_calculator import calculate_ip_info
from src.core.validators import validate_host_count, validate_lan_prefix, validate_subnet_count


def _parse_network(base_network):
    if not isinstance(base_network, str):
        raise ValueError("Base network must be IPv4 in CIDR notation")
    try:
        return IPv4Network(base_network.strip(), strict=False)
    except (ValueError, AttributeError) as error:
        raise ValueError(f"Invalid IPv4 network: {base_network!r}") from error


def calculate_prefix_for_subnets(base_prefix, subnet_count):
    """Return the smallest LAN prefix that can provide the requested count."""
    base_prefix = validate_lan_prefix(base_prefix)
    subnet_count = validate_subnet_count(subnet_count)
    extra_bits = (subnet_count - 1).bit_length()
    new_prefix = base_prefix + extra_bits
    return validate_lan_prefix(new_prefix)


def calculate_prefix_for_hosts(host_count):
    """Return the smallest conventional LAN prefix that fits ``host_count``."""
    host_count = validate_host_count(host_count)
    for prefix in range(30, -1, -1):
        if (1 << (32 - prefix)) - 2 >= host_count:
            return prefix
    raise ValueError("Host requirement cannot fit in an IPv4 LAN")


def check_subnet_capacity(base_network, new_prefix, subnet_count):
    """Return whether a base network can hold the requested LAN subnets."""
    network = _parse_network(base_network)
    new_prefix = validate_lan_prefix(new_prefix)
    subnet_count = validate_subnet_count(subnet_count)
    if new_prefix < network.prefixlen:
        return False
    return (1 << (new_prefix - network.prefixlen)) >= subnet_count


def _build_subnets(network, new_prefix, count):
    if not check_subnet_capacity(str(network), new_prefix, count):
        raise ValueError("Base network does not have enough address space")
    return [
        calculate_ip_info(str(subnet.network_address), subnet.prefixlen)
        for subnet in islice(network.subnets(new_prefix=new_prefix), count)
    ]


def split_by_subnet_count(base_network, subnet_count):
    """Split a base network into the requested number of equal LAN subnets."""
    network = _parse_network(base_network)
    subnet_count = validate_subnet_count(subnet_count)
    new_prefix = calculate_prefix_for_subnets(network.prefixlen, subnet_count)
    return _build_subnets(network, new_prefix, subnet_count)


def split_by_host_count(base_network, host_count):
    """Split a base network into equal LAN subnets fitting each host count."""
    network = _parse_network(base_network)
    host_count = validate_host_count(host_count)
    new_prefix = calculate_prefix_for_hosts(host_count)
    if new_prefix < network.prefixlen:
        raise ValueError("Requested host capacity is larger than the base network")
    subnet_count = 1 << (new_prefix - network.prefixlen)
    return _build_subnets(network, new_prefix, subnet_count)
