import httpx
from fastapi import APIRouter
from app.config import settings

router = APIRouter(prefix="/models", tags=["models"])


@router.get("/available")
def list_models():
    headers = {"Authorization": f"Bearer {settings.OPENROUTER_API_KEY}"}
    with httpx.Client(timeout=30) as client:
        res = client.get("https://openrouter.ai/api/v1/models", headers=headers)
        res.raise_for_status()
from fastapi.responses import PlainTextResponse
from app.observability.dataset_generator import generate_chatml_dataset

@router.get("/export-dataset")
def export_dataset():
    """
    Exports high-quality execution traces from the database 
    into a ChatML JSONL dataset for fine-tuning custom Zynthra models.
    """
    dataset_content = generate_chatml_dataset()
    if not dataset_content:
        return PlainTextResponse("No successful traces found.", status_code=404)
        
    return PlainTextResponse(
        content=dataset_content,
        media_type="application/x-ndjson",
        headers={"Content-Disposition": 'attachment; filename="zynthra_finetune_v1.jsonl"'}
    )
