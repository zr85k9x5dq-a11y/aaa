from pydantic import BaseModel


class UserBase(BaseModel):
    vk_id: int
    first_name: str
    last_name: str


class UserCreate(UserBase):
    pass


class UserRead(UserBase):
    id: int

    model_config = {"from_attributes": True}
