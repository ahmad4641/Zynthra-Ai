import time
import logging
from typing import Dict, Any, Optional
from app.database import SessionLocal
from app.models.observability import Trace

logger = logging.getLogger(__name__)

class Tracer:
    """
    A utility to record LLM calls, latency, tokens, and payloads into the database.
    This provides enterprise-grade observability and debuggability.
    """
    def __init__(self, user_id: Optional[str] = None, session_id: Optional[str] = None):
        self.user_id = user_id
        self.session_id = session_id

    def trace_llm_call(
        self, 
        model: str, 
        request_payload: Dict[str, Any], 
        response_payload: Dict[str, Any], 
        latency_ms: float, 
        status: str = "success", 
        error_message: str = None
    ):
        try:
            db = SessionLocal()
            
            # Extract token usage if available (OpenAI/OpenRouter format)
            usage = response_payload.get("usage", {})
            prompt_tokens = usage.get("prompt_tokens", 0)
            completion_tokens = usage.get("completion_tokens", 0)
            total_tokens = usage.get("total_tokens", 0)
            
            trace = Trace(
                user_id=self.user_id,
                session_id=self.session_id,
                model=model,
                prompt_tokens=prompt_tokens,
                completion_tokens=completion_tokens,
                total_tokens=total_tokens,
                latency_ms=latency_ms,
                request_payload=request_payload,
                response_payload=response_payload,
                status=status,
                error_message=error_message
            )
            
            db.add(trace)
            db.commit()
            db.close()
            logger.info(f"Trace recorded for model {model} (Latency: {latency_ms:.2f}ms, Tokens: {total_tokens})")
        except Exception as e:
            logger.error(f"Failed to record trace: {str(e)}")

class track_latency:
    """Context manager to measure latency for a block of code."""
    def __enter__(self):
        self.start_time = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.latency_ms = (time.time() - self.start_time) * 1000
