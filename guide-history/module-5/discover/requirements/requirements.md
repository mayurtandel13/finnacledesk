# Requirements — Module 5: Signed Links and "First Click Wins"

## Goal

Implement four functions in `links.py` that create signed approval links and enforce "first click wins" for manager decisions. These functions ensure two critical security properties: links cannot be forged or altered (cryptographic signatures), and only the first decision counts even if two clicks arrive simultaneously (atomic database update). This keeps the manager in control: the system executes their decision exactly once, and no one can fake or replay a link.

## Functional Requirements

### FR1: Create HMAC-SHA256 signatures (sign function)
The `sign(payload, key)` function creates a cryptographic signature by computing HMAC-SHA256 of the payload (UTF-8 bytes) with the secret key, returning 64 lowercase hexadecimal characters. This is the foundation for unforgeable links: without the secret key, you cannot create a valid signature for any payload.

**Why HMAC-SHA256:** It's a one-way function (can't reverse the signature to get the key) and deterministic (same payload + key = same signature). The hex encoding makes it URL-safe.

**Test:** `test_the_signature_is_hmac_sha256_in_hex`

### FR2: Assemble signed tokens (make_token function)
The `make_token(claim_id, decision, expires_at, key)` function builds a token in the exact form `claim_id.decision.expires_at.signature`, where the signature is `sign()` of the first three parts joined by dots. For example: `EXP-0035.approve.1795755245.c4cc7040...`. The token encodes all the information needed to verify and execute a decision.

**Why this format:** Dots separate the parts cleanly. The signature covers everything that matters (which claim, what decision, when it expires) but not itself, so anyone can read the parts and verify the signature matches.

**Test:** `test_a_good_link_works`

### FR3: Validate tokens securely (check_token function)
The `check_token(token, key, now)` function returns `(outcome, claim_id, decision)` where outcome is "ok", "invalid", or "expired". It performs checks in order:

1. **Form validation (cheapest):** Split on dots, expect exactly 4 parts. Check claim_id matches `EXP-\d+`, decision is "approve" or "reject", expiry is numeric, signature is 64 hex characters. Invalid form → `("invalid", "", "")`.

2. **Signature verification (expensive crypto):** Recompute the signature of the first three parts and compare with `hmac.compare_digest` (never `==`). Mismatch → `("invalid", "", "")`.

3. **Expiry check:** If `now >= expires_at`, the link is expired → `("expired", claim_id, decision)`.

If all checks pass → `("ok", claim_id, decision)`.

**Why this order:** Fail fast on cheap checks before expensive cryptography. Parse before checking expiry so we can return the claim_id and decision even for expired tokens (the manager can see what they missed).

**Why `hmac.compare_digest`:** Regular `==` stops comparing as soon as it finds a mismatch, so comparing "aaaaa" vs "zzzzz" is faster than "aaaaa" vs "aazzz". An attacker could measure the time to guess the signature byte by byte. `hmac.compare_digest` always takes the same time regardless of where the mismatch is.

**Test:** `test_a_changed_letter_is_refused`, `test_a_link_signed_with_another_key_is_refused`, `test_a_badly_formed_token_is_refused`, `test_an_expired_link_is_refused`

### FR4: Record decisions atomically (record_decision function)
The `record_decision(conn, claim_id, new_status)` function updates the claim's status to new_status (either "approved" or "rejected") and sets `decided_by = 'manager'`, but **only if** `status = 'manager_review'`. It returns `True` if the update succeeded (this click was first), `False` if the status was already changed (second click).

**The atomic UPDATE:** One SQL statement:
```sql
UPDATE claims SET status = ?, decided_by = 'manager' 
WHERE claim_id = ? AND status = 'manager_review'
```

The `rowcount` after execution tells us how many rows changed. 1 means this click was first; 0 means someone already decided.

**Why this works:** The WHERE clause checks and updates in one atomic operation. If two clicks arrive at the same moment, the database ensures only one UPDATE finds `status = 'manager_review'` and changes it. The second UPDATE finds the status is already "approved" or "rejected" and changes nothing (rowcount = 0).

**Why not read-then-write:** If we read the status first, check it, then write, two clicks could both pass the check before either writes. The database can't prevent this without manual locking. The guarded UPDATE is simpler and correct.

**No commit:** The function doesn't commit. `approvals.py` calls it inside a transaction it manages (BEGIN, record_decision, UPDATE approval_requests, COMMIT/ROLLBACK).

**Test:** `test_the_first_click_records_the_decision`, `test_a_second_click_changes_nothing`, `test_a_claim_that_is_not_waiting_is_never_changed`

## Guardrails

**G1: Cryptographic integrity.** Every token carries an HMAC-SHA256 signature. Changing a single character in the claim ID, decision, or expiry breaks the signature, making the token invalid. Without the secret key (stored in `data/approval.key`, never logged or printed), no one can forge a valid token. The key is 32 random bytes, created once and owner-only (Unix mode 0o600).

**G2: Timing-safe comparison.** Signature comparison uses `hmac.compare_digest`, never `==`. This prevents timing attacks where an attacker measures how long comparison takes to guess the signature byte by byte. All security-critical comparisons must be constant-time.

**G3: Atomic decisions.** The "first click wins" rule is enforced by a single guarded UPDATE. No read-then-write, no manual locking. The database guarantees atomicity: even if two clicks arrive at the same nanosecond, only one changes the status from "manager_review".

**G4: Change only links.py.** The given files (`approvals.py`, `approval_pages.py`, `tests/test_module5.py`) are locked. We build only what the module asks for: the four functions in `links.py`.

**G5: Never commit the key.** `data/approval.key` is in `.gitignore`. The key never appears in logs, prints, or git. The finish checklist verifies the key isn't staged.

## How Each Requirement Will Be Tested

- **FR1 (sign):** `uv run pytest tests/test_module5.py::test_the_signature_is_hmac_sha256_in_hex` verifies the signature is 64 hex characters and matches the expected HMAC-SHA256.

- **FR2 (make_token):** `uv run pytest tests/test_module5.py::test_a_good_link_works` verifies the token has the right form and can be parsed back.

- **FR3 (check_token):** Multiple tests verify invalid tokens (changed letter, wrong key, bad form, expired) return the right outcome.

- **FR4 (record_decision):** Tests verify the first click changes the status, the second click returns False and changes nothing, and claims not in "manager_review" are never touched.

- **All requirements together:** `uv run pytest tests/test_module5.py` passes all tests. `uv run pytest` passes all tests including earlier modules. The end-to-end test: `uv run approvals.py list` shows a waiting claim with links, `uv run approvals.py decide "<approve link>"` records the decision, running it again prints "Decision already recorded". Finally, `uv run check.py` passes every line.
