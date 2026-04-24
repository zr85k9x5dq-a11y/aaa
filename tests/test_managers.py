import pytest

from app.schemas.users import UserCreate


@pytest.mark.asyncio
async def test_get_or_create_user_creates_new(db_manager):
    user = await db_manager.user_manager.get_or_create_user(
        vk_user_id=500, first_name="Новый", last_name="Пользователь"
    )
    await db_manager.commit()

    assert user.vk_id == 500
    assert user.first_name == "Новый"


@pytest.mark.asyncio
async def test_get_or_create_user_returns_existing(db_manager):
    await db_manager.users.add(
        UserCreate(vk_id=600, first_name="Старый", last_name="Юзер")
    )
    await db_manager.commit()

    user = await db_manager.user_manager.get_or_create_user(
        vk_user_id=600, first_name="Другое", last_name="Имя"
    )

    assert user.vk_id == 600
    assert user.first_name == "Старый"


@pytest.mark.asyncio
async def test_note_manager_crud(db_manager):
    await db_manager.users.add(
        UserCreate(vk_id=700, first_name="N", last_name="M")
    )
    await db_manager.commit()

    note = await db_manager.note_manager.create_note(700, "Title", "Body")
    await db_manager.commit()
    assert note.title == "Title"

    notes = await db_manager.note_manager.get_user_notes(700)
    assert len(notes) == 1

    fetched = await db_manager.note_manager.get_note_by_id(note.id)
    assert fetched is not None
    assert fetched.content == "Body"

    await db_manager.note_manager.delete_note(note.id)
    deleted = await db_manager.note_manager.get_note_by_id(note.id)
    assert deleted is None
