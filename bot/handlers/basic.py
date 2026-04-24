from vkbottle.bot import Bot, Message

from bot.keyboards import get_main_menu_keyboard


def setup_basic_handlers(bot: Bot):
    """Базовые хендлеры: приветствие, меню, помощь, информация о боте."""

    @bot.on.message(text=["привет", "начать", "start", "Начать"])
    async def hello_handler(message: Message, user):
        await message.answer(
            f"Привет, {user.first_name}! Я бот-шаблон.\n"
            "Используй клавиатуру для навигации.",
            keyboard=get_main_menu_keyboard(),
        )

    @bot.on.message(text=["меню", "Меню"])
    async def menu_handler(message: Message):
        await message.answer(
            "Главное меню:",
            keyboard=get_main_menu_keyboard(),
        )

    @bot.on.message(text=["помощь", "Помощь", "help"])
    async def help_handler(message: Message):
        await message.answer(
            "Доступные команды:\n"
            "• «Мои заметки» — список ваших заметок\n"
            "• «Создать заметку» — пошаговое создание\n"
            "• «Помощь» — это сообщение\n"
            "• «О боте» — информация о боте\n\n"
            "Также поддерживаются:\n"
            "• Регулярные выражения (попробуйте написать число)\n"
            "• Вложения (отправьте фото)",
        )

    @bot.on.message(text=["о боте", "О боте", "about"])
    async def about_handler(message: Message):
        await message.answer(
            "Учебный шаблон VK-бота\n\n"
            "Стек: vkbottle + SQLAlchemy + SQLite\n"
            "Паттерн: Repository + Manager\n"
            "Примеры: FSM, Middleware, Keyboards, Custom Rules, Error Handling",
        )
