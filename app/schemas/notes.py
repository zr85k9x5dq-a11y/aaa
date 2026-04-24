from pydantic import BaseModel


class NoteBase(BaseModel):
    user_vk_id: int
    title: str
    content: str = ""


class NoteCreate(NoteBase):
    pass


class NoteUpdate(BaseModel):
    title: str | None = None
    content: str | None = None


class NoteRead(NoteBase):
    id: int

    model_config = {"from_attributes": True}
