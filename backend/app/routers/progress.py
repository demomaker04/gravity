from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, case

from ..database import get_db
from ..models.submission import Submission
from ..models.execution import Execution, Progress
from ..models.challenge import Challenge
from ..services.auth import get_current_user

router = APIRouter(prefix="/api/progress", tags=["progress"])

CATEGORIES = [
    "LLM Fundamentals", "Tool Calling", "RAG", "Agent Architecture",
    "Multi-Agent Systems", "Agent Evaluation", "Production Agent Engineering", "AI Security"
]


@router.get("")
async def get_progress(request: Request, db: AsyncSession = Depends(get_db)):
    user = await get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="authentication required")

    stats_result = await db.execute(
        select(
            func.count(Progress.challenge_id).label("attempted"),
            func.coalesce(
                func.sum(case((Progress.best_score >= 80, 1), else_=0)), 0
            ).label("completed"),
            func.coalesce(func.round(func.avg(Progress.best_score)), 0).label("average"),
            func.coalesce(func.max(Progress.best_score), 0).label("best"),
        ).where(Progress.user_id == user.id)
    )
    stats = stats_result.one()

    skills = []
    for category in CATEGORIES:
        total = (await db.execute(select(func.count()).select_from(Challenge).where(Challenge.category == category))).scalar() or 0
        done = (await db.execute(
            select(func.count()).select_from(Progress)
            .join(Challenge, Challenge.id == Progress.challenge_id)
            .where(Progress.user_id == user.id, Challenge.category == category, Progress.best_score >= 80)
        )).scalar() or 0
        skills.append({"name": category, "completed": done, "total": total, "percent": round(done / total * 100) if total else 0})

    recent_result = await db.execute(
        select(Challenge.title, Challenge.slug, Submission.score, Submission.created_at, Execution.duration_ms, Execution.status)
        .join(Challenge, Challenge.id == Submission.challenge_id)
        .join(Execution, Execution.id == Submission.execution_id)
        .where(Submission.user_id == user.id)
        .order_by(Submission.id.desc())
        .limit(8)
    )
    recent = recent_result.all()

    return {
        "attempted": stats.attempted or 0,
        "completed": int(stats.completed or 0),
        "average": int(stats.average or 0),
        "best": stats.best or 0,
        "streak": 0,
        "skills": skills,
        "recent": [{"title": r.title, "slug": r.slug, "score": r.score, "created_at": r.created_at, "duration_ms": r.duration_ms, "status": r.status} for r in recent],
    }
