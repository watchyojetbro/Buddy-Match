"""
Buddies API:
  POST /api/buddies?token={buddy_token} — Submit buddy form.
  GET  /api/buddies?token={admin_token} — List all buddies for the session (admin only).
"""
from datetime import datetime
from bson import ObjectId

from fastapi import APIRouter, HTTPException, Query, status

from app.database import get_buddies_collection
from app.models.buddy import BuddyCreate, BuddyResponse
from app.services.tokens import find_session_by_token, get_token_role, TokenRole

router = APIRouter(prefix="/api/buddies", tags=["buddies"])


def _buddy_doc_to_response(doc: dict) -> BuddyResponse:
    """Convert a MongoDB document to BuddyResponse."""
    return BuddyResponse(
        id=str(doc["_id"]),
        session_id=str(doc["session_id"]),
        name=doc["name"],
        email=doc.get("email"),
        languages=doc.get("languages") or [],
        country=doc.get("country") or "",
        interests=doc.get("interests") or [],
        hobbies=doc.get("hobbies") or [],
        needs=doc.get("needs") or [],
        bio=doc.get("bio") or "",
        created_at=doc["created_at"],
    )


@router.post("", response_model=BuddyResponse)
def submit_buddy(body: BuddyCreate, token: str = Query(..., description="Buddy form token")):
    """Submit a buddy form. Token must be the session's buddy_token."""
    session = find_session_by_token(token)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid or expired form link.")
    role = get_token_role(session, token)
    if role != TokenRole.BUDDY:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This link is for the buddy form. Use the correct form link.",
        )

    session_id = session["_id"]
    doc = {
        "session_id": session_id,
        "name": body.name,
        "email": body.email,
        "languages": body.languages,
        "country": body.country,
        "interests": body.interests,
        "hobbies": body.hobbies,
        "needs": body.needs,
        "bio": body.bio,
        "created_at": datetime.utcnow(),
    }
    coll = get_buddies_collection()
    result = coll.insert_one(doc)
    doc["_id"] = result.inserted_id

    from app.services.mistral_client import get_embedding_for_profile
    embedding = get_embedding_for_profile(doc)
    if embedding is not None:
        coll.update_one({"_id": doc["_id"]}, {"$set": {"embedding": embedding}})
        doc["embedding"] = embedding

    return _buddy_doc_to_response(doc)


@router.get("", response_model=list[BuddyResponse])
def list_buddies(token: str = Query(..., description="Admin token")):
    """List all buddies for the session. Admin token only."""
    session = find_session_by_token(token)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid or expired session link.")
    role = get_token_role(session, token)
    if role != TokenRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only the admin dashboard can list buddies.",
        )

    session_id = session["_id"]
    coll = get_buddies_collection()
    cursor = coll.find({"session_id": session_id}).sort("created_at", -1)
    return [_buddy_doc_to_response(doc) for doc in cursor]
