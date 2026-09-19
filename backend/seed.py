"""Challenge seeding — run directly or called from app lifespan."""
import asyncio
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))


async def main():
    from app.database import get_engine, get_session_factory, Base
    from app.models import *  # noqa
    from app.seed import seed_challenges

    engine = get_engine()
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    factory = get_session_factory(engine)
    async with factory() as session:
        await seed_challenges(session)
    await engine.dispose()
    print("Seeding complete.")


if __name__ == "__main__":
    asyncio.run(main())
