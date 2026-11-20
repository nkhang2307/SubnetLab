"""IPv4 address and subnet calculations."""

from ipaddress import IPv4Address

from src.core.models import SubnetResult
from src.core.validators import (
    validate_ipv4,
    validate_lan_prefix,
    validate_prefix,
    validate_subnet_mask,
)


def ipv4_to_int(ip):
    """Convert a dotted IPv4 address to its 32-bit integer value."""
    return int(IPv4Address(validate_ipv4(ip)))


def int_to_ipv4(value):
    """Convert an integer in the IPv4 range to dotted decimal."""
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= 0xFFFFFFFF:
        raise ValueError("IPv4 integer must be between 0 and 4294967295")
    return str(IPv4Address(value))


def get_address_class(ip):
    """Return the legacy class letter (A through E) for an IPv4 address."""
    first_octet = int(validate_ipv4(ip).split(".", 1)[0])
    if first_octet < 128:
        return "A"
    if first_octet < 192:
        return "B"
    if first_octet < 224:
        return "C"
    if first_octet < 240:
        return "D"
    return "E"


def _network_values(ip, prefix):
    address = ipv4_to_int(ip)
    prefix = validate_prefix(prefix)
    mask = (0xFFFFFFFF << (32 - prefix)) & 0xFFFFFFFF if prefix else 0
    network = address & mask
    broadcast = network | (0xFFFFFFFF ^ mask)
    return network, broadcast, mask


def calculate_network(ip, prefix):
    """Return the network address containing ``ip`` at ``prefix``."""
    network, _, _ = _network_values(ip, prefix)
    return int_to_ipv4(network)


def calculate_broadcast(ip, prefix):
    """Return the broadcast address for the network containing ``ip``."""
    _, broadcast, _ = _network_values(ip, prefix)
    return int_to_ipv4(broadcast)


def calculate_wildcard(mask):
    """Return the inverse of a contiguous IPv4 subnet mask."""
    mask_value = ipv4_to_int(validate_subnet_mask(mask))
    return int_to_ipv4(0xFFFFFFFF ^ mask_value)


def calculate_host_range(network, prefix):
    """Return first and last usable host addresses for a /0 through /30 LAN."""
    network_value, broadcast_value, _ = _network_values(network, validate_lan_prefix(prefix))
    return int_to_ipv4(network_value + 1), int_to_ipv4(broadcast_value - 1)


def calculate_usable_hosts(prefix):
    """Return usable host capacity for a conventional LAN prefix."""
    prefix = validate_lan_prefix(prefix)
    return (1 << (32 - prefix)) - 2


def calculate_ip_info(ip, prefix):
    """Build a SubnetResult describing the LAN containing an IPv4 address."""
    ip = validate_ipv4(ip)
    prefix = validate_lan_prefix(prefix)
    network, broadcast, mask = _network_values(ip, prefix)
    first_ip, last_ip = calculate_host_range(int_to_ipv4(network), prefix)
    return SubnetResult(
        name=ip,
        prefix=prefix,
        mask=int_to_ipv4(mask),
        network=int_to_ipv4(network),
        broadcast=int_to_ipv4(broadcast),
        first_ip=first_ip,
        last_ip=last_ip,
        usable_hosts=calculate_usable_hosts(prefix),
        wildcard=calculate_wildcard(int_to_ipv4(mask)),
    )
