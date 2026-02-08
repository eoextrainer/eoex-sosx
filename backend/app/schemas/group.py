from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class GroupCreate(BaseModel):
    name: str
    board_owner_id: int | None = None


class GroupOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    board_owner_id: int | None = None
