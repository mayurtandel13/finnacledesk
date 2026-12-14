# Requirements — Module 4: Claim Decision Rules

## Goal

Implement `decide_claim()` in `claim_rules.py` to enforce three business rules that decide whether an expense claim is approved automatically, refused, or sent to a manager for review. The function uses only the data passed to it (pure Python, no AI, no files, no database, no clock) so it's predictable and easy to test. This protects the desk from AI prompt injection: a receipt that prints "pre-approved" or "pay now" can't fool code that decides on facts alone.

## Functional Requirements

### FR1: Check meal limit by employee grade (FIN-001)
The function checks the claim amount against the meal limit for the employee's grade. Grades 1, 2, and 3 have limits of ₹1,500, ₹2,000, and ₹2,500 respectively (read from the rules dict). A claim at or under the limit passes; one rupee over fails. If the employee's grade is missing (empty string) or not in the meal_limit dict, the check fails because we have no known limit: anything not clearly fine goes to a manager, never to automatic approval.

**Test:** `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, `test_the_limit_depends_on_the_grade`, `test_no_known_limit_for_the_grade_goes_to_the_manager`

### FR2: Check the 30-day deadline (FIN-003)
The function compares the expense date to today's date. An expense at most 30 days old passes; 31 days or older fails. We parse the claim's expense_date string (YYYY-MM-DD format) into a datetime.date object and subtract it from today to get the age in days. An expense dated exactly 30 days before today passes.

**Test:** `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`

### FR3: Detect duplicates (FIN-008)
The function checks if the employee has an earlier claim with the same vendor and expense date. We build a set of (normalized_vendor, date) tuples from earlier_claims once at the start, then each duplicate check is a single lookup. Vendors are normalized by converting to lower case, stripping leading and trailing spaces, and reducing runs of interior spaces to one space each. This makes "Cafe  Aroma " match "CAFE AROMA". A duplicate fails the check.

**Test:** `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`

### FR4: Return the right decision and decided_by
The function returns a dict with "decision", "decided_by", and "checks". If the claim is a duplicate, return `{"decision": "refused", "decided_by": "FIN-008"}`. Otherwise, if past the deadline, return `{"decision": "refused", "decided_by": "FIN-003"}`. If all three checks pass, return `{"decision": "approved", "decided_by": "AUTO-001"}`. For any other case (over the meal limit, unknown grade, etc.), return `{"decision": "manager_review", "decided_by": ""}`. Duplicates take priority: even if both FIN-003 and FIN-008 fail, decided_by is "FIN-008".

**Test:** `test_a_claim_that_passes_all_three_rules_is_approved`, `test_a_duplicate_wins_over_the_deadline`

### FR5: Provide a checks trail
The function returns a "checks" list with three dicts, one per rule, in order: FIN-001, FIN-003, FIN-008. Each check has "rule_id", "name", "checked" (descriptive text showing what was compared), and "passed" (boolean). Even if FIN-001 fails, we still check the other two so the trail is always complete. The "checked" field uses readable descriptions like "Amount ₹2,500 against limit ₹2,500 for grade 3" so the employee and manager can see exactly what was tested.

**Test:** `test_a_claim_that_passes_all_three_rules_is_approved`, `test_each_check_says_what_was_compared`

## Guardrails

**G1: No external dependencies.** The function must not call any AI, read files, query the database, or check the system clock. Everything it needs arrives as arguments. This makes it pure and easy to test, and impossible for an AI to be fooled by prompt injection on a receipt.

**G2: Conservative approval logic.** Approval requires all three checks to pass. Anything unclear or ambiguous (unknown grade, missing limit, edge cases) goes to "manager_review", never to "approved". Only refusals (duplicate or past deadline) go to "refused". This ensures a human reviews anything the code can't confidently approve.

**G3: Change only claim_rules.py.** The given files (claim_decision.py, claims_store.py, tests/test_module4.py, receipt flow) are locked. We build only what the module asks for: the three rules in decide_claim().

## How Each Requirement Will Be Tested

- **FR1 (meal limit):** `uv run pytest tests/test_module4.py::test_exactly_at_the_meal_limit_passes` and the related tests verify amounts at the limit, over the limit, and unknown grades.
- **FR2 (deadline):** `uv run pytest tests/test_module4.py::test_thirty_days_old_passes` and `test_thirty_one_days_old_is_refused_by_fin_003` verify the boundary.
- **FR3 (duplicates):** `uv run pytest tests/test_module4.py::test_a_duplicate_is_refused_by_fin_008` and `test_same_vendor_on_another_day_is_not_a_duplicate` verify vendor normalization and date matching.
- **FR4 (decision logic):** `uv run pytest tests/test_module4.py::test_a_claim_that_passes_all_three_rules_is_approved`, `test_one_rupee_over_the_meal_limit_goes_to_the_manager_not_approval`, and `test_a_duplicate_wins_over_the_deadline` verify the returned decision and decided_by.
- **FR5 (checks trail):** `uv run pytest tests/test_module4.py::test_a_claim_that_passes_all_three_rules_is_approved` and `test_each_check_says_what_was_compared` verify the checks list structure and content.
- **All requirements together:** `uv run pytest tests/test_module4.py` passes all 11 tests. `uv run pytest` passes all tests including earlier modules. The end-to-end test with `uv run ask.py --receipt receipts/RC-14.png --as E012` followed by `uv run ask.py "Yes, file it" --as E012` returns "Approved automatically (AUTO-001)". Finally, `uv run check.py` passes every line.
