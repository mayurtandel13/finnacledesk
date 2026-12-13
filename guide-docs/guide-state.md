# G.U.I.D.E. State - Module 3a

**Current Stage:** Finish

**Stages Done:** Start, Requirements, Execution Plan, Code Generation Plan, Code and Test Run

---

## Module 3a: Expense Claims Tool

This module adds the first tool that works with private employee data: `get_my_expense_claims`. The tool returns an employee's own expense claims and nothing else, ensuring no employee can ever see another person's data through any prompt.

**Key constraint:** The tool learns who is asking from the system (the `_meta` field), never from the AI model's arguments, so the model cannot name an employee.
