import uuid
from enum import Enum

from pydantic import BaseModel


class IngredientTier(str, Enum):
    always = "always"
    seasonal_bonus = "seasonal_bonus"
    seasonal_limited = "seasonal_limited"


class Season(str, Enum):
    spring = "spring"
    summer = "summer"
    autumn = "autumn"
    winter = "winter"


class IngredientResponse(BaseModel):
    id: uuid.UUID
    name: str
    display_name: str
    tier: IngredientTier
    season: Season | None = None
    available_from: str | None = None  # date string YYYY-MM-DD
    available_until: str | None = None
    animated: bool
    animation_type: str | None = None
    hot: bool
