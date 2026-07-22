import pytest
from app.services.router_service import pick_model
from app.services.model_registry import resolve_model

def test_pick_model_code_prompt():
    prompt = "def hello_world(): print('Hello')"
    assert pick_model(prompt) == "claude-sonnet"

def test_pick_model_creative_prompt():
    prompt = "write a poem about the ocean"
    assert pick_model(prompt) == "gpt-4.1"

def test_pick_model_long_prompt():
    prompt = "summarize this text"
    assert pick_model(prompt) == "gemini-pro"

def test_pick_model_default():
    prompt = "what is the capital of France?"
    assert pick_model(prompt) == "claude-sonnet"

def test_resolve_model():
    assert resolve_model("gpt-4o") == "openai/gpt-4o"
    assert resolve_model("unknown-model") == "unknown-model"
