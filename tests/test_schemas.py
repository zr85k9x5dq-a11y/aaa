import pytest
from pydantic import ValidationError

from app.schemas.notes import NoteCreate, NoteRead, NoteUpdate
from app.schemas.users import UserCreate, UserRead


def test_user_create_valid():
    user = UserCreate(vk_id=1, first_name="A", last_name="B")
    assert user.vk_id == 1


def test_user_create_missing_field():
    with pytest.raises(ValidationError):
        UserCreate(vk_id=1, first_name="A")


def test_user_read_from_attributes():
    user = UserRead(id=1, vk_id=2, first_name="X", last_name="Y")
    assert user.id == 1


def test_note_create_default_content():
    note = NoteCreate(user_vk_id=1, title="Test")
    assert note.content == ""


def test_note_update_partial():
    update = NoteUpdate(title="New")
    dumped = update.model_dump(exclude_unset=True)
    assert "title" in dumped
    assert "content" not in dumped


def test_note_read_valid():
    note = NoteRead(id=1, user_vk_id=1, title="T", content="C")
    assert note.id == 1
