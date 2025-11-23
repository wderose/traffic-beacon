"""Tests for the log analyzer module."""

from pathlib import Path

import pytest

from traffic_beacon.log_analyzer import most_active_cookies


def test_most_active_cookie_single_result(log_file: Path):
    result = most_active_cookies(str(log_file), "2018-12-09")
    assert result == ["AtY01aUfhg1K31C7"]


def test_most_active_cookie_ties(log_file: Path):
    result = most_active_cookies(str(log_file), "2018-12-08")
    assert set(result) == {
        "SAZuXPGUrfbcn5UA",
        "4sMM2LxV07bPJzwf",
        "fbcn5UAVanZf6UtG",
    }


def test_no_cookies_for_date_returns_empty_list(log_file: Path):
    result = most_active_cookies(str(log_file), "2018-12-10")
    assert result == []


def test_completely_empty_file_raises_error(tmp_path: Path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("", encoding="utf-8")
    with pytest.raises(ValueError, match="File is empty or missing header row"):
        most_active_cookies(str(empty_file), "2018-12-09")


def test_empty_file_returns_empty_list(tmp_path: Path):
    empty_file = tmp_path / "empty.csv"
    empty_file.write_text("cookie,timestamp\n", encoding="utf-8")
    result = most_active_cookies(str(empty_file), "2018-12-09")
    assert result == []


def test_file_without_header_raises_error(tmp_path: Path):
    no_header = tmp_path / "no_header.csv"
    no_header.write_text(
        "AtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="Invalid header.*Expected 'cookie,timestamp'"):
        most_active_cookies(str(no_header), "2018-12-09")


def test_file_with_wrong_header_names_raises_error(tmp_path: Path):
    wrong_header = tmp_path / "wrong_header.csv"
    wrong_header.write_text(
        "id,time\nAtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00\n", encoding="utf-8"
    )
    with pytest.raises(ValueError, match="Invalid header.*Expected 'cookie,timestamp'"):
        most_active_cookies(str(wrong_header), "2018-12-09")


def test_file_with_wrong_header_order_raises_error(tmp_path: Path):
    wrong_order = tmp_path / "wrong_order.csv"
    wrong_order.write_text(
        "timestamp,cookie\n2018-12-09T14:19:00+00:00,AtY01aUfhg1K31C7\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Invalid header.*Expected 'cookie,timestamp'"):
        most_active_cookies(str(wrong_order), "2018-12-09")


def test_file_with_wrong_number_of_header_columns_raises_error(tmp_path: Path):
    wrong_cols = tmp_path / "wrong_cols.csv"
    wrong_cols.write_text(
        "cookie,timestamp,extra\nAtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00,data\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Invalid header.*Expected 2 columns"):
        most_active_cookies(str(wrong_cols), "2018-12-09")


def test_file_with_case_insensitive_header_works(tmp_path: Path):
    case_header = tmp_path / "case_header.csv"
    case_header.write_text(
        "COOKIE,Timestamp\nAtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(case_header), "2018-12-09")
    assert result == ["AtY01aUfhg1K31C7"]


def test_invalid_row_format_raises_error(tmp_path: Path):
    invalid_file = tmp_path / "invalid.csv"
    invalid_file.write_text(
        "cookie,timestamp\nAtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00,extra\n",
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match="Invalid row.*Expected 2 columns"):
        most_active_cookies(str(invalid_file), "2018-12-09")


def test_row_with_too_few_columns_raises_error(tmp_path: Path):
    invalid_file = tmp_path / "invalid.csv"
    invalid_file.write_text("cookie,timestamp\nAtY01aUfhg1K31C7\n", encoding="utf-8")
    with pytest.raises(ValueError, match="Invalid row.*Expected 2 columns"):
        most_active_cookies(str(invalid_file), "2018-12-09")


def test_empty_row_is_skipped(tmp_path: Path):
    file_with_empty_row = tmp_path / "empty_row.csv"
    file_with_empty_row.write_text(
        "cookie,timestamp\nAtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00\n\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(file_with_empty_row), "2018-12-09")
    assert result == ["AtY01aUfhg1K31C7"]


def test_invalid_date_format_raises_error(log_file: Path):
    with pytest.raises(ValueError, match="Invalid date format"):
        most_active_cookies(str(log_file), "2018/12/09")


def test_invalid_date_string_raises_error(log_file: Path):
    with pytest.raises(ValueError, match="Invalid date format"):
        most_active_cookies(str(log_file), "not-a-date")


def test_nonexistent_file_raises_file_not_found(tmp_path: Path):
    nonexistent = tmp_path / "nonexistent.csv"
    with pytest.raises(FileNotFoundError):
        most_active_cookies(str(nonexistent), "2018-12-09")


def test_file_with_no_matching_dates_returns_empty_list(tmp_path: Path):
    file_with_data = tmp_path / "other_date.csv"
    file_with_data.write_text(
        "cookie,timestamp\nAtY01aUfhg1K31C7,2019-01-01T14:19:00+00:00\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(file_with_data), "2018-12-09")
    assert result == []


def test_single_cookie_single_occurrence(log_file: Path):
    result = most_active_cookies(str(log_file), "2018-12-07")
    assert result == ["4sMM2LxV07bPJzwf"]


def test_date_matching_precise_not_partial(tmp_path: Path):
    file_with_similar_dates = tmp_path / "similar_dates.csv"
    file_with_similar_dates.write_text(
        "cookie,timestamp\n"
        "cookie1,2018-12-09T14:19:00+00:00\n"
        "cookie2,2018-12-091T14:19:00+00:00\n"
        "cookie3,2018-12-09xyzT14:19:00+00:00\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(file_with_similar_dates), "2018-12-09")
    assert result == ["cookie1"]


def test_empty_cookie_is_skipped(tmp_path: Path):
    file_with_empty_cookie = tmp_path / "empty_cookie.csv"
    file_with_empty_cookie.write_text(
        "cookie,timestamp\n"
        "  ,2018-12-09T14:19:00+00:00\n"
        "valid_cookie,2018-12-09T15:19:00+00:00\n"
        ",2018-12-09T16:19:00+00:00\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(file_with_empty_cookie), "2018-12-09")
    assert result == ["valid_cookie"]


def test_malformed_timestamp_is_skipped(tmp_path: Path):
    file_with_malformed = tmp_path / "malformed.csv"
    file_with_malformed.write_text(
        "cookie,timestamp\n"
        "cookie1,2018-12-09T14:19:00+00:00\n"
        "cookie2,2018-12-0914:19:00+00:00\n"
        "cookie3,2018-12-09xyzT14:19:00+00:00\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(file_with_malformed), "2018-12-09")
    assert result == ["cookie1"]


def test_very_long_cookie_name(tmp_path: Path):
    long_cookie = "A" * 1000
    file_with_long_cookie = tmp_path / "long_cookie.csv"
    file_with_long_cookie.write_text(
        f"cookie,timestamp\n{long_cookie},2018-12-09T14:19:00+00:00\n",
        encoding="utf-8",
    )
    result = most_active_cookies(str(file_with_long_cookie), "2018-12-09")
    assert result == [long_cookie]
