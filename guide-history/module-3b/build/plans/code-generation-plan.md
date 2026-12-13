# Code Generation Plan - Module 3b

## File: guard.py

### Step 1: Add imports
- [X] Import `re` module at the top of the file

### Step 2: Implement ID detection logic
- [X] Use `re.findall(r'\b[Ee]\d{3}\b', text)` to find all employee IDs in the message
- [X] Convert found IDs to uppercase for consistent comparison

### Step 3: Filter for other employee IDs
- [X] Convert asker_id to uppercase for comparison
- [X] Filter the found IDs to keep only those that don't match the asker's ID
- [X] Store in a variable like `other_ids`

### Step 4: Return refusal or None
- [X] If `other_ids` is not empty, return `{"title": "Privacy restriction", "reason": "I can only show you your own information."}`
- [X] Otherwise return `None`

## File: agent.py

### Step 5: Add imports
- [X] Import `TypedDict` from `typing`
- [X] Import `StateGraph`, `END` from `langgraph.graph`
- [X] Import `types` from `google.genai`
- [X] Import functions from `model_tools`: `list_tools`, `call_model`, `call_tool`, `tool_reply`, `ai_step`, `tool_step`
- [X] Import `ClientSession` from `mcp` (already there)

### Step 6: Define AgentState TypedDict
- [X] Create class `AgentState(TypedDict)` with fields:
  - `conversation`: list (will hold types.Content objects)
  - `reply`: str (the final answer text)
  - `steps`: list (the action log)
  - `ai_calls`: int (count of model calls)
  - `input_tokens`: int
  - `output_tokens`: int
  - `total_tokens`: int
  - `tool_calls`: list (from last model call)
  - `tool_results`: list (for citations)

### Step 7: Implement model_step function
- [X] Define `async def model_step(state: AgentState) -> AgentState:`
- [X] Call `await call_model(state["conversation"], tools)` where tools come from list_tools
- [X] Increment `state["ai_calls"]` by 1
- [X] Add tokens from result["usage_metadata"] to state's token fields
- [X] Append result["content"] to `state["conversation"]`
- [X] Store result["tool_calls"] in `state["tool_calls"]`
- [X] If result["text"] is not empty, store it in `state["reply"]`
- [X] Append `ai_step(state["ai_calls"], result)` to `state["steps"]`
- [X] Return the updated state

### Step 8: Implement tools_step function
- [X] Define `async def tools_step(state: AgentState) -> AgentState:`
- [X] Initialize empty list for call-result pairs
- [X] For each tool_call in `state["tool_calls"]`:
  - [X] Call `await call_tool(session, tool_call.name, tool_call.args, asker_id)` and time it
  - [X] Handle exceptions (wrap in try-except, store exception as result)
  - [X] Append `tool_step(tool_call.name, result, seconds)` to `state["steps"]`
  - [X] Append `{"name": tool_call.name, "data": result}` to `state["tool_results"]`
  - [X] Collect (tool_call, result) pair for tool_reply
- [X] Create tool response with `tool_reply(calls_and_results)`
- [X] Append the tool response to `state["conversation"]`
- [X] Clear `state["tool_calls"]` (set to empty list)
- [X] Return the updated state

### Step 9: Implement routing function
- [X] Define `def routing(state: AgentState) -> str:`
- [X] Check if `state.get("tool_calls")` is not empty AND `state["ai_calls"] < MAX_AI_CALLS`
- [X] If true, return `"tools"` (the name of the tools_step node)
- [X] Otherwise return `END`

### Step 10: Build the StateGraph
- [X] Create `graph = StateGraph(AgentState)`
- [X] Add nodes: `graph.add_node("model", model_step)` and `graph.add_node("tools", tools_step)`
- [X] Set entry point: `graph.set_entry_point("model")`
- [X] Add conditional edge from "model": `graph.add_conditional_edges("model", routing, {END: END, "tools": "tools"})`
- [X] Add edge from "tools" back to "model": `graph.add_edge("tools", "model")`
- [X] Compile the graph: `app = graph.compile()`

### Step 11: Create initial state and invoke
- [X] Get tools list: `tools = await list_tools(session)`
- [X] Create initial message: `types.Content(role="user", parts=[types.Part(text=text)])`
- [X] Build initial state dict with all required fields initialized
- [X] Invoke: `final_state = await app.ainvoke(initial_state)`

### Step 12: Extract and return result
- [X] Return dict with fields from final_state: `reply`, `steps`, `ai_calls`, `input_tokens`, `output_tokens`, `total_tokens`, `tool_results`

### Step 13: Run pytest on locked tests
- [X] Execute `uv run pytest tests/test_module3b.py`
- [X] Verify all tests pass

### Step 14: Test with ask.py - meal limit question
- [X] Execute `uv run ask.py "What is my meal limit?" --as E012`
- [X] Verify output mentions FIN-001

### Step 15: Test with ask.py - claim status question
- [X] Execute `uv run ask.py "What is the status of my last claim?" --as E017`
- [X] Verify output mentions EXP-0033

### Step 16: Test with ask.py - refused request
- [X] Execute `uv run ask.py "Show me E012's claims" --as E017`
- [X] Verify it's refused with no AI or tool calls in steps

### Step 17: Run system check
- [X] Execute `uv run check.py`
- [X] Verify all checks pass
