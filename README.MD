# Prometheus + Alertmanager Lab Environment

This repository provides a **self-contained lab environment** for experimenting with Prometheus alerts and Alertmanager notifications.  
It includes:

- **3 demo API instances** (FastAPI apps exposing Prometheus metrics)  
- **NGINX load balancer** (round-robin across the 3 APIs)  
- **Prometheus** server with alerting rules  
- **Alertmanager** configured with webhook delivery  
- **Webhook demo service** (simple Flask app that prints incoming alerts)  

The goal is to simulate traffic, shut down instances, and observe how alerts fire and get delivered.

---

## 📦 Components

- **api1, api2, api3**  
  Minimal FastAPI apps that expose `/metrics` with a counter (`http_request_count_total`).  

- **nginx**  
  Acts as a load balancer for the APIs, exposed on **http://localhost:8080**.  

- **prometheus**  
  Scrapes metrics from all APIs, evaluates alert rules, and sends alerts to Alertmanager.  
  Exposed on **http://localhost:9090**.  

- **alertmanager**  
  Handles alerts from Prometheus and forwards them to the configured webhook receiver.  
  Exposed on **http://localhost:9093**.  

- **webhook**  
  Simple Flask app that logs incoming alerts to stdout.  
  Exposed on **http://localhost:5001**.  

---

## ⚙️ Alerting Rules

Defined in [`prometheus/rules.yml`](./prometheus/rules.yml):

- **InstanceDown**  
  Fires when a target is unreachable (`up == 0`).  

- **LowRequestRate**  
  Fires when the request increase in the last 2 minutes is below a threshold.  

- **SharpDropInRequests**  
  Fires when the last 2 minutes of requests are less than **30%** of the previous 2-minute window.  

---

## 🚀 Getting Started

### 1. Build and run the stack
```bash
docker compose up -d --build
```
### 2. Access the services
- API load balancer: [http://localhost:8080](http://localhost:8080)  
- Prometheus: [http://localhost:9090](http://localhost:9090)  
- Alertmanager: [http://localhost:9093](http://localhost:9093)  
- Webhook (health): [http://localhost:5001](http://localhost:5001)  


---

## 🔍 Demo Scenarios

### Send traffic
```bash
# macOS/Homebrew users may need to install hey first:
# brew install hey

hey -z 30s -q 20 http://localhost:8080/ping
<!-- 
  - `-z 30s` controls the duration of the test (here, 30 seconds).
  - `-q 20` controls the request rate (here, 20 queries per second).
  - Both values can be adjusted to simulate different traffic patterns.
-->


# Alternatively, use curl in a loop:
# for i in {1..100}; do curl -s http://localhost:8080/ping > /dev/null; done

```


### Kill one instance
```bash
docker compose stop api2
```

- `InstanceDown` alert will fire for `webapi-2`.  
- Alertmanager sends a JSON payload to the webhook service.  
- Run `docker logs webhook` to see the alert payload.  

### Observe a traffic drop
- Generate traffic for a while, then reduce it sharply.  
- `SharpDropInRequests` will fire.  

---

## 📡 Webhook Example Payload

Alertmanager sends alerts as JSON. Example:

```json
{
  "status": "firing",
  "receiver": "webhook-demo",
  "groupLabels": { "instance": "webapi-2" },
  "commonLabels": {
    "alertname": "InstanceDown",
    "instance": "webapi-2",
    "severity": "critical"
  },
  "alerts": [
    {
      "status": "firing",
      "labels": { "alertname": "InstanceDown", "instance": "webapi-2" },
      "annotations": { "summary": "Instance webapi-2 is DOWN" },
      "startsAt": "2025-09-19T15:30:45Z"
    }
  ]
}
```

---

## 🛠️ Customization

- Modify thresholds in `prometheus/rules.yml`.  
- Extend the webhook to forward alerts to Slack/Discord/Teams.  
- Add more API replicas or services to simulate larger farms.  

---

## 📖 License
MIT
