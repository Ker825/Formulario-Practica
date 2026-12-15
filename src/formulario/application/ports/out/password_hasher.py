from __future__ import annotations

from typing import Protocol


class PasswordHasher(Protocol):
    """Driven port for password hashing and verification."""

    def hash(self, plain: str) -> str: ...

    def verify(self, plain: str, hashed: str) -> bool: ...
