# Code Generation Plan — Module 5

## Steps to Implement the Four Functions

- [x] **Step 1:** Import the required modules at the top of `links.py`: `import hmac`, `import hashlib`, and `import re`.

- [x] **Step 2:** Implement `sign(payload, key)`:
   - Create HMAC object: `h = hmac.new(key, payload.encode('utf-8'), hashlib.sha256)`
   - Return the hexadecimal digest: `return h.hexdigest()`
   - This gives us 64 lowercase hex characters

- [x] **Step 3:** Implement `make_token(claim_id, decision, expires_at, key)`:
   - Build the payload: `payload = f"{claim_id}.{decision}.{expires_at}"`
   - Get the signature: `signature = sign(payload, key)`
   - Return the full token: `return f"{payload}.{signature}"`

- [x] **Step 4:** Implement `check_token(token, key, now)` - Start with form validation:
   - Split the token: `parts = token.split(".")`
   - Check we have exactly 4 parts: `if len(parts) != 4: return ("invalid", "", "")`
   - Extract: `claim_id, decision, expires_at_str, provided_sig = parts`

- [x] **Step 5:** Validate each part's format:
   - Claim ID: `if not re.match(r"^EXP-\d+$", claim_id): return ("invalid", "", "")`
   - Decision: `if decision not in ("approve", "reject"): return ("invalid", "", "")`
   - Expiry: `if not expires_at_str.isdigit(): return ("invalid", "", "")` then `expires_at = int(expires_at_str)`
   - Signature: `if len(provided_sig) != 64 or not all(c in "0123456789abcdef" for c in provided_sig): return ("invalid", "", "")`

- [x] **Step 6:** Verify the signature with timing-safe comparison:
   - Rebuild payload: `payload = f"{claim_id}.{decision}.{expires_at}"`
   - Compute expected signature: `expected_sig = sign(payload, key)`
   - Compare with `hmac.compare_digest(expected_sig, provided_sig)`
   - If False: `return ("invalid", "", "")`

- [x] **Step 7:** Check expiry:
   - If `now >= expires_at`: `return ("expired", claim_id, decision)`
   - Otherwise: `return ("ok", claim_id, decision)`

- [x] **Step 8:** Implement `record_decision(conn, claim_id, new_status)`:
   - Execute the guarded UPDATE: `cursor = conn.execute("UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'", (new_status, claim_id))`
   - Check the row count: `return cursor.rowcount == 1`
   - This returns True if one row changed (first click), False if zero rows changed (already decided)

- [x] **Step 9:** Remove the `raise NotImplementedError` lines from all four functions.

- [ ] **Step 10:** Run `python -m pytest tests/test_module5.py -v` and verify all 10 tests pass.

- [ ] **Step 11:** Run `python -m pytest -v` and verify all tests including earlier modules pass.

- [ ] **Step 12:** Run `python approvals.py list` and verify it shows a waiting claim with Approve and Reject links. If none exist, file RC-10 as E013 first.

- [ ] **Step 13:** Run `python approvals.py decide "<approve link>"` and verify it prints "Decision recorded: approved". Run the same command again and verify it prints "Decision already recorded".

- [ ] **Step 14:** Run `python check.py` and verify every line passes.
