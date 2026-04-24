from vkbottle import GroupEventType, GroupTypes
from vkbottle.bot import Bot, Message

from app.database.database import async_session_maker
from app.database.db_manager import DBManager
from app.logger import logger
from bot.keyboards import (
    get_cancel_keyboard,
    get_confirm_keyboard,
    get_inline_notes_keyboard,
    get_main_menu_keyboard,
    get_note_actions_keyboard,
)
from bot.states import NoteStates


def setup_note_handlers(bot: Bot):
    """Хендлеры для CRUD-операций с заметками и FSM для создания."""

    # --- Список заметок (текстовая команда) ---

    @bot.on.message(text=["мои заметки", "Мои заметки", "заметки"])
    async def list_notes_handler(message: Message):
        async with DBManager(async_session_maker) as db:
            notes = await db.note_manager.get_user_notes(message.from_id)

        if not notes:
            await message.answer(
                "У вас пока нет заметок. Нажмите «Создать заметку».",
                keyboard=get_main_menu_keyboard(),
            )
            return

        await message.answer(
            f"Ваши заметки ({len(notes)}):",
            keyboard=get_inline_notes_keyboard(notes),
        )

    # --- FSM: начало создания заметки ---

    @bot.on.message(text=["создать заметку", "Создать заметку"])
    async def start_create_note(message: Message):
        await bot.state_dispenser.set(message.peer_id, NoteStates.WAITING_TITLE)
        await message.answer(
            "Введите заголовок заметки:",
            keyboard=get_cancel_keyboard(),
        )

    # --- FSM: получение заголовка ---

    @bot.on.message(state=NoteStates.WAITING_TITLE)
    async def process_title(message: Message):
        title = message.text.strip()
        if not title:
            await message.answer("Заголовок не может быть пустым. Попробуйте ещё раз:")
            return

        await bot.state_dispenser.set(
            message.peer_id, NoteStates.WAITING_CONTENT, title=title
        )
        await message.answer(
            f"Заголовок: «{title}»\n\nТеперь введите текст заметки:",
            keyboard=get_cancel_keyboard(),
        )

    # --- FSM: получение содержимого ---

    @bot.on.message(state=NoteStates.WAITING_CONTENT)
    async def process_content(message: Message):
        content = message.text.strip()
        title = message.state_peer.payload.get("title", "")

        await bot.state_dispenser.set(
            message.peer_id, NoteStates.CONFIRM, title=title, content=content
        )
        await message.answer(
            f"Подтвердите создание заметки:\n\n"
            f"Заголовок: {title}\n"
            f"Текст: {content}",
            keyboard=get_confirm_keyboard(),
        )

    # --- Callback-обработчики для заметок ---

    @bot.on.raw_event(GroupEventType.MESSAGE_EVENT, dataclass=GroupTypes.MessageEvent)
    async def handle_note_callbacks(event: GroupTypes.MessageEvent):
        payload = event.object.payload
        cmd = payload.get("cmd")

        if cmd not in (
            "view_note", "delete_note", "list_notes",
            "create_note", "confirm_note", "cancel_note",
        ):
            return

        peer_id = event.object.peer_id
        user_id = event.object.user_id

        await bot.api.messages.send_message_event_answer(
            event_id=event.object.event_id,
            user_id=user_id,
            peer_id=peer_id,
            event_data='{"type": "show_snackbar", "text": "Обработка..."}',
        )

        if cmd == "view_note":
            note_id = payload.get("note_id")
            async with DBManager(async_session_maker) as db:
                note = await db.note_manager.get_note_by_id(note_id)
            if note:
                await bot.api.messages.send(
                    peer_id=peer_id,
                    message=f"📝 {note.title}\n\n{note.content}",
                    keyboard=get_note_actions_keyboard(note.id),
                    random_id=0,
                )
            else:
                await bot.api.messages.send(
                    peer_id=peer_id, message="Заметка не найдена.", random_id=0
                )

        elif cmd == "delete_note":
            note_id = payload.get("note_id")
            async with DBManager(async_session_maker) as db:
                await db.note_manager.delete_note(note_id)
                await db.commit()
            await bot.api.messages.send(
                peer_id=peer_id,
                message="Заметка удалена.",
                keyboard=get_main_menu_keyboard(),
                random_id=0,
            )

        elif cmd == "list_notes":
            async with DBManager(async_session_maker) as db:
                notes = await db.note_manager.get_user_notes(user_id)
            if notes:
                await bot.api.messages.send(
                    peer_id=peer_id,
                    message=f"Ваши заметки ({len(notes)}):",
                    keyboard=get_inline_notes_keyboard(notes),
                    random_id=0,
                )
            else:
                await bot.api.messages.send(
                    peer_id=peer_id,
                    message="У вас нет заметок.",
                    keyboard=get_main_menu_keyboard(),
                    random_id=0,
                )

        elif cmd == "create_note":
            await bot.state_dispenser.set(peer_id, NoteStates.WAITING_TITLE)
            await bot.api.messages.send(
                peer_id=peer_id,
                message="Введите заголовок заметки:",
                keyboard=get_cancel_keyboard(),
                random_id=0,
            )

        elif cmd == "confirm_note":
            state = await bot.state_dispenser.get(peer_id)
            if state and state.state == NoteStates.CONFIRM:
                title = state.payload.get("title", "Без названия")
                content = state.payload.get("content", "")
                async with DBManager(async_session_maker) as db:
                    await db.note_manager.create_note(user_id, title, content)
                    await db.commit()
                await bot.state_dispenser.delete(peer_id)
                await bot.api.messages.send(
                    peer_id=peer_id,
                    message=f"Заметка «{title}» сохранена!",
                    keyboard=get_main_menu_keyboard(),
                    random_id=0,
                )
            else:
                await bot.api.messages.send(
                    peer_id=peer_id, message="Нечего подтверждать.", random_id=0
                )

        elif cmd == "cancel_note":
            await bot.state_dispenser.delete(peer_id)
            await bot.api.messages.send(
                peer_id=peer_id,
                message="Действие отменено.",
                keyboard=get_main_menu_keyboard(),
                random_id=0,
            )
            logger.debug("Создание заметки отменено, peer_id=%d", peer_id)
