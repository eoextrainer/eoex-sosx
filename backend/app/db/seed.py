from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import get_password_hash
from app.db.session import SessionLocal
from app.models.role import RoleType
from app.models.user import User
from app.services.user_service import ensure_role


def seed_roles(db: Session) -> None:
    for role in RoleType:
        ensure_role(db, role)


def seed_admin(db: Session) -> None:
    existing = db.query(User).filter(User.email == settings.default_admin_email).first()
    if existing:
        return
    admin_role = ensure_role(db, RoleType.ADMIN)
    user = User(
        email=settings.default_admin_email,
        hashed_password=get_password_hash(settings.default_admin_password),
        is_active=True,
    )
    user.roles.append(admin_role)
    db.add(user)
    db.commit()


def seed_board_user(db: Session) -> None:
    email = "board@eoex.local"
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        return
    board_role = ensure_role(db, RoleType.BOARD_MANAGER)
    user = User(
        email=email,
        hashed_password=get_password_hash("BoardPass123!"),
        is_active=True,
        nickname="Board",
        first_name="Board",
        surname="Manager",
    )
    user.roles.append(board_role)
    db.add(user)
    db.commit()


def seed_community_user(db: Session) -> None:
    email = "community@eoex.local"
    existing = db.query(User).filter(User.email == email).first()
    if existing:
        return
    community_role = ensure_role(db, RoleType.COMMUNITY)
    user = User(
        email=email,
        hashed_password=get_password_hash("Community123!"),
        is_active=True,
        nickname="Community",
        first_name="Community",
        surname="Member",
    )
    user.roles.append(community_role)
    db.add(user)
    db.commit()


def main() -> None:
    db = SessionLocal()
    try:
        seed_roles(db)
        seed_admin(db)
        seed_board_user(db)
        seed_community_user(db)
    finally:
        db.close()


if __name__ == "__main__":
    main()
