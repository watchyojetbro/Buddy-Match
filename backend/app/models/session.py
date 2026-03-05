"""
Session model: a "matching session" has three tokens (admin, mentee, buddy)
and optional name. Stored in MongoDB 'sessions' collection.
"""
from datetime import datetime
from typing import Optional

from pydantic import BaseModel

# --- Request body when creating a session ---
class SessionCreate(BaseModel):
    """Optional name for the session (e.g. "Fall 2025 intake")."""
    name: Optional[str] = None


# --- What we return to the client after creating or fetching a session ---
class SessionResponse(BaseModel):
    id: str
    admin_token: str
    mentee_token: str
    buddy_token: str
    name: Optional[str] = None
    created_at: datetime
    mentee_count: int = 0
    buddy_count: int = 0

    class Config:
        from_attributes = True


# --- Internal: how a session document looks when read from DB ---
class SessionInDB(BaseModel):
    id: str
    admin_token: str
    mentee_token: str
    buddy_token: str
    name: Optional[str] = None
    created_at: datetime

    class Config:
        from_attributes = True
