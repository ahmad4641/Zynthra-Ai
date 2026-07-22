from typing import List, Dict


class ContextBuilder:
    """Builds an injectable system prompt from user info and retrieved memories."""

    @staticmethod
    def build(user_meta: Dict[str, str], memories: List[Dict], max_chars: int = 1500) -> str:
        parts = ["System:\nYou are Zynthra AI. Use the following user facts when answering."]
        # user_meta: simple dict like {"company": "Zynthra"}
        for k, v in user_meta.items():
            parts.append(f"{k}: {v}")

        parts.append("\nRelevant memories:")
        total = 0
        for m in memories:
            content = m.get("metadata", {}).get("content") or m.get("metadata", {}).get("text")
            if not content:
                continue
            if total + len(content) > max_chars:
                break
            parts.append(f"- {content}")
            total += len(content)

        parts.append("\nUser:\n")
        return "\n".join(parts)
