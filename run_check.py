#!/usr/bin/env python
"""Run check.py and display results."""
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "check.py"],
    capture_output=True,
    text=True
)

print(result.stdout)
if result.stderr:
    print(result.stderr, file=sys.stderr)
sys.exit(result.returncode)
