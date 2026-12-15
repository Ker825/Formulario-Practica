from __future__ import annotations

import hmac
import secrets

from itsdangerous import BadSignature, SignatureExpired, URLSafeTimedSerializer


class SessionManager:
    """Signs and verifies admin session cookies and CSRF tokens."""

    def __init__(self, secret_key: str, max_age_seconds: int = 86400) -> None:
        self._serializer = URLSafeTimedSerializer(secret_key, salt="formulario-session")
        self._csrf_serializer = URLSafeTimedSerializer(secret_key, salt="formulario-csrf")
        self._max_age = max_age_seconds

    def crear_session_token(self, login: str) -> str:
        return str(self._serializer.dumps({"login": login, "nonce": secrets.token_hex(8)}))

    def leer_session_token(self, token: str | None) -> str | None:
        if not token:
            return None
        try:
            data = self._serializer.loads(token, max_age=self._max_age)
        except (BadSignature, SignatureExpired):
            return None
        if isinstance(data, dict):
            login = data.get("login")
            return login if isinstance(login, str) and login else None
        return None

    def crear_csrf_token(self, scope: str = "anon") -> str:
        return str(self._csrf_serializer.dumps({"scope": scope, "r": secrets.token_hex(8)}))

    def verificar_csrf_token(
        self, cookie_token: str | None, form_token: str | None, scope: str = "anon"
    ) -> bool:
        if not cookie_token or not form_token:
            return False
        if not hmac.compare_digest(cookie_token, form_token):
            return False
        try:
            data = self._csrf_serializer.loads(form_token, max_age=self._max_age)
        except (BadSignature, SignatureExpired):
            return False
        return isinstance(data, dict) and data.get("scope") == scope
