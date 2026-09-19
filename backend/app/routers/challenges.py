import json
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..database import get_db
from ..models.challenge import Challenge

router = APIRouter(prefix="/api/challenges", tags=["challenges"])


def public_challenge(row: Challenge) -> dict:
    """Return challenge data safe for the client — hidden_tests are never included."""
    return {
        "id": row.id,
        "slug": row.slug,
        "title": row.title,
        "description": row.description,
        "category": row.category,
        "difficulty": row.difficulty,
        "estimated_time": row.estimated_time,
        "skills": json.loads(row.skills),
        "challenge_type": row.challenge_type,
        "starter_code": row.starter_code,
        "language": row.language,
        "visible_tests": json.loads(row.visible_tests),
        # hidden_tests intentionally omitted
        "allowed_tools": json.loads(row.allowed_tools),
        "allowed_datasets": json.loads(row.allowed_datasets),
        "llm_config": json.loads(row.llm_config),
        "evaluation_config": json.loads(row.evaluation_config),
        "constraints": json.loads(row.constraints),
        "hints": json.loads(row.hints),
        "executable": row.executable,
        "entry_point": row.entry_point,
        "entry_signature": row.entry_signature,
    }


@router.get("")
async def list_challenges(
    category: str = Query(None),
    difficulty: str = Query(None),
    q: str = Query(None),
    db: AsyncSession = Depends(get_db),
):
    stmt = select(Challenge)
    if category:
        stmt = stmt.where(Challenge.category == category)
    if difficulty:
        stmt = stmt.where(Challenge.difficulty == difficulty)
    if q:
        stmt = stmt.where(Challenge.title.ilike(f"%{q}%") | Challenge.description.ilike(f"%{q}%"))
    stmt = stmt.order_by(Challenge.id)
    result = await db.execute(stmt)
    rows = result.scalars().all()
    return {"challenges": [public_challenge(r) for r in rows]}


@router.get("/{slug}")
async def get_challenge(slug: str, db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Challenge).where(Challenge.slug == slug))
    row = result.scalar_one_or_none()
    if not row:
        raise HTTPException(status_code=404, detail="not found")
    return public_challenge(row)
