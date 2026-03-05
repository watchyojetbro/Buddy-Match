"""
Sessions API:
  POST /api/sessions     — Create a new matching session (returns 3 tokens).
  GET  /api/sessions/{token} — Get session info by any token (admin/mentee/buddy); returns counts.
"""
from datetime import datetime
from bson import ObjectId

from fastapi import APIRouter, HTTPException, status

from app.database import get_sessions_collection, get_mentees_collection, get_buddies_collection
from app.models.session import SessionCreate, SessionResponse
from app.services.tokens import generate_token

router = APIRouter(prefix="/api/sessions", tags=["sessions"])


@router.post("", response_model=SessionResponse)
def create_session(body: SessionCreate | None = None):
    """
    Create a new matching session. Generates three unique tokens:
    - admin_token: for the dashboard (keep private)
    - mentee_token: share with new students for the mentee form
    - buddy_token: share with buddies for the buddy form
    """
    name = (body and body.name) or None
    admin_token = generate_token()
    mentee_token = generate_token()
    buddy_token = generate_token()

    doc = {
        "admin_token": admin_token,
        "mentee_token": mentee_token,
        "buddy_token": buddy_token,
        "name": name,
        "created_at": datetime.utcnow(),
    }
    try:
        coll = get_sessions_collection()
        result = coll.insert_one(doc)
    except Exception as e:
        msg = str(e)
        if "DNS query name does not exist" in msg or "nodename nor servname provided" in msg:
            msg = (
                "That hostname’s DNS record doesn’t exist. Use the connection string for your "
                "current cluster in backend/.env (MONGO_URI). Old or deleted clusters show this error. "
                "In Atlas: Connect → Drivers → copy the SRV string for this cluster. Then restart the backend."
            )
        else:
            msg = f"Database error: {msg}"
        raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=msg)
    session_id = str(result.inserted_id)

    return SessionResponse(
        id=session_id,
        admin_token=admin_token,
        mentee_token=mentee_token,
        buddy_token=buddy_token,
        name=name,
        created_at=doc["created_at"],
        mentee_count=0,
        buddy_count=0,
    )


@router.get("/{token}", response_model=SessionResponse)
def get_session(token: str):
    """
    Get session by any of the three tokens. Used by:
    - Admin dashboard (admin token) to show session + counts
    - Mentee/buddy form pages to validate the link
    """
    from app.services.tokens import find_session_by_token

    session = find_session_by_token(token)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid or expired session link.")

    session_id = str(session["_id"])
    mentees = get_mentees_collection()
    buddies = get_buddies_collection()
    mentee_count = mentees.count_documents({"session_id": ObjectId(session_id)})
    buddy_count = buddies.count_documents({"session_id": ObjectId(session_id)})

    return SessionResponse(
        id=session_id,
        admin_token=session["admin_token"],
        mentee_token=session["mentee_token"],
        buddy_token=session["buddy_token"],
        name=session.get("name"),
        created_at=session["created_at"],
        mentee_count=mentee_count,
        buddy_count=buddy_count,
    )
