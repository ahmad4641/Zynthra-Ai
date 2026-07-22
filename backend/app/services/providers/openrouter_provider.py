import httpx
from app.config import settings

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"


def call_openrouter(prompt: str, model: str) -> str:
    headers = {
        "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://zynthra.ai",
        "X-Title": "Zynthra AI",
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 2000,
    }

    with httpx.Client(timeout=60) as client:
        res = client.post(OPENROUTER_URL, headers=headers, json=payload)
        res.raise_for_status()
        data = res.json()

    return data["choices"][0]["message"]["content"]


def call_openrouter_messages(messages: list[dict], model: str, tools: list[dict] = None) -> dict:
    """Advanced OpenRouter call supporting multiple messages and tools."""
    headers = {
        "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://zynthra.ai",
        "X-Title": "Zynthra AI",
    }
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": 3000,
    }
    if tools:
        payload["tools"] = tools

    with httpx.Client(timeout=60) as client:
        res = client.post(OPENROUTER_URL, headers=headers, json=payload)
        res.raise_for_status()
        data = res.json()

    return data["choices"][0]["message"]


import json
from app.observability.tracer import Tracer, track_latency

def call_openrouter_stream(messages: list[dict], model: str, tools: list[dict] = None, tracer: Tracer = None):
    """Streams the OpenRouter response, yielding text chunks and accumulating tool calls."""
    headers = {
        "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": "https://zynthra.ai",
        "X-Title": "Zynthra AI",
    }
    payload = {
        "model": model,
        "messages": messages,
        "max_tokens": 3000,
        "stream": True
    }
    if tools:
        payload["tools"] = tools

    with track_latency() as t:
        with httpx.Client(timeout=60) as client:
            with client.stream("POST", OPENROUTER_URL, headers=headers, json=payload) as response:
                response.raise_for_status()
                
                tool_calls = {}
                full_content = ""
                
                for line in response.iter_lines():
                    if line.startswith("data: "):
                        data_str = line[6:]
                        if data_str == "[DONE]":
                            break
                        try:
                            chunk = json.loads(data_str)
                            if not chunk.get("choices"):
                                continue
                                
                            delta = chunk["choices"][0].get("delta", {})
                            
                            # Handle content
                            if "content" in delta and delta["content"]:
                                full_content += delta["content"]
                                yield {"type": "content", "data": delta["content"]}
                                
                            # Handle tool calls
                            if "tool_calls" in delta:
                                for tc in delta["tool_calls"]:
                                    idx = tc["index"]
                                    if idx not in tool_calls:
                                        tool_calls[idx] = {
                                            "id": tc.get("id", ""), 
                                            "type": "function", 
                                            "function": {"name": tc.get("function", {}).get("name", ""), "arguments": ""}
                                        }
                                    if tc.get("function") and "arguments" in tc["function"]:
                                        tool_calls[idx]["function"]["arguments"] += tc["function"]["arguments"]
                                        
                        except Exception as e:
                            pass
                            
                final_tool_calls = []
                if tool_calls:
                    final_tool_calls = [tc for idx, tc in sorted(tool_calls.items())]
                    yield {"type": "tool_calls", "data": final_tool_calls}
                    
                # Record trace after stream finishes
                if tracer:
                    response_payload = {
                        "content": full_content,
                        "tool_calls": final_tool_calls
                    }
                    tracer.trace_llm_call(model, payload, response_payload, t.latency_ms)

