#Token generation and validation.
import secrets
from enum import Enum
from typing import Optional

from bson import ObjectId

from app.database import get_sessions_collection


def generate_token() -> str:
    #Generate a new URL-safe token.
    return secrets.token_urlsafe(16)


class TokenRole(str, Enum):
    #What kind of token was provided.
    ADMIN = "admin"
    MENTEE = "mentee"
    BUDDY = "buddy"
    UNKNOWN = "unknown"


def find_session_by_token(token: str) -> Optional[dict]:
    #Look up a session by any of its three tokens.
    if not token or not token.strip():
        return None
    coll = get_sessions_collection()
    return coll.find_one(
        {"$or": [
            {"admin_token": token},
            {"mentee_token": token},
            {"buddy_token": token},
        ]}
    )


def get_token_role(session_doc: dict, token: str) -> TokenRole:
    #Return role of the token.
    if session_doc.get("admin_token") == token:
        return TokenRole.ADMIN
    if session_doc.get("mentee_token") == token:
        return TokenRole.MENTEE
    if session_doc.get("buddy_token") == token:
        return TokenRole.BUDDY
    return TokenRole.UNKNOWN


def session_id_from_doc(doc: dict) -> str:
    #extract session id string 
    return str(doc["_id"])
