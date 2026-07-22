import json
import logging
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models.observability import Trace

logger = logging.getLogger(__name__)

def generate_chatml_dataset() -> str:
    """
    Extracts successful LLM traces from the database and formats them into 
    ChatML JSONL format for fine-tuning custom models (Phase 15).
    """
    db: Session = SessionLocal()
    dataset_lines = []
    
    try:
        # Fetch all successful traces
        traces = db.query(Trace).filter(Trace.status == "success").all()
        
        for trace in traces:
            # We need valid request and response payloads to create a training pair
            if not trace.request_payload or not trace.response_payload:
                continue
                
            messages = trace.request_payload.get("messages", [])
            if not messages:
                continue
                
            response_content = trace.response_payload.get("content", "")
            tool_calls = trace.response_payload.get("tool_calls", [])
            
            # Format assistant response. If it used tools, we include that in the target.
            assistant_message = {"role": "assistant", "content": response_content}
            if tool_calls:
                assistant_message["tool_calls"] = tool_calls
                
            # Construct the full conversation thread for this sample
            conversation = messages.copy()
            conversation.append(assistant_message)
            
            # Create a ChatML entry
            entry = {
                "messages": conversation
            }
            
            dataset_lines.append(json.dumps(entry))
            
        return "\n".join(dataset_lines)
    except Exception as e:
        logger.error(f"Failed to generate dataset: {e}")
        return ""
    finally:
        db.close()
