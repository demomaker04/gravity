from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .database import Base, get_engine, get_session_factory
import app.database as db_module
from .routers import auth, challenges, executions, submissions, progress


@asynccontextmanager
async def lifespan(application: FastAPI):
    settings = get_settings()
    engine = get_engine()
    db_module.engine = engine
    db_module.AsyncSessionLocal = get_session_factory(engine)

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    from .seed import seed_challenges
    async with db_module.AsyncSessionLocal() as session:
        await seed_challenges(session)

    yield
    await engine.dispose()


def create_app() -> FastAPI:
    settings = get_settings()
    application = FastAPI(title="CodeForge API", lifespan=lifespan)

    application.add_middleware(
        CORSMiddleware,
        allow_origins=[settings.frontend_origin],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(auth.router)
    application.include_router(challenges.router)
    application.include_router(executions.router)
    application.include_router(submissions.router)
    application.include_router(progress.router)

    return application


app = create_app()
