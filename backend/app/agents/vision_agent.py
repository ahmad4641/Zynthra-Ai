import logging
from app.services.providers.openrouter_provider import call_openrouter
from app.ai_router.model_selector import resolve_model

logger = logging.getLogger(__name__)

def handle(prompt: str, user_id: str, explicit_model: str) -> tuple[str, str]:
    logger.info("VisionAgent handling request")
    
    # Vision tasks default to gpt-4o which has multimodal capabilities
    model_key = "gpt-4o" if explicit_model == "auto" else explicit_model
    model_id = resolve_model(model_key)
    
    # In a real implementation, we would extract image URLs from the prompt or payload
    # For now, we just pass the prompt to the model.
    system_prompt = "You are a Vision AI. The user is asking you to analyze an image. If no image is provided, kindly ask the user to upload one."
    full_prompt = f"{system_prompt}\n\n{prompt}"
    
    reply = call_openrouter(full_prompt, model_id)
    return reply, model_key
