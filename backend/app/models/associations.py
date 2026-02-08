from __future__ import annotations

from sqlalchemy import Boolean, Column, ForeignKey, Integer, Table

from app.db.base import Base

user_roles = Table(
    "user_roles",
    Base.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("role_id", ForeignKey("roles.id"), primary_key=True),
)

group_memberships = Table(
    "group_memberships",
    Base.metadata,
    Column("user_id", ForeignKey("users.id"), primary_key=True),
    Column("group_id", ForeignKey("groups.id"), primary_key=True),
    Column("is_manager", Boolean, nullable=False, default=False),
    Column("is_director", Boolean, nullable=False, default=False),
)
