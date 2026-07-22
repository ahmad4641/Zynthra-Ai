Auth Service
============

Minimal FastAPI auth service skeleton.

Run locally:

```bash
python -m pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Docker:

```bash
docker build -t zynthra/auth-service .
docker run -p 8000:8000 zynthra/auth-service
```

Endpoints:
- `GET /health`
- `POST /register` (stub)
