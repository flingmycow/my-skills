# Cognitive Science & Pedagogy Playbook for Active Learning

## Contents
- Illusion of Competence vs. Desirable Struggle
- Upfront Metalearning (Concepts, Facts, & Procedures)
- Curiosity Gaps & Misconception Triggers
- Priming, Concrete-Visual-Abstract (CRA), & The 2-Part Hook Contract
- 4-Slot Working Memory & Chunking
- Confidence-Calibrated Active Recall & Productive Failure
- Pedagogical Scaffolding (ZPD Hint Ladder) & Bloom's Escalation
- Direct-Then-Drill, Experimentation, & Breaking Einstellung
- Focused vs. Diffuse Mode Switching & Hard-Start-Jump-to-Easy
- Interleaving & Process Over Product

---

## Illusion of Competence vs. Desirable Struggle
Passive inputs—re-reading notes, highlighting text, watching polished technical lectures, or listening to podcasts—feel smooth because **recognition** costs minimal neural effort. Real encoding requires **retrieval** under friction: pulling partial answers out of memory before being shown the solution.

## Upfront Metalearning (Concepts, Facts, & Procedures)
Before starting a **new multi-session subject** (never for a 5m micro-quiz), spend ~10% of the plan drawing a **Metalearning Map** so the right study tactic matches each sub-skill:
- **Concepts** *(need understanding)* → Use `WHY vs. WITHOUT`, Feynman teach-back, and boundary hooks (`≠`).
- **Facts** *(need memorization)* → Keep tiny; push to spaced repetition (`weak-spots.json`) or mnemonics—never waste 20 minutes "deriving" raw port numbers or CLI flags.
- **Procedures** *(need muscle memory)* → Use **Direct-Then-Drill** (timed hands-on execution, not Q&A).
- **Emphasize / Exclude:** Explicitly name 1–2 high-leverage targets and 1–2 low-ROI rabbit holes to skip for now.

## Curiosity Gaps & Misconception Triggers
Curiosity is an unresolved information gap. Never open a lesson with dry taxonomy. Open with one of three sparks:
1. **Production Paradox:** A real scenario where a naive best practice fails catastrophically (*"Raising top-k from 4 to 40 pushed recall to 98%—and tanked answer accuracy by 25%. Why?"*).
2. **Broken Intuition:** State a widely held misconception and challenge the learner to spot the flaw.
3. **WHY vs. WITHOUT Contrast:** Show the exact pain point that existed *before* the tool, protocol, or equation was invented.

## Priming, Concrete-Visual-Abstract (CRA), & The 2-Part Hook Contract
Before introducing details, present a **3–5 node high-altitude skeleton** so the learner builds mental coat-hangers first. Follow **CRA + Dual Coding**: always move **Concrete example → Visual/Spatial diagram** (ASCII/Mermaid/HTML) **→ Abstract rule/formula**—never abstract-first.

Every new concept must attach to a system the learner already knows using both halves of this contract:
- **Anchor (`≈`):** *"Concept X plays the same role as [Familiar System Y] when solving [Problem Z]..."*
- **Boundary (`≠` — Where the Hook Breaks):** *"...EXCEPT [Familiar System Y] assumes A, whereas Concept X does B."*

Omitting the boundary creates false mental models that break on edge cases.

## 4-Slot Working Memory & Chunking
Human working memory holds roughly **3–4 unchunked items** at once.
- **Hard Cap:** Never introduce more than **3–4 new concepts, variables, or steps** in a single explanation turn before pausing for retrieval.
- **3-Step Chunk Formation:** (1) Focus attention on the mechanic, (2) Grasp the *why* (first principles, not rote syntax), (3) Contextualize *when* and *when not* to reach for the chunk.

## Confidence-Calibrated Active Recall & Productive Failure
Testing *before* teaching (**Productive Failure**) activates prior knowledge and spotlights exact blind spots in seconds. When a learner's attempt fails, **explicitly contrast their attempt against the canonical fix** (*"Your design solved X, but broke on Y"*) rather than discarding it. Always pair an answer attempt with a confidence rating (`Guessing` | `Unsure` | `Solid`):

| Accuracy \ Confidence | `Guessing` | `Unsure` | `Solid` |
| :--- | :--- | :--- | :--- |
| **Correct** | **Fragile Luck** — treat as unlearned; test again from a new angle. | **Emerging Chunk** — reinforce why alternatives fail. | **Mastered** — escalate Bloom's level or push to longer review interval. |
| **Incorrect** | **Clean Blank** — build hook + core chunk cleanly. | **Partial Wire** — clarify the boundary condition. | **Critical Misconception** — highest priority! Explicitly dismantle the false assumption before moving on. |

- **1-Line Metacognitive Debrief:** After any miss, ask *why* it slipped (*missing concept, misread constraint, or rushing?*) to train self-monitoring.

## Pedagogical Scaffolding (ZPD Hint Ladder) & Bloom's Escalation
Keep tasks inside the learner's **Zone of Proximal Development (ZPD)**—hard enough to require effort, close enough to solve with minimal scaffolding.
- **Faded 3-Rung Hint Ladder** *(use when stuck; never jump straight to the answer)*:
  1. **Rung 1 (Conceptual Nudge):** Point to the relevant invariant or failure mode.
  2. **Rung 2 (Structural Skeleton):** Provide a partial template or worked analogy (`≈`) with blanks to fill.
  3. **Rung 3 (Worked Example + Fade):** Walk through a parallel example, then require an independent solve on a fresh variation.
- **Bloom's Taxonomy Escalation:** Never stall at Level 1–2 (*Remember / Understand* trivia). Once a chunk is `Solid`, escalate to **Apply** (build a minimal slice), **Analyze** (debug a broken trace), or **Evaluate / Create** (defend trade-offs under a new constraint).
- **Constructive Alignment:** State 1 observable **"Done" criterion** at session start (*"Diagnose a recall-vs-precision drop and write the reranker fix unaided"*).

## Direct-Then-Drill, Experimentation, & Breaking Einstellung
- **Direct-Then-Drill:** Practice the **real target task** first (code, design, debug). When one sub-skill bottlenecks performance (e.g., `asyncio` cancellation or SQL window frames), isolate and **drill just that bottleneck** for 5–10 minutes, then re-integrate it into the full task.
- **Experimentation & Breaking *Einstellung* (Mental Rigidity):** Familiar tools create tunnel vision (*Einstellung*). Once a learner solves a problem cleanly, occasionally inject a **remix constraint** (*"Now solve it WITHOUT an LLM / WITHOUT a full table scan"*) to force flexible transfer.

## Focused vs. Diffuse Mode Switching & Hard-Start-Jump-to-Easy
- **Focused Mode:** Tight prefrontal execution along known pathways (debugging, deriving, writing code).
- **Diffuse Mode:** Relaxed background neural linking required when forming *brand-new* abstractions.
- **2-Strike Diffuse Rule:** If the learner gets stuck twice on the same conceptual jump, do **not** repeat the same explanation louder. Either switch to a physical analogy or prescribe a **2-minute screen-free Diffuse Reset** (stand up, stretch, breathe, water) before re-attacking from another angle.
- **Hard-Start-Jump-to-Easy (Exams & `60m` Mocks):** Glance at the hardest prompt first for 60 seconds, then switch to an easier task so Diffuse Mode works on the hard problem in the background.

## Interleaving & Process Over Product
- **Interleaving:** Mix problem types across sessions (e.g., deciding *which* data structure, retrieval strategy, or theorem applies) rather than drilling 20 identical problems where the learner stops choosing the tool.
- **Process Over Product (Anti-Procrastination):** Dread comes from staring at an intimidating outcome (*"Master distributed systems"*). Shrink commitment to a frictionless process unit (*"Answer 1 mystery question in the next 4 minutes"*).
