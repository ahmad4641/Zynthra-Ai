from app.ai_router.intent_classifier import classify_intent, Intent
from app.ai_router.model_selector import resolve_model
from app.agents import chat_agent, code_agent, file_agent, research_agent, vision_agent, voice_agent
import logging

logger = logging.getLogger(__name__)

def dispatch(prompt: str, user_id: str = None, explicit_model: str = "auto") -> tuple[str, str]:
    """
    Dispatches the prompt to the appropriate agent based on Intent.
    Returns (reply_text, model_used).
    """
    intent = classify_intent(prompt)
    logger.info(f"Router classified intent as: {intent}")
    
    # Select Agent
    if intent == Intent.CODE:
        reply, model_used = code_agent.handle(prompt, user_id, explicit_model)
    elif intent == Intent.FILE:
        reply, model_used = file_agent.handle(prompt, user_id, explicit_model)
    elif intent == Intent.RESEARCH:
        reply, model_used = research_agent.handle(prompt, user_id, explicit_model)
    elif intent == Intent.VISION:
        reply, model_used = vision_agent.handle(prompt, user_id, explicit_model)
    elif intent == Intent.VOICE:
        reply, model_used = voice_agent.handle(prompt, user_id, explicit_model)
    else: # Intent.CHAT or MEMORY
        reply, model_used = chat_agent.handle(prompt, user_id, explicit_model)
        
    return reply, model_used

def dispatch_stream(prompt: str, user_id: str = None, explicit_model: str = "auto"):
    """Dispatches prompt and returns a stream generator."""
    intent = classify_intent(prompt)
    logger.info(f"Router (stream) classified intent as: {intent}")
    
    if intent == Intent.CODE:
        reply_stream, model_used = code_agent.handle_stream(prompt, user_id, explicit_model)
    elif intent == Intent.RESEARCH:
        reply_stream, model_used = research_agent.handle_stream(prompt, user_id, explicit_model)
    else:
        # Fallback to chat agent
        reply_stream, model_used = chat_agent.handle_stream(prompt, user_id, explicit_model)
        
    return reply_stream, model_used
