import uuid
from datetime import datetime

from pydantic import BaseModel


class PostIngredientIn(BaseModel):
    ingredient_id: uuid.UUID


class PostCreate(BaseModel):
    vessel_type: str
    is_hot: bool
    caption: str | None = None
    late_post_mins: int = 0
    ingredient_ids: list[uuid.UUID]


class PostResponse(BaseModel):
    id: uuid.UUID
    user_id: uuid.UUID
    photo_url: str
    vessel_type: str
    is_hot: bool
    caption: str | None = None
    posted_at: datetime
    expires_at: datetime
    late_post_mins: int


class QuickPostCreate(BaseModel):
    vessel_type: str
    is_hot: bool
    caption: str | None = None
    toppings: list[str] = []


class FeedPost(PostResponse):
    user_username: str
    user_display_name: str
    user_avatar_url: str | None = None
    ingredient_ids: list[uuid.UUID] = []
