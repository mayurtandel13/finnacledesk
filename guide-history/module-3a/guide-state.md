# G.U.I.D.E. State - Module 3a

**Current Stage:** Complete

**Stages Done:** Start, Requirements, Execution Plan, Code Generation Plan, Code and Test Run, Finish

---

## Module 3a Complete

The `get_my_expense_claims` tool is implemented, tested, and committed. The tool enforces the critical security rule: an employee can never see another person's claims. The asker's identity comes from the system's metadata, not from the AI model's arguments.

---

## Module 3a: Expense Claims Tool

This module adds the first tool that works with private employee data: `get_my_expense_claims`. The tool returns an employee's own expense claims and nothing else, ensuring no employee can ever see another person's data through any prompt.

**Key constraint:** The tool learns who is asking from the system (the `_meta` field), never from the AI model's arguments, so the model cannot name an employee.
