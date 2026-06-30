"""Módulo base para todos os modelos ORM."""

# ruff: noqa: E402
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base declarativa global para todos os modelos."""

    pass


# =========================================================
# IMPORTS MODELS PARA O ALEMBIC, ADICIONE NO __all__ TAMBÉM
# =========================================================

from src.api.v1.usuarios.models import User, UserDependent

__all__ = ["Base", "User", "UserDependent"]
