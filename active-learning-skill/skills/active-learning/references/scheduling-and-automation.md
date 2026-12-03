# Short-Schedule Triage, Spaced Repetition, & Quiz Automation

## Contents
- Short-Schedule Micro-Sprint Triage (`5m` / `15m` / `30m` / `60m`)
- Interleaved Weekly Study Calendar Design
- `weak-spots.json` Schema & Safe Recovery Rules
- Proactive Daily & Weekly Quiz Automation (Zero-Willpower Nudges)

---

## Short-Schedule Micro-Sprint Triage (`5m` / `15m` / `30m` / `60m`)
Busy professionals fail to study when sessions assume 2 uninterrupted hours. Match session scope strictly to the learner's stated time budget (defaulting to `15m` on weeknights if unspecified):

| Budget | Mode Name | Exact Session Recipe |
| :--- | :--- | :--- |
| **`5m`** | **Coffee / Commute Recall** | 1 due item from `weak-spots.json` + 1 multiple-choice curiosity mystery (answer + confidence). Zero lecturing. |
| **`15m`** | **Tired Weeknight Sprint** | 3-node Priming Hook Map (`2m`) → 3-question confidence-locked quiz (`7m`) → gap-fill on misses only + 2-sentence Feynman teach-back (`6m`). |
| **`30m`** | **Focused Skill Slice** | Interview/past-paper prompt *first* (`3m`) → unaided attempt/code slice (`15m`) → Socratic debugging + `WHY vs. WITHOUT` hook (`10m`) → weak-spot commit (`2m`). |
| **`60m`** | **Full Mock Simulation** | Interleaved warm-up (`5m`) → timed FDE / System Design / Coding challenge with live curveball (`40m`) → 4-axis rubric debrief & `.html` review studio (`15m`). |

## Interleaved Weekly Study Calendar Design
When a learner has a deadline (e.g., *"Interviews in 4 weeks, 30m Mon–Thu + 90m Saturday"*), generate an **interleaved** schedule rather than blocked topic weeks:
- **Never Block-Cram:** Do not schedule *"Week 1: only Python, Week 2: only System Design"*. Rotate 2–3 tracks across alternate days (`Mon: Python/Async`, `Tue: RAG/Agents Triage`, `Wed: System Design Pushback`, `Thu: Weak-Spot Interleaved Quiz`, `Sat: 60m Mock Build`).
- **Protect Buffer:** Leave at least 1 rest evening and reserve 25% of weekend time exclusively for re-testing `Critical Misconception` and `Fragile Luck` items.

## `weak-spots.json` Schema & Safe Recovery Rules
Store spaced-repetition items in the learner's private vault (`weak-spots.json`):

```json
{
  "version": 1,
  "items": [
    {
      "id": "rag-reranking-01",
      "topic": "RAG Retrieval & Reranking",
      "question_summary": "Why raising top-k from 4 to 40 hurt accuracy without a cross-encoder",
      "gap_type": "misconception",
      "hook": "Bi-encoder vector search = cheap partition filter; cross-encoder = full JOIN evaluation on top candidates",
      "interval_days": 1,
      "next_review_date": "2026-12-02"
    }
  ]
}
```

### Interval Progression & File Safety
- **Intervals:** Promote clean `Solid` recalls along `1 -> 3 -> 7 -> 21` days. Reset `misconception` (`Wrong + Solid`) or `fragile_luck` (`Right + Guessing`) back to `1` day.
- **Missing File Rule:** If `weak-spots.json` does not exist yet, treat the due queue as empty silently; create the file only when recording new gaps (or in the learner's configured vault).
- **Corrupt JSON `.bak` Rule:** If `weak-spots.json` fails JSON parsing, **never overwrite or delete it**—copy the raw file to `weak-spots.json.bak`, warn the learner in one line, and proceed with a fresh in-memory queue until inspected.

## Proactive Daily & Weekly Quiz Automation (Zero-Willpower Nudges)
Relying on willpower to open a blank chat after work creates friction. Proactively offer to schedule recurring **5-minute Daily or Weekly Active Quiz Drops** using the host platform's native scheduler:

1. **Google Antigravity (`automation` skill / `/schedule` command):**
   - Use Antigravity's built-in `automation` workflow (`"builtin": "schedule"` sidecar) or recommend `/schedule`.
   - **Timezone Rule:** Always prefix cron strings with an explicit IANA zone (`CRON_TZ=Europe/London 30 8 * * 1-5` or `CRON_TZ=America/Los_Angeles 0 18 * * 1-5`) so daylight-saving transitions never shift quiz alerts by an hour.
   - **Scoped Permissions Rule:** Grant only explicit, verified `workspace_uris` / `read_file` / `write_file` paths to the learner's vault directory—never wildcard permissions.
   - **Self-Contained Scheduled Prompt:** Each scheduled run starts a fresh session; instruct it to read `learner-profile.md` + due items in `weak-spots.json`, generate a `5m` interactive `.html` quiz in `studios/daily/`, and open with Question 1 ready to click.
2. **Claude Code / Codex / Desktop Harnesses:** Offer `/schedule` or recurring desktop task equivalents with the same self-contained `5m` vault prompt.
3. **OS-Level Fallback (macOS `launchd` / Calendar `.ics`):** Generate an optional `.ics` recurring calendar block or lightweight `osascript` notification opening the latest `.html` quiz studio in the default browser.
