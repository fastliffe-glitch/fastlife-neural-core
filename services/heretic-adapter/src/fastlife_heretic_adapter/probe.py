"""Non-invasive Heretic installation probe.

This module never loads model weights, starts a transformation, accesses the
network intentionally, or invokes a shell. It only asks the Heretic CLI for
its help text so the host can report whether the executable is callable.
"""

from __future__ import annotations

import shutil
import subprocess
from dataclasses import asdict, dataclass
from typing import Literal

ProbeStatus = Literal["available", "not_installed", "timed_out", "help_failed"]


@dataclass(frozen=True)
class ProbeResult:
    status: ProbeStatus
    executable: str | None
    return_code: int | None
    detail: str


def probe_heretic(
    executable: str | None = None,
    timeout_seconds: float = 15.0,
) -> ProbeResult:
    """Check that the Heretic CLI exists and responds to --help.

    A successful probe is not evidence that a GPU, model, datasets, or a
    complete transformation environment is available.
    """
    resolved = executable or shutil.which("heretic")
    if not resolved:
        return ProbeResult(
            status="not_installed",
            executable=None,
            return_code=None,
            detail="Heretic CLI was not found on PATH; no model work was attempted.",
        )

    try:
        completed = subprocess.run(
            [resolved, "--help"],
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout_seconds,
            check=False,
            shell=False,
        )
    except subprocess.TimeoutExpired:
        return ProbeResult(
            status="timed_out",
            executable=resolved,
            return_code=None,
            detail=f"Heretic --help exceeded the {timeout_seconds:g}s probe timeout.",
        )
    except OSError as error:
        return ProbeResult(
            status="help_failed",
            executable=resolved,
            return_code=None,
            detail=f"Heretic could not be started: {type(error).__name__}.",
        )

    if completed.returncode == 0:
        return ProbeResult(
            status="available",
            executable=resolved,
            return_code=0,
            detail="Heretic CLI responded to --help; model execution was not tested.",
        )

    return ProbeResult(
        status="help_failed",
        executable=resolved,
        return_code=completed.returncode,
        detail="Heretic CLI returned a non-zero status for --help.",
    )


def result_as_dict(result: ProbeResult) -> dict[str, object]:
    return asdict(result)
