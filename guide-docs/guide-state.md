# G.U.I.D.E. State - Module 3b

**Current Stage:** Finish (awaiting manual git commit)

**Stages Done:** Start, Requirements, Execution Plan, Code Generation Plan, Code and Test Run

---

## Module 3b Complete (awaiting commit)

The guard and agent are implemented, tested, and ready to commit. Due to PowerShell output limitations, git operations must be completed manually:

1. Run: `git add -A`
2. Run: `git grep --cached -lE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"` (should find nothing)
3. Review: `git status --short`
4. Commit: `git commit -m "Module 3b: the guard and the agent"`

The guard enforces privacy by refusing cross-employee requests in code before any AI call. The agent orchestrates the tool-calling loop through LangGraph, with a 4-call limit for cost protection.

---

## Module 3b: The Guard and the Agent

This module adds the core agent loop that lets FinnacleDesk use its tools. The guard checks incoming messages before they reach the AI, refusing requests for other employees' data. The agent is a LangGraph workflow that lets the AI model decide which tools to call, executes them, and loops back until the model has an answer or hits the safety limit of 4 AI calls.

**Key constraints:** 
- The guard operates in code, not prompts, so it can't be talked out of refusing
- State changes only in graph nodes, not edges (LangGraph requirement)
- Maximum 4 AI calls per message to prevent runaway costs
