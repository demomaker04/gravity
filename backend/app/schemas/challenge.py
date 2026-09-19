from pydantic import BaseModel
from typing import Any


class ChallengeResponse(BaseModel):
    id: int
    slug: str
    title: str
    description: str
    category: str
    difficulty: str
    estimated_time: int
    skills: list[str]
    challenge_type: str
    starter_code: str
    language: str
    visible_tests: list[Any]
    allowed_tools: list[str]
    allowed_datasets: list[str]
    llm_config: dict
    evaluation_config: dict
    constraints: list[str]
    hints: list[str]
    executable: bool
    entry_point: str
    entry_signature: str

    class Config:
        from_attributes = True


class ChallengeListResponse(BaseModel):
    challenges: list[ChallengeResponse]
