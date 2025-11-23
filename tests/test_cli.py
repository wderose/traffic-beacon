"""Tests for the CLI module."""

from pathlib import Path

import pytest

from traffic_beacon.cli import main


def test_cli_single_result(log_file, capsys):
    exit_code = main(["-f", str(log_file), "-d", "2018-12-09"])
    output = capsys.readouterr().out.strip().splitlines()

    assert exit_code == 0
    assert output == ["AtY01aUfhg1K31C7"]


def test_cli_ties(log_file, capsys):
    exit_code = main(["-f", str(log_file), "-d", "2018-12-08"])
    output = set(capsys.readouterr().out.strip().splitlines())

    assert exit_code == 0
    assert output == {
        "SAZuXPGUrfbcn5UA",
        "4sMM2LxV07bPJzwf",
        "fbcn5UAVanZf6UtG",
    }


def test_cli_no_results(log_file, capsys):
    exit_code = main(["-f", str(log_file), "-d", "2018-12-10"])
    output = capsys.readouterr().out.strip()

    assert exit_code == 0
    assert output == "No cookies found for the specified date."


def test_cli_empty_file(tmp_path: Path, capsys):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("cookie,timestamp\n", encoding="utf-8")
    exit_code = main(["-f", str(empty_file), "-d", "2018-12-09"])
    output = capsys.readouterr().out.strip()

    assert exit_code == 0
    assert output == "No cookies found for the specified date."


def test_cli_invalid_file_returns_error(tmp_path: Path, capsys):
    invalid_file = tmp_path / "invalid.csv"
    invalid_file.write_text(
        "cookie,timestamp\nAtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00,extra\n",
        encoding="utf-8",
    )
    exit_code = main(["-f", str(invalid_file), "-d", "2018-12-09"])
    output = capsys.readouterr().out.strip()

    assert exit_code == 1
    assert "Invalid input" in output or "Invalid row" in output


def test_cli_nonexistent_file_returns_error(tmp_path: Path, capsys):
    nonexistent = tmp_path / "nonexistent.csv"
    exit_code = main(["-f", str(nonexistent), "-d", "2018-12-09"])
    output = capsys.readouterr().out.strip()

    assert exit_code == 1
    assert "File not found" in output


def test_cli_invalid_date_format_returns_error(log_file, capsys):
    exit_code = main(["-f", str(log_file), "-d", "2018/12/09"])
    output = capsys.readouterr().out.strip()

    assert exit_code == 1
    assert "Invalid input" in output or "Invalid date format" in output


def test_cli_missing_required_args(capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["-f", "file.csv"])
    assert exc_info.value.code == 2


def test_cli_verbose_flag(log_file, capsys):
    exit_code = main(["-f", str(log_file), "-d", "2018-12-09", "-v"])
    output = capsys.readouterr().out.strip().splitlines()

    assert exit_code == 0
    assert output == ["AtY01aUfhg1K31C7"]


def test_cli_unknown_argument_raises_error(log_file, capsys):
    with pytest.raises(SystemExit) as exc_info:
        main(["-f", str(log_file), "-d", "2018-12-09", "--unknown-arg"])
    assert exc_info.value.code == 2
