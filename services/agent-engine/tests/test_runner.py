from __future__ import annotations

import asyncio
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastlife_agent_engine.runner import run_dsh_task


class HarnessRunnerTests(unittest.TestCase):
    def test_rejects_empty_task(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                asyncio.run(run_dsh_task("  ", directory))

    def test_rejects_missing_workspace(self):
        with self.assertRaises(FileNotFoundError):
            asyncio.run(run_dsh_task("inspect", "/definitely/not/a/real/workspace"))

    def test_requires_real_final_completion_event(self):
        with tempfile.TemporaryDirectory() as directory:
            executable = Path(directory) / "fake-dsh"
            executable.write_text(
                "#!/usr/bin/env python3\n"
                "import json, sys\n"
                "sys.stdin.read()\n"
                "print(json.dumps({'type':'session','sessionId':'test'}))\n"
                "print(json.dumps({'type':'final','reason':{'kind':'completed'}}))\n",
                encoding="utf-8",
            )
            executable.chmod(0o755)
            with patch("fastlife_agent_engine.runner.shutil.which", return_value=str(executable)):
                result = asyncio.run(run_dsh_task(
                    "run a harmless check", directory, executable="fake-dsh"
                ))
            self.assertEqual(result.status, "completed")
            self.assertEqual(result.events[-1]["reason"]["kind"], "completed")


if __name__ == "__main__":
    unittest.main()
