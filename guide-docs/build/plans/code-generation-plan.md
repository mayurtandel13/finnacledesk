# Code Generation Plan - Module 3a

## File: finnacle_mcp_server/server.py

### Step 1: Add the input model
- [X] Add `GetMyExpenseClaimsInput` class after the existing `SearchHandbookInput` class
- [X] Make it inherit from `BaseModel`
- [X] Add docstring: "The checked input of get_my_expense_claims. No fields: the model can't name an employee."
- [X] Include `pass` statement (empty class body, no fields)

### Step 2: Write the tool function signature and decorator
- [X] Add `@mcp.tool()` decorator
- [X] Define function `get_my_expense_claims(ctx: Context) -> str:`
- [X] The function takes only `ctx`, no other parameters (enforces zero inputs)

### Step 3: Write the tool's docstring
- [X] Describe what it returns: "Get the expense claims of the employee who is asking."
- [X] State it takes no input
- [X] List all nine fields with formats: claim_id, employee_id, expense_date (YYYY-MM-DD), vendor, category, amount (number in rupees), status, decided_by, submitted_on (YYYY-MM-DD)
- [X] State claims are sorted newest first by expense_date

### Step 4: Check for asker_id (security guardrail)
- [X] Call `asker_id = asker_id_from(ctx)` to get who is asking
- [X] If asker_id is None or empty, raise ValueError with message: "Cannot determine who is asking. The request must include asker_id in meta."
- [X] Add logger.info line showing which employee called the tool

### Step 5: Read and parse the CSV file
- [X] Import csv and Path at the top of the file
- [X] Define path: `Path(__file__).parent.parent / "data" / "expense_claims.csv"`
- [X] Open the file with encoding='utf-8'
- [X] Use csv.DictReader to read rows as dictionaries
- [X] Convert to a list of dictionaries

### Step 6: Filter claims for the asker
- [X] Filter the list to keep only rows where `row["employee_id"] == asker_id`
- [X] Store in a variable `my_claims`

### Step 7: Sort claims newest first
- [X] Sort `my_claims` by `expense_date` field in descending order (reverse=True)
- [X] Use sorted() with lambda key function

### Step 8: Convert amount to number
- [X] For each claim in the sorted list, convert the `amount` field from string to int
- [X] Handle the case where amount might be empty (though it shouldn't be in our data)

### Step 9: Return JSON
- [X] Use `json.dumps(my_claims, ensure_ascii=False)` to convert to JSON string
- [X] Return the JSON string

### Step 10: Run the locked tests
- [X] Execute `uv run pytest tests/test_module3a.py`
- [X] Verify all 7 tests pass

### Step 11: Run the tools_check script for E017
- [X] Execute `uv run tools_check.py --as E017`
- [X] Verify output shows only EXP-0033

### Step 12: Run the tools_check script for E012
- [X] Execute `uv run tools_check.py --as E012`
- [X] Verify output shows EXP-0031 and EXP-0027 in that order

### Step 13: Run the system check
- [X] Execute `uv run check.py`
- [X] Verify all checks pass
