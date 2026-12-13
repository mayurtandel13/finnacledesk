# Module 3b Finish Instructions

## Summary
All code is complete and all tests pass:
- ✅ pytest: 12/12 tests passed
- ✅ Guard refuses cross-employee requests with no AI calls
- ✅ Agent loop works with LangGraph
- ✅ check.py: 8/8 checks passed

## Git Operations to Complete

PowerShell output is blocked, so please run these commands manually:

### 1. Stage all files
```bash
git add -A
```

### 2. Check for API keys (should find nothing)
```bash
git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"
```
Expected: No output (no files with keys)

### 3. Review staged files
```bash
git status --short
```
Expected staged files:
- M agent.py
- M guard.py
- M guide-docs/audit.md
- M guide-docs/guide-state.md
- A guide-docs/build/plans/code-generation-plan.md
- A guide-docs/build/test-report.md
- A guide-docs/discover/plans/execution-plan.md
- A guide-docs/discover/requirements/requirement-verification-questions.md
- A guide-docs/discover/requirements/requirements.md

Also unstage these temp files if they appear:
- module3b_tests_log.txt
- run_module3b_tests.py
- verify*.py
- do_git.py
- simple_git.py
- verify_log.txt
- git_operations.txt

### 4. Commit
```bash
git commit -m "Module 3b: the guard and the agent"
```

## Files Changed

### agent.py
- Added imports: TypedDict, StateGraph, END, model_tools functions
- Defined AgentState TypedDict
- Implemented model_step() - calls AI with tools
- Implemented tools_step() - executes requested tools
- Implemented routing() - decides next step
- Built and compiled StateGraph
- Implemented answer() - returns complete result

### guard.py
- Added import: re
- Implemented refusal_for() - detects employee IDs with regex
- Returns refusal dict or None

## Test Results Summary

All requirements met:
1. Guard refuses other employee IDs before AI call ✓
2. Agent stops after 4 AI calls ✓  
3. Steps in execution order ✓
4. All pytest tests pass ✓
5. All check.py checks pass ✓
