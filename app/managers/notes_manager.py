from app.logger import logger
from app.repositories.notes import NotesRepository
from app.schemas.notes import NoteCreate, NoteRead, NoteUpdate


class NoteManager:
    def __init__(self, notes_repo: NotesRepository):
        self.notes_repo = notes_repo

    async def create_note(self, vk_user_id: int, title: str, content: str = "") -> NoteRead:
        note_data = NoteCreate(user_vk_id=vk_user_id, title=title, content=content)
        note = await self.notes_repo.add(note_data)
        logger.info("Заметка создана: id=%d, user_vk_id=%d", note.id, vk_user_id)
        return note

    async def get_user_notes(self, vk_user_id: int) -> list[NoteRead]:
        return await self.notes_repo.get_all(user_vk_id=vk_user_id)

    async def get_note_by_id(self, note_id: int) -> NoteRead | None:
        return await self.notes_repo.get_one_or_none(id=note_id)

    async def update_note(self, note_id: int, data: NoteUpdate) -> None:
        await self.notes_repo.edit(data, exclude_unset=True, id=note_id)
        logger.info("Заметка обновлена: id=%d", note_id)

    async def delete_note(self, note_id: int) -> None:
        await self.notes_repo.delete(id=note_id)
        logger.info("Заметка удалена: id=%d", note_id)
