"""Supervised adapter for DeepSeek Harness's documented headless CLI."""

from __future__ import annotations

import asyncio
import json
import shutil
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Literal

RunStatus = Literal["completed", "failed", "timed_out", "invalid_output"]


@dataclass(frozen=True)
class DshRunResult:
    status: RunStatus
    return_code: int | None
    events: list[dict[str, Any]]
    stderr_excerpt: str


async def run_dsh_task(
    task: str,
    workspace: str | Path,
    executable: str = "dsh",
    timeout_seconds: float = 1800.0,
) -> DshRunResult:
    """Run one headless task in one workspace; never auto-approve tool calls."""
    if not task.strip():
        raise ValueError("task must not be empty")
    if len(task) > 100_000:
        raise ValueError("task exceeds the 100000-character limit")

    root = Path(workspace).expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError("workspace must be an existing directory")

    binary = shutil.which(executable)
    if binary is None:
        raise FileNotFoundError(f"DeepSeek Harness executable not found: {executable}")

    command = [
        binary, "--profile", "headless",
        "--permission-mode", "workspace-write",
        "--approval-policy", "ask", "--json", "-",
    ]
    process = await asyncio.create_subprocess_exec(
        *command,
        cwd=str(root),
        stdin=asyncio.subprocess.PIPE,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE,
    )
    try:
        stdout, stderr = await asyncio.wait_for(
            process.communicate(task.encode("utf-8")),
            timeout=timeout_seconds,
        )
    except TimeoutError:
        process.kill()
        await process.wait()
        return DshRunResult(
            status="timed_out", return_code=None, events=[],
            stderr_excerpt="DeepSeek Harness exceeded the configured time limit.",
        )

    if len(stdout) > 8 * 1024 * 1024:
        return DshRunResult(
            status="invalid_output", return_code=process.returncode, events=[],
            stderr_excerpt="The event stream exceeded the 8 MiB adapter limit.",
        )

    events: list[dict[str, Any]] = []
    try:
        for line in stdout.splitlines():
            if not line.strip():
                continue
            event = json.loads(line)
            if not isinstance(event, dict) or not isinstance(event.get("type"), str):
                raise ValueError("event must be a JSON object with a type")
            events.append(event)
    except (json.JSONDecodeError, ValueError):
        return DshRunResult(
            status="invalid_output", return_code=process.returncode, events=events,
            stderr_excerpt="DeepSeek Harness returned a malformed JSON event stream.",
        )

    final_event = next((event for event in reversed(events) if event.get("type") == "final"), None)
    reason = final_event.get("reason") if final_event else None
    completed = (
        process.returncode == 0
        and isinstance(reason, dict)
        and reason.get("kind") == "completed"
    )
    return DshRunResult(
        status="completed" if completed else "failed",
        return_code=process.returncode,
        events=events,
        stderr_excerpt=stderr.decode("utf-8", errors="replace")[-4000:],
    )


def result_as_dict(result: DshRunResult) -> dict[str, Any]:
    return asdict(result)
