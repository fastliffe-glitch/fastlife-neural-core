from __future__ import annotations

import subprocess
import unittest
from unittest.mock import patch

from fastlife_heretic_adapter.probe import probe_heretic


class HereticProbeTests(unittest.TestCase):
    @patch("fastlife_heretic_adapter.probe.shutil.which", return_value=None)
    def test_missing_executable_is_reported_without_execution(self, _which):
        result = probe_heretic()
        self.assertEqual(result.status, "not_installed")
        self.assertIsNone(result.executable)

    @patch("fastlife_heretic_adapter.probe.subprocess.run")
    @patch("fastlife_heretic_adapter.probe.shutil.which", return_value="/usr/bin/heretic")
    def test_available_cli_uses_help_without_shell(self, _which, run):
        run.return_value = subprocess.CompletedProcess(
            args=["/usr/bin/heretic", "--help"],
            returncode=0,
            stdout="usage: heretic [options]",
        )
        result = probe_heretic()
        self.assertEqual(result.status, "available")
        args, kwargs = run.call_args
        self.assertEqual(args[0], ["/usr/bin/heretic", "--help"])
        self.assertIs(kwargs["shell"], False)
        self.assertEqual(kwargs["stdin"], subprocess.DEVNULL)

    @patch("fastlife_heretic_adapter.probe.subprocess.run", side_effect=subprocess.TimeoutExpired("heretic", 1))
    @patch("fastlife_heretic_adapter.probe.shutil.which", return_value="/usr/bin/heretic")
    def test_timeout_is_reported(self, _which, _run):
        result = probe_heretic(timeout_seconds=1)
        self.assertEqual(result.status, "timed_out")


if __name__ == "__main__":
    unittest.main()
