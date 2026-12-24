#!/usr/bin/env python3
"""Run the quilt-port test suite (no pytest needed)."""
import runpy
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")  # the report uses ✓ and ✗
    runpy.run_path(str(Path(__file__).parent / "tests" / "test_port.py"), run_name="__main__")
