from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..database import get_db
from ..models.submission import Submission
from ..models.execution import Execution, Progress
from ..models.challenge import Challenge
from ..schemas.submission import SubmissionRequest, SubmissionResponse
from ..services.auth import get_current_user, now

router = APIRouter(prefix="/api/submissions", tags=["submissions"])


@router.get("")
async def list_submissions(request: Request, db: AsyncSession = Depends(get_db)):
    user = await get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="authentication required")
    result = await db.execute(
        select(Submission, Challenge.slug, Challenge.title, Execution.status, Execution.duration_ms)
        .join(Challenge, Challenge.id == Submission.challenge_id)
        .join(Execution, Execution.id == Submission.execution_id)
        .where(Submission.user_id == user.id)
        .order_by(Submission.id.desc())
    )
    rows = result.all()
    return {
        "submissions": [
            {
                "id": s.id,
                "challenge_id": s.challenge_id,
                "slug": slug,
                "title": title,
                "score": s.score,
                "created_at": s.created_at,
                "status": status,
                "duration_ms": duration_ms,
            }
            for s, slug, title, status, duration_ms in rows
        ]
    }


@router.get("/{submission_id}")
async def get_submission(submission_id: int, request: Request, db: AsyncSession = Depends(get_db)):
    user = await get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="authentication required")
    result = await db.execute(
        select(Submission, Challenge.slug, Challenge.title, Execution.status, Execution.duration_ms)
        .join(Challenge, Challenge.id == Submission.challenge_id)
        .join(Execution, Execution.id == Submission.execution_id)
        .where(Submission.id == submission_id, Submission.user_id == user.id)
    )
    row = result.one_or_none()
    if not row:
        raise HTTPException(status_code=404, detail="not found")
    s, slug, title, status, duration_ms = row
    return {"id": s.id, "slug": slug, "title": title, "score": s.score, "created_at": s.created_at, "status": status, "duration_ms": duration_ms}


@router.post("", status_code=201, response_model=SubmissionResponse)
async def create_submission(body: SubmissionRequest, request: Request, db: AsyncSession = Depends(get_db)):
    user = await get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="authentication required")

    exec_result = await db.execute(
        select(Execution).where(Execution.id == body.execution_id, Execution.user_id == user.id)
    )
    execution = exec_result.scalar_one_or_none()
    if not execution:
        raise HTTPException(status_code=404, detail="execution not found")

    db.add(Submission(user_id=user.id, challenge_id=execution.challenge_id, code=body.code, created_at=now(), score=execution.score, execution_id=execution.id))

    existing = await db.execute(select(Progress).where(Progress.user_id == user.id, Progress.challenge_id == execution.challenge_id))
    progress = existing.scalar_one_or_none()
    if progress:
        progress.best_score = max(progress.best_score, execution.score)
        progress.attempts += 1
    else:
        db.add(Progress(user_id=user.id, challenge_id=execution.challenge_id, best_score=execution.score, attempts=1))

    await db.commit()
    return {"saved": True, "score": execution.score, "execution_id": execution.id}
