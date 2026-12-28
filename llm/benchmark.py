"""Measure streaming TTFT, generation TPS and aggregate throughput at concurrency 1 and 4."""
import argparse
import concurrent.futures
import json
import statistics
import time
from pathlib import Path

import httpx

PROMPT = "In one short paragraph, explain customer churn and how a prediction model helps."


def one(base, model, key, backend):
    messages = [{"role": "user", "content": PROMPT + (" /no_think" if backend == "ollama" else "")}]
    payload = {"model": model, "messages": messages, "max_tokens": 64, "temperature": 0,
               "stream": True, "stream_options": {"include_usage": True}}
    if backend == "vllm":
        payload["chat_template_kwargs"] = {"enable_thinking": False}
    headers = {"Authorization": f"Bearer {key}"} if key else {}
    start = time.perf_counter()
    first = last = None
    tokens = None
    with httpx.stream("POST", base.rstrip("/") + "/chat/completions", json=payload, headers=headers,
                      timeout=240, trust_env=False) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line.startswith("data: "):
                continue
            item = line[6:]
            if item == "[DONE]":
                break
            data = json.loads(item)
            if data.get("usage"):
                tokens = data["usage"]["completion_tokens"]
            for choice in data.get("choices", []):
                if choice.get("delta", {}).get("content"):
                    now = time.perf_counter()
                    first = first or now
                    last = now
    if first is None or tokens is None or tokens <= 1 or last is None or last <= first:
        raise RuntimeError("Missing streamed content or token usage; no artificial benchmark recorded")
    return {"ttft_s": first - start, "completion_tokens": tokens,
            "generation_tps": (tokens - 1) / (last - first), "wall_s": time.perf_counter() - start}


def main():
    import os

    p = argparse.ArgumentParser()
    p.add_argument("--base", required=True)
    p.add_argument("--model", default="Qwen/Qwen3-0.6B")
    p.add_argument("--backend", choices=["vllm", "ollama"], default="vllm")
    p.add_argument("--label", required=True)
    p.add_argument("--requests", type=int, default=8)
    p.add_argument("--out", required=True)
    args = p.parse_args()
    if args.requests < 4:
        p.error("Use at least 4 requests for concurrency 4.")
    def run():
        return one(args.base, args.model, os.getenv("LLM_API_KEY", ""), args.backend)
    # Warm-up is excluded, including the initial model/cold-start delay.
    warmup = run()
    rows = []
    for concurrency in (1, 4):
        start = time.perf_counter()
        with concurrent.futures.ThreadPoolExecutor(max_workers=concurrency) as pool:
            samples = list(pool.map(lambda _: run(), range(args.requests)))
        duration = time.perf_counter() - start
        total = sum(s["completion_tokens"] for s in samples)
        rows.append({"concurrency": concurrency, "requests": len(samples),
                     "median_ttft_ms": round(1000 * statistics.median(s["ttft_s"] for s in samples), 2),
                     "mean_generation_tps": round(statistics.mean(s["generation_tps"] for s in samples), 2),
                     "aggregate_tps": round(total / duration, 2), "completion_tokens": total,
                     "wall_seconds": round(duration, 4), "samples": samples})
    result = {"label": args.label, "endpoint": args.base, "model": args.model, "backend": args.backend,
              "warmup": warmup, "results": rows}
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
