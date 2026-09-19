from pydantic import BaseModel
from typing import Any


class ExecutionRequest(BaseModel):
    slug: str
    code: str
    mode: str = "run"
