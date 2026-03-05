from typing import Any

from app.config import get_settings


def _profile_to_text(profile: dict[str, Any], prefix: str = "") -> str:
    parts = [
        prefix,
        profile.get("name") or "",
        profile.get("bio") or "",
        "Languages: " + ", ".join(profile.get("languages") or []),
        "Country: " + (profile.get("country") or ""),
        "Interests: " + ", ".join(profile.get("interests") or []),
        "Hobbies: " + ", ".join(profile.get("hobbies") or []),
        "Needs: " + ", ".join(profile.get("needs") or []),
    ]
    return " ".join(p for p in parts if p).strip() or "No info"


def get_embedding_for_profile(profile: dict[str, Any]) -> list[float] | None:
    text = _profile_to_text(profile)
    return get_embedding(text)


def get_embedding(text: str) -> list[float] | None:
    api_key = (get_settings().MISTRAL_API_KEY or "").strip()
    if not api_key:
        return None
    try:
        from mistralai import Mistral
        client = Mistral(api_key=api_key)
        response = client.embeddings.create(
            model="mistral-embed",
            inputs=text[:8000],
        )
        if response.data and len(response.data) > 0:
            return response.data[0].embedding
        return None
    except Exception:
        return None


def get_match_explanation(mentee: dict[str, Any], buddy: dict[str, Any]) -> str:
    api_key = (get_settings().MISTRAL_API_KEY or "").strip()
    fallback = "Explanation unavailable. Set MISTRAL_API_KEY in backend/.env with a key from console.mistral.ai"
    if not api_key:
        return fallback
    mentee_text = _profile_to_text(mentee, "Mentee: ")
    buddy_text = _profile_to_text(buddy, "Buddy: ")
    try:
        from mistralai import Mistral
        client = Mistral(api_key=api_key)
        response = client.chat.complete(
            model="mistral-small-latest",
            messages=[
                {
                    "role": "user",
                    "content": (
                        "In 1-2 short sentences, explain why this mentee and buddy are a good match. "
                        "Mention specific overlaps (e.g. language, interests). Be concise.\n\n"
                        f"Mentee: {mentee_text}\n\nBuddy: {buddy_text}"
                    ),
                },
            ],
            max_tokens=150,
        )
        if response.choices and len(response.choices) > 0:
            msg = response.choices[0].message
            content = msg.content
            if isinstance(content, str):
                return content.strip() or fallback
            return fallback
        return fallback
    except Exception as e:
        import logging
        logging.getLogger(__name__).warning("Mistral explanation failed: %s", e)
        return fallback + " (API error: check key and quota)"
