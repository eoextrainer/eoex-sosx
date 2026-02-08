from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.db.session import get_db
from app.models.role import Role
from app.models.role import RoleType
from app.schemas.role import RoleOut

router = APIRouter()


@router.get("/", response_model=list[RoleOut])
def list_roles(
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN)),
) -> list[RoleOut]:
    return db.query(Role).order_by(Role.id.asc()).all()
