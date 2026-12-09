from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class SubnetResult:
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
    name: str
    hosts: int


@dataclass
class VLSMResult:
    base_network: str
    allocated_subnets: list[SubnetResult] = field(default_factory=list)
    remaining_networks: list[str] = field(default_factory=list)
