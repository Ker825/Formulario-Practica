from __future__ import annotations

from pwdlib import PasswordHash


class Argon2PasswordHasher:
    """Argon2 password hasher adapter implementing PasswordHasher port."""

    def __init__(self) -> None:
        self._hasher = PasswordHash.recommended()

    def hash(self, plain: str) -> str:
        return str(self._hasher.hash(plain))

    def verify(self, plain: str, hashed: str) -> bool:
        try:
            return bool(self._hasher.verify(plain, hashed))
        except Exception:
            return False
