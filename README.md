# net-recon

Passive network reconnaissance tool. Sniffs and maps network topology in real time.

`net-recon` observes packets on a local interface, extracts hosts and communication edges, and renders a compact topology view in the terminal. It is designed for lab networks, blue-team inventory work, and quick situational awareness.

> Use only on networks you own or have explicit permission to monitor.

## Features

- Passive host discovery from ARP, IP, TCP, UDP, and ICMP traffic
- Real-time topology map with host roles and observed protocols
- JSON export for automation and reporting
- Demo mode that works without packet-capture privileges
- Small Python package with a tested core model

## Install

```powershell
git clone https://github.com/your-username/net-recon.git
cd net-recon
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e ".[capture,dev]"
```

Packet capture requires elevated privileges on most systems.

On Windows, install [Npcap](https://npcap.com/) before using live capture.

## Usage

Run a safe demo:

```powershell
net-recon --demo
```

Sniff a live interface:

```powershell
net-recon --interface Ethernet --count 100
```

Write results to JSON:

```powershell
net-recon --demo --json topology.json
```

Show all options:

```powershell
net-recon --help
```

## Output

```text
Observed hosts
  192.168.1.1      gateway.local       mac=aa:bb:cc:00:00:01 roles=gateway protocols=ARP,DNS
  192.168.1.24     workstation         mac=aa:bb:cc:00:00:24 roles=client protocols=ARP,DNS,HTTPS

Observed links
  192.168.1.24 -> 192.168.1.1    DNS,HTTPS packets=8
```

## Development

```powershell
pip install -e ".[dev]"
pytest
python -m net_recon --demo
```

## Project Status

This is an early project scaffold intended to be easy to extend. Good next additions include richer protocol classification, pcap input support, and a web topology view.

## License

MIT. See [LICENSE](LICENSE).
