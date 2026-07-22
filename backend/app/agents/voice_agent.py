import logging

logger = logging.getLogger(__name__)

def handle(prompt: str, user_id: str, explicit_model: str) -> tuple[str, str]:
    logger.info("VoiceAgent handling request (Stub)")
    return "Voice and audio processing capabilities are currently under development.", "system"
