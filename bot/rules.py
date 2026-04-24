from vkbottle import ABCRule
from vkbottle.bot import Message


class AdminRule(ABCRule[Message]):
    """Кастомное правило: проверяет, является ли отправитель администратором.

    Список admin_ids передаётся при создании правила.
    """

    def __init__(self, admin_ids: list[int]):
        self.admin_ids = admin_ids

    async def check(self, message: Message) -> bool:
        return message.from_id in self.admin_ids


class MinLengthRule(ABCRule[Message]):
    """Кастомное правило: сообщение должно быть не короче min_length символов."""

    def __init__(self, min_length: int):
        self.min_length = min_length

    async def check(self, message: Message) -> bool:
        return len(message.text) >= self.min_length
