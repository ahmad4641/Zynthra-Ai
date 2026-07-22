from fastapi import FastAPI

app = FastAPI(title="AI Service")


@app.get("/health")
async def health():
    return {"status": "ok", "service": "ai-service"}


@app.post("/infer")
async def infer(payload: dict):
    # Placeholder for model routing / inference
    return {"result": "stub", "input": payload}
