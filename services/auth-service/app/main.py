from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Auth Service")


class RegisterRequest(BaseModel):
    email: str
    password: str
    full_name: str | None = None


@app.get("/health")
async def health():
    return {"status": "ok", "service": "auth-service"}


@app.post("/register")
async def register(req: RegisterRequest):
    # Placeholder: implement DB + hashing + email validation
    if "@" not in req.email:
        raise HTTPException(status_code=400, detail="invalid email")
    return {"message": "user registered (stub)", "email": req.email}
