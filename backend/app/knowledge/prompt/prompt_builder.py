from typing import List, Dict


class PromptBuilder:
    @staticmethod
    def build(kb_meta: Dict[str, str], retrieved: List[Dict], user_query: str, max_chars: int = 1500) -> str:
        parts = ["System:\nYou are Zynthra Knowledge Engine. Use the following knowledge base entries when answering."]
        for k, v in kb_meta.items():
            parts.append(f"{k}: {v}")
        parts.append("\nRetrieved Documents:")
        total = 0
        for r in retrieved:
            content = r.get("metadata", {}).get("content")
            if not content:
                continue
            if total + len(content) > max_chars:
                break
            parts.append(f"- {content}")
            total += len(content)
        parts.append("\nUser Query:\n" + user_query)
        return "\n".join(parts)
