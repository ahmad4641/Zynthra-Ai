from app.agents.agent_manager import run_agentic_loop
from app.ai_router.model_selector import resolve_model
from app.memory.memory_engine import process_memory
import logging

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are Zynthra AI Code Assistant — an expert programming assistant.
Provide clear, optimized, and secure code.
Use the user's known tech stack and project context when available."""


def handle(prompt: str, user_id: str, explicit_model: str) -> tuple[str, str]:
    logger.info("CodeAgent handling request with Tool Calling")

    # Retrieve user's memory (project info, tech stack, preferences)
    memory_context = process_memory(prompt, user_id)

    # Code generally benefits from Claude Sonnet
    model_key = "claude-sonnet" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)

    reply = run_agentic_loop(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
        memory_context=memory_context,
        model_id=model_id,
        tool_names=["calculator"] # Can add file_reader later
    )

    return reply, model_key


from app.agents.agent_manager import run_agentic_loop_stream

def handle_stream(prompt: str, user_id: str, explicit_model: str):
    logger.info("CodeAgent handling stream request with Tool Calling")
    memory_context = process_memory(prompt, user_id)
    model_key = "claude-sonnet" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)

    stream_gen = run_agentic_loop_stream(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
        memory_context=memory_context,
        model_id=model_id,
        tool_names=["calculator"]
    )
    return stream_gen, model_key
