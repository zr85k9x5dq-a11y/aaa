import json

from vkbottle.dispatch.rules.base import AttachmentTypeRule
from vkbottle.bot import Bot, Message

from app.logger import logger
from bot.rules import AdminRule, MinLengthRule


ADMIN_IDS = [1]


def setup_example_handlers(bot: Bot):
    """Примеры хендлеров: regex, вложения, кастомные правила, VK API."""

    # --- Пример: regex-правило (распознавание чисел) ---

    @bot.on.message(regex=r"^(\d+)$")
    async def regex_number_handler(message: Message, match):
        number = int(match[0])
        await message.answer(
            f"Вы отправили число: {number}\n"
            f"Квадрат: {number ** 2}\n"
            f"Чётное: {'да' if number % 2 == 0 else 'нет'}",
        )

    # --- Пример: обработка фото-вложений ---

    @bot.on.message(AttachmentTypeRule("photo"))
    async def photo_handler(message: Message):
        photos = message.attachments
        count = sum(1 for a in photos if a.photo)
        await message.answer(
            f"Получено фото: {count} шт.\n"
            "Бот умеет обрабатывать вложения (фото, документы и др.)",
        )

    # --- Пример: кастомное правило AdminRule ---

    @bot.on.message(AdminRule(ADMIN_IDS), text="статус")
    async def admin_status_handler(message: Message):
        await message.answer("Статус бота: работает. (Доступно только админам)")

    # --- Пример: кастомное правило MinLengthRule ---

    @bot.on.message(MinLengthRule(100))
    async def long_message_handler(message: Message):
        await message.answer(
            f"Длинное сообщение ({len(message.text)} символов). "
            "Бот может реагировать на сообщения по длине.",
        )

    # --- Пример: прямой вызов VK API ---

    @bot.on.message(text=["мой профиль", "Мой профиль", "профиль"])
    async def profile_handler(message: Message):
        users_info = await bot.api.users.get(
            user_ids=[message.from_id],
            fields=["photo_200", "city", "bdate", "online"],
        )
        if not users_info:
            await message.answer("Не удалось получить информацию о профиле.")
            return

        user = users_info[0]
        city_name = user.city.title if user.city else "не указан"
        bdate = user.bdate or "не указана"
        online_status = "онлайн" if user.online else "оффлайн"

        await message.answer(
            f"Ваш профиль VK:\n\n"
            f"Имя: {user.first_name} {user.last_name}\n"
            f"Город: {city_name}\n"
            f"Дата рождения: {bdate}\n"
            f"Статус: {online_status}",
        )
        logger.info("Профиль запрошен: vk_id=%d", message.from_id)

    # --- Пример: payload-кнопки (обычная клавиатура с payload) ---

    @bot.on.message(payload=json.dumps({"cmd": "help"}))
    async def payload_help_handler(message: Message):
        await message.answer("Это ответ на кнопку с payload «help».")
