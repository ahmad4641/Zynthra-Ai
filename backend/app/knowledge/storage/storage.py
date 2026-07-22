import json
import os
from typing import Dict, Any, Optional

STORE_PATH = os.path.join(os.path.dirname(__file__), "_kb_meta.json")


class KBStorage:
    def __init__(self):
        if not os.path.exists(STORE_PATH):
            with open(STORE_PATH, "w", encoding="utf-8") as f:
                json.dump({}, f)

    def _load(self) -> Dict[str, Any]:
        with open(STORE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)

    def _save(self, data: Dict[str, Any]):
        with open(STORE_PATH, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def save_entry(self, user_id: str, title: str, content: str, metadata: Optional[Dict[str, Any]] = None) -> str:
        data = self._load()
        user_bucket = data.setdefault(user_id, {})
        entry_id = str(len(user_bucket) + 1)
        user_bucket[entry_id] = {"title": title, "content": content, "metadata": metadata or {}}
        self._save(data)
        return entry_id

    def list_entries(self, user_id: str):
        data = self._load()
        return data.get(user_id, {})

    def get_entry(self, user_id: str, entry_id: str):
        data = self._load()
        return data.get(user_id, {}).get(entry_id)

    def delete_entry(self, user_id: str, entry_id: str):
        data = self._load()
        if entry_id in data.get(user_id, {}):
            del data[user_id][entry_id]
            self._save(data)
            return True
        return False
