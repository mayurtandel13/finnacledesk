# Execution Plan — Module 5

## Files to Change

**links.py** — Fill in the four functions: `sign()`, `make_token()`, `check_token()`, and `record_decision()`.

## Work Units

### Unit 1: Implement the four functions in links.py

Fill in the four functions in `links.py`:

1. **sign(payload, key)** — Use `hmac.new(key, payload.encode('utf-8'), hashlib.sha256)` to compute the HMAC-SHA256. Return `.hexdigest()` to get the 64 lowercase hex characters. This is the cryptographic signature that makes links unforgeable.

2. **make_token(claim_id, decision, expires_at, key)** — Build the payload as `f"{claim_id}.{decision}.{expires_at}"` (the first three parts joined by dots). Call `sign(payload, key)` to get the signature. Return `f"{payload}.{signature}"` (all four parts joined by dots).

3. **check_token(token, key, now)** — Perform three checks in order:
   - **Form validation:** Split on dots, expect exactly 4 parts. Use regex to verify claim_id matches `^EXP-\d+$`, decision is "approve" or "reject", expiry is numeric (use `str.isdigit()` or try parsing), signature is 64 hex characters (all in `0123456789abcdef`). Return `("invalid", "", "")` if any check fails.
   - **Signature verification:** Rebuild the payload from the first three parts, compute the expected signature with `sign(payload, key)`, compare with `hmac.compare_digest(expected, actual)`. If mismatch, return `("invalid", "", "")`.
   - **Expiry check:** Parse `expires_at` to int, compare `now >= expires_at`. If expired, return `("expired", claim_id, decision)`.
   - If all pass, return `("ok", claim_id, decision)`.

4. **record_decision(conn, claim_id, new_status)** — Execute one UPDATE:
   ```sql
   UPDATE claims SET status = ?, decided_by = 'manager' 
   WHERE claim_id = ? AND status = 'manager_review'
   ```
   Pass `(new_status, claim_id)` as parameters. After execution, check `cursor.rowcount`: return `True` if it's 1 (this click was first), `False` if it's 0 (already decided). Don't call `commit()` — the caller manages the transaction.

## Tests to Run

After implementing:

1. `uv run pytest tests/test_module5.py` — All 10 tests for the four functions must pass.
2. `uv run pytest` — All tests from earlier modules must still pass.
3. `uv run approvals.py list` — Must show a waiting claim with Approve and Reject links. If none, file RC-10 as E013 first.
4. `uv run approvals.py decide "<approve link>"` — Must print "Decision recorded: approved". Running it again must print "Decision already recorded".
5. `uv run check.py` — All linting and code quality checks must pass.

## What We Will Not Do

- Change any given files: `approvals.py`, `approval_pages.py`, `tests/test_module5.py`.
- Add error handling beyond what the tests require: the given code already validates inputs before calling our functions.
- Add logging or debugging output: the functions are pure utilities called by `approvals.py`, which does the logging.
- Commit or print the secret key: `data/approval.key` is in `.gitignore` and never leaves `approvals.py`.
- Add features not in the module's scope: audit logging, link revocation, or other enhancements. This module builds only the four functions.
