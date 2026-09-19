from sqlalchemy import Column, Integer, String, Text, Boolean
from ..database import Base


class Challenge(Base):
    __tablename__ = "challenges"

    id = Column(Integer, primary_key=True)
    slug = Column(String(128), unique=True, nullable=False)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=False)
    category = Column(String(128), nullable=False)
    difficulty = Column(String(32), nullable=False)
    estimated_time = Column(Integer, nullable=False)
    skills = Column(Text, nullable=False)
    challenge_type = Column(String(32), nullable=False)
    starter_code = Column(Text, nullable=False)
    language = Column(String(32), nullable=False)
    visible_tests = Column(Text, nullable=False)
    hidden_tests = Column(Text, nullable=False)
    allowed_tools = Column(Text, nullable=False)
    allowed_datasets = Column(Text, nullable=False)
    llm_config = Column(Text, nullable=False)
    evaluation_config = Column(Text, nullable=False)
    constraints = Column(Text, nullable=False)
    hints = Column(Text, nullable=False)
    solution_explanation = Column(Text, nullable=False)
    executable = Column(Boolean, nullable=False, default=False)
    entry_point = Column(String(64), nullable=False, default="agent")
    entry_signature = Column(String(128), nullable=False, default="agent(user_request: str) -> dict")
