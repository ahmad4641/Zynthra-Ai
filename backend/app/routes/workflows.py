from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.core.deps import get_current_user
from app.agents.workflow_engine import WorkflowEngine
from pydantic import BaseModel
from typing import List, Dict, Any

router = APIRouter(prefix="/workflows", tags=["workflows"])

class WorkflowExecutionRequest(BaseModel):
    nodes: List[Dict[str, Any]]
    edges: List[Dict[str, Any]]
    initial_payload: str = ""

@router.post("/execute")
def execute_workflow(
    payload: WorkflowExecutionRequest,
    user=Depends(get_current_user)
):
    """
    Executes a visual workflow synchronously and returns the results.
    """
    try:
        engine = WorkflowEngine(nodes=payload.nodes, edges=payload.edges)
        results = engine.execute(initial_payload=payload.initial_payload)
        
        # Determine the final output (typically the last node executed)
        final_output = list(results.values())[-1] if results else "No output generated."
        
        return {
            "status": "success",
            "results_by_node": results,
            "final_output": final_output
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
