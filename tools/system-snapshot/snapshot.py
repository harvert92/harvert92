"""Collect a small, read-only system inventory using the Python standard library."""

import argparse
import json
import os
import platform
import shutil
from pathlib import Path


def disk_summary(total, free):
    """Calculate remaining disk capacity using bytes and a practice threshold."""
    if total <= 0 or not 0 <= free <= total:
        raise ValueError("Invalid disk capacity")
    free_percent = free / total * 100
    return {
        "total_gib": round(total / (1024 ** 3), 2),
        "free_gib": round(free / (1024 ** 3), 2),
        "free_percent": round(free_percent, 2),
        "low_space_notice": free_percent < 10,
    }


def collect_snapshot():
    """Read basic system details without modifying the machine."""
    usage = shutil.disk_usage(Path.home())
    return {
        "operating_system": platform.system(),
        "architecture": platform.machine(),
        "logical_cpu_count": os.cpu_count(),
        "python_version": platform.python_version(),
        "home_volume": disk_summary(usage.total, usage.free),
    }


def main():
    parser = argparse.ArgumentParser(description="Collect a read-only system snapshot.")
    parser.add_argument("--json", action="store_true", help="Print structured JSON.")
    args = parser.parse_args()
    try:
        report = collect_snapshot()
    except OSError as error:
        parser.exit(1, f"Could not inspect the home volume: {error}\n")

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        disk = report["home_volume"]
        print("SYSTEM SNAPSHOT")
        print("OS:", report["operating_system"])
        print("Architecture:", report["architecture"])
        print("Logical CPUs:", report["logical_cpu_count"])
        print("Python:", report["python_version"])
        print(f"Home-volume free space: {disk['free_gib']} GiB ({disk['free_percent']}%)")
        if disk["low_space_notice"]:
            print("Practice notice: Less than 10% of the inspected volume is free.")


if __name__ == "__main__":
    main()
