from app.models.note import Note
from app.schemas.notes import NoteRead

from .base import BaseRepository


class NotesRepository(BaseRepository):
    model = Note
    schema = NoteRead
