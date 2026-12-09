from ipaddress import IPv4Address


def validate_ipv4(ip):
    if not isinstance(ip, str):
        raise ValueError("IPv4 address must be text")
    try:
        return str(IPv4Address(ip.strip()))
    except (ValueError, AttributeError) as error:
        raise ValueError(f"Invalid IPv4 address: {ip!r}") from error


def validate_prefix(prefix):
    if isinstance(prefix, bool):
        raise ValueError("Prefix must be an integer from 0 to 32")
    try:
        value = int(prefix)
    except (TypeError, ValueError, OverflowError) as error:
        raise ValueError("Prefix must be an integer from 0 to 32") from error
    if isinstance(prefix, float):
        raise ValueError("Prefix must be an integer from 0 to 32")
    if isinstance(prefix, str):
        if str(value) != prefix.strip():
            raise ValueError("Prefix must be an integer from 0 to 32")
    elif prefix != value:
        raise ValueError("Prefix must be an integer from 0 to 32")
    if not 0 <= value <= 32:
        raise ValueError("Prefix must be from 0 to 32")
    return value


def validate_subnet_mask(mask):
    normalized = validate_ipv4(mask)
    value = int(IPv4Address(normalized))
    inverse = (~value) & 0xFFFFFFFF
    if inverse & (inverse + 1):
        raise ValueError(f"Subnet mask is not contiguous: {mask!r}")
    return normalized


def _validate_positive_integer(value, label):
    if isinstance(value, bool):
        raise ValueError(f"{label} must be a positive integer")
    if isinstance(value, str):
        if not value.strip().isdigit():
            raise ValueError(f"{label} must be a positive integer")
        value = int(value.strip())
    if not isinstance(value, int) or value <= 0:
        raise ValueError(f"{label} must be a positive integer")
    return value


def validate_host_count(hosts):
    return _validate_positive_integer(hosts, "Host count")


def validate_subnet_count(count):
    return _validate_positive_integer(count, "Subnet count")


def validate_lan_prefix(prefix):
    value = validate_prefix(prefix)
    if value > 30:
        raise ValueError("LAN prefixes /31 and /32 are not supported")
    return value
