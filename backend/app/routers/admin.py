"""
Admin API:
  GET /api/admin/mentees/{mentee_id}/matches?token={admin_token} — Top buddy matches for a mentee.
  Uses vector similarity (Phase 2) when embeddings exist, else weighted scoring. Optional NLP explanation.
"""
from bson import ObjectId

from fastapi import APIRouter, HTTPException, Query, status

from app.database import get_mentees_collection, get_buddies_collection
from app.services.tokens import find_session_by_token, get_token_role, TokenRole
from app.services.matching import get_top_matches_hybrid
from app.services.mistral_client import get_match_explanation

router = APIRouter(prefix="/api/admin", tags=["admin"])


def _serialize_buddy_with_score(doc: dict, explanation: str | None = None) -> dict:
    """Return buddy fields plus match_score (and optional match_explanation) for API response."""
    out = {
        "id": str(doc["_id"]),
        "session_id": str(doc["session_id"]),
        "name": doc["name"],
        "email": doc.get("email"),
        "languages": doc.get("languages") or [],
        "country": doc.get("country") or "",
        "interests": doc.get("interests") or [],
        "hobbies": doc.get("hobbies") or [],
        "needs": doc.get("needs") or [],
        "bio": doc.get("bio") or "",
        "created_at": doc["created_at"],
        "match_score": doc["match_score"],
    }
    if explanation is not None:
        out["match_explanation"] = explanation
    return out


@router.get("/mentees/{mentee_id}/matches")
def get_mentee_matches(
    mentee_id: str,
    token: str = Query(..., description="Admin token"),
    top_n: int = Query(5, ge=1, le=20, description="Number of top matches to return"),
    include_explanation: bool = Query(False, description="If true, call Mistral for a short NLP explanation per match (Phase 2)"),
):
    """
    Get the top suggested buddy matches for a given mentee.
    When embeddings exist (Mistral configured), uses vector similarity; otherwise weighted scoring.
    If include_explanation=true and MISTRAL_API_KEY is set, each match includes a short "why" explanation.
    """
    session = find_session_by_token(token)
    if not session:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Invalid or expired session link.")
    if get_token_role(session, token) != TokenRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Admin token required.")

    session_id = session["_id"]
    mentees = get_mentees_collection()
    buddies_coll = get_buddies_collection()

    try:
        mentee_oid = ObjectId(mentee_id)
    except Exception:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid mentee id.")

    mentee_doc = mentees.find_one({"_id": mentee_oid, "session_id": session_id})
    if not mentee_doc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Mentee not found in this session.")

    buddies_list = list(buddies_coll.find({"session_id": session_id}))
    top = get_top_matches_hybrid(mentee_doc, buddies_list, top_n=top_n, use_vector_first=True)

    matches_payload = []
    for b in top:
        explanation = None
        if include_explanation:
            explanation = get_match_explanation(mentee_doc, b)
        matches_payload.append(_serialize_buddy_with_score(b, explanation))

    return {"mentee_id": mentee_id, "matches": matches_payload}
