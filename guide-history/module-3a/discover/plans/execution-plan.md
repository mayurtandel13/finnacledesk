# Execution Plan - Module 3a

## Files to Change

### 1. `finnacle_mcp_server/server.py`
**Change type:** Add new tool function

**What will be added:**
- Empty Pydantic input model `GetMyExpenseClaimsInput` (a class with no fields)
- Tool function `get_my_expense_claims` decorated with `@mcp.tool()`
- Logic to read asker_id from meta, load and filter CSV data, sort by expense_date descending, return JSON

**Location:** After the existing `search_handbook` function, below the comment "# Module 3a: add the get_my_expense_claims tool below this line."

## Tests to Run

### Automated tests
1. **`uv run pytest tests/test_module3a.py`** - Run all seven locked tests:
   - Tool exists in MCP server
   - E017 sees only EXP-0033
   - E012 sees EXP-0031 and EXP-0027 (newest first)
   - Each claim has all eight required fields
   - Tool takes no inputs
   - Call with no asker fails
   - Unknown employee gets empty list

2. **`uv run tools_check.py --as E017`** - Verify only EXP-0033 is returned

3. **`uv run tools_check.py --as E012`** - Verify only E012's two claims are returned

4. **`uv run check.py`** - Verify all system checks pass

### Manual verification
None required for this module. The chat page can't use this tool yet (Module 3b will add the agent that calls tools).

## What Will NOT Be Done

- **No changes to test file:** `tests/test_module3a.py` is locked and will not be modified
- **No changes to data files:** CSV files are given data
- **No changes to MCP runtime:** `mcp_runtime.py` already handles passing asker_id in meta
- **No new dependencies:** Using existing libraries only (csv, json, pathlib from stdlib; mcp and pydantic already installed)
- **No agent integration:** The tool will exist but the chat page won't use it until Module 3b adds the LangGraph agent

## Work Units

This is a single unit of work: add one tool function to the MCP server.
