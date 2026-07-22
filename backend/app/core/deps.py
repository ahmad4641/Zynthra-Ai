from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from app.database import get_db
from app.firebase import verify_firebase_token
from app.models.user import User
from app.core.security import decode_token

security = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db),
) -> User:
    token = credentials.credentials
    user = None

    # Try Firebase token first
    try:
        decoded = verify_firebase_token(token)
        firebase_uid = decoded.get("uid")
        if firebase_uid:
            user = db.query(User).filter(User.firebase_uid == firebase_uid).first()
            if not user:
                user = User(
                    firebase_uid=firebase_uid,
                    email=decoded.get("email", ""),
                    name=decoded.get("name"),
                    picture=decoded.get("picture"),
                )
                db.add(user)
                db.commit()
                db.refresh(user)
    except Exception:
        user = None

    # If Firebase auth failed, attempt local JWT auth
    if not user:
        try:
            payload = decode_token(token)
            user_id = payload.get("sub")
            if not user_id:
                raise ValueError("Token missing subject")
            user = db.query(User).filter(User.id == user_id).first()
        except Exception:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User not found")

    return user
