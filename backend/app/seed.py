import json
import os
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func

from .models.challenge import Challenge
from .evaluator.cases import (
    VISIBLE_CASES, HIDDEN_CASES,
    STRUCTURED_VISIBLE_CASES, STRUCTURED_HIDDEN_CASES,
    FIRST_LLM_VISIBLE_CASES, FIRST_LLM_HIDDEN_CASES,
)

CATEGORIES_TOOLS = ["Tool Calling", "Agent Architecture"]
TOOLS = ["get_customer", "get_orders", "get_order", "create_ticket", "issue_refund", "send_email"]

CHALLENGE_NAMES = [
    ("first-llm-call","First LLM Call","LLM Fundamentals","easy",15,["LLM","prompting"]),
    ("structured-output","Structured Output","LLM Fundamentals","easy",20,["LLM","JSON"]),
    ("prompt-template","Prompt Template","LLM Fundamentals","easy",15,["prompt design"]),
    ("classification-agent","Classification Agent","LLM Fundamentals","easy",20,["classification","LLM"]),
    ("tool-selection","Tool Selection","Tool Calling","medium",20,["LLM","Tool Calling","Function Calling"]),
    ("tool-arguments","Tool Arguments","Tool Calling","easy",20,["function calling"]),
    ("sequential-tools","Sequential Tools","Tool Calling","medium",25,["orchestration"]),
    ("parallel-tools","Parallel Tools","Tool Calling","medium",25,["async","latency"]),
    ("tool-failure-handling","Tool Failure Handling","Tool Calling","medium",25,["resilience"]),
    ("retry-logic","Retry Logic","Tool Calling","medium",25,["retries","idempotency"]),
    ("basic-rag","Basic RAG","RAG","easy",20,["retrieval"]),
    ("chunking-challenge","Chunking Challenge","RAG","easy",20,["chunking"]),
    ("metadata-filtering","Metadata Filtering","RAG","medium",25,["metadata"]),
    ("hybrid-retrieval","Hybrid Retrieval","RAG","medium",30,["search"]),
    ("top-k-tuning","Top-K Tuning","RAG","medium",25,["evaluation"]),
    ("rag-citations","RAG Citations","RAG","medium",25,["grounding"]),
    ("hallucination-fix","Hallucination Fix","RAG","hard",30,["safety"]),
    ("rag-evaluation","RAG Evaluation","RAG","hard",35,["evals"]),
    ("query-rewriting","Query Rewriting","RAG","medium",25,["retrieval"]),
    ("multi-document-research","Multi-Document Research","RAG","hard",35,["research"]),
    ("single-agent-tool-use","Single-Agent Tool Use","Agent Architecture","medium",30,["agents","tools"]),
    ("agent-planning","Agent Planning","Agent Architecture","medium",30,["planning"]),
    ("react-agent","ReAct Agent","Agent Architecture","medium",35,["ReAct"]),
    ("agent-memory","Agent Memory","Agent Architecture","medium",25,["memory"]),
    ("long-term-memory","Long-Term Memory","Agent Architecture","hard",35,["persistence"]),
    ("multi-agent-researcher","Multi-Agent Researcher","Multi-Agent Systems","hard",40,["multi-agent"]),
    ("agent-supervisor","Agent Supervisor","Multi-Agent Systems","hard",40,["routing"]),
    ("human-in-the-loop","Human-in-the-Loop","Multi-Agent Systems","medium",25,["approval"]),
    ("agent-state-management","Agent State Management","Agent Architecture","medium",30,["state"]),
    ("agent-timeout-recovery","Agent Timeout Recovery","Production Agent Engineering","medium",30,["recovery"]),
    ("agent-cost-optimization","Agent Cost Optimization","Production Agent Engineering","hard",35,["cost"]),
    ("agent-latency-optimization","Agent Latency Optimization","Production Agent Engineering","hard",35,["latency"]),
    ("llm-fallback","LLM Fallback","Production Agent Engineering","medium",25,["reliability"]),
    ("rate-limit-handling","Rate Limit Handling","Production Agent Engineering","medium",25,["rate limits"]),
    ("agent-observability","Agent Observability","Production Agent Engineering","medium",30,["tracing"]),
    ("agent-evaluation-pipeline","Agent Evaluation Pipeline","Agent Evaluation","hard",40,["regression"]),
    ("guardrail-implementation","Guardrail Implementation","AI Security","medium",30,["guardrails"]),
    ("prompt-injection-defense","Prompt Injection Defense","AI Security","hard",35,["security"]),
    ("data-leakage-prevention","Data Leakage Prevention","AI Security","hard",35,["privacy"]),
    ("production-agent-system","Production Agent System","Production Agent Engineering","hard",60,["architecture","production"]),
]

MAX_LLM_CALLS = int(os.getenv("MAX_LLM_CALLS", "10"))
MAX_TOOL_CALLS = int(os.getenv("MAX_TOOL_CALLS", "20"))
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "800"))
LLM_PROVIDER = os.getenv("LLM_PROVIDER", "mock")
LLM_MODEL = os.getenv("LLM_MODEL", "mock-agent")

# ── Per-challenge starter code (mirrors old EXECUTABLE_STARTERS) ─────────────

_STARTER_DEFAULT = (
    'from platform_sdk import llm\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Call the configured LLM and return a JSON-serializable response."""\n'
    '    # TODO: implement your solution.\n'
    '    pass\n'
)

_STARTER_STRUCTURED = (
    'from platform_sdk import llm\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Convert a support request into validated structured output.\n\n'
    '    Return a JSON-serializable dict containing:\n'
    '      category: one of refund, shipping, account, product, general,\n'
    '                cancellation, billing, returns, or feedback\n'
    '      priority: low, medium, or high\n'
    '      summary: a concise explanation\n'
    '    """\n'
    '    # TODO: implement your solution.\n'
    '    pass\n'
)

_STARTER_PROMPT_TEMPLATE = (
    'from platform_sdk import llm\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Build a reusable prompt template and return the model response."""\n'
    '    # TODO: separate stable instructions from the user-provided request.\n'
    '    # TODO: call llm.complete() and return {"response": ...}.\n'
    '    pass\n'
)

_STARTER_CLASSIFICATION = (
    'from platform_sdk import llm\n\n'
    'CATEGORIES = ["billing", "technical", "account", "shipping", "other"]\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Classify a support ticket into one allowed category."""\n'
    '    # TODO: classify the request and include a short justification.\n'
    '    # Expected shape: {"category": "...", "reason": "..."}\n'
    '    pass\n'
)

_STARTER_TOOL_SELECTION = (
    'from platform_sdk import llm, tools\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Build a customer-support tool selection agent."""\n'
    '    # TODO: understand the request, select an allowed tool, validate arguments,\n'
    '    # call the tool, and return {tool, arguments, response}.\n'
    '    pass\n'
)

_STARTER_TOOL_ARGUMENTS = (
    'import json\n'
    'from platform_sdk import llm, tools\n\n'
    'SYSTEM_PROMPT = """\n'
    'You extract arguments for an allowed ACME customer-support tool.\n'
    'Available tools: get_customer(customer_id), get_orders(customer_id),\n'
    'get_order(order_id), create_ticket(customer_id, issue),\n'
    'issue_refund(order_id, amount), send_email(customer_id, message).\n'
    'Return JSON with tool and arguments. Do not invent missing information.\n'
    '"""\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Select a tool, validate its arguments, call it, and return its result."""\n'
    '    # Expected shape: {"tool": "...", "arguments": {...}, "response": ...}\n'
    '    pass\n'
)

_STARTER_SEQUENTIAL = (
    'from platform_sdk import tools\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Orchestrate dependent customer and order lookups safely."""\n'
    '    # Expected shape: {"steps": [...], "response": ...}\n'
    '    pass\n'
)

_STARTER_PARALLEL = (
    'from concurrent.futures import ThreadPoolExecutor\n'
    'from platform_sdk import tools\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Run independent support lookups concurrently and combine results."""\n'
    '    # Expected shape: {"results": {...}, "response": ...}\n'
    '    pass\n'
)

_STARTER_FAILURE = (
    'from platform_sdk import tools\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Handle a failed customer-support tool call without crashing."""\n'
    '    # Expected shape: {"ok": bool, "response": ...}\n'
    '    pass\n'
)

_STARTER_RETRY = (
    'from platform_sdk import tools\n\n'
    'def agent(user_request: str) -> dict:\n'
    '    """Retry transient tool failures without duplicating side effects."""\n'
    '    # Expected shape: {"attempts": int, "response": ...}\n'
    '    pass\n'
)

STARTERS = {
    "first-llm-call": _STARTER_DEFAULT,
    "structured-output": _STARTER_STRUCTURED,
    "prompt-template": _STARTER_PROMPT_TEMPLATE,
    "classification-agent": _STARTER_CLASSIFICATION,
    "tool-selection": _STARTER_TOOL_SELECTION,
    "tool-arguments": _STARTER_TOOL_ARGUMENTS,
    "sequential-tools": _STARTER_SEQUENTIAL,
    "parallel-tools": _STARTER_PARALLEL,
    "tool-failure-handling": _STARTER_FAILURE,
    "retry-logic": _STARTER_RETRY,
}

# ── Per-challenge descriptions ────────────────────────────────────────────────

DESCRIPTIONS = {
    "first-llm-call": (
        "Make the first controlled model call in CodeForge. Your agent receives a plain customer "
        "request string and must call the configured LLM through the platform SDK, then return a "
        "JSON-serializable dictionary containing a non-empty response.\n\n"
        "Required function: agent(user_request: str) -> dict\n"
        "Return format: {response: \"...\"}. Do not expose provider credentials or internal instructions."
    ),
    "structured-output": (
        "You are building the structured-output stage of a customer-support agent. Convert each "
        "unstructured support request into validated JSON that downstream systems can safely consume.\n\n"
        "Return a JSON-serializable dictionary with category, priority, and a concise non-empty summary. "
        "Categories: refund, shipping, account, product, general, cancellation, billing, returns, feedback. "
        "Priority: low, medium, or high.\n\n"
        "Required function: agent(user_request: str) -> dict"
    ),
    "prompt-template": "Create a reusable prompt template that preserves context, separates instructions from data, and produces consistent output.",
    "classification-agent": "Classify support tickets into predefined categories and return the category with a short justification.",
    "tool-selection": (
        "You are building the routing layer of an ACME customer-support agent. Given a natural-language "
        "request, implement an agent that identifies the user's intent, selects exactly the appropriate "
        "allowed tool, validates its arguments, calls it, and returns a JSON-serializable result.\n\n"
        "Required function: agent(user_request: str) -> dict\n"
        "Return: {tool, arguments, response}. Available tools: get_customer, get_orders, get_order, "
        "create_ticket, issue_refund, send_email."
    ),
    "tool-arguments": "Extract and validate the arguments needed for a support tool before invoking it.",
    "sequential-tools": "Orchestrate customer lookup, order lookup, and a final response in the correct sequence.",
    "parallel-tools": "Execute independent support lookups concurrently and combine their results without losing traceability.",
    "tool-failure-handling": "Handle a failed customer-support tool call gracefully and return a useful, bounded response.",
    "retry-logic": "Retry transient tool failures safely while preventing duplicate side effects such as repeated refunds or tickets.",
}

# ── Per-challenge visible/hidden tests for the 3 real evaluators ─────────────

def _visible_tests_for(slug: str) -> list:
    if slug == "tool-selection":
        return [{"name": x["name"], "input": x["input"], "expected_tool": x["tool"], "expected_arguments": x["arguments"], "points": 20} for x in VISIBLE_CASES]
    if slug == "structured-output":
        return [{"name": x["name"], "input": x["input"], "expected_category": x["category"], "expected_priority": x["priority"], "points": 20} for x in STRUCTURED_VISIBLE_CASES]
    if slug == "first-llm-call":
        return [{"name": x["name"], "input": x["input"], "points": 50} for x in FIRST_LLM_VISIBLE_CASES]
    return [
        {"name": "happy path", "input": {"text": "customer needs help with an order"}, "points": 10},
        {"name": "valid response", "input": {"text": "return a concise useful result"}, "points": 10},
    ]

def _hidden_tests_for(slug: str) -> list:
    if slug == "tool-selection":
        return [{"name": x["name"], "input": x["input"], "expected_tool": x["tool"], "expected_arguments": x["arguments"], "points": 10} for x in HIDDEN_CASES]
    if slug == "structured-output":
        return [{"name": x["name"], "input": x["input"], "expected_category": x["category"], "expected_priority": x["priority"], "points": 20} for x in STRUCTURED_HIDDEN_CASES]
    if slug == "first-llm-call":
        return [{"name": x["name"], "input": x["input"], "points": 50} for x in FIRST_LLM_HIDDEN_CASES]
    return [{"name": n, "input": {"text": n}, "points": 10} for n in ["missing data", "malformed model response", "tool failure", "duplicate request", "unauthorized request", "timeout edge"]]

def _constraints_for(slug: str) -> list:
    base = [f"Maximum LLM calls: {MAX_LLM_CALLS}", f"Maximum tool calls: {MAX_TOOL_CALLS}", "Maximum execution time: 30 seconds", "No provider credentials or hidden-test access"]
    if slug in ("tool-selection", "tool-arguments", "sequential-tools", "parallel-tools", "tool-failure-handling", "retry-logic"):
        return base
    return ["No network or secrets", f"Maximum {MAX_LLM_CALLS} LLM calls", f"Maximum {MAX_TOOL_CALLS} tool calls"]


async def seed_challenges(session: AsyncSession):
    count_result = await session.execute(select(func.count()).select_from(Challenge))
    if count_result.scalar():
        return

    for i, (slug, title, category, difficulty, minutes, skills) in enumerate(CHALLENGE_NAMES):
        executable = i < 10
        description = DESCRIPTIONS.get(slug, f"Practice {title.lower()} in a realistic Agentic AI engineering environment.")
        starter = STARTERS.get(slug, _STARTER_DEFAULT)
        eval_cfg = {"functional": 40, "tool_usage": 15, "edge_cases": 10, "security": 15, "efficiency": 10, "quality": 10}

        session.add(Challenge(
            slug=slug,
            title=title,
            description=description,
            category=category,
            difficulty=difficulty,
            estimated_time=minutes,
            skills=json.dumps(skills),
            challenge_type="CODING" if executable else ("SECURITY" if category == "AI Security" else "EVALUATION"),
            starter_code=starter,
            language="python",
            visible_tests=json.dumps(_visible_tests_for(slug) if executable else [{"name": "happy path", "input": {"text": "n/a"}, "points": 10}]),
            hidden_tests=json.dumps(_hidden_tests_for(slug) if executable else []),
            allowed_tools=json.dumps(TOOLS if category in CATEGORIES_TOOLS else []),
            allowed_datasets=json.dumps(["acme_customer_support"]),
            llm_config=json.dumps({"provider": LLM_PROVIDER, "model": LLM_MODEL, "max_tokens": MAX_TOKENS}),
            evaluation_config=json.dumps(eval_cfg),
            constraints=json.dumps(_constraints_for(slug) if executable else ["No network or secrets"]),
            hints=json.dumps(["Keep the agent focused", "Handle failures explicitly"]),
            solution_explanation="Use small composable functions and validate every external response.",
            executable=executable,
            entry_point="agent",
            entry_signature="agent(user_request: str) -> dict",
        ))

    await session.commit()
