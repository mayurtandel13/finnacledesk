#!/usr/bin/env python
"""Run all tests and display results."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "-m", "pytest", "--tb=no", "-q"],
    capture_output=True,
    text=True
)

print(result.stdout)
if result.stderr:
    print(result.stderr)
sys.exit(result.returncode)
