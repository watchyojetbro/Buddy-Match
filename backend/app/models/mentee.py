"""
Mentee model: fields that a new international student fills in.
Same shape as buddy; we use separate collections for clarity.
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


# --- Request body when a mentee submits the form ---
class MenteeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=200)
    email: Optional[str] = Field(None, max_length=320)
    languages: list[str] = Field(default_factory=list, max_length=20)  # e.g. ["English", "Arabic"]
    country: str = Field("", max_length=100)
    interests: list[str] = Field(default_factory=list, max_length=30)
    hobbies: list[str] = Field(default_factory=list, max_length=30)
    needs: list[str] = Field(default_factory=list, max_length=20)  # study help, events, clubs, etc.
    bio: str = Field("", max_length=2000)


# --- What we store in MongoDB (includes session_id and created_at) ---
class MenteeInDB(MenteeCreate):
    id: str
    session_id: str
    created_at: datetime


# --- What we return when listing mentees or getting one ---
class MenteeResponse(BaseModel):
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
