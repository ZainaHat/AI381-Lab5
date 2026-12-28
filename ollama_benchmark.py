import requests
import time
import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

def run():
    start = time.perf_counter()
    first = None
    with requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen3:0.6b",
            "prompt": "Explain customer churn in three sentences.",
            "stream": True,
            "think": False,
            "options": {"num_predict": 128, "num_gpu": 0}
        },
        stream=True,
        timeout=300
    ) as r:
        r.raise_for_status()
        for line in r.iter_lines(chunk_size=1):
            if not line:
                continue
            d = json.loads(line)
            if d.get("response") and first is None:
                first = time.perf_counter()
            if d.get("done"):
                if first is None:
                    raise RuntimeError("No response tokens")
                return {
                    "ttft_ms": round((first-start)*1000, 2),
                    "tokens_per_second": round(d["eval_count"]/(d["eval_duration"]/1e9), 2),
                    "output_tokens": d["eval_count"],
                    "latency_s": round(time.perf_counter()-start, 3)
                }
    raise RuntimeError("Incomplete response")

run()
results = []
for c in [1, 4]:
    with ThreadPoolExecutor(max_workers=c) as pool:
        rows = list(pool.map(lambda _: run(), range(c)))
    result = {
        "concurrency": c,
        "avg_ttft_ms": round(sum(x["ttft_ms"] for x in rows)/c, 2),
        "avg_tokens_per_second": round(sum(x["tokens_per_second"] for x in rows)/c, 2),
        "requests": rows
    }
    results.append(result)
    print(json.dumps(result, indent=2))

Path("reports").mkdir(exist_ok=True)
Path("reports/local.json").write_text(json.dumps(results, indent=2))
print("Benchmark completed!")
