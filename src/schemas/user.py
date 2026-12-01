import uuid
from enum import StrEnum

from pydantic import BaseModel


class NotificationPref(StrEnum):
    lunch = "lunch"
    dinner = "dinner"
    both = "both"


class UserCreate(BaseModel):
    username: str
    display_name: str
    notification_pref: NotificationPref = NotificationPref.both
    notification_time: str | None = None  # "HH:MM"


class UserUpdate(BaseModel):
    display_name: str | None = None
    avatar_url: str | None = None
    notification_pref: NotificationPref | None = None
    notification_time: str | None = None


class UserResponse(BaseModel):
    id: uuid.UUID
    username: str
    display_name: str
    avatar_url: str | None = None
    notification_pref: NotificationPref
    notification_time: str | None = None


class UserProfile(UserResponse):
    post_count: int = 0
    badge_count: int = 0
