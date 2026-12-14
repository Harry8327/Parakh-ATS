import logging
import json
import httpx
from datetime import datetime, timezone
from typing import List, Optional, Dict

from backend.core.config import SUPABASE_URL, SUPABASE_KEY

logger = logging.getLogger('ats_resume_scorer')


def _get_headers() -> Optional[Dict[str, str]]:
    if not SUPABASE_URL or not SUPABASE_KEY:
        logger.error('SUPABASE_URL or SUPABASE_KEY is empty - history is disabled')
        return None
    headers = {
        "apikey": SUPABASE_KEY,
        "Content-Type": "application/json",
        "Prefer": "return=representation",
    }
    # Legacy service_role keys are JWTs and go in Authorization too.
    # New-style sb_secret_ keys are not JWTs, so as far as I know they go in apikey only.
    if not SUPABASE_KEY.startswith('sb_'):
        headers["Authorization"] = f"Bearer {SUPABASE_KEY}"
    return headers


def _table_url() -> str:
    return f"{SUPABASE_URL.rstrip('/')}/rest/v1/analyses"


async def save_analysis(user_id: str, filename: str, analysis_result: Dict) -> Optional[str]:
    headers = _get_headers()
    if not headers:
        return None

    def _json_default(o):
        if hasattr(o, 'model_dump'):
            return o.model_dump()
        return str(o)

    serializable = json.loads(json.dumps(analysis_result, default=_json_default))

    doc = {
        "user_id": user_id,
        "filename": filename,
        "ats_score": serializable.get("ats_score", 0),
        "keyword_match": serializable.get("keyword_match", 0),
        "missing_keywords": serializable.get("missing_keywords", []),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "analysis_result": serializable,
    }

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.post(_table_url(), headers=headers, json=doc)
        if response.status_code >= 400:
            logger.error(f"Supabase insert failed {response.status_code}: {response.text}")
            return None
        data = response.json()
        if data:
            inserted_id = str(data[0].get("id"))
            logger.info(f"Saved analysis for user {user_id}: {inserted_id}")
            return inserted_id
        return None
    except Exception as exc:
        logger.error(f"Failed to save analysis to Supabase: {exc}")
        return None


async def get_user_history(user_id: str) -> List[Dict]:
    headers = _get_headers()
    if not headers:
        return []

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(
                _table_url(),
                headers=headers,
                params={"user_id": f"eq.{user_id}", "order": "created_at.desc"},
            )
        if response.status_code >= 400:
            logger.error(f"Supabase fetch failed {response.status_code}: {response.text}")
            return []

        results = []
        for doc in response.json():
            results.append({
                "id": str(doc.get("id")),
                "filename": doc.get("filename", "resume"),
                "resume_name": doc.get("filename", "resume"),
                "job_title": "Software Engineer",
                "ats_score": doc.get("ats_score", 0),
                "keyword_match": doc.get("keyword_match", 0),
                "missing_keywords": doc.get("missing_keywords", []),
                "date": doc.get("created_at", ""),
                "created_at": doc.get("created_at", ""),
                "analysis_result": doc.get("analysis_result", {}),
            })
        return results
    except Exception as exc:
        logger.error(f"Failed to fetch history from Supabase: {exc}")
        return []


async def delete_analysis(analysis_id: str, user_id: str) -> bool:
    headers = _get_headers()
    if not headers:
        return False

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.delete(
                _table_url(),
                headers=headers,
                params={"id": f"eq.{analysis_id}", "user_id": f"eq.{user_id}"},
            )
        if response.status_code >= 400:
            logger.error(f"Supabase delete failed {response.status_code}: {response.text}")
            return False
        return True
    except Exception as exc:
        logger.error(f"Failed to delete analysis {analysis_id}: {exc}")
        return False