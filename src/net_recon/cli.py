from __future__ import annotations

import argparse
import json
from pathlib import Path

from .demo import build_demo_topology
from .renderer import render_topology
from .sniffer import sniff_topology


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="net-recon",
        description="Passive network reconnaissance tool that maps observed topology.",
    )
    parser.add_argument("-i", "--interface", help="Network interface to sniff.")
    parser.add_argument("-c", "--count", type=int, default=0, help="Number of packets to capture. 0 means unlimited.")
    parser.add_argument("-t", "--timeout", type=int, help="Stop capture after this many seconds.")
    parser.add_argument("--demo", action="store_true", help="Render sample data without sniffing packets.")
    parser.add_argument("--json", type=Path, help="Write topology data to a JSON file.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.demo:
        topology = build_demo_topology()
    else:
        topology = sniff_topology(interface=args.interface, count=args.count, timeout=args.timeout)

    print(render_topology(topology))

    if args.json:
        args.json.write_text(json.dumps(topology.to_dict(), indent=2), encoding="utf-8")
        print(f"\nWrote {args.json}")

    return 0
