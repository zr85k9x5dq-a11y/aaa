from vkbottle import BaseStateGroup


class NoteStates(BaseStateGroup):
    """FSM-состояния для пошагового создания заметки."""

    WAITING_TITLE = "note_waiting_title"
    WAITING_CONTENT = "note_waiting_content"
    CONFIRM = "note_confirm"
