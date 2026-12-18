# Churn API SLO

- SLI: P95 latency of /predict requests.
- Objective: P95 latency <= 500 ms.
- Measurement window: rolling 5 minutes.
- Alert: P95 latency exceeds 500 ms for 1 minute.
- Monitoring: Prometheus and Alertmanager.
