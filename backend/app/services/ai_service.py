import logging
from app.services.router_service import pick_model
from app.services.model_registry import resolve_model
from app.services.providers.openrouter_provider import call_openrouter

logger = logging.getLogger(__name__)

def get_ai_response(prompt: str, model: str = "auto") -> tuple[str, str]:
    """
    Returns (reply_text, model_used)
    If model == 'auto', router decides. Otherwise respects explicit choice.
    Implements a fallback mechanism if the chosen model fails.
    """
    chosen_key = pick_model(prompt) if model == "auto" else model
    model_id = resolve_model(chosen_key)
    
    try:
        reply = call_openrouter(prompt, model_id)
        return reply, chosen_key
    except Exception as e:
        logger.error(f"Primary model {model_id} failed: {e}. Attempting fallback...")
        fallback_key = "gpt-4o-mini"
        fallback_model_id = resolve_model(fallback_key)
        try:
            reply = call_openrouter(prompt, fallback_model_id)
            return reply, fallback_key
        except Exception as fallback_err:
            logger.error(f"Fallback model {fallback_model_id} also failed: {fallback_err}")
            raise RuntimeError("All AI models failed to respond.") from fallback_err
