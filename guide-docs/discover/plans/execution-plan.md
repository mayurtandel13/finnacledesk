# Execution Plan — Module 4

## Files to Change

**claim_rules.py** — Fill in the `decide_claim()` function with the three business rules.

## Work Units

### Unit 1: Implement decide_claim() with three rules

Fill in the `decide_claim()` function in `claim_rules.py` with:

1. **Parse and normalize inputs** — Convert expense_date string to a datetime.date object. Build a set of (normalized_vendor, expense_date) tuples from earlier_claims for fast duplicate lookup. Normalize vendors by converting to lower case, stripping leading/trailing spaces, and reducing interior space runs to single spaces.

2. **Check FIN-001 (meal limit)** — Look up the employee's grade in rules["meal_limit"]. If the grade is missing or not in the dict, the check fails (no known limit). Otherwise, compare the claim amount to the limit: at or under passes, over fails. Record the check with rule_id "FIN-001", name "Meal expense limit", what was compared (amount, limit, grade), and whether it passed.

3. **Check FIN-003 (deadline)** — Calculate the age in days by subtracting expense_date from today. If the age is 30 days or less, it passes; 31 or more fails. Record the check with rule_id "FIN-003", name "Claim submission deadline", what was compared (expense date, age in days, deadline), and whether it passed.

4. **Check FIN-008 (duplicate)** — Normalize the claim's vendor and check if (normalized_vendor, expense_date) is in the duplicate set. If found, it fails (duplicate). Otherwise it passes. Record the check with rule_id "FIN-008", name "Duplicate claim", what was compared (vendor, date, whether found), and whether it passed.

5. **Decide the outcome** — If FIN-008 failed (duplicate), return `{"decision": "refused", "decided_by": "FIN-008", "checks": [...]}`. Otherwise, if FIN-003 failed (past deadline), return `{"decision": "refused", "decided_by": "FIN-003", "checks": [...]}`. If all three checks passed, return `{"decision": "approved", "decided_by": "AUTO-001", "checks": [...]}`. For any other case (FIN-001 failed, unknown grade, etc.), return `{"decision": "manager_review", "decided_by": "", "checks": [...]}`.

## Tests to Run

After implementing:

1. `uv run pytest tests/test_module4.py` — All 11 tests for decide_claim must pass.
2. `uv run pytest` — All tests from earlier modules must still pass.
3. `uv run ask.py --receipt receipts/RC-14.png --as E012` then `uv run ask.py "Yes, file it" --as E012` — Must return "Approved automatically (AUTO-001)".
4. `uv run check.py` — All linting and code quality checks must pass.

## What We Will Not Do

- Change any given files: `claim_decision.py`, `claims_store.py`, `receipt_reader.py`, `receipt_flow.py`, `handler.py`, `tests/test_module4.py`.
- Add error handling beyond what the tests require: the given code already validates inputs before calling decide_claim.
- Add features not in the module's scope: currency formatting, logging, database queries, or any other enhancement. This module builds only the three rules.
