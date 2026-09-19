"""Trusted capability policy for one challenge execution."""

from dataclasses import dataclass
import json


@dataclass(frozen=True)
class ChallengePolicy:
    llm_enabled: bool
    allowed_tools: frozenset[str]

    @classmethod
    def from_challenge(cls, challenge):
        """Build policy from a trusted challenge database row."""
        try:
            config = json.loads(challenge["llm_config"])
        except (KeyError, TypeError, json.JSONDecodeError):
            config = {}

        llm_enabled = config.get("enabled") is True if isinstance(config, dict) else False

        try:
            configured_tools = json.loads(challenge["allowed_tools"])
        except (KeyError, TypeError, json.JSONDecodeError):
            configured_tools = []
        if not isinstance(configured_tools, (list, tuple, set, frozenset)):
            configured_tools = []
        allowed_tools = frozenset(
            tool for tool in configured_tools if isinstance(tool, str)
        )
        return cls(llm_enabled=llm_enabled, allowed_tools=allowed_tools)
