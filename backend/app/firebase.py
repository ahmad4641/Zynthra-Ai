import json
import os

import firebase_admin
from firebase_admin import auth as firebase_auth, credentials
from app.config import settings

if settings.FIREBASE_CREDENTIALS_JSON:
    cred = credentials.Certificate(json.loads(settings.FIREBASE_CREDENTIALS_JSON))
else:
    cred = credentials.Certificate(settings.FIREBASE_CREDENTIALS_PATH)

firebase_admin.initialize_app(cred)


def verify_firebase_token(id_token: str):
    """Verify a Firebase ID token and return decoded token claims."""
    return firebase_auth.verify_id_token(id_token)
