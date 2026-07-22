from typing import List
import re


class Chunker:
    """Naive chunker that splits text into chunks of approx `chunk_size` characters by sentence boundaries."""

    def __init__(self, chunk_size: int = 1000, overlap: int = 200):
        self.chunk_size = chunk_size
        self.overlap = overlap

    def split(self, text: str) -> List[str]:
        # split into sentences
        sentences = re.split(r'(?<=[.!?])\s+', text)
        chunks: List[str] = []
        current = []
        current_len = 0
        for s in sentences:
            if current_len + len(s) <= self.chunk_size:
                current.append(s)
                current_len += len(s) + 1
            else:
                chunks.append(" ".join(current).strip())
                # start new chunk with overlap
                if self.overlap > 0:
                    # keep last part of current
                    tail = " ".join(current)[-self.overlap:]
                    current = [tail, s]
                    current_len = len(tail) + len(s) + 1
                else:
                    current = [s]
                    current_len = len(s)
        if current:
            chunks.append(" ".join(current).strip())
        return [c for c in chunks if c]
