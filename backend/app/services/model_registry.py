import functools

MODEL_REGISTRY = {
    # -- Anthropic --
    "claude-sonnet": "anthropic/claude-sonnet-4.6",
    "claude-opus": "anthropic/claude-opus-4.8",
    "claude-haiku": "anthropic/claude-haiku-4.5",

    # -- OpenAI --
    "gpt-4.1": "openai/gpt-4.1",
    "gpt-4o": "openai/gpt-4o",
    "gpt-4o-mini": "openai/gpt-4o-mini",

    # -- Google --
    "gemini-pro": "google/gemini-1.5-pro",
    "gemini-flash": "google/gemini-1.5-flash",

    # -- Meta --
    "llama-3.1-405b": "meta-llama/llama-3.1-405b-instruct",
    "llama-3.1-70b": "meta-llama/llama-3.1-70b-instruct",

    # -- Mistral --
    "mistral-large": "mistralai/mistral-large",
    "mixtral-8x22b": "mistralai/mixtral-8x22b-instruct",

    # -- DeepSeek --
    "deepseek-v3": "deepseek/deepseek-v3",
    "deepseek-r1": "deepseek/deepseek-r1",

    # -- Qwen --
    "qwen-2.5-72b": "qwen/qwen-2.5-72b-instruct",
}


@functools.lru_cache(maxsize=128)
def resolve_model(key: str) -> str:
    return MODEL_REGISTRY.get(key, key)
