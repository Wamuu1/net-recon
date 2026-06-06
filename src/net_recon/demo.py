from __future__ import annotations

from .models import Topology


def build_demo_topology() -> Topology:
    topology = Topology()
    topology.observe_host(
        "192.168.1.1",
        mac="aa:bb:cc:00:00:01",
        hostname="gateway.local",
        role="gateway",
        protocol="ARP",
    )
    topology.observe_host(
        "192.168.1.24",
        mac="aa:bb:cc:00:00:24",
        hostname="workstation",
        role="client",
        protocol="ARP",
    )
    topology.observe_host(
        "192.168.1.52",
        mac="aa:bb:cc:00:00:52",
        hostname="nas",
        role="server",
        protocol="SMB",
    )

    for protocol in ("DNS", "HTTPS", "HTTPS", "NTP"):
        topology.observe_link("192.168.1.24", "192.168.1.1", protocol=protocol)
    for protocol in ("SMB", "SMB", "MDNS"):
        topology.observe_link("192.168.1.24", "192.168.1.52", protocol=protocol)
    return topology
