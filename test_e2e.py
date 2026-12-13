#!/usr/bin/env python
"""Run the end-to-end test for Module 4."""
import sys
import os

# Set UTF-8 encoding for stdout/stderr
if sys.platform == 'win32':
    import codecs
    sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer, 'strict')
    sys.stderr = codecs.getwriter('utf-8')(sys.stderr.buffer, 'strict')

# Now import and run ask
import ask

if __name__ == "__main__":
    # Set args for the test
    sys.argv = ["ask.py", "--receipt", "receipts/RC-14.png", "--as", "E012"]
    ask.main()
