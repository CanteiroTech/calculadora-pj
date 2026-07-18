"""Script para criar o usuário administrador no banco."""

import asyncio

from sqlalchemy import select

from src.core.database import async_session_factory
from src.core.enums import UserRolesEnum
from src.core.models import Users
from src.core.security import generate_password_hash


async def create_admin_user(email: str, password: str) -> None:
    """Cria o usuário administrador no banco."""
    session = async_session_factory()
    try:
        stmt = select(Users).filter_by(email=email)
        user = await session.execute(stmt)
        user = user.scalar_one_or_none()
        if user:
            print(f"Usuário administrador já existe: {user.uuid}")
            await session.close()
            return
        session.add(
            Users(**{"email": email, "password": generate_password_hash(password), "role": UserRolesEnum.ADMIN})
        )
        await session.commit()
    except Exception as e:
        print(f"Erro ao criar usuário administrador: {e}")
        await session.rollback()


if __name__ == "__main__":
    email = input("Email: ")
    password = input("Senha: ")
    asyncio.run(create_admin_user(email, password))
