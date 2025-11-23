"""Command-line interface module."""

import argparse
import logging
import sys
from typing import Optional, Sequence

from traffic_beacon.log_analyzer import most_active_cookies


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Find the most active cookie(s) for a specific day.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "-f",
        "--file",
        dest="file",
        required=True,
        help="Path to the cookie log CSV file.",
    )
    parser.add_argument(
        "-d",
        "--date",
        dest="date",
        required=True,
        help="Target date in YYYY-MM-DD (UTC).",
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable verbose logging (DEBUG level).",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """
    Entry point for the CLI.

    Examples
    --------
    $ traffic-beacon -f cookie_log.csv -d 2018-12-09
    """
    if argv is None:
        argv = sys.argv[1:]

    parser = build_parser()
    args = parser.parse_args(argv)

    log_level = logging.DEBUG if args.verbose else logging.INFO
    logging.basicConfig(
        level=log_level,
        format="%(message)s",
        stream=sys.stdout,
        force=True,  # Override any existing configuration, needed for CLI tests
    )
    logger = logging.getLogger(__name__)

    try:
        cookies = most_active_cookies(args.file, args.date)
    except FileNotFoundError:
        logger.error(f"File not found: {args.file}")
        return 1
    except PermissionError:
        logger.error(f"Permission denied: {args.file}")
        return 1
    except ValueError as e:
        logger.error(f"Invalid input: {e}")
        return 1
    except OSError as e:
        logger.error(f"File system error: {e}")
        return 1
    except KeyboardInterrupt:
        logger.error("Interrupted by user")
        return 130

    if not cookies:
        logger.info("No cookies found for the specified date.")
    else:
        for cookie in cookies:
            logger.info(cookie)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
