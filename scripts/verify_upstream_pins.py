#!/usr/bin/env python3
"""Verify pinned upstream submodules against UPSTREAM.lock.json."""
from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    lock_path = ROOT / "UPSTREAM.lock.json"
    if not lock_path.is_file():
        print("ERROR: UPSTREAM.lock.json is missing", file=sys.stderr)
        return 1

    lock = json.loads(lock_path.read_text(encoding="utf-8"))
    failures: list[str] = []

    for source in lock.get("sources", []):
        name = source.get("name", "unnamed")
        path = ROOT / source["local_path"]
        expected = source["commit"]

        if not path.exists():
            failures.append(f"{name}: submodule path missing: {source['local_path']}")
            continue

        try:
            actual = subprocess.check_output(
                ["git", "-C", str(path), "rev-parse", "HEAD"],
                text=True,
                stderr=subprocess.STDOUT,
            ).strip()
        except subprocess.CalledProcessError as exc:
            failures.append(f"{name}: cannot read submodule HEAD: {exc.output.strip()}")
            continue

        if actual != expected:
            failures.append(f"{name}: expected {expected}, found {actual}")
        else:
            print(f"OK: {name} pinned at {actual}")

    if failures:
        for failure in failures:
            print(f"ERROR: {failure}", file=sys.stderr)
        return 1

    print("All upstream submodules match UPSTREAM.lock.json.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
