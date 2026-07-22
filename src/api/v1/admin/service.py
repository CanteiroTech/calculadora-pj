from fastapi import HTTPException
from sqlalchemy import delete

from src.api.v1.admin.schemas import AdminPartnersUpdate, AdminUsersInput
from src.core.enums.user_roles_enum import UserRolesEnum
from src.core.logger import logger
from src.core.models.persons_models import PersonsPartners
from src.core.repositories import PersonsRepository, UsersRepository
from src.core.security import generate_password_hash


class AdminService:
    def __init__(self, user_repo: UsersRepository, persons_repo: PersonsRepository):
        self.user_repo = user_repo
        self.persons_repo = persons_repo

    async def get_users(self):
        return await self.user_repo.get_all()

    async def create_user(self, user_type: UserRolesEnum, data: AdminUsersInput):
        try:
            if user_type == UserRolesEnum.ADMIN:
                logger.info(f"Creating admin user with email {data.email}")
                return await self.user_repo.insert(
                    {
                        "email": data.email,
                        "password": generate_password_hash(data.password),
                        "role": UserRolesEnum.ADMIN,
                    }
                )
            else:
                if not data.name:
                    raise HTTPException(status_code=400, detail="Name is required for non-admin users")
                person = await self.persons_repo.insert({"name": data.name, "description": data.description})
                return await self.user_repo.insert(
                    {
                        "email": data.email,
                        "password": generate_password_hash(data.password),
                        "person_uuid": person.uuid,
                    }
                )
        except Exception as e:
            logger.error(str(e))
            raise HTTPException(status_code=500)

    async def update_user(self, user_uuid: str, data: AdminUsersInput):
        try:
            user_data = await self.user_repo.get_by_uuid(user_uuid)
            logger.info(f"Updating user {user_uuid}")
            if not user_data:
                raise HTTPException(status_code=403, detail="User not found")

            await self.user_repo.upsert(
                {"uuid": user_uuid, "email": data.email, "password": generate_password_hash(data.password)}
            )
            if user_data.role != UserRolesEnum.ADMIN:
                await self.persons_repo.upsert(
                    {"uuid": user_data.person_uuid, "name": data.name, "description": data.description}
                )
            return user_data
        except Exception as e:
            logger.error(str(e))
            raise HTTPException(status_code=500)

    async def delete_user(self, user_uuid: str):
        try:
            await self.user_repo.delete(user_uuid)
        except Exception as e:
            logger.error(str(e))
            raise HTTPException(status_code=500)

    async def get_all_partners(self):
        try:
            return await self.persons_repo.get_all_partners()
        except Exception as e:
            logger.error(str(e))
            raise HTTPException(status_code=500)

    async def update_partner(self, partner_uuid: str, data: AdminPartnersUpdate):
        try:
            partner = await self.persons_repo.get_by_uuid(partner_uuid)
            if not partner:
                raise HTTPException(status_code=404)
            return await self.persons_repo.upsert({"uuid": partner_uuid, **data.model_dump(exclude_unset=True)})
        except Exception as e:
            logger.error(str(e))
            raise HTTPException(status_code=500)

    async def delete_partner(self, partner_uuid: str):
        try:
            await self.persons_repo.delete(partner_uuid)
            stmt = delete(PersonsPartners).where(PersonsPartners.partner_uuid == partner_uuid)
            await self.persons_repo.session.execute(stmt)
            await self.persons_repo.session.commit()
        except Exception as e:
            logger.error(str(e))
            raise HTTPException(status_code=500)
