from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    database_url: str = "postgresql+asyncpg://codeforge:devpassword@db:5432/codeforge"
    secret_key: str = "change-me-in-production"
    cookie_secure: bool = False
    cookie_name: str = "cf_session"
    session_max_age: int = 604800
    max_execution_time: int = 30
    max_output_size: int = 12000
    max_llm_calls: int = 10
    max_tool_calls: int = 20
    max_tokens: int = 800
    llm_provider: str = "mock"
    llm_model: str = "mock-agent"
    hf_token: str = ""
    hf_base_url: str = "https://api-inference.huggingface.co"
    sandbox_image: str = "codeforge-sandbox:latest"
    frontend_origin: str = "http://localhost:5173"
    debug: bool = False

    class Config:
        env_file = ".env"


@lru_cache()
def get_settings() -> Settings:
    return Settings()
