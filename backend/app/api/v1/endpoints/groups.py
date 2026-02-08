from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.db.session import get_db
from app.models.group import Group
from app.models.role import RoleType
from app.schemas.group import GroupCreate, GroupOut

router = APIRouter()


@router.get("/", response_model=list[GroupOut])
def list_groups(
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN, RoleType.BOARD_MANAGER, RoleType.BOARD_DIRECTOR)),
) -> list[GroupOut]:
    return db.query(Group).order_by(Group.id.asc()).all()


@router.post("/", response_model=GroupOut, status_code=status.HTTP_201_CREATED)
def create_group(
    group_in: GroupCreate,
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN, RoleType.BOARD_MANAGER, RoleType.BOARD_DIRECTOR)),
) -> GroupOut:
    existing = db.query(Group).filter(Group.name == group_in.name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Group with this name already exists",
        )
    group = Group(name=group_in.name, board_owner_id=group_in.board_owner_id)
    db.add(group)
    db.commit()
    db.refresh(group)
    return group
