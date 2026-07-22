import functools

# Mapping of Zynthra-supported models to OpenRouter keys
MODEL_REGISTRY = {
    # Anthropic
    "claude-sonnet": "anthropic/claude-sonnet-4.6",
    "claude-opus": "anthropic/claude-opus-4.8",
    # OpenAI
    "gpt-4.1": "openai/gpt-4.1",
    "gpt-4o": "openai/gpt-4o",
    "gpt-4o-mini": "openai/gpt-4o-mini",
    # Google
    "gemini-pro": "google/gemini-1.5-pro",
    # Others
    "llama-3.1-405b": "meta-llama/llama-3.1-405b-instruct",
    "deepseek-v3": "deepseek/deepseek-v3",
}

@functools.lru_cache(maxsize=128)
def resolve_model(key: str) -> str:
    """Resolves an internal model key to a provider's model string."""
    return MODEL_REGISTRY.get(key, key)
