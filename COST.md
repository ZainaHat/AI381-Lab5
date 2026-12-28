# Estimated Monthly AKS Cost

## Assumptions
- AKS Free tier for the control plane.
- Two Linux worker nodes.
- 2 vCPUs and 8 GB RAM per node.
- 730 operating hours per month.
- Churn API, Argo CD, Prometheus and Grafana.

## Estimated Monthly Costs

| Resource | Monthly Cost |
|---|---:|
| AKS control plane | $0 |
| Worker nodes (2 x $70) | $140 |
| Managed disks | $10 |
| Load balancer | $20 |
| Monitoring and storage | $15 |
| Network traffic | $5 |
| Total | $190 |

## Cost Optimization
- Use HPA to scale application replicas.
- Use cluster autoscaling to optimize node usage.
- Configure CPU and memory requests and limits.
- Limit monitoring data retention.

Minikube is suitable for local development,
while AKS provides managed cloud infrastructure.

These are illustrative estimates in USD,
not verified Azure prices. Actual costs depend
on region, VM size, traffic and resource usage.

## Lab 6 – LLM serving cost (Azure Container Apps)

Configuration: 2 vCPUs, 4 GiB, 0 minimum replicas, 1 maximum replica. No GPU.
Collect actual local and cloud results with `python -m llm.benchmark` at concurrency 1 and 4.
Use the Azure Consumption plan's **regional active vCPU-second and GiB-second prices** in USD
from the official Azure pricing page (https://azure.microsoft.com/pricing/details/container-apps/).

For one active replica, active cost = wall seconds × (2 × CPU-second rate + 4 × GiB-second rate).
Cost per million output tokens = active cost × 1,000,000 / measured completion tokens.

Run `python -m llm.cost --local reports/local.json --cloud reports/cloud.json --cpu-second RATE --gib-second RATE`
(substitute numeric current regional rates; no rate or cloud metric has been assumed).
The script creates reports/benchmark.md from measured data. Copy it into this document after running it.
At concurrency 4, aggregate tokens/s is the throughput denominator, not a single request's generation speed.
Scale-to-zero reduces idle compute cost but may cause a substantial cold start. Requests, idle billing,
free grant, registry storage, logs, networking and model startup can change the total actual bill.
Use an Azure budget alert before deployment.
