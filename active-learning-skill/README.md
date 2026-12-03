# Active Learning Skill (`active-learning`)

An open-source, cognitive-science-backed [Agent Skill](https://agentskills.io/specification) that transforms AI coding assistants (**Google Antigravity**, **Claude Code**, **Gemini CLI**, **OpenAI Codex**, **Cursor**) from passive lecture encyclopedias into active Socratic coaches.

Built using **Anthropic Pattern 2 (Domain-Specific Progressive Disclosure)** so `SKILL.md` stays ultra-compact (`<350` words) and loads domain packs on demand.

---

## Why This Exists: Eliminating the Illusion of Competence

Passive studying—copying notes, binge-watching technical YouTube talks, and listening to podcasts—feels productive because **recognition** is effortless. Under live engineering, exam, or interview pressure, passive familiarity evaporates.

| Habit | WITHOUT `active-learning` (Passive Trap) | WITH `active-learning` (Active Engine) |
| :--- | :--- | :--- |
| **Starting a Topic** | Dry textbook definitions that trigger boredom and procrastination. | **Curiosity Spark:** Opens with a broken production mystery or common misconception. |
| **Mental Anchors** | Isolated facts overload 4-slot working memory. | **2-Part Priming Hooks:** Maps `<=4` nodes anchored to systems you *already* know (`Anchor ≈` + `Where Hook Breaks ≠`). |
| **Testing Timing** | Waiting until "ready" after hours of reading before attempting problems. | **Test-First + Confidence Lock:** Diagnostic predictions *before* explanations, separating **Critical Misconceptions** (`Wrong + Solid`) from **Fragile Luck** (`Right + Guessing`). |
| **Interactive Quizzes** | Plain text answers sitting inches below the question. | **Zero-CDN `.html` Studios:** Offline-ready clickable Hook Maps, Confidence-Locked Quizzes, and 1-click weak-spot exports. |
| **YouTube Videos** | Watching 60-minute videos at 1.5x speed and forgetting 90%. | **Timestamped Transcript CLI:** Extracts `[MM:SS]` chunks in seconds for instant active quizzing. |

---

## Quick Install

### Option 1: Universal `skills` CLI
```bash
npx skills add <your-github-username>/active-learning-skill
```

### Option 2: Direct Symlink / Clone
Clone the repository and symlink `skills/active-learning` into your agent's global skills directory:

```bash
git clone https://github.com/<your-github-username>/active-learning-skill.git
cd active-learning-skill

# Cross-agent standard (~/.agents/skills)
mkdir -p ~/.agents/skills
ln -s "$(pwd)/skills/active-learning" ~/.agents/skills/active-learning

# Google Antigravity
mkdir -p ~/.gemini/config/skills
ln -s "$(pwd)/skills/active-learning" ~/.gemini/config/skills/active-learning

# Claude Code
mkdir -p ~/.claude/skills
ln -s "$(pwd)/skills/active-learning" ~/.claude/skills/active-learning
```

---

## Repository Structure

```text
skills/active-learning/
├── SKILL.md                                   # Universal 5-Beat Active Learning Engine (<350 words)
├── scripts/
│   └── fetch_youtube_transcript.py            # PEP 723 CLI: extracts timestamped YouTube chunks via uv run
├── references/
│   ├── cognitive-science-playbook.md          # Working memory, chunking, focused/diffuse resets, interleaving
│   ├── fde-ai-interview-pack.md               # Timed Forward Deployed & AI Engineer coding/system-design drills
│   ├── stem-networking-eli5-pack.md           # 3-rung ELI5 physical model -> packet trace -> failure mode
│   ├── interactive-html-studios.md            # Spec for inline widgets & zero-CDN standalone .html studios
│   └── scheduling-and-automation.md           # 5m/15m/30m/60m short-schedule triage & automated quiz nudges
└── examples/
    └── sample-hook-quiz-studio.html           # Self-contained offline demo studio (open directly in any browser!)
```

---

## Optional Personalization (Zero Repo Edits Needed)

Keep your personal context **outside** this repository (e.g., in a private `vault/learner-profile.md` or your global `GEMINI.md` / `CLAUDE.md`):

```markdown
# Learner Profile
- **Anchor Domains (Hooks):** PostgreSQL, Python, Distributed Systems, Cooking
- **Current Target:** AI Engineer & Forward Deployed Engineer Interviews
- **Preferred Sprint Length:** 15m weeknights, 60m weekends
```

## YouTube Transcript Helper Usage

Requires Python 3.10+ and [`uv`](https://docs.astral.sh/uv/) (auto-resolves `youtube-transcript-api` in an isolated ephemeral environment—no global `pip install` needed):

```bash
uv run --no-managed-python skills/active-learning/scripts/fetch_youtube_transcript.py \
  "https://www.youtube.com/watch?v=2X4EKHL5g1Y" \
  --format markdown \
  --chunk-seconds 180
```

## Running Tests

```bash
uv run --no-managed-python --with pytest pytest tests/ -v
```

## License

MIT
