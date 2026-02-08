from __future__ import annotations

from enum import Enum
from datetime import datetime

from sqlalchemy import DateTime, Enum as SAEnum, Integer, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class RoleType(str, Enum):
    ADMIN = "admin"
    BOARD_MANAGER = "board_manager"
    BOARD_DIRECTOR = "board_director"
    COMMUNITY = "community"


class Role(Base):
    __tablename__ = "roles"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    name: Mapped[RoleType] = mapped_column(
        SAEnum(RoleType, name="role_type"), unique=True, nullable=False
    )
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    users = relationship("User", secondary="user_roles", back_populates="roles")

    def is_admin_role(self) -> bool:
        return self.name == RoleType.ADMIN

