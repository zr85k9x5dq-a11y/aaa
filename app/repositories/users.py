from app.models.user import User
from app.schemas.users import UserRead

from .base import BaseRepository


class UsersRepository(BaseRepository):
    model = User
    schema = UserRead
