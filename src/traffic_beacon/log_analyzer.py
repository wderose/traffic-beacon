"""Log analyzer module."""

import csv
import datetime
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Union

PathLike = Union[str, Path]

MAX_COOKIE_LENGTH = 4096  # 4KB limit for cookie values


def validate_date(date_str: str) -> datetime.date:
    """Validate and normalize a date string in YYYY-MM-DD format."""
    try:
        dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    except ValueError as exc:
        raise ValueError(
            f"Invalid date format: {date_str!r}. Expected YYYY-MM-DD"
        ) from exc
    return dt.date()


def timestamp_matches_date(timestamp: str, date_str: str) -> bool:
    if not timestamp.startswith(date_str):
        return False
    if len(timestamp) == len(date_str):
        return True
    return timestamp[len(date_str)] == "T"


def iter_rows_stream(path: PathLike) -> Iterable[Dict[str, str]]:
    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.reader(f)
        header = next(reader, None)

        if header is None:
            raise ValueError("File is empty or missing header row.")
        if len(header) != 2:
            raise ValueError(
                f"Invalid header: {header!r}. Expected 2 columns: cookie,timestamp."
            )
        if header[0].lower() != "cookie" or header[1].lower() != "timestamp":
            raise ValueError(
                f"Invalid header: {header!r}. Expected 'cookie,timestamp'."
            )

        for row in reader:
            if not row:
                continue  # Skip empty rows
            if len(row) != 2:
                raise ValueError(
                    f"Invalid row: {row!r}. Expected 2 columns: cookie,timestamp."
                )
            yield {"cookie": row[0], "timestamp": row[1]}


def most_active_cookies(path: PathLike, date_str: str) -> List[str]:
    """
    Find the most active cookie(s) for a given date.

    Uses a streaming approach with Python's built-in Counter for efficient
    processing without loading the entire file into memory.

    Args:
        path: Path to the cookie log CSV file
        date_str: Target date in YYYY-MM-DD format (UTC)

    Returns:
        List of cookie strings that have the highest count for the given date.
        Returns empty list if no cookies found.

    Examples:
        >>> most_active_cookies("cookie_log.csv", "2018-12-09")
        ['AtY01aUfhg1K31C7']
    """
    validate_date(date_str)
    counts = Counter()

    for row in iter_rows_stream(path):
        cookie = row["cookie"].strip()
        if not cookie:
            continue
        if MAX_COOKIE_LENGTH < len(cookie):
            continue  # Skip cookies that are too long

        ts = row["timestamp"]
        if timestamp_matches_date(ts, date_str):
            counts[cookie] += 1

    if not counts:
        return []

    max_count = 0
    max_cookies = []
    for cookie, count in counts.items():
        if max_count < count:
            max_count = count
            max_cookies = [cookie]
        elif count == max_count:
            max_cookies.append(cookie)

    return max_cookies
