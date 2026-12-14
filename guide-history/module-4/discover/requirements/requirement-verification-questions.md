# Requirement Verification Questions — Module 4

## Question 1: Date comparison boundary
When checking if a claim is "at most 30 days old", which day counts as day 30?

**Example:** Today is 2026-12-09. An expense dated 2026-11-09 is exactly 30 days ago.

A. The expense_date itself (2026-11-09 passes, 2026-11-08 fails)  
B. One day before (2026-11-10 passes, 2026-11-09 fails)  
C. The difference in calendar days (30 days or fewer passes)  
D. Other (please describe)

**Recommended:** A — The expense dated 30 days before today passes; 31 days before fails. This matches the test `test_thirty_days_old_passes` which expects 2026-11-09 to pass when today is 2026-12-09.

[Answer]:A

---

## Question 2: Vendor normalization details
When comparing vendors for duplicates, what exact normalization do we apply?

A. Lower case, strip leading/trailing spaces, reduce interior runs of spaces to one space each  
B. Lower case, strip all spaces everywhere  
C. Case-insensitive only, preserve spacing  
D. Other (please describe)

**Recommended:** A — This matches the test example where "Cafe  Aroma " (with extra spaces) matches "CAFE AROMA". The docstring says "ignoring capitals and extra spaces", and `claims_store.py` shows a `normalise_vendor()` function that uses this exact approach.

[Answer]:A

---

## Question 3: Empty or missing grade handling
When an employee's grade is missing or unknown (empty string ""), how should decide_claim handle meal limit checks?

A. Treat it as failing FIN-001 and return manager_review  
B. Skip FIN-001 entirely and only check the other two rules  
C. Treat unknown grades as having no known limit and send to manager_review  
D. Other (please describe)

**Recommended:** C — The test `test_no_known_limit_for_the_grade_goes_to_the_manager` expects an empty grade to result in manager_review. The docstring says "anything not clearly fine goes to a person, never to approval."

[Answer]:C

---

## Question 4: Check order and "decided_by" priority
When multiple rules fail, which rule_id goes in "decided_by"?

A. The first rule that failed, in the order FIN-001, FIN-003, FIN-008  
B. The last rule that failed  
C. FIN-008 (duplicate) takes priority over others if it fails  
D. Other (please describe)

**Recommended:** C — The test `test_a_duplicate_wins_over_the_deadline` expects decided_by to be "FIN-008" even when both FIN-003 and FIN-008 fail. The docstring says refusals are "FIN-008 if a duplicate, else FIN-003 if past the deadline", showing duplicate has priority.

[Answer]:C

---

## Question 5: What goes in the "checked" field?
Each check dict needs a "checked" field showing what was compared. What level of detail?

A. Just the values (e.g., "2500 against 2500")  
B. Descriptive text with values (e.g., "Amount ₹2,500 against limit ₹2,500 for grade 3")  
C. Brief technical comparison (e.g., "amount=2500, limit=2500, grade=3")  
D. Other (please describe)

**Recommended:** B — The test `test_each_check_says_what_was_compared` only verifies that "checked" is non-empty and "passed" is boolean, so we have flexibility. Descriptive text matches the pattern in `claim_decision.py` where AUTO-001 checks include readable descriptions like "category read from the receipt: meal".

[Answer]:B
---

## Question 6: When all checks pass but grade has no limit
If FIN-003 and FIN-008 pass, but the grade is not in the meal_limit dict, what should the result be?

A. approved (the two rules that could be checked passed)  
B. manager_review with decided_by ""  
C. refused with decided_by "FIN-001"  
D. Other (please describe)

**Recommended:** B — The test `test_no_known_limit_for_the_grade_goes_to_the_manager` expects manager_review. The docstring says "anything not clearly fine goes to a person, never to approval" and "for example... no limit known for the grade."

[Answer]:B

---

## Assumptions

1. **Date objects, not strings:** The function receives `today` as a `datetime.date` object, and `expense_date` in the claim dict is a string in "YYYY-MM-DD" format that we parse into a date for comparison.

2. **All three checks always run:** Even if FIN-001 fails, we still check FIN-003 and FIN-008 so the checks list always has all three entries. This gives complete visibility into what was tested.

3. **Duplicate set includes all earlier claims:** The duplicate check builds a set from every claim in `earlier_claims`, regardless of their status (approved, refused, manager_review). A duplicate is a duplicate even if the earlier one was refused.

4. **Amount is provided as a number:** The claim dict's "amount" field is already a float or int, not a string that needs parsing.

5. **Vendor in earlier_claims is never None:** Every earlier claim has a "vendor" string, though it might be empty.

6. **Rules dict structure is fixed:** The rules dict always has the shape `{"meal_limit": {grade: amount, ...}, "max_age_days": int}`, matching the test's RULES constant.
