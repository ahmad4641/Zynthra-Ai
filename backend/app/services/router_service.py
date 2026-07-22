import re

CODE_PATTERN = re.compile(r"(def |function |class |import |```|<html|SELECT |npm |pip )", re.IGNORECASE)
CREATIVE_PATTERN = re.compile(r"(poem|story|lyrics|creative|imagine|write a scene)", re.IGNORECASE)
LONG_CONTEXT_PATTERN = re.compile(r"(summarize|analyze this document|long report|longform|transcript)", re.IGNORECASE)


def pick_model(prompt: str) -> str:
    """
    Returns a model registry key based on prompt heuristics.
    """
    if CODE_PATTERN.search(prompt):
        return "claude-sonnet"

    if CREATIVE_PATTERN.search(prompt):
        return "gpt-4.1"

    if LONG_CONTEXT_PATTERN.search(prompt) or len(prompt) > 4000:
        return "gemini-pro"

    return "claude-sonnet"
