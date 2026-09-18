"""Application-level coordination for challenge executions.

The runner remains responsible for executing candidate code, selecting cases,
invoking the evaluator, and formatting execution results. This module only
coordinates the request, runner, and execution persistence workflow.
"""

import json


class ExecutionValidationError(Exception):
    """A client supplied an invalid execution request."""


class ExecutionOrchestrator:
    def __init__(self, runner=None, db_factory=None, clock=None):
        self.runner = runner
        self.db_factory = db_factory
        self.clock = clock

    def execute(self, user_id, slug, code, mode="run"):
        if mode not in {"run", "submit"}:
            raise ExecutionValidationError("invalid execution mode")

        runner = self.runner
        db_factory = self.db_factory
        clock = self.clock
        if runner is None or db_factory is None or clock is None:
            # Resolve server-owned defaults lazily to avoid a module import
            # cycle while keeping the orchestrator easy to unit test.
            from server import Runner, db, now

            runner = runner or Runner()
            db_factory = db_factory or db
            clock = clock or now

        con = db_factory()
        try:
            challenge = con.execute(
                "SELECT * FROM challenges WHERE slug=?", (slug,)
            ).fetchone()
        finally:
            con.close()

        if not challenge or not challenge["executable"]:
            raise ExecutionValidationError("challenge is not executable yet")

        result = runner.execute(code, challenge, user_id, mode)
        self._persist_execution(
            db_factory=db_factory,
            clock=clock,
            user_id=user_id,
            challenge=challenge,
            result=result,
        )
        return result

    @staticmethod
    def _persist_execution(db_factory, clock, user_id, challenge, result):
        con = db_factory()
        try:
            started = clock()
            con.execute(
                "INSERT INTO executions VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    result["execution_id"],
                    user_id,
                    challenge["id"],
                    started,
                    clock(),
                    result["status"],
                    result["duration_ms"],
                    result["llm_calls"],
                    result["tool_calls"],
                    result["token_usage"],
                    result["tests_passed"],
                    result["tests_total"],
                    result["score"],
                    json.dumps(result),
                ),
            )
            con.commit()
        finally:
            con.close()
