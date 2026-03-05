"""
Mentees API:
  POST /api/mentees?token={mentee_token} — Submit mentee form (public link).
  GET  /api/mentees?token={admin_token}  — List all mentees for the session (admin only).
"""
from datetime import datetime
from bson import ObjectId

from fastapi import APIRouter, HTTPException, Query, status

from app.database import get_mentees_collection
from app.models.mentee import MenteeCreate, MenteeResponse
from app.services.tokens import find_session_by_token, get_token_role, TokenRole

router = APIRouter(prefix="/api/mentees", tags=["mentees"])


def _mentee_doc_to_response(doc: dict) -> MenteeResponse:
    """Convert a MongoDB document to MenteeResponse (id and session_id as strings)."""
    return MenteeResponse(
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


@router.post("", response_model=MenteeResponse)
def submit_mentee(body: MenteeCreate, token: str = Query(..., description="Mentee form token")):
    
  #Submit a mentee form.
    
    session = find_session_by_token(token)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid or expired form link.")
    role = get_token_role(session, token)
    if role != TokenRole.MENTEE:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="This link is for the mentee form. Use the correct form link.",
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
    coll = get_mentees_collection()
    result = coll.insert_one(doc)
    doc["_id"] = result.inserted_id

    from app.services.mistral_client import get_embedding_for_profile
    embedding = get_embedding_for_profile(doc)
    if embedding is not None:
        coll.update_one({"_id": doc["_id"]}, {"$set": {"embedding": embedding}})
        doc["embedding"] = embedding

    return _mentee_doc_to_response(doc)


@router.get("", response_model=list[MenteeResponse])
def list_mentees(token: str = Query(..., description="Admin token")):
    """List all mentees for the session. Only the admin token is allowed."""
    session = find_session_by_token(token)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid or expired session link.")
    role = get_token_role(session, token)
    if role != TokenRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only the admin dashboard can list mentees.",
        )

    session_id = session["_id"]
    coll = get_mentees_collection()
    cursor = coll.find({"session_id": session_id}).sort("created_at", -1)
    return [_mentee_doc_to_response(doc) for doc in cursor]
