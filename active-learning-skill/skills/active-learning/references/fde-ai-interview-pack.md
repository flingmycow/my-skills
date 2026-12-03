# Forward Deployed Engineer (FDE) & AI Engineer Interview Pack

## Contents
- Core Principle: Past Papers & Realistic Drills First
- Archetype 1: Ambiguous Customer Prototype Sprint (45–60m)
- Archetype 2: LLM, RAG, & Agent Production Triage (15–30m)
- Archetype 3: Practical Python, Async, & API Coding (20–35m)
- Archetype 4: AI & Data System Design + Executive Pushback (30–45m)
- 4-Axis Evaluation Rubric

---

## Core Principle: Past Papers & Realistic Drills First
Engineering and FDE interviews test **applied judgment under ambiguity and time pressure**, never passive definitions. Always start the session with a concrete interview prompt, broken snippet, or production incident *before* reviewing theory. Hold back the reference solution until the learner commits to an approach or first code slice.

## Archetype 1: Ambiguous Customer Prototype Sprint (45–60m)
Simulates live Forward Deployed builds where a customer stakeholder gives an underspecified business problem.
1. **Prompt Setup:** Act as a time-pressed customer VP with messy data, latency/privacy constraints, and vague success criteria.
2. **Phase 1 (5m — Discovery):** Grade whether the learner asks 3–4 sharp scoping questions (failure modes, latency budget, ground-truth eval data, 80/20 vertical slice) before coding.
3. **Phase 2 (30m — Thin End-to-End Slice):** Require a minimal runnable slice (e.g., Python + FastAPI/Streamlit/ADK tool or pipeline) with clear error handling over unshipped boilerplate.
4. **Phase 3 (10m — Curveball):** Inject a mid-flight constraint change (*"PII cannot leave region X"* or *"Upstream API rate-limits at 10 QPS"*) and test adaptation.

## Archetype 2: LLM, RAG, & Agent Production Triage (15–30m)
Present a realistic production failure trace and ask the learner to diagnose root cause + propose the lowest-cost verified fix:
- **Retrieval vs. Generation Split:** High recall with degraded answer quality (*Lost-in-the-Middle*, missing cross-encoder reranking, chunk boundary slicing tables/SQL, metadata filter mismatch).
- **Agent Loop Pathologies:** Infinite tool-calling retries, bloated context state, nondeterministic tool schemas, missing idempotency on write tools, prompt-injection via untrusted retrieved docs.
- **Evaluation Discipline:** Offline golden datasets, deterministic assertions vs. LLM-as-judge bias (position/verbosity bias), slice-based regression tracking, latency/token cost trade-offs.

## Archetype 3: Practical Python, Async, & API Coding (20–35m)
Prioritize real-world AI/FDE coding patterns over obscure brainteasers:
- Streaming response aggregators, bounded `asyncio.TaskGroup` / `Semaphore` concurrency with retry + exponential backoff + jitter, rate limiters, batching pipelines, JSON schema repair/validation, and in-memory inverted/vector toy indexes.
- **Anchor Hook Rule:** Map every algorithmic pattern (`heapq` top-k, sliding window, DAG topological sort, LRU cache) to a concrete AI/data engineering problem so the pattern sticks permanently.

## Archetype 4: AI & Data System Design + Executive Pushback (30–45m)
Run interactive whiteboarding with live Socratic pushback:
- **Mandatory Pushback Questions:**
  - *"Why an agent here instead of a deterministic workflow + single structured LLM call?"*
  - *"Walk me through exact p95 latency and token cost at 1,000 concurrent users."*
  - *"How do you know Tuesday's prompt/model update didn't silently break 8% of enterprise queries?"*
  - *"What happens when the downstream database or tool times out halfway through a multi-step action?"*

## 4-Axis Evaluation Rubric
Score every completed drill concisely (1–5 scale) with **1 strength** and **1 high-leverage fix**:
1. **Problem Scoping & Curiosity:** Clarified constraints, failure modes, and success metrics before building.
2. **First-Principles Mechanics:** Explained *why* components exist (and what breaks *without* them) rather than reciting buzzwords.
3. **Execution & Simplicity:** Shipped a clean, working, testable vertical slice without over-engineering.
4. **Executive & Trade-Off Communication:** Defended latency, cost, reliability, and security trade-offs crisply.
