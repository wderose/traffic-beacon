"""Test fixtures."""

from pathlib import Path

import pytest

SAMPLE_LOG = """cookie,timestamp
AtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00
SAZuXPGUrfbcn5UA,2018-12-09T10:13:00+00:00
5UAVanZf6UtGyKVS,2018-12-09T07:25:00+00:00
AtY01aUfhg1K31C7,2018-12-09T06:19:00+00:00
SAZuXPGUrfbcn5UA,2018-12-08T22:03:00+00:00
4sMM2LxV07bPJzwf,2018-12-08T21:30:00+00:00
fbcn5UAVanZf6UtG,2018-12-08T09:30:00+00:00
4sMM2LxV07bPJzwf,2018-12-07T23:30:00+00:00
"""


@pytest.fixture
def sample_log() -> str:
    return SAMPLE_LOG


@pytest.fixture
def log_file(tmp_path: Path, sample_log: str) -> Path:
    p = tmp_path / "cookie_log.csv"
    p.write_text(sample_log, encoding="utf-8")
    return p
