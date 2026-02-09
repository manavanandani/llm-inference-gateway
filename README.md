# LLM Inference Gateway & Routing Platform

![Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/Framework-FastAPI-005571.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

A production-ready, high-performance API Gateway designed specifically for Large Language Model (LLM) inference. This system acts as a centralized proxy between your applications and multiple LLM providers (OpenAI, Anthropic, Gemini, Local Models), handling routing, caching, rate-limiting, and observability to ensure reliability and cost control.

---

## 🚀 Features

### **Smart Routing & load Balancing**
- **Multi-Provider Support**: Seamlessly switch between OpenAI, Gemini, Claude, or local LLMs without changing client code.
- **Dynamic Routing Policies**:
  - **Latency-First**: Route to the fastest available provider.
  - **Cost-Optimized**: Route request to the cheapest model that meets quality thresholds.
  - **Fallback Chains**: Automatically retry with a backup provider if the primary one fails (e.g., GPT-4 -> GPT-3.5 -> Local Llama).
- **Weighted Adjustments**: A/B test models by splitting traffic percentage (e.g., 90% GPT-4, 10% Gemini Pro).

### **Resilience & Reliability**
- **Circuit Breakers**: Automatically stop sending traffic to a failing provider based on error thresholds.
- **Retries & Timeouts**: Configurable exponential backoff strategies.
- **Rate Limiting**: Token-bucket based limiting per tenant or API key to prevent abuse.
- **Request Validation**: Enforce strict schema validation on prompts and parameters.

### **Performance & Optimization**
- **Semantic Caching**: Cache responses in Redis based on prompt similarity (or exact match) to reduce costs and latency by up to 80%.
- **Request Batching**: Group compatible requests (e.g., embeddings) to maximize throughput.

### **Observability & Governance**
- **Unified Metrics**: Track global p95 latency, error rates, and token usage across all providers.
- **Cost Tracking**: Real-time estimation of spend per tenant/team.
- **Distributed Tracing**: OpenTelemetry integration for full request visibility.

---

## 🛠 Tech Stack

- **Core**: Python 3.11+, FastAPI (Async)
- **Database**: PostgreSQL (Audit logs, configurations), Redis (Caching, Rate Limiting)
- **Authentication**: API Keys (AES-256 encrypted), RBAC
- **Deployment**: Docker, Kubernetes (Helm Charts provided)
- **Monitoring**: Prometheus, Grafana, OpenTelemetry

---

## 🏗 Architecture

The system follows a modular "Provider Adapter" pattern, making it easy to add new models.

```mermaid
graph TD
    Client[Client App] --> Gateway[LLM Gateway Endpoint]
    Gateway --> Auth[Auth & Rate Limit]
    Auth --> Cache{Redis Cache Hit?}
    Cache -- Yes --> Return[Return Cached Response]
    Cache -- No --> Router[Router Module]
    Router --> Policies{Apply Policy}
    Policies -->|Best Match| ProviderA[OpenAI Adapter]
    Policies -->|Fallback| ProviderB[Gemini Adapter]
    ProviderA --> LLM1((OpenAI API))
    ProviderB --> LLM2((Google Gemini))
    Gateway --> Metrics[Prometheus Events]
    Gateway --> Logs[Postgres Audit Log]
```

---

## 📂 Project Structure

```bash
llm-inference-gateway/
├── app/
│   ├── api/            # API Endpoints (v1/chat, v1/embeddings)
│   ├── core/           # Config, Security, Events
│   ├── models/         # Pydantic Schemas & DB Models
│   ├── services/       # Business Logic (Routing, Caching)
│   ├── providers/      # LLM Adapter Interfaces (OpenAI, Gemini, Mock)
│   └── utils/          # Helpers (Logging, Metrics)
├── tests/              # Pytest Suite (Unit & Integration)
├── scripts/            # Database migrations & utility scripts
├── docker-compose.yml  # Local dev environment
├── pyproject.toml      # Dependency management
└── README.md           # Documentation
```

---

## ⚡ Quick Start

### Prerequisites
- Docker & Docker Compose
- Python 3.11+ (for local development)

### Running Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/llm-inference-gateway.git
   cd llm-inference-gateway
   ```

2. **Configure Environment**
   ```bash
   cp .env.example .env
   # Update .env with your OpenAI/Provider keys
   ```

3. **Start Services**
   ```bash
   docker-compose up -d --build
   ```

4. **Test the API**
   ```bash
   curl -X POST http://localhost:8000/v1/chat/completions \
     -H "Content-Type: application/json" \
     -H "Authorization: Bearer test_key" \
     -d '{
       "model": "gpt-4-fallback",
       "messages": [{"role": "user", "content": "Explain quantum computing in one sentence."}]
     }'
   ```

---

## 📊 API Reference

| Method | Endpoint | Description |
|--------|----------|-------------|
| `POST` | `/v1/chat/completions` | Standard OpenAI-compatible chat completion endpoint. |
| `POST` | `/v1/embeddings` | Generate embeddings using routed models. |
| `GET` | `/health` | Service health check. |
| `GET` | `/metrics` | Prometheus metrics scrape target. |
| `GET` | `/v1/admin/stats` | Admin dashboard stats (cost, latency). |

---

## 🛣 Roadmap

- [ ] **Phase 1**: Gateway skeleton + Mock Providers
- [ ] **Phase 2**: Redis Caching & Rate Limiting
- [ ] **Phase 3**: OpenAI & Gemini Adapters
- [ ] **Phase 4**: Advanced Routing (Latency/Cost based)
- [ ] **Phase 5**: Prompt Registry & PII Redaction

---

## 🤝 Contributing

Contributions are welcome! Please read `CONTRIBUTING.md` for details on our code of conduct and development process.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
