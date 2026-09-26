# AgentDojo Curriculum Architecture

## Scope and recommendation

This document is an architecture proposal only. It does not modify production code, create migrations, or classify the existing challenge bank.

The recommended V1 shape is:

```text
Track (one: Agentic AI Engineer)
  └── Level
        └── Module
              └── Topic
                    ├── versioned content document(s)
                    ├── optional knowledge checks
                    └── references to canonical challenges

Topic ── prerequisite ──> Topic
User ── progress ──> Topic
User ── attempts/submissions ──> Challenge
```

The Learn experience and the Challenges experience must join through the existing `challenges.id` (and use its slug only for URLs). A curriculum reference is not an executable challenge and must never contain execution policy, evaluator configuration, tool permissions, or sandbox behavior.

## 1. Current Architecture Findings

The repository at `/Users/rounakranjan/leetcode` is the current AgentDojo/CodeForge MVP. Its architecture is a single Python HTTP server with SQLite persistence and a static JavaScript frontend:

```text
Browser / app.js
        │ hash routes + JSON fetch
        ▼
server.py / API
        │
        ├── SQLite: users, sessions, challenges, submissions,
        │           executions, progress
        └── ExecutionOrchestrator
                ├── ExecutionIdentity
                ├── ChallengePolicy
                ├── RealRunner / evaluator
                └── Docker sandbox or development fallback
                        └── gateway / broker / sidecar
```

Relevant observations:

- `server.py:init_db()` creates all current tables and stores challenge metadata in SQLite.
- `seed()` populates 40 challenge rows from the `CHALLENGE_NAMES` tuple. The first ten are marked executable; later rows are seeded as non-executable until their evaluator exists.
- The frontend has a hardcoded `learningStages` array in `app.js`. It groups numeric challenge IDs into seven stages and derives order, locking, and progress in the browser.
- The current path is challenge-first: a path stage links directly to `#challenge/{slug}`. There are no module, topic, lesson, content, prerequisite, or knowledge-check objects.
- The current route is a hash-based single-page router. `#challenges` renders the catalog, `#challenge/{slug}` renders the workspace, and `#path` renders the current learning-path view.
- The current API exposes challenge records and challenge execution, but no curriculum API.
- The server filters hidden tests in `public_challenge()` before returning challenge metadata to the browser.

This means the current path is presentation metadata in JavaScript, not a persisted learning graph. It should be replaced incrementally, not treated as an existing curriculum domain.

## 2. Current Challenge Data Model

The canonical executable object is the `challenges` table. Its important fields are:

| Concern | Current representation |
|---|---|
| Stable identity | Integer `id`, unique `slug` |
| Display | `title`, `description`, `category`, `difficulty`, `estimated_time`, `skills` |
| Candidate workspace | `starter_code`, `language`, `entry_point`, `entry_signature` |
| Evaluation | `visible_tests`, `hidden_tests`, `evaluation_config` |
| Capabilities | `allowed_tools`, `allowed_datasets`, JSON `llm_config` |
| Candidate guidance | `constraints`, `hints`, `solution_explanation` |
| Availability | `challenge_type`, `executable` |

The database currently contains 40 challenges. IDs 1–10 are executable in the current seed; IDs 11–40 remain challenge records but are not executable yet. The original bank must remain unchanged during curriculum introduction.

Challenge metadata is seeded and refreshed by functions in `server.py`, including `refresh_*_challenge()` functions for the implemented evaluators. The initial tuple is the current source for the bank, while the SQLite row is the runtime source used by APIs and execution.

Public challenge responses are produced by `public_challenge(row)`. This converts JSON fields for frontend use and removes `hidden_tests`. The API currently provides:

- `GET /api/challenges`, with category, difficulty, search, skill, and sort filters.
- `GET /api/challenges/{slug}`.
- `POST /api/executions` with `{slug, code, mode}`.
- `GET /api/executions/{id}`.
- `POST /api/submissions`, plus submission history/detail endpoints.
- `GET /api/sdk/docs?slug=...`, whose SDK/tool documentation is selected by challenge slug.

The execution path must continue resolving the requested slug to the trusted challenge row. Curriculum should not replace this lookup.

## 3. Current Learning/Progress Model

The current learning model is the `learningStages` constant in `app.js`:

```js
{name: 'LLM Fundamentals', ids: [1, 2, 3]}
{name: 'Tool Calling', ids: [4, 5, 6, 7, 8, 9, 10]}
// ... five more stage entries
```

It is not persisted, has no stable topic IDs, and represents a linear challenge sequence rather than prerequisites. The browser calculates the next challenge and locked/current/completed state from challenge IDs and submissions.

The current progress table is:

```text
progress(user_id, challenge_id, best_score, attempts)
PRIMARY KEY (user_id, challenge_id)
```

It is updated only when a submission is saved. Therefore:

- an execution/run is not necessarily a stored learning attempt;
- a challenge is treated as completed when frontend logic sees a score of at least 80;
- topic viewed, content completed, knowledge-check progress, and module progress are not stored;
- module/category progress is calculated from challenge rows and challenge progress;
- the current `/api/progress` response exposes aggregate counts, category “skills,” recent submissions, and a hardcoded `streak: 0`.

This is sufficient for the existing challenge dashboard but not for a learning graph. Existing challenge progress should remain the source of truth for challenge performance and be reused by curriculum projections.

## 4. Proposed Curriculum Domain Model

Use the smallest model that supports the requested V1:

### Persisted curriculum entities

1. **Track** — a top-level learning product. V1 has one track: `agentic-ai-engineer`.
2. **Level** — one of the five requested levels. It supplies grouping and display order.
3. **Module** — the requested 16 modules, owned by a level.
4. **Topic** — the actual learning graph node. Topics are ordered within a module but may have arbitrary prerequisite edges.
5. **Topic challenge reference** — a join record from a topic to an existing `challenges.id`.
6. **Topic prerequisite** — a directed edge between topics.
7. **User topic progress** — durable learner state for a topic.

Do not create a second `Challenge` entity. The existing challenge table is the execution-domain challenge entity.

### Content representation, not a database entity

Treat a lesson as an ordered content document or content section belonging to a topic, rather than introducing a `lessons` database table in V1. Each topic can have one primary Markdown document containing:

- explanatory text;
- diagrams and examples;
- fenced code examples;
- small knowledge checks;
- links/keys for topic challenge references.

If later authoring needs independently addressable lessons, the content manifest can evolve into a `content_items` table without changing the topic/challenge boundary. V1 should not pay that schema cost before the authoring workflow requires it.

### Suggested logical fields

```text
track: id, slug, title, description, version, status
level: id, track_id, ordinal, slug, title, description
module: id, level_id, ordinal, slug, title, description
topic: id, module_id, ordinal, slug, title, summary,
       content_key, status, estimated_minutes
topic_challenge: topic_id, challenge_id, ordinal, role, required
topic_prerequisite: topic_id, prerequisite_topic_id
user_topic_progress: user_id, topic_id, status, viewed_at,
                     content_completed_at, practice_started_at,
                     completed_at, last_seen_at
```

Use opaque integer IDs or UUIDs for database identity and stable slugs for content/API URLs. Ordinals are display order only; they must not be used as foreign keys or execution identity.

The `role` field on a challenge reference can distinguish `practice`, `assessment`, or `capstone` without changing the executable challenge. `required` lets a topic contain optional enrichment challenges while retaining a clear completion rule.

## 5. Proposed Relationships

```text
Track 1 ── * Level 1 ── * Module 1 ── * Topic

Topic 1 ── * TopicChallenge * ── 1 Challenge
Topic 1 ── * TopicPrerequisite * ── 1 Topic
User 1 ── * UserTopicProgress * ── 1 Topic
User 1 ── * Progress * ── 1 Challenge       (existing)
```

The requested V1 curriculum can be represented as one track, five levels, 16 modules, and a set of topics under each module. A module is a grouping and navigation boundary; a topic is the smallest node that participates in prerequisites and progress.

The same canonical challenge can be referenced by multiple topics if a challenge reinforces multiple concepts. The join table must prevent accidental duplicate references for the same topic/challenge pair, but it should not enforce global one-to-one ownership.

The original `challenges.category` and `skills` remain useful execution/catalog metadata. They should not be treated as the authoritative curriculum hierarchy after the new graph exists. A challenge may temporarily have no curriculum reference during the mapping exercise.

## 6. Prerequisite Graph Design

Use only topic-to-topic prerequisite edges for V1:

```text
topic(topic_id)
topic_prerequisite(topic_id, prerequisite_topic_id)
```

The edge means “`prerequisite_topic_id` should be completed before `topic_id` is considered unlocked.” Multiple incoming edges are allowed, so a topic can require both a retrieval topic and an LLM fundamentals topic.

Examples:

```text
Document ingestion → Chunking → Embeddings → Retrieval
Retrieval → Context construction → Basic RAG → Advanced Retrieval
LLM Fundamentals → Structured Generation → Tool Calling → Agent Fundamentals
```

Do not add module-to-module or challenge-to-topic prerequisite tables in V1. Module prerequisites are derivable from topic edges, and challenges remain directly accessible regardless of learning progress. This keeps the graph expressive while avoiding two competing gating systems.

Required validation:

- no self-edge;
- no duplicate edge;
- no cycle in published curriculum versions;
- both topic IDs must belong to the same track for V1 unless cross-track prerequisites are explicitly enabled later;
- unpublished/incomplete topics may be edited without affecting learner unlocks.

Unlocking should be a curriculum service calculation, not an execution authorization. A user may open any challenge from the Challenges page; a topic’s UI can show a prerequisite warning or a Learn-path lock without blocking `POST /api/executions`.

## 7. Challenge Referencing Strategy

The join record is the critical anti-duplication mechanism:

```text
topic_challenge
  topic_id       → curriculum topic
  challenge_id   → challenges.id (canonical execution object)
  ordinal        → presentation order
  role           → practice | assessment | capstone
  required       → completion rule input
```

Both routes resolve to the same challenge URL and API resource:

```text
Learn → Tool Calling → Tool Selection → Practice
                                      └── challenge_id 5
Challenges → Tool Calling → Tool Selection
                           └── GET /api/challenges/tool-selection
```

The challenge page must continue to use the existing challenge slug in the route and the canonical database ID in execution persistence. `POST /api/executions` should continue accepting the challenge slug (or a future canonical challenge ID) and should not accept a topic ID as an execution selector.

Mapping rules for the later KEEP/EXPAND/MOVE/REPLACE exercise:

- KEEP/EXPAND/MOVE: preserve the existing challenge row and ID; update curriculum references/content mapping separately.
- REPLACE: introduce a new challenge row with a new canonical ID only when the execution contract genuinely changes; retain the old row for compatibility/history until an explicit retirement policy exists.
- Never copy starter code, hidden tests, evaluator configuration, `allowed_tools`, or `llm_config` into curriculum records.

## 8. Progress Model

### Store

Keep existing challenge progress and submission/execution history as-is for now. Add topic-level progress with milestones:

```text
status: not_started | viewed | learning | practice | completed
viewed_at
content_completed_at
practice_started_at
completed_at
last_seen_at
```

A topic can be marked complete when its required content/checks are complete and its required challenge references satisfy the configured completion rule. The exact rule should be explicit in curriculum metadata, for example `content_only`, `any_required_challenge_pass`, or `all_required_challenges_pass`; default V1 behavior should be conservative and use required challenges only when they are executable.

Knowledge-check answers do not need a separate answer table initially. Store only an outcome/checkpoint in topic progress, not answer content, unless analytics or retry history becomes a product requirement.

### Calculate

- challenge attempted: from `progress.attempts > 0` and/or executions, depending on the product definition;
- challenge passed: from existing best score threshold, currently frontend convention is `>= 80`;
- topic practice status: from linked canonical challenge progress;
- topic completion: from topic milestones plus required challenge completion;
- module completion: all required topics complete;
- level/track completion: all required descendants complete;
- “next topic”: graph traversal over unlocked, incomplete topics, with deterministic ordinal tie-breaking;
- percentages: calculated from the published curriculum snapshot, not hardcoded category counts.

This distinction prevents derived module progress from becoming stale and preserves the existing challenge score semantics.

## 9. Content Storage Recommendation

Use a hybrid model:

```text
Repository files: lesson prose, diagrams, examples, checks, content versioning
Database: published curriculum structure, references, prerequisites, user progress
Existing challenge rows: executable challenge metadata and security-relevant config
```

Recommended repository layout:

```text
curriculum/
  tracks/agentic-ai-engineer/
    track.yaml
    levels/01-foundations.yaml
    modules/03-tool-calling.yaml
    topics/03-04-tool-selection/
      topic.yaml
      content.md
      diagrams/
      examples/
```

The exact file format can be chosen later; YAML/JSON front matter plus Markdown is preferable to putting long lesson prose in SQLite. Content files provide version control, code review, diffs, diagrams, code fences, and a straightforward path to localization (`content.en.md`, later `content.hi.md`, etc.).

The database should hold a published manifest or normalized structural records, not arbitrary rendered Markdown. A future content build/import step can validate links, slugs, prerequisite cycles, challenge IDs, and content schema before publishing.

Why not database-only: substantial prose, code, diagrams, and localization create poor migration and editing ergonomics. Why not files-only: user progress, references, prerequisites, publication state, and authenticated queries need transactional lookup.

## 10. API Impact

Add a curriculum read API alongside the existing challenge API. Prefer an aggregate endpoint for the Learn page and focused endpoints for deep links:

```text
GET /api/learning-path
GET /api/tracks
GET /api/tracks/{track_slug}
GET /api/modules/{module_slug}
GET /api/topics/{topic_slug}
GET /api/topics/{topic_slug}/progress        (authenticated)
POST /api/topics/{topic_slug}/events         (authenticated, idempotent)
GET /api/progress                            (extend existing response)
```

`GET /api/learning-path` should return the published track tree, topic summaries, prerequisite IDs/status, content references, and embedded challenge summaries. The embedded challenge summary should be sourced from the same challenge serializer used by `/api/challenges`; it should not be a second challenge DTO with execution fields copied manually.

The existing endpoints remain authoritative:

```text
GET /api/challenges
GET /api/challenges/{slug}
POST /api/executions
GET/POST /api/submissions
GET /api/executions/{id}
GET /api/sdk/docs?slug=...
```

No curriculum endpoint should expose hidden tests or return a curriculum-controlled execution policy. Topic event writes should be authenticated, scoped to the session user, and idempotent so refreshes do not duplicate progress.

An eventual API version or `curriculum_version` field is recommended because content and graph ordering will evolve independently of challenge execution contracts.

## 11. Frontend Impact

Do not redesign the entire frontend. Adapt the existing SPA in three focused areas.

### Learn

- Rename or supplement the current `#path` view with `#learn`.
- Fetch `/api/learning-path` rather than using the hardcoded `learningStages` and numeric IDs.
- Add views for module/topic detail, content sections, checks, prerequisite status, and linked practice cards.
- Link every practice card to `#challenge/{canonical slug}`.
- Keep challenge workspace rendering and run/submit behavior unchanged.

Suggested routes:

```text
#learn
#learn/module/{module_slug}
#learn/topic/{topic_slug}
#challenge/{challenge_slug}       (shared canonical destination)
```

### Challenges

Keep the existing catalog route and filters. Replace its frontend-only stage lookup with curriculum metadata returned by the API, while allowing all challenges to remain discoverable and executable according to their existing availability.

### Docs

There are two distinct concepts today: challenge SDK docs from `/api/sdk/docs` and future learning content. Keep the challenge SDK drawer because it is part of the execution workspace. Add a separate Learn/Docs content route later rather than mixing lesson prose into the SDK response.

The existing `index.html` navigation can eventually expose `Learn`, `Challenges`, and `Docs`; the rest of the dashboard, progress, and authentication shell can remain in place.

## 12. Database Impact

The additive production schema would eventually include tables conceptually equivalent to:

```text
curriculum_tracks
curriculum_levels
curriculum_modules
curriculum_topics
curriculum_topic_challenges
curriculum_topic_prerequisites
user_topic_progress
```

Optional later tables:

```text
curriculum_publications / curriculum_versions
user_topic_content_progress
knowledge_check_attempts
```

Foreign keys should point from `curriculum_topic_challenges.challenge_id` to `challenges.id`, and from `user_topic_progress.topic_id` to the curriculum topic table. Add indexes for slug lookup, parent ordering, prerequisite traversal, and `(user_id, topic_id)`.

Do not alter the existing `challenges`, `executions`, `submissions`, or security-related fields to introduce curriculum concepts. A curriculum reference is a foreign-key relationship to the existing challenge row, not a copy of it.

For publication, either keep one active graph initially or include a `curriculum_version`/`published_at` boundary from the beginning. Do not silently change prerequisite semantics for users in the middle of a path; a published snapshot makes progress reproducible.

## 13. Security / Execution Boundary Analysis

The current security architecture must remain independent of curriculum metadata.

### Trusted execution identity

`ExecutionOrchestrator.execute()` loads the challenge by slug, verifies `challenge["executable"]`, creates an `ExecutionIdentity` containing execution ID, user ID, canonical challenge ID, challenge slug, mode, and expiry, then builds `ChallengePolicy` from the trusted challenge row. This is the correct boundary.

Curriculum must not be allowed to override any of these values. In particular, do not build an `ExecutionIdentity` from a topic record, and do not let a client submit a topic ID in place of the canonical challenge selector.

### Challenge policy

`ChallengePolicy.from_challenge()` derives LLM authorization from the stored `llm_config` and tool permissions from stored `allowed_tools`. Curriculum tags such as “Tool Calling” or “MCP” are descriptive only; they are not permissions. A topic reference must never grant a tool, model, dataset, provider, or network capability.

### Gateway and credentials

The gateway/broker validates short-lived execution credentials and records call budgets/telemetry. Provider credentials remain backend/sidecar configuration and are not placed in the candidate container. Curriculum APIs must not return provider credentials, gateway tokens, hidden tests, or evaluator internals.

### Sandbox and network isolation

Docker execution uses resource limits, read-only mounts, non-root users, dropped capabilities, no-new-privileges, and network isolation. The prototype network path additionally uses a trusted broker and sidecar. No curriculum change requires editing Docker flags, runner mounts, gateway transport, broker protocol, or sidecar policy.

The only execution-domain change that may eventually be useful is a repository/service boundary that accepts a canonical challenge object. That is refactoring, not a curriculum authorization mechanism, and must preserve the existing identity/policy tests.

## 14. Migration Strategy

Use an additive, read-compatible migration in stages:

1. Define the curriculum manifest and validate it without changing runtime behavior.
2. Add curriculum tables or a read-only manifest importer; leave all existing challenge rows untouched.
3. Populate only a small pilot mapping, such as the Tool Calling topics, using existing challenge IDs.
4. Add read APIs that return curriculum plus canonical challenge summaries.
5. Add a feature-flagged Learn view while the old `#path` view remains available.
6. Replace hardcoded stage grouping after API parity is verified.
7. Add topic progress writes and derive module/track progress.
8. Expand mappings through the separate KEEP/EXPAND/MOVE/REPLACE exercise.
9. Retire the old path presentation only after users and tests have moved to graph-backed responses.

Do not rename, delete, rewrite, or migrate the original challenge objects in this phase. A missing curriculum mapping is valid; it should display as unmapped rather than inventing a duplicate challenge.

## 15. Proposed Implementation Phases

### Phase 0 — Contract and content validation

Create the curriculum manifest/content conventions, stable slugs, graph validation, challenge-reference validation, and sample Tool Calling module/topic content. No production execution changes.

### Phase 1 — Read model

Introduce curriculum persistence/import and read endpoints. Return topic nodes and canonical challenge summaries. Add API tests for duplicate references, missing challenge IDs, cycles, and hidden-test redaction.

### Phase 2 — Learn UI

Add `#learn`, module/topic views, content rendering, practice links, and prerequisite display. Keep `#path` as a compatibility route and keep `#challenge/{slug}` as the shared destination.

### Phase 3 — Progress

Add topic milestone storage and event endpoints. Extend `/api/progress` with topic/module/track projections while retaining existing challenge score and submission fields.

### Phase 4 — Graph-backed discovery

Replace frontend `learningStages` and numeric challenge lists with API data. Keep Challenges independently accessible; do not enforce Learn prerequisites in the execution endpoint.

### Phase 5 — Curriculum expansion and authoring

Map all existing challenges through KEEP/EXPAND/MOVE/REPLACE, add localization/versioning as needed, and build editorial publishing tooling.

Every production change is necessary for one of three reasons: persisted graph structure is needed because the current path is hardcoded; topic progress is needed because challenge progress cannot represent learning state; and API/frontend changes are needed to render content and graph traversal. No execution/security change is required for the V1 curriculum.

## 16. Files That Would Need Modification

Future implementation would likely touch:

- `server.py` — curriculum repository/bootstrap and read/progress API routes; preferably split into modules before the domain grows further.
- `app.js` — Learn routes, API-backed graph rendering, and removal of hardcoded `learningStages` after parity.
- `index.html` — navigation labels/links for Learn and Docs if the existing shell is retained.
- `styles.css` — only styles for module/topic/content/check views, reusing existing panels and challenge cards.
- `README.md` — product/API/content authoring documentation.
- new `curriculum/` content and manifest files — versioned lessons, diagrams, examples, and topic metadata.
- new curriculum repository/service modules and tests — schema validation, graph traversal, API contracts, progress calculation.
- a future database migration mechanism — additive curriculum tables only, when implementation is authorized.

If the codebase is split as the README already suggests, curriculum repository/API code should be separate from execution, evaluator, sandbox, and gateway services.

## 17. Files That Should NOT Need Modification

No curriculum feature should require changes to these execution/security components for V1:

- `execution/identity.py` — canonical challenge-bound `ExecutionIdentity` remains unchanged.
- `execution/policy.py` — `ChallengePolicy` must continue deriving permissions from the trusted challenge row.
- `execution/orchestrator.py` — execution continues to resolve and persist the canonical challenge identity.
- `execution/network/protocol.py` — curriculum does not alter candidate RPC capabilities.
- `execution/network/broker.py`, `sidecar.py`, and `runtime.py` — sandbox/broker security remains independent.
- `evaluator.py` — existing evaluator contracts and hidden-case handling remain challenge-owned.
- `Dockerfile`, `Dockerfile.sandbox`, `Dockerfile.network-service`, and `docker-compose.yml` — no curriculum reason to change isolation controls.
- existing challenge rows and their starter/evaluator/security metadata — do not duplicate or rewrite them for Learn.

These files may be refactored later for service boundaries, but such work should be separately justified and tested as execution/security work, not bundled into curriculum implementation.

## 18. Risks / Open Questions

- **Completion semantics:** Should topic completion require every required challenge to pass, one challenge, or only content/check completion? Make this explicit per topic before progress UI is implemented.
- **Existing challenge mapping:** The current categories and seven frontend stages do not match the requested 16-module, five-level graph. The separate mapping exercise must decide KEEP/EXPAND/MOVE/REPLACE.
- **Non-executable challenges:** Many seeded records are not executable today. Learn must show availability accurately and must not imply that a non-executable challenge can be run.
- **Graph versioning:** If prerequisites change, should existing users retain the old graph snapshot? A published curriculum version is safer once real users exist.
- **Content authoring:** Decide whether repository Markdown is authored directly or generated from a CMS/export pipeline. The runtime contract should remain content-format agnostic.
- **Localization:** Stable `content_key`/topic IDs should not include language. Localized documents should share the same topic identity.
- **Challenge reuse:** A challenge may support multiple topics; UI copy should explain the context without cloning the executable object.
- **Score threshold:** The current frontend uses 80 as “completed,” while the backend stores raw best scores. Centralize this rule in the curriculum/progress service rather than duplicating it in JavaScript.
- **Attempt definition:** Decide whether `Run`, `Submit`, or both count as an attempt. Current durable `progress.attempts` increments on saved submission only.
- **Access model:** Experienced users must be able to access Challenges directly. Prerequisite state is a learning recommendation/gating display, not a sandbox authorization.
- **Public content caching:** Curriculum content may be cacheable; user progress and challenge execution responses are user-specific and must retain current session ownership rules.
- **Terminology:** The repository currently brands itself CodeForge in several places. Product naming should be resolved separately from this data-model work; it must not change challenge IDs or execution identity.

## Conclusion

AgentDojo can evolve into a learning + practice platform without duplicating its challenge bank. The essential design is an additive curriculum graph whose topics reference existing `challenges.id` values, with Markdown-based content and persisted topic prerequisites/progress. The Learn path becomes a new consumer of canonical challenge objects; the Challenges page remains an independent consumer; and the execution/security domain remains authoritative for identity, policy, evaluation, credentials, sandboxing, and network isolation.
