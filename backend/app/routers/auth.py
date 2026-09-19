import secrets
from fastapi import APIRouter, Depends, Response, Request, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from ..database import get_db
from ..models.user import User, Session
from ..schemas.auth import SignupRequest, LoginRequest, AuthResponse, UserResponse
from ..services.auth import hash_password, now
from ..config import get_settings

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/signup", response_model=AuthResponse)
async def signup(body: SignupRequest, response: Response, db: AsyncSession = Depends(get_db)):
    settings = get_settings()
    if len(body.password) < 8:
        raise HTTPException(status_code=400, detail="password must be at least 8 characters")

    existing = await db.execute(select(User).where(User.email == body.email.lower()))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="email already registered")

    user = User(email=body.email.lower(), password_hash=hash_password(body.password), created_at=now(), updated_at=now())
    db.add(user)
    await db.commit()
    await db.refresh(user)

    token = secrets.token_urlsafe(28)
    db.add(Session(token=token, user_id=user.id, created_at=now()))
    await db.commit()

    secure = "; Secure" if settings.cookie_secure else ""
    response.headers["Set-Cookie"] = f"{settings.cookie_name}={token}; HttpOnly; Path=/; SameSite=Lax; Max-Age={settings.session_max_age}{secure}"
    return AuthResponse(user=UserResponse(id=user.id, email=user.email))


@router.post("/login", response_model=AuthResponse)
async def login(body: LoginRequest, response: Response, db: AsyncSession = Depends(get_db)):
    settings = get_settings()
    result = await db.execute(
        select(User).where(User.email == body.email.lower(), User.password_hash == hash_password(body.password))
    )
    user = result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=401, detail="invalid credentials")

    token = secrets.token_urlsafe(28)
    db.add(Session(token=token, user_id=user.id, created_at=now()))
    await db.commit()

    secure = "; Secure" if settings.cookie_secure else ""
    response.headers["Set-Cookie"] = f"{settings.cookie_name}={token}; HttpOnly; Path=/; SameSite=Lax; Max-Age={settings.session_max_age}{secure}"
    return AuthResponse(user=UserResponse(id=user.id, email=user.email))


@router.post("/logout")
async def logout(request: Request, response: Response, db: AsyncSession = Depends(get_db)):
    settings = get_settings()
    token = request.cookies.get(settings.cookie_name, "")
    if token:
        await db.execute(Session.__table__.delete().where(Session.token == token))
        await db.commit()
    secure = "; Secure" if settings.cookie_secure else ""
    response.headers["Set-Cookie"] = f"{settings.cookie_name}=; HttpOnly; Path=/; SameSite=Lax; Max-Age=0{secure}"
    return {"signed_out": True}


@router.get("/me")
async def me(request: Request, db: AsyncSession = Depends(get_db)):
    settings = get_settings()
    token = request.cookies.get(settings.cookie_name, "")
    if not token:
        return {"user": None}
    result = await db.execute(
        select(User).join(Session, Session.user_id == User.id).where(Session.token == token)
    )
    user = result.scalar_one_or_none()
    if not user:
        return {"user": None}
    return {"user": {"id": user.id, "email": user.email}}
