from vkbottle.bot import Bot

from app.config import settings
from app.logger import logger
from bot.error_handler import error_handler
from bot.handlers.basic import setup_basic_handlers
from bot.handlers.examples import setup_example_handlers
from bot.handlers.notes import setup_note_handlers
from bot.middlewares.logging import LoggingMiddleware
from bot.middlewares.registration import RegistrationMiddleware

bot = Bot(token=settings.BOT_TOKEN)

bot.error_handler = error_handler

logger.info("Регистрация мидлварей...")
bot.labeler.message_view.register_middleware(LoggingMiddleware)
bot.labeler.message_view.register_middleware(RegistrationMiddleware)

logger.info("Регистрация хендлеров...")
setup_basic_handlers(bot)
setup_note_handlers(bot)
setup_example_handlers(bot)

logger.info("Бот готов к запуску")
