from vkbottle import Callback, Keyboard, KeyboardButtonColor, Text


def get_main_menu_keyboard() -> str:
    """Обычная (не inline) клавиатура главного меню."""
    kb = Keyboard(one_time=False)
    kb.add(Text("Мои заметки"), color=KeyboardButtonColor.PRIMARY)
    kb.add(Text("Создать заметку"), color=KeyboardButtonColor.POSITIVE)
    kb.row()
    kb.add(Text("Помощь"), color=KeyboardButtonColor.SECONDARY)
    kb.add(Text("О боте"), color=KeyboardButtonColor.SECONDARY)
    return kb.get_json()


def get_inline_notes_keyboard(notes: list) -> str:
    """Inline-клавиатура со списком заметок пользователя."""
    kb = Keyboard(inline=True)
    for i, note in enumerate(notes):
        if i > 0:
            kb.row()
        label = note.title[:35] + ("..." if len(note.title) > 35 else "")
        kb.add(
            Callback(label, payload={"cmd": "view_note", "note_id": note.id}),
            color=KeyboardButtonColor.PRIMARY,
        )
    kb.row()
    kb.add(
        Callback("Создать заметку", payload={"cmd": "create_note"}),
        color=KeyboardButtonColor.POSITIVE,
    )
    return kb.get_json()


def get_note_actions_keyboard(note_id: int) -> str:
    """Inline-клавиатура с действиями над заметкой."""
    kb = Keyboard(inline=True)
    kb.add(
        Callback("Удалить", payload={"cmd": "delete_note", "note_id": note_id}),
        color=KeyboardButtonColor.NEGATIVE,
    )
    kb.row()
    kb.add(
        Callback("Назад к списку", payload={"cmd": "list_notes"}),
        color=KeyboardButtonColor.SECONDARY,
    )
    return kb.get_json()


def get_confirm_keyboard() -> str:
    """Inline-клавиатура подтверждения."""
    kb = Keyboard(inline=True)
    kb.add(
        Callback("Сохранить", payload={"cmd": "confirm_note"}),
        color=KeyboardButtonColor.POSITIVE,
    )
    kb.add(
        Callback("Отмена", payload={"cmd": "cancel_note"}),
        color=KeyboardButtonColor.NEGATIVE,
    )
    return kb.get_json()


def get_cancel_keyboard() -> str:
    """Inline-клавиатура с кнопкой отмены (для FSM-шагов)."""
    kb = Keyboard(inline=True)
    kb.add(
        Callback("Отмена", payload={"cmd": "cancel_note"}),
        color=KeyboardButtonColor.NEGATIVE,
    )
    return kb.get_json()
