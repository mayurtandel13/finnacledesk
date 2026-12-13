# Requirement Verification Questions - Module 3b

## Questions

### 1. How should the guard detect employee IDs in the message?
- **A. Use regex pattern `\b[Ee]\d{3}\b` to match E### or e### as whole words** (recommended: matches the format, case-insensitive, word boundaries prevent false matches)
- B. Simple substring search for "E0", "E1", etc.
- C. Use a comprehensive list of all known employee IDs from the CSV
- D. Other (please describe)

**Why A:** The employee ID format is consistent (E + 3 digits), case-insensitive matching handles e012, and word boundaries ensure we don't match "E012" inside a URL or larger string. This is simple and reliable.

[Answer]:A

### 2. What should the guard's refusal message say?
- **A. Generic privacy message: "I can only show you your own information."** (recommended: doesn't reveal why, stays professional)
- B. Specific: "You asked for E012's claims, but I can only show your own."
- C. Brief: "Access denied"
- D. Other (please describe)

**Why A:** A generic message is clearer for the employee and doesn't reveal the detection logic. It's friendly and explains the limitation.

[Answer]:A

### 3. In the agent's state graph, what should the state TypedDict contain?
- A. Only conversation and reply
- **B. Conversation, reply, steps, ai_calls, tokens, and tool_results** (recommended: everything needed for the return value)
- C. Everything plus error tracking
- D. Other (please describe)

**Why B:** The state needs to track all data for the return value: the conversation history for Gemini, the final reply text, the step-by-step actions, AI call count, token usage, and tool results for citations.

[Answer]:B

### 4. What should happen if the model hits the 4-call limit without giving a text answer?
- **A. Return empty reply ("") and let handler.py substitute the fallback message** (recommended: handler already has this logic)
- B. Add a step saying "Stopped at limit" and return empty reply
- C. Return a hardcoded "Please contact Finance" message
- D. Other (please describe)

**Why A:** The handler's existing code already substitutes FINANCE_TEAM_REPLY when reply is empty, so the agent just returns "" and the fallback works naturally.

[Answer]:A

### 5. How should the routing edge decide whether to continue calling tools?
- A. Check only if tool_calls exist
- **B. Check tool_calls exist AND ai_calls < MAX_AI_CALLS** (recommended: enforces both conditions for safety)
- C. Check only if ai_calls < MAX_AI_CALLS
- D. Other (please describe)

**Why B:** We need both conditions: the model asked for tools (tool_calls not empty) AND we haven't hit the limit yet. If either fails, we should end.

[Answer]:B

### 6. Where should the conversation history be stored during the agent loop?
- A. As a list of dicts in state
- **B. As a list of types.Content objects in state** (recommended: Gemini's native format, no conversion needed)
- C. Split into separate user_messages and model_messages lists
- D. Other (please describe)

**Why B:** model_tools.call_model() expects a list of types.Content objects, and returns a Content object to append. Using Gemini's native format throughout avoids conversion and preserves thought signatures.

[Answer]:B

---

## Assumptions

1. **Employee ID format:** All employee IDs follow the pattern E### (letter E followed by exactly 3 digits). The guard will match this pattern case-insensitively.

2. **Guard runs first:** handler.py already ensures the guard runs before the agent, so we don't need to check this in our code.

3. **Tool execution:** The given `call_tool()` already handles passing asker_id in meta and returning parsed JSON results, so we just call it and use the result.

4. **Multiple tool calls per turn:** If the model asks for multiple tools in one AI call, we execute all of them before the next model call (Gemini's parallel tool calling).

5. **Step ordering:** Steps append as they happen: ai_step after each call_model(), tool_step after each call_tool(). The order in the list is the execution order.

6. **Token aggregation:** input_tokens, output_tokens, and total_tokens sum across all AI calls. Each call_model() returns usage_metadata with these fields.

7. **Tool results storage:** Each tool's result is stored as {"name": tool_name, "data": result_data} for the citations logic in handler.py.

8. **Error handling:** If a tool call fails (returns an Exception), we pass it to the model in the tool_reply so it knows the tool failed, and tool_step() shows it as "failed" in the steps.

9. **LangGraph invocation:** The graph runs with `.invoke(initial_state)` which returns the final state dict. We extract the needed fields for the return value.
