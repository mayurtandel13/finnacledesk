#!/usr/bin/env python
"""File RC-10 as E013 for Module 5 testing."""
import os
os.environ['PYTHONUTF8'] = '1'

import sys
import base64
from pathlib import Path

# Fix encoding on Windows
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

import handler

# Step 1: Attach receipt
receipt_path = Path("receipts/RC-10.png")
image = base64.b64encode(receipt_path.read_bytes()).decode("ascii")

msg1 = {
    "text": "",
    "history": [],
    "image": image,
    "image_mime": "image/png"
}
asker = {
    "employee_id": "E013",
    "name": "Sneha Patil"
}

print("Step 1: Attaching receipt RC-10 as E013...")
result1 = handler.handle(msg1, asker)
print(f"Result: {result1.get('steps', [{}])[-1].get('title', 'Unknown')}")

# Step 2: Confirm filing
msg2 = {
    "text": "Yes, file it",
    "history": [],
    "image": None,
    "image_mime": None
}

print("\nStep 2: Filing the claim...")
result2 = handler.handle(msg2, asker)
print(f"Result: {result2.get('reply', '')[:100]}")

if "manager" in result2.get('reply', '').lower():
    print("\n✓ Claim sent to manager review")
    sys.exit(0)
else:
    print(f"\n✗ Unexpected result: {result2.get('reply', '')}")
    sys.exit(1)
