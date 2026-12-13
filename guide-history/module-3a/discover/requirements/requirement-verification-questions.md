# Requirement Verification Questions - Module 3a

## Questions

### 1. What should the tool return when an employee has no claims?
- **A. An empty list `[]`** (recommended: matches JSON convention, easy for the model to handle)
- B. An error message
- C. A message saying "No claims found"
- D. Other (please describe)

**Why A:** An empty list is the natural JSON representation of "no results" and the test file expects this behavior (test_an_unknown_employee_gets_no_claims expects `[]`).

[Answer]:A

### 2. Should the tool include the `decided_by` field in the returned claims?
- **A. Yes, include all fields from the CSV** (recommended: gives complete information)
- B. No, exclude internal fields like decided_by
- C. Only include fields mentioned in the success criteria
- D. Other (please describe)

**Why A:** Complete data is more useful, and the test checks for 8 specific fields but doesn't prohibit additional ones. The decided_by field could be useful for understanding claim history.

[Answer]:A

### 3. What format should the amount field use?
- A. String with currency symbol: "4200 INR"
- **B. Numeric value only: 4200** (recommended: easier for calculations, model can format)
- C. String of the number: "4200"
- D. Other (please describe)

**Why B:** The CSV contains numeric values, and keeping them as numbers preserves data type for any calculations. The description will specify these are rupees.

[Answer]:B

### 4. How should the tool handle a malformed or missing asker_id in the meta?
- **A. Raise a clear error: "Cannot determine who is asking. The request must include asker_id in meta."** (recommended: explicit security failure)
- B. Return an empty list
- C. Log the error and return empty list
- D. Other (please describe)

**Why A:** This is a security-critical check. If the system can't identify who is asking, the tool must fail loudly rather than silently, and the test file expects an error (test_a_call_with_no_asker_is_refused).

[Answer]:A

---

## Assumptions

1. **Data source:** The tool reads from `data/expense_claims.csv` using the same approach as other data files in the project (reading CSV files directly).

2. **Sorting:** "Newest first" means sorting by `expense_date` descending (most recent expense date first), not by `submitted_on` date. This matches business logic where you want to see your most recent expenses.

3. **Date format:** The CSV already has dates in YYYY-MM-DD format, so we'll preserve that format in the JSON output.

4. **Employee matching:** We match claims where `employee_id` in the CSV exactly equals the `asker_id` from the meta. Case-sensitive exact match.

5. **Status field:** We return claims in all statuses (approved, pending, rejected if any exist). The employee should see all their claims regardless of status.

6. **Field names:** The tool returns field names exactly as they appear in the CSV (snake_case: claim_id, employee_id, expense_date, etc.).
