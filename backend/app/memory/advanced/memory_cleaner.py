from datetime import datetime, timedelta
from .memory_manager import MemoryManager


class MemoryCleaner:
    """Utilities to prune or downgrade low-importance memories."""

    def __init__(self, persist_dir: str = ".chroma_db"):
        self.mm = MemoryManager(persist_dir=persist_dir)

    def prune_older_than(self, days: int = 365):
        # This lightweight manager doesn't store timestamps; placeholder for extension.
        # Implementers should extend MemoryManager to include `created_at` and then filter here.
        raise NotImplementedError("Add `created_at` metadata to memories to enable pruning.")

    def downgrade_low_importance(self, threshold: int = 25):
        # Decrease importance or flag memories below threshold; placeholder implementation.
        meta = self.mm._load_meta()
        changed = 0
        for eid, data in meta.items():
            if data.get("importance", 25) < threshold:
                data["importance"] = max(0, data.get("importance", 25) - 5)
                changed += 1
        if changed:
            self.mm._save_meta(meta)
        return changed
