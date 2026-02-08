from __future__ import annotations

from pydantic import BaseModel, ConfigDict

from app.models.feature_request import FeatureRequestStatus


class FeatureRequestCreate(BaseModel):
    title: str
    description: str | None = None


class FeatureRequestOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None = None
    status: FeatureRequestStatus
    created_by_id: int
