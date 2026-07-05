"""Script para criar o usuário administrador no banco."""

import asyncio

from sqlalchemy import select

from src.api.v1.usuarios.models import User
from src.core.database import async_session_factory
from src.core.security import generate_password_hash


async def create_admin_user(name: str, email: str, password: str) -> None:
    """Cria o usuário administrador no banco."""
    session = async_session_factory()
    try:
        stmt = select(User).filter_by(email=email)
        user = await session.execute(stmt)
        user = user.scalar_one_or_none()
        if user:
            print(f"Usuário administrador já existe: {user.uuid}")
            await session.close()
            return
        session.add(User(**{"name": name, "email": email, "password": generate_password_hash(password)}))
        await session.commit()
    except Exception as e:
        print(f"Erro ao criar usuário administrador: {e}")
        await session.rollback()


if __name__ == "__main__":
    name = input("Nome: ")
    email = input("Email: ")
    password = input("Senha: ")
    asyncio.run(create_admin_user(name, email, password))
