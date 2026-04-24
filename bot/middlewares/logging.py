from vkbottle import BaseMiddleware
from vkbottle.bot import Message

from app.logger import logger


class LoggingMiddleware(BaseMiddleware[Message]):
    """Мидлварь логирования: пишет в лог каждое входящее сообщение."""

    async def pre(self):
        logger.info(
            "Сообщение от vk_id=%d: %s",
            self.event.from_id,
            self.event.text[:100] if self.event.text else "<пусто>",
        )
