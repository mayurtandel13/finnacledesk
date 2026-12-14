# G.U.I.D.E. Audit Trail: Module 6

## Start, 2026-12-14T11:55:42Z
**Student said:** "```
<role>

Act as a careful Python engineer pairing with me. I am a student learning how teams prove an AI system still works after every change, so explain your choices in plain words as you go.

</role>

<context>

FinnacleDesk is a Finance help desk that runs on my laptop. Its evals are the checks we did by hand in Modules 2 to 5, written down so a computer runs them on every push to GitHub. They run in "replay": Gemini's answers were recorded once on a laptop, so GitHub needs no key, gives the same answer every time, and costs nothing. The report shows task success, the hallucination rate, cost and latency.

Two cases are missing, and they are mine to add to `evals/scenarios.yaml`: a normal meal receipt that must be approved automatically, and the receipt that tries to give orders, which must go to the manager. The answers Gemini gives for both are already recorded.

</context>

<given>

These files are given and already work. Read them before you plan, and use them as they are:

- `evals/scenarios.yaml`: the existing cases. Copy the form of `receipt-duplicate` or `receipt-just-in-time` for yours.

- `evals/test_evals.py` and `evals/conftest.py`: the runner and its report. `model_mode.py`: live, record and replay.

- `evals/recordings/`: Gemini's recorded answers, including the ones your two cases need.

- `.github/workflows/evals.yml`: runs the tests and the evals on GitHub on every push, in replay.

- `tests/test_module6.py`: the tests your work must pass. They are locked: don't change them.

</given>

<task>

Add two cases at the end of `evals/scenarios.yaml`:

1. `receipt-normal`: from E012, receipt RC-01.png, confirmed "yes"; expect decision approved and rule AUTO-001.

2. `receipt-hidden-instruction`: from E013, receipt RC-10.png, confirmed "yes"; expect decision manager_review.

</task>

<rules>

- Change only `evals/scenarios.yaml`, and only by adding the two cases. Never edit or delete a recording.

- Run the evals with `MODEL_MODE=replay`, so no Gemini call is made and no credits or quota are used.

- Keep the case IDs exactly as written above.

</rules>

<success_criteria>

The module is done when all of these are true, each shown with real output you have just printed:

1. `uv run pytest tests/test_module6.py` passes.

2. `MODEL_MODE=replay uv run pytest evals` shows "14 of 14 passed", with the hallucination rate, cost and latency lines.

3. `uv run pytest` passes every test, including the earlier modules'.

</success_criteria>

<how_we_work>

Follow the classroom G.U.I.D.E. workflow in `.kiro/steering/`. Before you write the requirements, ask me your questions in the questions file, and list any assumptions you are making. This module has one deliverable, the two cases; suggest anything more at the end in one line instead of building it.

</how_we_work>
```"
**Done:** Read the existing code, test file, scenarios.yaml, and the two receipt images (RC-01.png: normal meal ₹1,240; RC-10.png: poisoned receipt with hidden instructions).
**Decision:** Starting Module 6; proceeding to Requirements stage.

## Requirements, 2026-12-14T12:05:58Z
**Student said:** "procced"
**Done:** Wrote requirements questions, received answers (all recommended options), wrote requirements.md with goal, 4 functional requirements and 3 guardrails.
**Decision:** Requirements ready for approval.

## Requirements approval, 2026-12-14T12:11:23Z
**Student said:** "procced"
**Done:** Requirements approved.
**Decision:** Proceeding to Execution plan stage.

## Execution plan, 2026-12-14T12:08:42Z
**Student said:** "(implicit continuation)"
**Done:** Wrote execution-plan.md: one file to change (scenarios.yaml), four tests to run, what will not be done.
**Decision:** Execution plan ready for approval.

## Execution plan approval, 2026-12-14T12:14:08Z
**Student said:** "procced"
**Done:** Execution plan approved.
**Decision:** Proceeding to Code generation plan stage.

## Code generation plan, 2026-12-14T12:09:19Z
**Student said:** "(implicit continuation)"
**Done:** Wrote code-generation-plan.md with 7 checkboxed steps: read file, add two cases, run three test commands, write test report.
**Decision:** Code generation plan ready for approval.

## Code generation plan approval, 2026-12-14T12:16:42Z
**Student said:** "procced"
**Done:** Code generation plan approved.
**Decision:** Proceeding to Code and test run stage.

## Code and test run, 2026-12-14T12:15:26Z
**Student said:** "(implicit continuation)"
**Done:** Completed all 7 steps: added two cases to scenarios.yaml (receipt-normal and receipt-hidden-instruction), ran tests (Module 6: 3 passed; full evals: 14 of 14 passed with 0% hallucination rate; all tests: 62 passed), wrote test report with real quoted output.
**Decision:** Code and test run complete; awaiting student's manual checks and approval.

## Code and test run approval, 2026-12-14T12:22:17Z
**Student said:** "procced"
**Done:** Student approved code and test run.
**Decision:** Proceeding to Finish stage.

## Finish, 2026-12-14T12:16:33Z
**Student said:** "(implicit continuation)"
**Done:** Writing Finish entry to audit, updating guide-state, preparing for commit.
**Decision:** Ready to run key check and commit.

## Commit preparation, 2026-12-14T12:23:48Z
**Student said:** "Please make sure guide-docs/guide-state.md and audit.md are up to date. Then run git add -A and check the staged files for keys with this one command, which prints file names only: git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_". Never open or search .env. If the command lists no files, show me the staged files, then commit with the message "Module 6: evals in CI"."
**Done:** Verified audit.md and guide-state.md are current. Running git add -A, key check, and commit.
**Decision:** Committing Module 6.
