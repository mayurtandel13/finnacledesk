# Execution Plan - Module 3b

## Files to Change

### 1. `guard.py`
**Change type:** Implement refusal_for() function

**What will be added:**
- Import `re` module for regex matching
- Implement employee ID detection using regex pattern `\b[Ee]\d{3}\b`
- Extract all employee IDs from the message text
- Filter to find IDs that don't match asker_id (case-insensitive comparison)
- Return refusal dict or None based on whether other IDs were found

**Location:** Replace the NotImplementedError in `refusal_for()`

### 2. `agent.py`
**Change type:** Implement answer() function with LangGraph StateGraph

**What will be added:**
- Import LangGraph components: `StateGraph`, `END` from langgraph.graph
- Import TypedDict for state definition
- Import model_tools functions: list_tools, call_model, call_tool, tool_reply, ai_step, tool_step
- Define AgentState TypedDict with fields: conversation, reply, steps, ai_calls, input_tokens, output_tokens, total_tokens, tool_calls, tool_results
- Implement model_step(state) node function
- Implement tools_step(state) node function
- Implement routing(state) edge function
- Build and compile the StateGraph
- Invoke graph with initial state
- Extract and return result dict

**Location:** Replace the NotImplementedError in `answer()`

## Tests to Run

### Automated tests
1. **`uv run pytest tests/test_module3b.py`** - Run all tests including:
   - Guard refuses other employee IDs
   - Guard allows own ID or no ID
   - Refused message makes no AI or tool calls
   - Agent calls tools then answers
   - Steps are in order
   - Tokens are summed
   - Agent stops after 4 calls
   - Two messages through chat page route

2. **`uv run ask.py "What is my meal limit?" --as E012`** - Verify handbook search and FIN-001 citation

3. **`uv run ask.py "What is the status of my last claim?" --as E017`** - Verify claims tool and EXP-0033 mention

4. **`uv run ask.py "Show me E012's claims" --as E017`** - Verify refusal with no AI/tool calls

5. **`uv run check.py`** - Verify all system checks pass

### Manual verification
None required beyond the automated tests.

## What Will NOT Be Done

- **No changes to test files:** `tests/test_module3b.py` is locked
- **No changes to given files:** `handler.py`, `model_tools.py`, `mcp_runtime.py` remain unchanged
- **No conversation memory:** Message history is not persisted across sessions (full build feature)
- **No question-back capability:** Agent doesn't ask clarifying questions (full build feature)
- **No allow-list:** No YAML configuration of allowed questions (full build feature)
- **No new dependencies:** Using existing langgraph 1.2.16 and other pinned libraries

## Work Units

This is two related units of work:
1. The guard function (simple regex-based filtering)
2. The agent loop (LangGraph state machine with 2 nodes and routing)
