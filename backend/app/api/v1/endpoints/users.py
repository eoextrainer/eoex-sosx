from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.db.session import get_db
from app.models.role import RoleType
from app.schemas.user import UserCreate, UserOut
from app.services.user_service import create_user, get_user_by_email, list_users

router = APIRouter()


@router.get("/", response_model=list[UserOut])
def get_users(
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN, RoleType.BOARD_MANAGER, RoleType.BOARD_DIRECTOR)),
) -> list[UserOut]:
    return list_users(db)


@router.post("/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(
    user_in: UserCreate,
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN)),
) -> UserOut:
    if get_user_by_email(db, user_in.email):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="User with this email already exists",
        )
    return create_user(db, user_in)
