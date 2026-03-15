from itsdangerous import URLSafeSerializer
from fastapi import Request

from app.settings import SECRET_KEY, SHARED_PASSWORD

serializer = URLSafeSerializer(SECRET_KEY, salt="speed-delivery-auth")
COOKIE_NAME = "speed_delivery_session"


def verify_password(password: str) -> bool:
    return password == SHARED_PASSWORD


def sign_session() -> str:
    return serializer.dumps({"authenticated": True})


def is_authenticated(request: Request) -> bool:
    raw = request.cookies.get(COOKIE_NAME)
    if not raw:
        return False
    try:
        payload = serializer.loads(raw)
        return bool(payload.get("authenticated"))
    except Exception:
        return False
