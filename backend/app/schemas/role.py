from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from app.models.role import RoleType


class RoleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: RoleType
    description: str | None = None
