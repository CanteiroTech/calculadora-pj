"""Módulo base para todos os modelos ORM."""

from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    """Base declarativa global para todos os modelos."""

    pass


__all__ = ["Base"]
