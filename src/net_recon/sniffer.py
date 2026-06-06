from __future__ import annotations

from typing import Any

from .models import Topology


def classify_protocol(packet: Any) -> str:
    if packet.haslayer("ARP"):
        return "ARP"
    if packet.haslayer("DNS"):
        return "DNS"
    if packet.haslayer("TCP"):
        return "TCP"
    if packet.haslayer("UDP"):
        return "UDP"
    if packet.haslayer("ICMP"):
        return "ICMP"
    if packet.haslayer("IP"):
        return "IP"
    return packet.__class__.__name__.upper()


def observe_packet(topology: Topology, packet: Any) -> None:
    protocol = classify_protocol(packet)

    if packet.haslayer("ARP"):
        arp = packet.getlayer("ARP")
        source = getattr(arp, "psrc", None)
        target = getattr(arp, "pdst", None)
        source_mac = getattr(arp, "hwsrc", None)
        target_mac = getattr(arp, "hwdst", None)
        if source:
            topology.observe_host(source, protocol=protocol, mac=source_mac)
        if source and target and target != "0.0.0.0":
            topology.observe_link(source, target, protocol=protocol, source_mac=source_mac, target_mac=target_mac)
        return

    if packet.haslayer("IP"):
        ip = packet.getlayer("IP")
        source = getattr(ip, "src", None)
        target = getattr(ip, "dst", None)
        if source and target:
            topology.observe_link(source, target, protocol=protocol)


def sniff_topology(interface: str | None = None, count: int = 0, timeout: int | None = None) -> Topology:
    try:
        from scapy.all import sniff
    except ImportError as exc:
        raise RuntimeError(
            "Live capture requires Scapy. Install it with: pip install -e \".[capture]\""
        ) from exc

    topology = Topology()

    def on_packet(packet: Any) -> None:
        observe_packet(topology, packet)

    sniff(iface=interface, count=count, timeout=timeout, prn=on_packet, store=False)
    return topology
