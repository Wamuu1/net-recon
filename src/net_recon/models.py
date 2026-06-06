from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Iterable


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


@dataclass(slots=True)
class Host:
    address: str
    mac: str | None = None
    hostname: str | None = None
    roles: set[str] = field(default_factory=set)
    protocols: set[str] = field(default_factory=set)
    first_seen: str = field(default_factory=utc_now)
    last_seen: str = field(default_factory=utc_now)
    packets: int = 0

    def observe(self, protocol: str | None = None, mac: str | None = None) -> None:
        self.packets += 1
        self.last_seen = utc_now()
        if protocol:
            self.protocols.add(protocol)
        if mac and not self.mac:
            self.mac = mac

    def to_dict(self) -> dict[str, object]:
        return {
            "address": self.address,
            "mac": self.mac,
            "hostname": self.hostname,
            "roles": sorted(self.roles),
            "protocols": sorted(self.protocols),
            "first_seen": self.first_seen,
            "last_seen": self.last_seen,
            "packets": self.packets,
        }


@dataclass(slots=True)
class Link:
    source: str
    target: str
    protocols: set[str] = field(default_factory=set)
    packets: int = 0
    first_seen: str = field(default_factory=utc_now)
    last_seen: str = field(default_factory=utc_now)

    def observe(self, protocol: str | None = None) -> None:
        self.packets += 1
        self.last_seen = utc_now()
        if protocol:
            self.protocols.add(protocol)

    def to_dict(self) -> dict[str, object]:
        return {
            "source": self.source,
            "target": self.target,
            "protocols": sorted(self.protocols),
            "packets": self.packets,
            "first_seen": self.first_seen,
            "last_seen": self.last_seen,
        }


class Topology:
    def __init__(self) -> None:
        self.hosts: dict[str, Host] = {}
        self.links: dict[tuple[str, str], Link] = {}

    def observe_host(
        self,
        address: str,
        *,
        protocol: str | None = None,
        mac: str | None = None,
        role: str | None = None,
        hostname: str | None = None,
    ) -> Host:
        host = self.hosts.get(address)
        if host is None:
            host = Host(address=address, mac=mac, hostname=hostname)
            self.hosts[address] = host
        elif hostname and not host.hostname:
            host.hostname = hostname

        host.observe(protocol=protocol, mac=mac)
        if role:
            host.roles.add(role)
        return host

    def observe_link(
        self,
        source: str,
        target: str,
        *,
        protocol: str | None = None,
        source_mac: str | None = None,
        target_mac: str | None = None,
    ) -> Link:
        self.observe_host(source, protocol=protocol, mac=source_mac)
        self.observe_host(target, protocol=protocol, mac=target_mac)

        key = (source, target)
        link = self.links.get(key)
        if link is None:
            link = Link(source=source, target=target)
            self.links[key] = link
        link.observe(protocol=protocol)
        return link

    def extend(self, observations: Iterable[tuple[str, str, str]]) -> None:
        for source, target, protocol in observations:
            self.observe_link(source, target, protocol=protocol)

    def to_dict(self) -> dict[str, object]:
        return {
            "hosts": [host.to_dict() for host in sorted(self.hosts.values(), key=lambda item: item.address)],
            "links": [
                link.to_dict()
                for link in sorted(self.links.values(), key=lambda item: (item.source, item.target))
            ],
        }
