from typing import List

try:
    import PyPDF2
except Exception:
    PyPDF2 = None


class PDFParser:
    """Simple PDF parser that extracts text from PDF files.

    Falls back to a clear error if PyPDF2 is not installed.
    """

    def __init__(self, path: str):
        self.path = path
        if PyPDF2 is None:
            raise RuntimeError("PyPDF2 not installed. Run `pip install PyPDF2`")

    def extract_text(self) -> str:
        text_parts: List[str] = []
        with open(self.path, "rb") as f:
            reader = PyPDF2.PdfReader(f)
            for page in reader.pages:
                text_parts.append(page.extract_text() or "")
        return "\n".join(text_parts)
