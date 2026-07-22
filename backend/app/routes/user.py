from fastapi import APIRouter, Depends
from app.core.deps import get_current_user

router = APIRouter(prefix="/user", tags=["user"])


@router.get("/me")
def get_me(user=Depends(get_current_user)):
    return {
        "id": str(user.id),
        "full_name": user.full_name,
        "email": user.email,
        "plan": user.plan
    }
