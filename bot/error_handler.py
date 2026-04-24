from vkbottle import ErrorHandler

from app.logger import logger

error_handler = ErrorHandler(redirect_arguments=False, raise_exceptions=False)


@error_handler.register_error_handler(KeyError)
async def handle_key_error(e: KeyError):
    logger.error("KeyError: отсутствует ключ %s", e)


@error_handler.register_error_handler(ValueError)
async def handle_value_error(e: ValueError):
    logger.error("ValueError: %s", e)


@error_handler.register_undefined_error_handler
async def handle_undefined_error(e: Exception):
    logger.exception("Необработанная ошибка: %s", e)
