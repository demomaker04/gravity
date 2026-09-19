import hashlib
import time
from fastapi import Request
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..models.user import User, Session
from ..config import get_settings


def hash_password(value: str) -> str:
    return hashlib.scrypt(value.encode(), salt=b"codeforge-mvp", n=2**14, r=8, p=1).hex()


def now() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


async def get_current_user(request: Request, db: AsyncSession):
    settings = get_settings()
    token = request.cookies.get(settings.cookie_name, "")
    if not token:
        auth = request.headers.get("Authorization", "")
        token = auth.replace("Bearer ", "").strip()
    if not token:
        return None
    result = await db.execute(
        select(User).join(Session, Session.user_id == User.id).where(Session.token == token)
    )
    return result.scalar_one_or_none()
