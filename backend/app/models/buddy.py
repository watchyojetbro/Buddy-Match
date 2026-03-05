"""
Buddy model: same fields as mentee (higher-semester student offering help).
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class BuddyCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    email: Optional[str] = Field(None, max_length=320)
    languages: list[str] = Field(default_factory=list, max_length=20)
    country: str = Field("", max_length=100)
    interests: list[str] = Field(default_factory=list, max_length=30)
    hobbies: list[str] = Field(default_factory=list, max_length=30)
    needs: list[str] = Field(default_factory=list, max_length=20)
    bio: str = Field("", max_length=2000)


class BuddyInDB(BuddyCreate):
    id: str
    session_id: str
    created_at: datetime


class BuddyResponse(BaseModel):
    id: str
    session_id: str
    name: str
    email: Optional[str] = None
    languages: list[str]
    country: str
    interests: list[str]
    hobbies: list[str]
    needs: list[str]
    bio: str
    created_at: datetime

    class Config:
        from_attributes = True
