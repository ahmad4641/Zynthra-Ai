import logging
from typing import List

logger = logging.getLogger(__name__)


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    """
    Splits a large text into overlapping chunks for embedding.
    This is the core of RAG — small, semantically meaningful pieces.
    """
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = " ".join(words[i:i + chunk_size])
        chunks.append(chunk)
        i += chunk_size - overlap
    return chunks


def load_pdf(file_path: str) -> str:
    """Extracts text from a PDF file using PyPDF2."""
    try:
        import PyPDF2
        text = ""
        with open(file_path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
        return text.strip()
    except ImportError:
        logger.warning("PyPDF2 not installed. Install with: pip install PyPDF2")
        return ""
    except Exception as e:
        logger.error(f"Error loading PDF {file_path}: {e}")
        return ""


def load_docx(file_path: str) -> str:
    """Extracts text from a DOCX file using python-docx."""
    try:
        import docx
        doc = docx.Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs if para.text.strip()])
        return text.strip()
    except ImportError:
        logger.warning("python-docx not installed. Install with: pip install python-docx")
        return ""
    except Exception as e:
        logger.error(f"Error loading DOCX {file_path}: {e}")
        return ""


def load_txt(file_path: str) -> str:
    """Loads a plain text, markdown, or CSV file."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read().strip()
    except Exception as e:
        logger.error(f"Error loading text file {file_path}: {e}")
        return ""


def load_document(file_path: str) -> str:
    """
    Auto-detects file type and extracts text content.
    Supports: PDF, DOCX, TXT, MD, CSV.
    """
    ext = file_path.lower().rsplit(".", 1)[-1] if "." in file_path else ""
    
    if ext == "pdf":
        return load_pdf(file_path)
    elif ext == "docx":
        return load_docx(file_path)
    elif ext in ("txt", "md", "csv", "json", "py", "js", "ts", "sql"):
        return load_txt(file_path)
    else:
        logger.warning(f"Unsupported file type: .{ext}")
        return ""


def process_document_for_rag(file_path: str, chunk_size: int = 500) -> List[str]:
    """
    Full pipeline: Load document → Extract text → Chunk → Return chunks.
    These chunks are then embedded into ChromaDB by the caller.
    """
    raw_text = load_document(file_path)
    if not raw_text:
        return []
    
    chunks = chunk_text(raw_text, chunk_size=chunk_size)
    logger.info(f"Processed {file_path}: {len(chunks)} chunks created.")
    return chunks
