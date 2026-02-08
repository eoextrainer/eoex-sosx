from __future__ import annotations

from datetime import date

from pydantic import BaseModel, ConfigDict


class UserBase(BaseModel):
    email: str
    nickname: str | None = None
    first_name: str | None = None
    surname: str | None = None
    date_of_birth: date | None = None
    primary_activity: str | None = None
    secondary_activity: str | None = None


class UserCreate(UserBase):
    password: str


class UserOut(UserBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_active: bool
