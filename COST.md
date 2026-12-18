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
