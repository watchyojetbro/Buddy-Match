import certifi
from pymongo import MongoClient
from pymongo.database import Database
from pymongo.collection import Collection

from app.config import get_settings

_client: MongoClient | None = None


def get_mongo_client() -> MongoClient:
    if _client is None:
        connect_db()
    return _client


def get_db() -> Database:
    return get_mongo_client()[get_settings().MONGO_DB_NAME]


def get_sessions_collection() -> Collection:
    return get_db().sessions


def get_mentees_collection() -> Collection:
    return get_db().mentees


def get_buddies_collection() -> Collection:
    return get_db().buddies


def connect_db() -> None:
    global _client
    uri = get_settings().MONGO_URI.strip()
    # Use certifi CA bundle so TLS works with Atlas on Windows (avoids TLSV1_ALERT_INTERNAL_ERROR)
    opts = {"serverSelectionTimeoutMS": 10000, "tlsCAFile": certifi.where()}
    _client = MongoClient(uri, **opts)
    _client.admin.command("ping")
    _ensure_indexes()


def _ensure_indexes() -> None:
    db = get_db()
    db.sessions.create_index("admin_token", unique=True)
    db.sessions.create_index("mentee_token", unique=True)
    db.sessions.create_index("buddy_token", unique=True)
    db.mentees.create_index("session_id")
    db.buddies.create_index("session_id")


def close_db() -> None:
    global _client
    if _client is not None:
        _client.close()
        _client = None
