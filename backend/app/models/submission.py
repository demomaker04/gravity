from sqlalchemy import Column, Integer, String, Text, Float
from ..database import Base


class Submission(Base):
    __tablename__ = "submissions"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, nullable=False)
    challenge_id = Column(Integer, nullable=False)
    code = Column(Text, nullable=False)
    created_at = Column(String(32), nullable=False)
    score = Column(Float, nullable=False)
    execution_id = Column(String(64), nullable=False)
