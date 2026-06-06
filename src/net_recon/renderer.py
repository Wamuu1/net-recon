from __future__ import annotations

from .models import Topology


def format_protocols(protocols: set[str]) -> str:
    return ",".join(sorted(protocols)) if protocols else "-"


def render_topology(topology: Topology) -> str:
    lines: list[str] = ["Observed hosts"]

    if not topology.hosts:
        lines.append("  none")
    else:
        for host in sorted(topology.hosts.values(), key=lambda item: item.address):
            hostname = host.hostname or "-"
            mac = host.mac or "-"
            roles = ",".join(sorted(host.roles)) if host.roles else "-"
            protocols = format_protocols(host.protocols)
            lines.append(
                f"  {host.address:<16} {hostname:<18} mac={mac:<17} "
                f"roles={roles:<12} protocols={protocols} packets={host.packets}"
            )

    lines.append("")
    lines.append("Observed links")

    if not topology.links:
        lines.append("  none")
    else:
        for link in sorted(topology.links.values(), key=lambda item: (item.source, item.target)):
            protocols = format_protocols(link.protocols)
            lines.append(f"  {link.source} -> {link.target}    {protocols} packets={link.packets}")

    return "\n".join(lines)
