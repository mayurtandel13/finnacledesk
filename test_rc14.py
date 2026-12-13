#!/usr/bin/env python
"""Test RC-14 end-to-end."""
import os
os.environ['PYTHONUTF8'] = '1'

import sys
import base64
import json
from pathlib import Path

# Fix encoding on Windows
if sys.platform == 'win32':
    import codecs
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')

import handler

# Step 1: Attach receipt
receipt_path = Path("receipts/RC-14.png")
image = base64.b64encode(receipt_path.read_bytes()).decode("ascii")

msg1 = {
    "text": "",
    "history": [],
    "image": image,
    "image_mime": "image/png"
}
asker = {
    "employee_id": "E012",
    "name": "Rohan Gupta"
}

print("Step 1: Attaching receipt RC-14...")
result1 = handler.handle(msg1, asker)
print(f"Status: {result1.get('steps', [{}])[-1].get('title', 'Unknown')}")

# Step 2: Confirm filing
msg2 = {
    "text": "Yes, file it",
    "history": [],
    "image": None,
    "image_mime": None
}

print("\nStep 2: Filing the claim...")
result2 = handler.handle(msg2, asker)

# Check if approved
reply = result2.get("reply", "")
if "Approved automatically" in reply and "AUTO-001" in reply:
    print(f"\n✓ SUCCESS: {reply.split('.')[0]}")
    sys.exit(0)
else:
    print(f"\n✗ FAIL: Expected 'Approved automatically (AUTO-001)', got: {reply[:100]}")
    print(json.dumps(result2, indent=2, ensure_ascii=False))
    sys.exit(1)
