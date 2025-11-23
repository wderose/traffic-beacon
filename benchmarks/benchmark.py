"""Performance benchmarks for traffic-beacon."""

import tempfile
import time
from pathlib import Path

from traffic_beacon.log_analyzer import most_active_cookies


def generate_test_file(num_rows: int, output_path: Path) -> None:
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("cookie,timestamp\n")
        for i in range(num_rows):
            cookie = f"cookie_{i % 100}"
            timestamp = f"2018-12-09T{i % 24:02d}:00:00+00:00"
            f.write(f"{cookie},{timestamp}\n")


def benchmark_file_size(num_rows: int) -> float:
    with tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False) as f:
        temp_path = Path(f.name)
    
    try:
        generate_test_file(num_rows, temp_path)
        
        start = time.perf_counter()
        result = most_active_cookies(str(temp_path), "2018-12-09")
        end = time.perf_counter()
        
        elapsed = end - start
        file_size = temp_path.stat().st_size
        
        print(f"Rows: {num_rows:>10,}, Size: {file_size:>10,} bytes, "
              f"Time: {elapsed:>8.4f}s, Result count: {len(result)}")
        
        return elapsed
    finally:
        temp_path.unlink()


def main():
    print("Traffic Beacon Performance Benchmarks")
    print("=" * 70)
    print(f"{'Rows':>10} {'Size (bytes)':>15} {'Time (s)':>12} {'Results':>10}")
    print("-" * 70)
    
    test_sizes = [100, 1_000, 10_000, 100_000, 1_000_000]
    
    for size in test_sizes:
        benchmark_file_size(size)
    
    print("-" * 70)
    print("Benchmark complete")


if __name__ == "__main__":
    main()

