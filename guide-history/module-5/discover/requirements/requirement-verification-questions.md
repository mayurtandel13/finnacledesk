# Requirement Verification Questions — Module 5

## Question 1: Signature algorithm details
The signature is HMAC-SHA256 over the payload. What encoding should be used?

A. The payload is UTF-8 bytes, the signature is 64 lowercase hexadecimal characters  
B. The payload is ASCII bytes, the signature is base64  
C. The payload is UTF-8 bytes, the signature is uppercase hexadecimal  
D. Other (please describe)

**Recommended:** A — The docstring says "as UTF-8" and "64 lower-case hexadecimal characters". The test expects lowercase hex: `assert all(c in "0123456789abcdef" for c in sign("a", KEY))`.

[Answer]: A

---

## Question 2: Token validation sequence
When checking a token, what order should the checks happen in?

A. Form validation, signature check, expiry check  
B. Expiry check, form validation, signature check  
C. Signature check, form validation, expiry check  
D. Other (please describe)

**Recommended:** A — Check the form first (cheapest), then verify the signature (expensive crypto operation), then check expiry. The test expects ("invalid", "", "") for bad form and ("expired", claim_id, decision) for expired tokens, so we need to parse before checking expiry.

[Answer]:A

---

## Question 3: What makes a token "invalid"?
Which conditions should return ("invalid", "", "")?

A. Wrong number of parts, bad claim ID pattern, bad decision word, non-numeric expiry, non-hex signature, or signature mismatch  
B. Only signature mismatch  
C. Any error including expired tokens  
D. Other (please describe)

**Recommended:** A — The docstring lists: "wrong form: claim IDs look like EXP-0035, the decision is approve or reject, the expiry is digits, the signature is 64 hex characters; or a signature that doesn't match". All these cases return "invalid".

[Answer]:A

---

## Question 4: Timing-safe comparison
Why use `hmac.compare_digest` instead of `==` for signature comparison?

A. It prevents timing attacks where an attacker measures how long comparison takes to guess the signature byte by byte  
B. It's faster than string comparison  
C. It automatically handles different encodings  
D. Other (please describe)

**Recommended:** A — The rule says "so the time taken doesn't reveal how much of a forged signature was right". Regular `==` returns False as soon as it finds a mismatch, so comparing "aaaaa" vs "zzzzz" is faster than "aaaaa" vs "aazzz", leaking information.

[Answer]: A

---

## Question 5: "First click wins" implementation
How should `record_decision()` ensure only the first click records a decision?

A. Read the current status, check if it's 'manager_review', then update if it is  
B. Update with WHERE clause `claim_id = ? AND status = 'manager_review'`, check rowcount  
C. Use a database lock to prevent concurrent access  
D. Other (please describe)

**Recommended:** B — The rule says "one guarded UPDATE whose WHERE clause includes `status = 'manager_review'`; its row count says whether this click was first. Don't read the status first and then write: two clicks at the same moment could both pass the read." The WHERE condition makes it atomic.

[Answer]: B

---

## Question 6: Transaction ownership
Who commits the database transaction in `record_decision()`?

A. record_decision() commits the transaction itself  
B. The caller (approvals.py) commits after record_decision() returns  
C. No commit needed, autocommit is on  
D. Other (please describe)

**Recommended:** B — The rule says "record_decision() doesn't commit; approvals.py runs it inside its own transaction." Looking at approvals.py's decide() function, it manages BEGIN/COMMIT/ROLLBACK itself.

[Answer]:B

---

## Assumptions

1. **Claim ID pattern:** Claim IDs always match the pattern `EXP-\d+` (EXP- followed by digits). The test uses "EXP-0035" and approvals.py has `TOKEN_PATTERN = re.compile(r"(EXP-\d+)\...")`.

2. **Decision values:** Only two decision values are valid: "approve" and "reject" (lowercase). These map to statuses "approved" and "rejected" in approvals.py's DECISIONS dict.

3. **Expiry boundary:** A token is expired if `now >= expires_at` (at or after). The test `check_token(make_token("EXP-0035", "reject", NOW, KEY), KEY, NOW)[0] == "expired"` shows that now == expires_at means expired.

4. **Empty signature handling:** An empty or missing signature component makes the token invalid, not a special case.

5. **Database structure:** The claims table has columns `claim_id` (PRIMARY KEY), `status`, and `decided_by`. This matches what claims_store.py creates.

6. **Status values:** A claim waiting for the manager has `status = 'manager_review'`. After the manager decides, it becomes "approved" or "rejected".

7. **Multiple parts handling:** If a token has more than 4 parts (extra dots), it's invalid. We split on "." and expect exactly 4 parts.

8. **Case sensitivity:** Signatures are lowercase hex. Decision words are lowercase ("approve", "reject"). Claim IDs preserve case but the pattern expects uppercase "EXP".
