from pydantic import BaseModel


class SubmissionRequest(BaseModel):
    execution_id: str
    code: str


class SubmissionResponse(BaseModel):
    saved: bool
    score: float
