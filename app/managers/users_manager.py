from app.logger import logger
from app.repositories.users import UsersRepository
from app.schemas.users import UserCreate, UserRead


class UserManager:
    def __init__(self, users_repo: UsersRepository):
        self.users_repo = users_repo

    async def get_or_create_user(
        self, vk_user_id: int, first_name: str, last_name: str
    ) -> UserRead:
        user = await self.users_repo.get_one_or_none(vk_id=vk_user_id)
        if user:
            logger.debug("Пользователь найден: %s (vk_id=%d)", user.first_name, user.vk_id)
            return user

        user_data = UserCreate(
            vk_id=vk_user_id,
            first_name=first_name,
            last_name=last_name,
        )
        created_user = await self.users_repo.add(user_data)
        logger.info("Создан пользователь: %s (vk_id=%d)", created_user.first_name, created_user.vk_id)
        return created_user
