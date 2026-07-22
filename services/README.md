Services monorepo

This `services/` folder contains microservices for Zynthra AI. Initial skeleton includes:

- `auth-service`
- `ai-service`

Each service includes a minimal FastAPI app, `requirements.txt`, and `Dockerfile`.

Run locally per-service using `uvicorn app.main:app --reload --port <port>` or build Docker images as documented in each service README.
