"""Trusted identity for one top-level candidate execution."""

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ExecutionIdentity:
    execution_id: str
    user_id: int
    challenge_id: int
    challenge_slug: str
    mode: str
    issued_at: float
    expires_at: float
