from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.api.deps import get_current_user, require_role
from app.db.session import get_db
from app.models.feature_request import FeatureRequest, FeatureRequestStatus
from app.models.role import RoleType
from app.schemas.feature_request import FeatureRequestCreate, FeatureRequestOut

router = APIRouter()


@router.get("/", response_model=list[FeatureRequestOut])
def list_feature_requests(
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN, RoleType.BOARD_MANAGER, RoleType.BOARD_DIRECTOR)),
) -> list[FeatureRequestOut]:
    return db.query(FeatureRequest).order_by(FeatureRequest.id.asc()).all()


@router.post("/", response_model=FeatureRequestOut, status_code=status.HTTP_201_CREATED)
def create_feature_request(
    feature_request_in: FeatureRequestCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
) -> FeatureRequestOut:
    feature_request = FeatureRequest(
        title=feature_request_in.title,
        description=feature_request_in.description,
        created_by_id=current_user.id,
    )
    db.add(feature_request)
    db.commit()
    db.refresh(feature_request)
    return feature_request


@router.patch("/{request_id}", response_model=FeatureRequestOut)
def update_feature_request_status(
    request_id: int,
    status_in: FeatureRequestStatus,
    db: Session = Depends(get_db),
    _=Depends(require_role(RoleType.ADMIN, RoleType.BOARD_MANAGER, RoleType.BOARD_DIRECTOR)),
) -> FeatureRequestOut:
    feature_request = db.query(FeatureRequest).filter(FeatureRequest.id == request_id).first()
    if not feature_request:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Not found")
    feature_request.status = status_in
    db.add(feature_request)
    db.commit()
    db.refresh(feature_request)
    return feature_request
