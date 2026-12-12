"""Command-line entry point for the Heretic preflight adapter."""

from __future__ import annotations

import argparse
import json

from .probe import probe_heretic, result_as_dict


def main() -> int:
    parser = argparse.ArgumentParser(prog="fastlife-heretic")
    subparsers = parser.add_subparsers(dest="command", required=True)
    probe_parser = subparsers.add_parser(
        "probe",
        help="check the Heretic CLI without loading a model or starting a job",
    )
    probe_parser.add_argument("--executable", help="explicit Heretic executable path")
    probe_parser.add_argument("--timeout", type=float, default=15.0)
    probe_parser.add_argument("--json", action="store_true", help="emit JSON")
    args = parser.parse_args()

    if args.command == "probe":
        result = probe_heretic(args.executable, args.timeout)
        payload = result_as_dict(result)
        if args.json:
            print(json.dumps(payload, sort_keys=True))
        else:
            print(f"Heretic probe: {result.status}")
            print(result.detail)
        return 0 if result.status == "available" else 2

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
