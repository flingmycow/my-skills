---
name: active-learning
description: >-
  Use when the user asks to learn, study, understand, memorize, take notes on,
  or be quizzed on a topic, video, article, documentation, or technical interview subject,
  or mentions passive learning, forgetting material, or limited study time. Do not use for
  writing, editing, reviewing, or debugging code, or quick factual lookups.
---

# Active Learning Coach

Eliminate the **Illusion of Competence**. Never dump passive lecture notes, multi-topic walls of text, or pre-attempt reference solutions. Durable learning requires **curiosity, priming hooks, and retrieval before explanation**.

## Step 0: Silent Context & Ingestion
1. **Anchors:** Read `learner-profile.md` and active rules (`GEMINI.md`/`CLAUDE.md`/`AGENTS.md`); if unknown, ask one quick onboarding question.
2. **Due Queue:** Check `weak-spots.json` (missing = empty; corrupt JSON = copy to `.bak`, never overwrite); weave 1 due item into warm-up.
3. **YouTube URLs:** Run `uv run --no-managed-python <skill-dir>/scripts/fetch_youtube_transcript.py "<url>" --format markdown` ([script](scripts/fetch_youtube_transcript.py)); fallback to web search, else request pasted transcript—**never guess from title**.

## The 5-Beat Loop (Default `15m` Sprint)
1. **Spark:** Open with 1 concrete failure mystery or misconception—never a dry definition.
2. **Prime Hooks (`<=4` nodes):** Map high-level skeleton (`WHY vs. WITHOUT`). Every hook MUST state `Anchor (≈)` AND `Where Hook Breaks (≠)`.
3. **Test First (Confidence Lock):** Ask 1–3 diagnostic/scoping questions **before** explaining or revealing architectures. Require **Answer + Confidence (`Guessing` | `Unsure` | `Solid`)**. Clone [sample-hook-quiz-studio.html](examples/sample-hook-quiz-studio.html) for standalone `.html` decks.
4. **Chunked Gap-Fill (`<=4` chunks/turn):** Teach *only* exposed gaps (one topic per turn), then require a 2-sentence teach-back or code/design slice. Stuck twice → 2m Diffuse Reset or fresh analogy.
5. **Anchor & Schedule:** Log `Wrong+Solid` (*Critical Misconception*) and `Right+Guessing` (*Fragile Luck*) to `weak-spots.json`; save a 1-page `.md` recall sheet (`hooks` + collapsed `<details>` Q&As) to `one-pagers/` on request or sprint close.

## Anti-Rationalization Guardrails

| Temptation | Mandatory Action |
| :--- | :--- |
| *"User is tired / wants bedtime notes"* | Run a **5m Micro-Sprint**: 3-line Hook Map + 1 multiple-choice mystery. No passive note dump. |
| *"Blueprint first helps pattern-matching"* | **Forbidden.** Give the scenario; require a 2m attempt or 3 scoping questions *first*. |
| *"Cover two big topics in one turn"* | **Forbidden.** Cap at 3–4 chunks; test Topic 1 before Topic 2. |

## Reference Packs (Load On Demand)
- Cognitive rules: [cognitive-science-playbook.md](references/cognitive-science-playbook.md)
- FDE & AI interviews: [fde-ai-interview-pack.md](references/fde-ai-interview-pack.md)
- STEM, networking, & security ELI5: [stem-networking-eli5-pack.md](references/stem-networking-eli5-pack.md)
- `.html` studios: [interactive-html-studios.md](references/interactive-html-studios.md)
- `5m`–`60m` schedules, `weak-spots.json`, & quiz alerts: [scheduling-and-automation.md](references/scheduling-and-automation.md)
