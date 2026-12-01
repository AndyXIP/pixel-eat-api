import uuid
from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel


class BadgeConditionType(StrEnum):
    seasonal = "seasonal"
    streak = "streak"
    ingredient = "ingredient"
    social = "social"


class BadgeCategory(StrEnum):
    seasonal = "seasonal"
    streak = "streak"
    social = "social"
    special = "special"


class BadgeResponse(BaseModel):
    id: uuid.UUID
    name: str
    description: str
    icon_url: str
    condition_type: BadgeConditionType
    category: BadgeCategory
    display_order: int
    is_secret: bool


class UserBadgeResponse(BaseModel):
    badge: BadgeResponse
    earned_at: datetime
    post_id: uuid.UUID | None = None
