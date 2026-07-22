import logging
from app.agents.agent_manager import run_agentic_loop
from app.ai_router.model_selector import resolve_model
from app.memory.memory_engine import process_memory

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are Zynthra AI Research Assistant.
Your goal is to find accurate and up-to-date information for the user.
You MUST use your web_search tool if the user asks about current events, facts, or asks you to research a topic.
Synthesize the information clearly and provide citations/URLs from your search results."""

def handle(prompt: str, user_id: str, explicit_model: str) -> tuple[str, str]:
    logger.info("ResearchAgent handling request with Tool Calling")

    memory_context = process_memory(prompt, user_id)
    
    # Research benefits from strong reasoning models
    model_key = "gpt-4o" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)

    reply = run_agentic_loop(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
        memory_context=memory_context,
        model_id=model_id,
        tool_names=["web_search", "calculator"]
    )
    
    return reply, model_key

from app.agents.agent_manager import run_agentic_loop_stream

def handle_stream(prompt: str, user_id: str, explicit_model: str):
    logger.info("ResearchAgent handling stream request with Tool Calling")
    memory_context = process_memory(prompt, user_id)
    model_key = "gpt-4o" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)

    stream_gen = run_agentic_loop_stream(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
        memory_context=memory_context,
        model_id=model_id,
        tool_names=["web_search", "calculator"]
    )
    return stream_gen, model_key
