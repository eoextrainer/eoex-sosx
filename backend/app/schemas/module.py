from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class ModuleBase(BaseModel):
    name: str
    description: str | None = None


class ModuleCreate(ModuleBase):
    is_enabled: bool = True


class ModuleUpdate(BaseModel):
    description: str | None = None
    is_enabled: bool | None = None


class ModuleOut(ModuleBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    is_enabled: bool
