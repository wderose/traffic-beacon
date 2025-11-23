"""Integration tests for the traffic-beacon executable."""

import subprocess
import sys
from pathlib import Path


def test_executable_help():
    result = subprocess.run(
        [sys.executable, "traffic-beacon", "--help"],
        capture_output=True,
        text=True,
        cwd=Path(__file__).parent.parent,
    )
    assert result.returncode == 0
    assert "Find the most active cookie" in result.stdout


def test_executable_basic_usage(log_file):
    result = subprocess.run(
        [
            sys.executable,
            "traffic-beacon",
            "-f",
            str(log_file),
            "-d",
            "2018-12-09",
        ],
        capture_output=True,
        text=True,
        cwd=Path(__file__).parent.parent,
    )
    assert result.returncode == 0
    assert "AtY01aUfhg1K31C7" in result.stdout
