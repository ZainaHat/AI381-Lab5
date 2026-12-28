"""Compute a measured comparison, not an invented price or speed."""
import argparse
import json
from pathlib import Path


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--local", required=True)
    p.add_argument("--cloud", required=True)
    p.add_argument("--cpu-second", type=float, required=True, help="Actual regional USD per vCPU-second")
    p.add_argument("--gib-second", type=float, required=True, help="Actual regional USD per GiB-second")
    p.add_argument("--out", default="reports/benchmark.md")
    args = p.parse_args()
    if args.cpu_second < 0 or args.gib_second < 0:
        p.error("Rates must be nonnegative")
    local = json.loads(Path(args.local).read_text())
    cloud = json.loads(Path(args.cloud).read_text())
    lines = ["# Measured benchmark", "", "|Platform|Concurrency|Median TTFT (ms)|Mean generation TPS|"
             "Aggregate TPS|Active USD / 1M output tokens|", "|---|---:|---:|---:|---:|---:|"]
    for data in (local, cloud):
        for row in data["results"]:
            price = "-"
            if data is cloud:
                dollars = (2 * args.cpu_second + 4 * args.gib_second) * row["wall_seconds"]
                price = f"{dollars * 1e6 / row['completion_tokens']:.4f}"
            lines.append(f"|{data['label']}|{row['concurrency']}|{row['median_ttft_ms']}|"
                         f"{row['mean_generation_tps']}|{row['aggregate_tps']}|{price}|")
    lines.extend(["", f"Regional price inputs: CPU ${args.cpu_second}/vCPU-s; RAM ${args.gib_second}/GiB-s.",
                  "Assumes one actively billed replica; excludes startup, free grants, idle billing, requests, "
                  "network, logs and storage; warm-up excluded."])
    path = Path(args.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n")
    print(path.read_text())


if __name__ == "__main__":
    main()
