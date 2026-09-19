from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..database import get_db
from ..models.execution import Execution
from ..schemas.execution import ExecutionRequest
from ..services.execution import ExecutionService
from ..services.auth import get_current_user

router = APIRouter(prefix="/api", tags=["executions"])


@router.post("/executions")
async def create_execution(body: ExecutionRequest, request: Request, db: AsyncSession = Depends(get_db)):
    user = await get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="authentication required")
    service = ExecutionService(db)
    try:
        result = await service.execute(user.id, body.slug, body.code, body.mode)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    return result


@router.get("/executions/{execution_id}")
async def get_execution(execution_id: str, request: Request, db: AsyncSession = Depends(get_db)):
    user = await get_current_user(request, db)
    if not user:
        raise HTTPException(status_code=401, detail="authentication required")
    result = await db.execute(
        select(Execution).where(Execution.id == execution_id, Execution.user_id == user.id)
    )
    row = result.scalar_one_or_none()
    if not row:
        raise HTTPException(status_code=404, detail="not found")
    # Return full result JSON so client can display breakdown, test results, feedback
    try:
        import json
        return json.loads(row.result_json)
    except Exception:
        return {"id": row.id, "status": row.status, "score": row.score, "duration_ms": row.duration_ms}
