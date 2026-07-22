from app.services.providers.openrouter_provider import call_openrouter
from app.ai_router.model_selector import resolve_model
from app.memory.memory_engine import process_memory
import logging

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = """You are Zynthra AI, a helpful and intelligent AI assistant.
You remember things about the user and provide personalized responses.
Always be friendly, concise, and context-aware."""


def handle(prompt: str, user_id: str, explicit_model: str) -> tuple[str, str]:
    logger.info("ChatAgent handling request")

    # Process memory — extracts new facts and retrieves relevant context
    memory_context = process_memory(prompt, user_id)

    # Build the full prompt with memory context
    full_prompt = SYSTEM_PROMPT
    if memory_context:
        full_prompt += f"\n\n{memory_context}"
    full_prompt += f"\n\nUser: {prompt}"

    model_key = "gpt-4o" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)

    reply = call_openrouter(full_prompt, model_id)
    return reply, model_key


from app.agents.agent_manager import run_agentic_loop_stream

def handle_stream(prompt: str, user_id: str, explicit_model: str):
    logger.info("ChatAgent handling stream request")
    memory_context = process_memory(prompt, user_id)
    model_key = "gpt-4o" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)

    stream_gen = run_agentic_loop_stream(
        prompt=prompt,
        system_prompt=SYSTEM_PROMPT,
        memory_context=memory_context,
        model_id=model_id,
        tool_names=[] # Chat agent might not need tools initially, or we can add them
    )
    return stream_gen, model_key
