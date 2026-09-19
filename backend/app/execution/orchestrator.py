"""Application-level coordination for challenge executions."""

import json
import secrets
import time

from .identity import ExecutionIdentity


class ExecutionValidationError(Exception):
    """A client supplied an invalid execution request."""


class ExecutionOrchestrator:
    def __init__(self, runner=None, db_factory=None, clock=None, identity_clock=None, execution_lifetime=None):
        self.runner = runner
        self.db_factory = db_factory
        self.clock = clock
        self.identity_clock = identity_clock
        self.execution_lifetime = execution_lifetime
