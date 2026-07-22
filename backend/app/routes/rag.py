import os
import uuid
import shutil
import logging
from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from app.core.deps import get_current_user
from app.rag.document_loader import process_document_for_rag
from app.memory.vector_store import add_memory

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/rag", tags=["rag"])

UPLOAD_DIR = "uploads/rag"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/upload")
async def upload_and_embed(
    file: UploadFile = File(...),
    user=Depends(get_current_user)
):
    """
    Accepts a file upload (PDF, DOCX, TXT, MD, CSV),
    extracts text, chunks it, and embeds all chunks into ChromaDB.
    """
    # Save file to disk
    file_id = str(uuid.uuid4())[:8]
    safe_filename = f"{file_id}_{file.filename}"
    file_path = os.path.join(UPLOAD_DIR, safe_filename)

    try:
        with open(file_path, "wb") as f:
            shutil.copyfileobj(file.file, f)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")

    # Process: Extract text → Chunk → Embed
    chunks = process_document_for_rag(file_path)

    if not chunks:
        raise HTTPException(status_code=400, detail="Could not extract text from this file type.")

    # Embed each chunk into ChromaDB under the user's namespace
    user_id = str(user.id)
    for i, chunk in enumerate(chunks):
        add_memory(user_id, chunk)

    logger.info(f"RAG | Embedded {len(chunks)} chunks from {file.filename} for user {user_id}")

    return {
        "status": "success",
        "filename": file.filename,
        "chunks_created": len(chunks),
        "message": f"Successfully embedded {len(chunks)} chunks into the knowledge base."
    }
