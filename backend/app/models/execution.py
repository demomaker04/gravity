from sqlalchemy import Column, Integer, String, Text, Float
from ..database import Base


class Execution(Base):
    __tablename__ = "executions"

    id = Column(String(64), primary_key=True)
    user_id = Column(Integer, nullable=False)
    challenge_id = Column(Integer, nullable=False)
    started_at = Column(String(32), nullable=False)
    ended_at = Column(String(32))
    status = Column(String(32), nullable=False)
    duration_ms = Column(Integer)
    llm_calls = Column(Integer, default=0)
    tool_calls = Column(Integer, default=0)
    token_usage = Column(Integer, default=0)
    tests_passed = Column(Integer, default=0)
    tests_total = Column(Integer, default=0)
    score = Column(Float, default=0)
    result_json = Column(Text, nullable=False)


class Progress(Base):
    __tablename__ = "progress"

    user_id = Column(Integer, primary_key=True)
    challenge_id = Column(Integer, primary_key=True)
    best_score = Column(Float, nullable=False)
    attempts = Column(Integer, nullable=False)
