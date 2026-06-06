from net_recon.demo import build_demo_topology
from net_recon.models import Topology
from net_recon.renderer import render_topology


def test_observe_link_creates_hosts_and_link() -> None:
    topology = Topology()

    topology.observe_link("10.0.0.10", "10.0.0.1", protocol="DNS")
    topology.observe_link("10.0.0.10", "10.0.0.1", protocol="HTTPS")

    assert set(topology.hosts) == {"10.0.0.10", "10.0.0.1"}
    assert topology.hosts["10.0.0.10"].packets == 2
    assert topology.links[("10.0.0.10", "10.0.0.1")].packets == 2
    assert topology.links[("10.0.0.10", "10.0.0.1")].protocols == {"DNS", "HTTPS"}


def test_topology_serializes_sorted_protocols() -> None:
    topology = Topology()
    topology.observe_host("10.0.0.1", protocol="UDP", role="gateway")
    topology.observe_host("10.0.0.1", protocol="ARP")

    data = topology.to_dict()

    assert data["hosts"][0]["roles"] == ["gateway"]
    assert data["hosts"][0]["protocols"] == ["ARP", "UDP"]


def test_demo_topology_renders_hosts_and_links() -> None:
    output = render_topology(build_demo_topology())

    assert "Observed hosts" in output
    assert "192.168.1.1" in output
    assert "Observed links" in output
    assert "192.168.1.24 -> 192.168.1.52" in output
