# Most Active Cookie

Command line tool to find the most active cookie for a given UTC day from a cookie log file.

## Overview

This tool processes a cookie log file and returns the most active cookie(s) for a specific date. The most active cookie is defined as the cookie that appears the most times in the log file for the given day. If multiple cookies tie for the highest count, all of them are returned.

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for fast, reliable Python package management.

### Prerequisites

- Python 3.8 or higher
- [uv](https://github.com/astral-sh/uv) installed

### Install `uv`
Follow instructions from [uv docs](https://docs.astral.sh/uv/getting-started/installation/), e.g.:
Use curl to download the script and execute it with `sh`:
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

If your system doesn't have `curl`, you can use `wget`:
```bash
wget -qO- https://astral.sh/uv/install.sh | sh
```

`uv` is also available in the core Homebrew packages:
```bash
brew install uv
```

### Install the `traffic-beacon` package

Run `uv venv` to create an environment:
```bash
uv venv
```

Activate the enviroment:
```bash
source .venv/bin/activate
```

```bash
# Install the package in development mode with dev dependencies
uv pip install -e ".[dev]"

# Or install just the package
uv pip install -e .
```

## Usage

### Basic Usage

After installation, you can use `traffic-beacon` in several ways:

#### As an installed command (after installation)

```bash
traffic-beacon -f data/cookie_log.csv -d 2018-12-09
```

#### Not Recommended: As a direct executable (from project root)

You can also run the executable script directly from the project root. First, make sure the script has executable permissions:

```bash
chmod +x traffic-beacon
```

Then you can run it:

```bash
./traffic-beacon -f data/cookie_log.csv -d 2018-12-09
```

This will output the most active cookie(s) for December 9th, 2018:

```
AtY01aUfhg1K31C7
```

### Command Line Options

- `-f, --file`: Path to the cookie log CSV file (required)
- `-d, --date`: Target date in YYYY-MM-DD format (UTC timezone) (required)
- `-v, --verbose`: Enable verbose logging (DEBUG level)

### Examples

```bash
# Find most active cookie for a specific date (installed command)
traffic-beacon -f data/cookie_log.csv -d 2018-12-09

# Or as executable
./traffic-beacon -f data/cookie_log.csv -d 2018-12-09

# Handle multiple cookies with the same count
./traffic-beacon -f data/cookie_log.csv -d 2018-12-08
# Output:
# 4sMM2LxV07bPJzwf
# SAZuXPGUrfbcn5UA
# fbcn5UAVanZf6UtG

# With verbose logging
./traffic-beacon -f data/cookie_log.csv -d 2018-12-09 -v
```

## Input Format

The log file must be a CSV file with the following format:

```csv
cookie,timestamp
AtY01aUfhg1K31C7,2018-12-09T14:19:00+00:00
SAZuXPGUrfbcn5UA,2018-12-09T10:13:00+00:00
5UAVanZf6UtGyKVS,2018-12-09T07:25:00+00:00
...
```

- The file must have a header row: `cookie,timestamp`
- Cookies are sorted by timestamp (most recent first)
- Timestamps are in ISO 8601 format with UTC timezone

## Implementation

traffic-beacon uses Python's built-in `Counter` from the `collections` module for processing logs:
- Processes the file line-by-line (streaming)
- Uses minimal memory
- Fast for large files
- No external dependencies (only uses standard library)

## Performance and Limitations

### Performance Characteristics

- **Memory Usage**: O(k) where k is the number of unique cookies for the target date, not the file size
- **Time Complexity**: O(n) where n is the number of rows in the file

### Limitations

- **Cookie Length**: Cookies longer than 4KB are automatically skipped

To benchmark performance, run:
```bash
python benchmarks/benchmark.py
```

## Development

### Code Formatting

This project uses [Ruff](https://docs.astral.sh/ruff/) for code formatting and linting.

#### Lint and format with Ruff

```bash
# Check for issues
ruff check src tests

# Auto-fix issues
ruff check --fix src tests

# Format imports
ruff format src tests
```

### Running Tests

Tests are written using [pytest](https://pytest.org/).

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run a specific test file
pytest tests/test_log_analyzer.py

# Run integration tests
pytest tests/test_integration.py
```

### Project Structure

```
.
├── benchmarks/
│   └── benchmark.py             # Performance benchmarks
├── data/
│   └── cookie_log.csv          # Sample cookie log file
├── dist/                        # Distribution packages (created by uv build)
├── src/
│   └── traffic_beacon/
│       ├── __init__.py
│       ├── log_analyzer.py     # Core implementation using Counter
│       └── cli.py              # Command-line interface
├── tests/
│   ├── __init__.py
│   ├── conftest.py             # Test fixtures and sample data
│   ├── test_log_analyzer.py    # Tests for log_analyzer implementation
│   ├── test_cli.py             # Tests for CLI
│   └── test_integration.py     # Integration tests for executable
├── traffic-beacon               # Executable script (run with ./traffic-beacon)
├── pyproject.toml              # Project configuration
└── README.md
```

## Assumptions

- The `-d` parameter takes dates in UTC timezone
- Cookies in the log file are sorted by timestamp (most recent occurrence is first)
- If multiple cookies have the same maximum count, all are returned on separate lines
- The implementation uses only Python standard library (no external dependencies)

## Building Distributions

This project can be built into distribution packages (wheel and source distribution) using `uv build`.

### Build Distributions

```bash
# Build both wheel and source distribution
uv build

# The distributions will be created in the dist/ directory
```

After building, you'll find the distribution files in the `dist/` directory:
- `traffic_beacon-0.1.0-py3-none-any.whl` - Wheel distribution (binary package)
- `traffic_beacon-0.1.0.tar.gz` - Source distribution

### Installing from Built Distributions

You can install the built wheel directly:

```bash
# Install from wheel
uv pip install dist/traffic_beacon-0.1.0-py3-none-any.whl

# Or install from source distribution
uv pip install dist/traffic_beacon-0.1.0.tar.gz
```

### Publishing to PyPI

To publish the package to PyPI:

```bash
# Build the distributions first
uv build

# Publish using uv
uv publish
```

Note: For `uv publish`, you'll need to configure your PyPI credentials. You can set them via environment variables or use `uv publish --help` for more options.