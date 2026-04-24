from sqlalchemy.ext.asyncio import async_sessionmaker

from app.managers.notes_manager import NoteManager
from app.managers.users_manager import UserManager
from app.repositories.notes import NotesRepository
from app.repositories.users import UsersRepository


class DBManager:
    def __init__(self, session_factory: async_sessionmaker):
        self.session_factory = session_factory

    async def __aenter__(self):
        self.session = self.session_factory()

        self.users = UsersRepository(self.session)
        self.notes = NotesRepository(self.session)

        self.user_manager = UserManager(self.users)
        self.note_manager = NoteManager(self.notes)
        return self

    async def __aexit__(self, *args):
        await self.session.rollback()
        await self.session.close()

    async def commit(self):
        await self.session.commit()
