from __future__ import annotations

from sqlalchemy.orm import Session

from app.core.security import get_password_hash, verify_password
from app.models.role import Role, RoleType
from app.models.user import User
from app.schemas.user import UserCreate


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email).first()


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def list_users(db: Session) -> list[User]:
    return db.query(User).order_by(User.id.asc()).all()


def create_user(db: Session, user_in: UserCreate, roles: list[Role] | None = None) -> User:
    user = User(
        email=user_in.email,
        hashed_password=get_password_hash(user_in.password),
        is_active=True,
        nickname=user_in.nickname,
        first_name=user_in.first_name,
        surname=user_in.surname,
        date_of_birth=user_in.date_of_birth,
        primary_activity=user_in.primary_activity,
        secondary_activity=user_in.secondary_activity,
    )
    if roles:
        user.roles = roles
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user


def ensure_role(db: Session, role_type: RoleType) -> Role:
    role = db.query(Role).filter(Role.name == role_type).first()
    if role:
        return role
    role = Role(name=role_type, description=f"{role_type.value} role")
    db.add(role)
    db.commit()
    db.refresh(role)
    return role
