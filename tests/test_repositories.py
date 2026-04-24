import pytest

from app.schemas.notes import NoteCreate, NoteUpdate
from app.schemas.users import UserCreate


@pytest.mark.asyncio
async def test_create_user(db_manager):
    user_data = UserCreate(vk_id=123456, first_name="Иван", last_name="Иванов")
    user = await db_manager.users.add(user_data)
    await db_manager.commit()

    assert user is not None
    assert user.vk_id == 123456
    assert user.first_name == "Иван"
    assert user.id is not None


@pytest.mark.asyncio
async def test_get_user_by_vk_id(db_manager):
    user_data = UserCreate(vk_id=111222, first_name="Пётр", last_name="Петров")
    await db_manager.users.add(user_data)
    await db_manager.commit()

    found = await db_manager.users.get_one_or_none(vk_id=111222)
    assert found is not None
    assert found.first_name == "Пётр"


@pytest.mark.asyncio
async def test_get_nonexistent_user(db_manager):
    found = await db_manager.users.get_one_or_none(vk_id=999999)
    assert found is None


@pytest.mark.asyncio
async def test_create_note(db_manager):
    user_data = UserCreate(vk_id=100, first_name="A", last_name="B")
    await db_manager.users.add(user_data)
    await db_manager.commit()

    note_data = NoteCreate(user_vk_id=100, title="Тест", content="Содержимое")
    note = await db_manager.notes.add(note_data)
    await db_manager.commit()

    assert note is not None
    assert note.title == "Тест"
    assert note.content == "Содержимое"
    assert note.user_vk_id == 100


@pytest.mark.asyncio
async def test_get_user_notes(db_manager):
    user_data = UserCreate(vk_id=200, first_name="X", last_name="Y")
    await db_manager.users.add(user_data)
    await db_manager.commit()

    for i in range(3):
        await db_manager.notes.add(
            NoteCreate(user_vk_id=200, title=f"Note {i}", content=f"Content {i}")
        )
    await db_manager.commit()

    notes = await db_manager.notes.get_all(user_vk_id=200)
    assert len(notes) == 3


@pytest.mark.asyncio
async def test_delete_note(db_manager):
    user_data = UserCreate(vk_id=300, first_name="D", last_name="E")
    await db_manager.users.add(user_data)
    await db_manager.commit()

    note = await db_manager.notes.add(
        NoteCreate(user_vk_id=300, title="Del", content="")
    )
    await db_manager.commit()

    await db_manager.notes.delete(id=note.id)

    found = await db_manager.notes.get_one_or_none(id=note.id)
    assert found is None


@pytest.mark.asyncio
async def test_edit_note(db_manager):
    user_data = UserCreate(vk_id=400, first_name="E", last_name="F")
    await db_manager.users.add(user_data)
    await db_manager.commit()

    note = await db_manager.notes.add(
        NoteCreate(user_vk_id=400, title="Old", content="old content")
    )
    await db_manager.commit()

    await db_manager.notes.edit(
        NoteUpdate(title="New Title"), exclude_unset=True, id=note.id
    )
    await db_manager.commit()

    updated = await db_manager.notes.get_one_or_none(id=note.id)
    assert updated.title == "New Title"
    assert updated.content == "old content"
