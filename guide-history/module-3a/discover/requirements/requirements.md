# Requirements - Module 3a: Expense Claims Tool

## Goal

Add a secure tool to FinnacleDesk's MCP server that returns an employee's own expense claims. The tool enforces the most critical security rule for financial systems: an employee can never see another person's claims, no matter how the question is phrased.

## Functional Requirements

**FR1: Personal claims only**  
The tool returns only the expense claims belonging to the employee who is asking, identified by matching the `employee_id` in the CSV to the `asker_id` from the system. Claims are sorted newest first by `expense_date` (most recent expense date appears first).

*Test:* Call the tool as E017 and verify it returns only EXP-0033. Call as E012 and verify it returns EXP-0031 and EXP-0027 in that order.

**FR2: Complete claim data**  
Each returned claim includes all nine fields from `data/expense_claims.csv`: claim_id, employee_id, expense_date, vendor, category, amount (as a number in rupees), status, decided_by, and submitted_on. Dates stay in YYYY-MM-DD format.

*Test:* Check that a claim has all eight required fields (claim_id, employee_id, expense_date, vendor, category, amount, status, submitted_on) and that expense_date matches the YYYY-MM-DD format.

**FR3: No claims returns empty list**  
When an employee has no claims, or the asker_id doesn't match any employee, the tool returns an empty JSON array `[]`, not an error.

*Test:* Call the tool as E999 (unknown employee) and verify it returns `[]`.

**FR4: No model-controlled inputs**  
The tool accepts no input parameters at all. The AI model receives a Pydantic schema with no fields, so it has no way to specify an employee ID in its arguments.

*Test:* Inspect the tool's inputSchema and verify it has no properties.

## Guardrails

**G1: System-only identity**  
Who is asking comes from `ctx.request_context.meta.asker_id`, set by the desk's `mcp_runtime.py`, never from the AI model's arguments. The tool reads this with `getattr(ctx.request_context.meta, "asker_id", None)` because meta is an object, not a dictionary. If asker_id is missing or None, the tool raises an error immediately: "Cannot determine who is asking. The request must include asker_id in meta." This prevents any execution path where the caller's identity is unknown.

*How code enforces:* The function checks asker_id at the start and raises ValueError if it's missing, before reading any data.

*Test:* Call the tool with no meta and verify it fails with an error message containing "asker".

**G2: No side effects on communication**  
The MCP server communicates with the desk over standard output using JSON-RPC. The tool logs only to standard error (using Python's `logger`), never printing to standard output, so the connection never breaks.

*How code enforces:* All logging uses `logger.info()` or `logger.error()`, which write to stderr by Python's default logging configuration.

*Test:* The tool calls complete successfully in all tests (a print to stdout would break the MCP protocol and cause failures).
