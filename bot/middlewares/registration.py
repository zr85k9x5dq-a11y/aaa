from vkbottle import BaseMiddleware
from vkbottle.bot import Message

from app.database.database import async_session_maker
from app.database.db_manager import DBManager
from app.logger import logger


class RegistrationMiddleware(BaseMiddleware[Message]):
    """Мидлварь авто-регистрации: создаёт пользователя в БД при первом обращении."""

    async def pre(self):
        vk_id = self.event.from_id
        user_info = await self.event.get_user()

        async with DBManager(async_session_maker) as db:
            user = await db.user_manager.get_or_create_user(
                vk_id, user_info.first_name, user_info.last_name
            )
            await db.commit()

        self.send({"user": user})
