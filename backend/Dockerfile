FROM python:3.12-slim AS base
WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir --upgrade pip setuptools wheel \
    && pip install --no-cache-dir \
        fastapi==0.115.0 \
        "uvicorn[standard]==0.30.6" \
        "sqlalchemy[asyncio]==2.0.36" \
        asyncpg==0.30.0 \
        alembic==1.13.3 \
        "pydantic-settings==2.5.2" \
        "pydantic[email]==2.9.2" \
        python-multipart==0.0.12

FROM base AS dev
RUN pip install --no-cache-dir watchfiles==0.24.0
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

FROM base AS prod
COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
