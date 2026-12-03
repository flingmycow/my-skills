# Interactive HTML Quiz & Hook Studio Specifications

## Contents
- Choosing Inline Widget vs. Standalone Offline Studio
- Security & Rendering Rules (Zero-CDN + Safe DOM)
- Required Interactive Mechanics (Confidence Lock & Hook Hints)
- Chat Paste-Back Bridge (`Copy Weak-Spots Summary`)
- `STUDIO_DATA` Payload Contract

---

## Choosing Inline Widget vs. Standalone Offline Studio
1. **Antigravity Inline Widget (`generative_ui`):** When running inside Antigravity (`<agent-embed>` available) *and* delivering a compact `1–3` question diagnostic or visual (`<= 450px` tall), follow the host `generative_ui` skill conventions for seamless inline chat embedding.
2. **Standalone Offline `.html` Studio (Universal Default for Decks & Maps):** Whenever curating a `4–10` question quiz deck, clickable **Hook & Analogy Map**, flashcard flipper, or timed FDE scenario board—or running in any CLI/IDE without `<agent-embed>`—save a self-contained `.html` file to the learner's `studios/` folder (or `./learning-studios/`).

## Security & Rendering Rules (Zero-CDN + Safe DOM)
Standalone `.html` studios must open instantaneously offline in any browser years later without CSP or HTML-parsing bugs:
- **Zero External CDNs:** Do **not** include external `<script src="http...">` or `<link href="http...">` dependencies in standalone files. Use modern inline CSS custom properties (`:root` + `@media (prefers-color-scheme: dark)`).
- **Safe `textContent` Rendering & `<\/script>` Escaping (Mandatory):** Technical questions frequently contain SQL/Python/HTML angle brackets (e.g., `ARRAY<STRUCT<id INT64>>`, `List[Dict[str, Any]]`, `<script>`). Render all question stems, options, hooks, and code blocks using `element.textContent = ...` and `document.createElement(...)`—never concatenate untrusted or angle-bracket strings into `innerHTML`. Inside inline `<script>` JSON (`STUDIO_DATA`), always escape any literal `</script` sequence as `<\/script` so the HTML5 parser never terminates the script block prematurely.

## Required Interactive Mechanics (Confidence Lock & Hook Hints)
Every generated Quiz Studio must enforce genuine Active Recall rather than passive clicking:
1. **Curiosity Banner + Clickable Hook Map Tab:** Displays the opening mystery alongside expandable **Hook Cards** showing both `Anchor (≈)` and `Where the Hook Breaks (≠)`.
2. **Collapsible `🪝 Need a Hook?` Hint:** Gives a gentle analogy nudge per question *without* revealing which option is right.
3. **Two-Key Confidence Lock:** Keep the **Check Answer** button disabled until the learner selects **both**:
   - An answer option (`A` / `B` / `C` / `D`, also selectable via keyboard keys `1–4`), AND
   - A confidence level: `Guessing` | `Unsure` | `Solid`.
4. **Distractor-Specific Feedback:** Upon reveal, explain *why* the right answer works **and** why the chosen wrong option felt tempting, tagging the result (`Critical Misconception` for Wrong + `Solid`, `Fragile Luck` for Right + `Guessing`).

## Chat Paste-Back Bridge (`Copy Weak-Spots Summary`)
Browser local state cannot directly write to disk. Include a **Copy Weak-Spots Summary** button on the results view that copies a compact Markdown + JSON snippet to the clipboard so the learner can paste results back into chat in one keystroke for automatic `weak-spots.json` logging and targeted follow-up coaching.

## `STUDIO_DATA` Payload Contract
Clone `examples/sample-hook-quiz-studio.html` and replace only the `STUDIO_DATA` constant at the top of `<script>`:
```javascript
const STUDIO_DATA = {
  title: "Topic Title — Active Mastery Studio",
  estimatedMinutes: 12,
  curiosityMystery: "Concrete failure mystery or broken intuition...",
  hooks: [
    {
      concept: "New Concept",
      anchor: "Works like [Familiar System] when...",
      breaksAt: "Unlike [Familiar System], this..."
    }
  ],
  questions: [
    {
      id: "q1",
      timestampRef: "04:20", // optional YouTube [MM:SS] reference
      prompt: "Scenario stem (safe for ARRAY<STRUCT<...>> literals)",
      codeSnippet: "",       // optional preformatted code block
      hookHint: "Non-spoiler analogy nudge",
      options: ["Option A", "Option B", "Option C", "Option D"],
      correctIndex: 1,
      explanation: "First-principles WHY vs WITHOUT explanation.",
      distractorNotes: ["Why A tempts", "Why B wins", "Why C fails", "Why D fails"]
    }
  ]
};
```
