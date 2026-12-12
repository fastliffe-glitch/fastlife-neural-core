"""Minimal command-line wrapper for a single supervised DSH task."""

from __future__ import annotations

import argparse
import asyncio
import json

from .runner import result_as_dict, run_dsh_task


def main() -> int:
    parser = argparse.ArgumentParser(prog="fastlife-agent")
    parser.add_argument("--workspace", required=True)
    parser.add_argument("--task", required=True)
    parser.add_argument("--executable", default="dsh")
    parser.add_argument("--timeout", type=float, default=1800.0)
    args = parser.parse_args()

    try:
        result = asyncio.run(run_dsh_task(
            task=args.task, workspace=args.workspace,
            executable=args.executable, timeout_seconds=args.timeout,
        ))
    except (ValueError, FileNotFoundError, OSError) as error:
        print(json.dumps({"status": "failed", "error": str(error)}))
        return 2

    print(json.dumps(result_as_dict(result), ensure_ascii=False))
    return 0 if result.status == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
