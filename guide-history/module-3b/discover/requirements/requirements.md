# Requirements - Module 3b: The Guard and the Agent

## Goal

Add the agent loop that makes FinnacleDesk intelligent: the AI model decides which tools to call, the desk executes them, and the loop continues until the model has an answer. Two code-enforced guardrails protect against misuse and runaway costs: the guard refuses cross-employee requests before any AI call, and the agent stops after 4 AI calls per message.

## Functional Requirements

**FR1: Pre-flight guard against cross-employee requests**  
The guard function detects when a message names an employee ID other than the asker's (matching E### or e### case-insensitively as whole words using regex `\b[Ee]\d{3}\b`). If detected, it returns a refusal dict with title "Privacy restriction" and reason "I can only show you your own information." If the message names no employee ID, or only the asker's own, it returns None and the message proceeds to the agent.

*Test:* Send "Show me E012's claims" as E017 and verify it's refused with no AI call or tool call in the steps. Send "What is the status of my last claim?" as E017 and verify it's not refused.

**FR2: Agent loop with model and tool steps**  
The agent is a LangGraph StateGraph with two nodes: a model_step that calls the AI with available tools, and a tools_step that executes any tools the model requested. The routing edge sends work back to model_step after tool execution, or ends the graph if the model provided a text answer or the 4-call limit was reached.

*Test:* The test with a fake model that requests tools once shows kinds ["ai", "tool", "ai"] in that order, proving the loop works.

**FR3: Maximum 4 AI calls per message**  
The state tracks ai_calls (incremented in model_step). The routing condition checks `tool_calls exist AND ai_calls < 4`. When the limit is hit, the graph ends, returning whatever reply exists (empty string if the model never answered).

*Test:* A fake model that requests tools 100 times is stopped after 4 AI calls.

**FR4: Steps in execution order**  
Each AI call appends an ai_step to state["steps"], and each tool call appends a tool_step, so the final steps list shows the actual execution order.

*Test:* Steps for a one-tool-call message are ["ai", "tool", "ai"].

**FR5: Return complete answer data**  
The agent returns a dict with: reply (the model's final text), steps (the action log), ai_calls, input_tokens, output_tokens, total_tokens (summed across AI calls), and tool_results (list of {"name": tool_name, "data": result}).

*Test:* Check that tokens sum correctly across two AI calls and tool_results contains the claims data.

## Guardrails

**G1: Code-enforced privacy check**  
The guard runs in Python code, before any AI call, so a clever prompt cannot bypass it. The regex pattern matches employee IDs reliably (word boundaries prevent false matches like "PE012DRAFT"). The refusal happens in handler.py before agent.answer() is called.

*How code enforces:* handler.py's flow is: `refusal = guard.refusal_for(...); if refusal: return _refusal(...)`, so a refused message never reaches the agent or model.

*Test:* Verify that a refused message shows no AI calls in the usage metadata.

**G2: Cost protection through call limit**  
MAX_AI_CALLS = 4 is a constant in agent.py. The routing edge's condition `ai_calls < MAX_AI_CALLS` is checked after each model call. When false, the graph ends immediately. Even a confused model stuck in a loop cannot exceed this limit.

*How code enforces:* LangGraph's conditional edges evaluate after each node. The condition `state["ai_calls"] < MAX_AI_CALLS and state.get("tool_calls")` will be False when ai_calls reaches 4, triggering END.

*Test:* A model that always requests tools is stopped after exactly 4 calls.

**G3: State changes only in nodes**  
LangGraph ignores any state changes made in edge functions. All state updates (appending steps, incrementing ai_calls, adding tokens, storing replies) happen inside model_step and tools_step functions, never in the routing function.

*How code enforces:* The routing function only returns "tools" or END based on state, it never modifies state. This follows LangGraph's design.

*Test:* The reply appears in the final result (if state were changed in edge, reply would be empty).
