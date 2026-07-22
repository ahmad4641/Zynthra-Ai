import json
import logging
from app.services.providers.openrouter_provider import call_openrouter_messages
from app.tools import get_tools_for_agent

logger = logging.getLogger(__name__)

def run_agentic_loop(
    prompt: str, 
    system_prompt: str, 
    memory_context: str, 
    model_id: str, 
    tool_names: list[str],
    max_iterations: int = 5
) -> str:
    """
    Executes the ReAct loop: reasoning, tool calling, and observing until a final answer is reached.
    """
    tools = get_tools_for_agent(tool_names)
    openai_tools = [t.to_openai_schema() for t in tools] if tools else None

    # Construct initial messages
    full_system_prompt = system_prompt
    if memory_context:
        full_system_prompt += f"\n\n{memory_context}"

    messages = [
        {"role": "system", "content": full_system_prompt},
        {"role": "user", "content": prompt}
    ]

    for iteration in range(max_iterations):
        logger.info(f"Agentic loop iteration {iteration + 1}/{max_iterations}")
        
        response = call_openrouter_messages(messages, model_id, tools=openai_tools)
        
        # Append assistant's response to history
        # OpenRouter returns a dict like {"role": "assistant", "content": "...", "tool_calls": [...]}
        # We need to clean it up before appending, as None values might cause issues depending on the model.
        assistant_message = {"role": "assistant"}
        if response.get("content"):
            assistant_message["content"] = response["content"]
        if response.get("tool_calls"):
            assistant_message["tool_calls"] = response["tool_calls"]
            
        messages.append(assistant_message)

        if not response.get("tool_calls"):
            # No tools called, the agent has finished its task
            return response.get("content", "")

        # Agent decided to call tools
        for tool_call in response["tool_calls"]:
            function_name = tool_call["function"]["name"]
            try:
                arguments = json.loads(tool_call["function"]["arguments"])
            except json.JSONDecodeError:
                arguments = {}

            logger.info(f"Agent called tool: {function_name} with args: {arguments}")

            # Execute tool
            tool = next((t for t in tools if t.name == function_name), None)
            if tool:
                try:
                    result = tool.execute(**arguments)
                except Exception as e:
                    result = f"Error executing {function_name}: {str(e)}"
            else:
                result = f"Error: Tool {function_name} not found."

            # Append tool result
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "name": function_name,
                "content": str(result)
            })

    # If we hit max iterations without a final answer
    return "The agent reached the maximum number of iterations without finding a final answer."

from app.services.providers.openrouter_provider import call_openrouter_stream
from app.observability.tracer import Tracer
import uuid

def run_agentic_loop_stream(
    prompt: str, 
    system_prompt: str, 
    memory_context: str, 
    model_id: str, 
    tool_names: list[str],
    max_iterations: int = 5,
    user_id: str = None
):
    """
    Executes the ReAct loop but yields JSON encoded SSE events for real-time frontend updates.
    """
    tools = get_tools_for_agent(tool_names)
    openai_tools = [t.to_openai_schema() for t in tools] if tools else None

    full_system_prompt = system_prompt
    if memory_context:
        full_system_prompt += f"\n\n{memory_context}"

    messages = [
        {"role": "system", "content": full_system_prompt},
        {"role": "user", "content": prompt}
    ]

    # Initialize a new trace session for this loop
    session_id = str(uuid.uuid4())
    tracer = Tracer(user_id=user_id, session_id=session_id)

    for iteration in range(max_iterations):
        logger.info(f"Agentic stream loop iteration {iteration + 1}/{max_iterations}")
        
        stream_gen = call_openrouter_stream(messages, model_id, tools=openai_tools, tracer=tracer)

        
        has_tools = False
        final_content = ""
        final_tool_calls = []
        
        for chunk in stream_gen:
            if chunk["type"] == "content":
                final_content += chunk["data"]
                # Yield raw content delta for UI
                yield json.dumps({"type": "content_delta", "data": chunk["data"]}) + "\n"
                
            elif chunk["type"] == "tool_calls":
                has_tools = True
                final_tool_calls = chunk["data"]
                
                # Notify UI that we are executing tools
                for tc in final_tool_calls:
                    yield json.dumps({
                        "type": "tool_call", 
                        "name": tc["function"]["name"],
                        "arguments": tc["function"]["arguments"]
                    }) + "\n"
        
        # Append assistant's response to history
        assistant_message = {"role": "assistant"}
        if final_content:
            assistant_message["content"] = final_content
        if final_tool_calls:
            assistant_message["tool_calls"] = final_tool_calls
            
        messages.append(assistant_message)

        if not has_tools:
            # We are done!
            return

        # Execute tools and append results
        for tool_call in final_tool_calls:
            function_name = tool_call["function"]["name"]
            try:
                arguments = json.loads(tool_call["function"]["arguments"])
            except json.JSONDecodeError:
                arguments = {}

            logger.info(f"Stream Agent called tool: {function_name}")

            tool = next((t for t in tools if t.name == function_name), None)
            if tool:
                try:
                    result = tool.execute(**arguments)
                except Exception as e:
                    result = f"Error executing {function_name}: {str(e)}"
            else:
                result = f"Error: Tool {function_name} not found."

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call["id"],
                "name": function_name,
                "content": str(result)
            })
            
            # Notify UI of the result (optional, but good for debug UX)
            yield json.dumps({"type": "tool_result", "name": function_name, "result": str(result)}) + "\n"

    yield json.dumps({"type": "content_delta", "data": "\n[Max Iterations Reached]"}) + "\n"
