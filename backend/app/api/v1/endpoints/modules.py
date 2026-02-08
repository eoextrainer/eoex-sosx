from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import require_role
from app.db.session import get_db
from app.models.module import Module
from app.models.role import RoleType
from app.schemas.module import ModuleCreate, ModuleOut, ModuleUpdate

router = APIRouter()


@router.get("/", response_model=list[ModuleOut])
def list_modules(db: Session = Depends(get_db)) -> list[ModuleOut]:
    return db.query(Module).order_by(Module.id.asc()).all()


@router.post("/", response_model=ModuleOut, status_code=status.HTTP_201_CREATED)
def create_module(
    module_in: ModuleCreate,
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN)),
) -> ModuleOut:
    existing = db.query(Module).filter(Module.name == module_in.name).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Module with this name already exists",
        )
    module = Module(
        name=module_in.name,
        description=module_in.description,
        is_enabled=module_in.is_enabled,
    )
    db.add(module)
    db.commit()
    db.refresh(module)
    return module


@router.patch("/{module_id}", response_model=ModuleOut)
def update_module(
    module_id: int,
    module_in: ModuleUpdate,
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN)),
) -> ModuleOut:
    module = db.query(Module).filter(Module.id == module_id).first()
    if not module:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    if module_in.description is not None:
        module.description = module_in.description
    if module_in.is_enabled is not None:
        module.is_enabled = module_in.is_enabled
    db.add(module)
    db.commit()
    db.refresh(module)
    return module
