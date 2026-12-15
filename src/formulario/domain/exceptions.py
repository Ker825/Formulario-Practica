from __future__ import annotations


class DomainError(Exception):
    """Base exception for domain invariant violations."""


class DatosContactoInvalidos(DomainError):
    """Raised when one or more contact fields fail domain validation."""

    def __init__(self, mensaje: str, campo: str | None = None) -> None:
        super().__init__(mensaje)
        self.campo = campo
        self.mensaje = mensaje


class ContactoNoEncontrado(DomainError):
    """Raised when a requested contact does not exist."""


class CredencialesInvalidas(DomainError):
    """Raised when administrator authentication fails."""
