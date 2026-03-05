"""
Matching: weighted scoring (Phase 1) and vector similarity (Phase 2).

Phase 1: language, interests, hobbies, needs overlap + same-country bonus.
Phase 2: if mentee and buddies have "embedding" (list of floats), we rank by
cosine similarity first, then optionally blend with weighted score.
"""

from typing import Any


def _cosine_similarity(a: list[float], b: list[float]) -> float:
    """Cosine similarity between two vectors. Returns value in [-1, 1] (or 0 if invalid)."""
    if not a or not b or len(a) != len(b):
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(y * y for y in b) ** 0.5
    if norm_a <= 0 or norm_b <= 0:
        return 0.0
    return dot / (norm_a * norm_b)


def _normalize_list(items: list[str]) -> set[str]:
    """Lowercase and strip for case-insensitive comparison."""
    return {s.strip().lower() for s in items if s and isinstance(s, str)}


def _normalize_string(s: str) -> str:
    return (s or "").strip().lower()


def score_mentee_buddy(mentee: dict[str, Any], buddy: dict[str, Any]) -> int:
    """
    Compute a single match score between one mentee and one buddy.
    Higher score = better match. Returns 0 or positive integer.
    """
    total = 0

    mentee_langs = _normalize_list(mentee.get("languages") or [])
    buddy_langs = _normalize_list(buddy.get("languages") or [])
    total += 20 * len(mentee_langs & buddy_langs)

    mentee_int = _normalize_list(mentee.get("interests") or [])
    buddy_int = _normalize_list(buddy.get("interests") or [])
    total += 15 * len(mentee_int & buddy_int)

    mentee_hob = _normalize_list(mentee.get("hobbies") or [])
    buddy_hob = _normalize_list(buddy.get("hobbies") or [])
    total += 10 * len(mentee_hob & buddy_hob)

    mentee_needs = _normalize_list(mentee.get("needs") or [])
    buddy_needs = _normalize_list(buddy.get("needs") or [])
    total += 25 * len(mentee_needs & buddy_needs)

    if _normalize_string(mentee.get("country") or "") and _normalize_string(buddy.get("country") or ""):
        if _normalize_string(mentee["country"]) == _normalize_string(buddy["country"]):
            total += 5

    return total


def get_top_matches(mentee: dict[str, Any], buddies: list[dict[str, Any]], top_n: int = 5) -> list[dict[str, Any]]:
    """
    Score one mentee against all buddies and return the top N, sorted by score descending.
    Each returned item is the buddy document with an extra "match_score" field.
    """
    scored = []
    for buddy in buddies:
        s = score_mentee_buddy(mentee, buddy)
        buddy_with_score = {**buddy, "match_score": s}
        scored.append(buddy_with_score)
    scored.sort(key=lambda x: x["match_score"], reverse=True)
    return scored[:top_n]


def get_top_matches_vector(
    mentee: dict[str, Any],
    buddies: list[dict[str, Any]],
    top_n: int = 5,
) -> list[dict[str, Any]]:
    """
    Phase 2: rank buddies by cosine similarity of embeddings.
    Each buddy must have an "embedding" field (list of floats). Mentee must have one too.
    Returns list of buddies with "match_score" set to similarity in [0, 1] (we use (1+cos)/2 so it's 0-1).
    """
    mentee_emb = mentee.get("embedding")
    if not mentee_emb or not isinstance(mentee_emb, list):
        return []

    scored = []
    for buddy in buddies:
        buddy_emb = buddy.get("embedding")
        if not buddy_emb or not isinstance(buddy_emb, list):
            continue
        cos = _cosine_similarity(mentee_emb, buddy_emb)
        normalized = (cos + 1) / 2.0
        scored.append({**buddy, "match_score": round(normalized, 4)})
    scored.sort(key=lambda x: x["match_score"], reverse=True)
    return scored[:top_n]


def get_top_matches_hybrid(
    mentee: dict[str, Any],
    buddies: list[dict[str, Any]],
    top_n: int = 5,
    use_vector_first: bool = True,
) -> list[dict[str, Any]]:
    """
    Use vector similarity if both mentee and buddies have embeddings; otherwise fall back to weighted scoring.
    When use_vector_first is True, we prefer vector ranking when available.
    """
    vector_matches = get_top_matches_vector(mentee, buddies, top_n=top_n)
    if use_vector_first and vector_matches:
        return vector_matches
    return get_top_matches(mentee, buddies, top_n=top_n)
