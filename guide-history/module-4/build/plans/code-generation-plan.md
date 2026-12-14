# Code Generation Plan — Module 4

## Steps to Implement decide_claim()

- [x] **Step 1:** Remove the `raise NotImplementedError` line from `decide_claim()` in `claim_rules.py`.

- [x] **Step 2:** Parse the expense_date string from the claim dict into a `datetime.date` object using `date.fromisoformat(claim["expense_date"])`.

- [x] **Step 3:** Build the duplicate detection set by iterating through `earlier_claims` and creating a set of tuples. For each earlier claim, normalize the vendor (lower case, strip whitespace, collapse multiple spaces to single space using regex `re.sub(r"\s+", " ", vendor.strip()).lower()`), and add `(normalized_vendor, earlier_claim["expense_date"])` to the set.

- [x] **Step 4:** Check FIN-001 (meal limit). Get the employee's grade from `claim["grade"]`. Check if the grade exists and is non-empty. If not, or if it's not in `rules["meal_limit"]`, the check fails (no known limit). Otherwise, get the limit from `rules["meal_limit"][grade]` and compare `claim["amount"]` to it. Create a check dict with rule_id "FIN-001", name "Meal expense limit", a descriptive "checked" string showing the amount, limit, and grade, and "passed" as True if amount <= limit and we have a known limit, False otherwise.

- [x] **Step 5:** Check FIN-003 (deadline). Calculate the age in days: `(today - expense_date).days`. Compare to `rules["max_age_days"]`. The check passes if age <= max_age_days. Create a check dict with rule_id "FIN-003", name "Claim submission deadline", a descriptive "checked" string showing the expense date, age, and deadline, and "passed" as True if age <= deadline, False otherwise.

- [x] **Step 6:** Check FIN-008 (duplicate). Normalize the claim's vendor the same way as in Step 3. Check if `(normalized_vendor, claim["expense_date"])` exists in the duplicate set. The check fails if found (is a duplicate), passes if not found. Create a check dict with rule_id "FIN-008", name "Duplicate claim", a descriptive "checked" string showing the vendor and date, and whether a duplicate was found, and "passed" as True if not a duplicate, False if duplicate.

- [x] **Step 7:** Build the checks list in order: `[fin001_check, fin003_check, fin008_check]`.

- [x] **Step 8:** Determine the decision and decided_by. If FIN-008 failed (duplicate), return `{"decision": "refused", "decided_by": "FIN-008", "checks": checks}`. Else if FIN-003 failed (past deadline), return `{"decision": "refused", "decided_by": "FIN-003", "checks": checks}`. Else if all three checks passed, return `{"decision": "approved", "decided_by": "AUTO-001", "checks": checks}`. Otherwise (FIN-001 failed or anything else unclear), return `{"decision": "manager_review", "decided_by": "", "checks": checks}`.

- [x] **Step 9:** Add `import re` at the top of `claim_rules.py` for regex-based whitespace normalization.

- [x] **Step 10:** Run `uv run pytest tests/test_module4.py` and verify all 11 tests pass.

- [x] **Step 11:** Run `uv run pytest` and verify all tests including earlier modules pass.

- [x] **Step 12:** Run the end-to-end test: `uv run ask.py --receipt receipts/RC-14.png --as E012` followed by `uv run ask.py "Yes, file it" --as E012` and verify it returns "Approved automatically (AUTO-001)".

- [x] **Step 13:** Run `uv run check.py` and verify every line passes.
