"""OpenAI-compatible HTTP client for either vLLM or the documented Ollama fallback."""
import os

import httpx

MODEL = os.getenv("LLM_MODEL", "Qwen/Qwen3-0.6B")
BASE = os.getenv("LLM_BASE_URL", "http://localhost:8001/v1").rstrip("/")
KEY = os.getenv("LLM_API_KEY", "")
BACKEND = os.getenv("LLM_BACKEND", "vllm")


def headers():
    return {"Authorization": f"Bearer {KEY}"} if KEY else {}


def chat(messages, max_tokens=96):
    payload = {"model": MODEL, "messages": messages, "temperature": 0, "max_tokens": max_tokens}
    if BACKEND == "vllm":
        payload["chat_template_kwargs"] = {"enable_thinking": False}
    else:
        # Ollama's qwen3 model is configured locally without thinking (see QUICKSTART).
        messages = [dict(m) for m in messages]
        messages[-1]["content"] += "\n/no_think"
        payload["messages"] = messages
    response = httpx.post(f"{BASE}/chat/completions", headers=headers(), json=payload, timeout=180, trust_env=False)
    response.raise_for_status()
    result = response.json()
    usage = result.get("usage")
    if not usage or not {"prompt_tokens", "completion_tokens"}.issubset(usage):
        raise RuntimeError("The LLM did not report token usage")
    return result["choices"][0]["message"]["content"].strip(), {
        "input_tokens": int(usage["prompt_tokens"]),
        "output_tokens": int(usage["completion_tokens"]),
        "total_tokens": int(usage["prompt_tokens"]) + int(usage["completion_tokens"]),
    }
