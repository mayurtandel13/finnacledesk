"""Module 3b: the agent. The AI model decides which tool to call; the desk calls it; the model answers.

Use the helpers in model_tools.py: list_tools(), call_model(), call_tool(), tool_reply(),
ai_step() and tool_step().
"""

import time
from typing import TypedDict

from google.genai import types
from langgraph.graph import END, StateGraph
from mcp import ClientSession

from model_tools import ai_step, call_model, call_tool, list_tools, tool_reply, tool_step

MAX_AI_CALLS = 4  # a confused model must not loop and spend money


class AgentState(TypedDict):
    """The state that flows through the LangGraph nodes."""
    conversation: list  # list of types.Content objects for Gemini
    reply: str  # the final answer text
    steps: list  # the "What I did" action log
    ai_calls: int  # count of model calls
    input_tokens: int
    output_tokens: int
    total_tokens: int
    tool_calls: list  # tool calls from the last model response
    tool_results: list  # for handler's citation logic
    session: ClientSession  # MCP session (passed through state)
    asker_id: str  # who is asking (passed through state)


async def model_step(state: AgentState) -> AgentState:
    """Call the AI model with the conversation and available tools."""
    # Get the tools available from the MCP server
    tools = await list_tools(state["session"])
    
    # Call the model with the conversation history
    result = await call_model(state["conversation"], tools)
    
    # Update state with the results
    state["ai_calls"] += 1
    state["input_tokens"] += result["usage_metadata"]["input_tokens"]
    state["output_tokens"] += result["usage_metadata"]["output_tokens"]
    state["total_tokens"] += result["usage_metadata"]["total_tokens"]
    
    # Append the model's response to the conversation
    state["conversation"].append(result["content"])
    
    # Store tool calls for the routing decision
    state["tool_calls"] = result["tool_calls"]
    
    # If the model gave a text answer, save it
    if result["text"]:
        state["reply"] = result["text"]
    
    # Add this AI call to the steps
    state["steps"].append(ai_step(state["ai_calls"], result))
    
    return state


async def tools_step(state: AgentState) -> AgentState:
    """Execute the tools the model requested."""
    calls_and_results = []
    
    for tool_call in state["tool_calls"]:
        start = time.time()
        try:
            # Call the tool through MCP
            result = await call_tool(
                state["session"],
                tool_call.name,
                tool_call.args,
                state["asker_id"]
            )
        except Exception as e:
            # If the tool fails, pass the error to the model
            result = e
        
        seconds = round(time.time() - start, 2)
        
        # Add to the action log
        state["steps"].append(tool_step(tool_call.name, result, seconds))
        
        # Save for citations
        state["tool_results"].append({"name": tool_call.name, "data": result})
        
        # Collect for the tool reply message
        calls_and_results.append((tool_call, result))
    
    # Create the tool response message for Gemini
    tool_response = tool_reply(calls_and_results)
    state["conversation"].append(tool_response)
    
    # Clear tool_calls so routing knows we're done with them
    state["tool_calls"] = []
    
    return state


def routing(state: AgentState) -> str:
    """Decide where to go next: call tools, or end."""
    # Continue if the model asked for tools AND we haven't hit the limit
    if state.get("tool_calls") and state["ai_calls"] < MAX_AI_CALLS:
        return "tools"
    else:
        return END


async def answer(session: ClientSession, text: str, asker_id: str) -> dict:
    """Answer one message with a LangGraph StateGraph: a model step, a tool step, and a routing edge.

    Start the conversation with the employee's message:
        [types.Content(role="user", parts=[types.Part(text=text)])]
    After the model step, the edge goes to the tool step if the model asked for tools (and fewer
    than MAX_AI_CALLS calls have been made), otherwise it ends. After the tool step, go back to the
    model. Change state only inside the steps; LangGraph ignores state changed in an edge.

    Return a dict with:
    - reply: the model's final text ("" if it stopped at the limit without one);
    - steps: the "What I did" lines in the order they happened (use ai_step() and tool_step());
    - ai_calls, input_tokens, output_tokens, total_tokens: summed over the AI calls;
    - tool_results: a list of {"name": tool name, "data": what the tool returned}.
    """
    # Build the graph
    graph = StateGraph(AgentState)
    
    # Add the two nodes
    graph.add_node("model", model_step)
    graph.add_node("tools", tools_step)
    
    # Start at the model
    graph.set_entry_point("model")
    
    # After model: either call tools or end
    graph.add_conditional_edges(
        "model",
        routing,
        {END: END, "tools": "tools"}
    )
    
    # After tools: go back to model
    graph.add_edge("tools", "model")
    
    # Compile the graph
    app = graph.compile()
    
    # Create the initial state
    initial_state: AgentState = {
        "conversation": [types.Content(role="user", parts=[types.Part(text=text)])],
        "reply": "",
        "steps": [],
        "ai_calls": 0,
        "input_tokens": 0,
        "output_tokens": 0,
        "total_tokens": 0,
        "tool_calls": [],
        "tool_results": [],
        "session": session,
        "asker_id": asker_id,
    }
    
    # Run the graph
    final_state = await app.ainvoke(initial_state)
    
    # Extract and return the result
    return {
        "reply": final_state["reply"],
        "steps": final_state["steps"],
        "ai_calls": final_state["ai_calls"],
        "input_tokens": final_state["input_tokens"],
        "output_tokens": final_state["output_tokens"],
        "total_tokens": final_state["total_tokens"],
        "tool_results": final_state["tool_results"],
    }
