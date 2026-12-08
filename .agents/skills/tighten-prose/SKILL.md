---
name: tighten-prose
description: Deduplicate cross-section repetitions, tighten verbose Markdown prose to a target compression ratio, preserve fenced code blocks and tables verbatim, and audit claim retention. Invoke when asked to rework, condense, deduplicate, or tighten a long Markdown document.
---

# Tighten Prose & Deduplicate

Rework an existing Markdown document to eliminate cross-section repetition and tighten verbose phrasing while keeping concrete facts, numbers, code blocks, and Markdown tables intact.

## Inputs

- `input_file` (required): Path to the source Markdown document.
- `ratio` (optional, default `0.55`): Target prose word-count multiplier (e.g., `0.55` cuts roughly 45% of prose words).

If the user omits `input_file`, ask for the file path before proceeding.

## Workflow

### Step 1: Run the Deterministic Pipeline (`scripts/tighten.py`)

Locate `scripts/tighten.py` inside this skill's directory (`.agents/skills/tighten-prose/scripts/tighten.py` or `~/.gemini/skills/tighten-prose/scripts/tighten.py`) and run it against the target file:

```bash
python3 <skill-dir>/scripts/tighten.py "<input_file>" "<ratio>"
```

The script executes four isolated stages:
1. Extracts fenced code blocks and Markdown tables as `[[PRESERVED_N]]` placeholders before splitting on `##` headings.
2. Extracts atomic factual claims per section via isolated `agy -p` calls.
3. Deduplicates claims globally and assigns each unique claim to one owning section (`keep_claims`) while listing duplicates under `drop_duplicates`.
4. Rewrites each section in a fresh `agy -p` context window within the prose-only word budget, restores placeholders, writes `reworked.md`, and audits every `keep_claims` item.

### Step 2: Repair Flagged `[DROPPED]` or `[PARTIAL]` Claims

Check the command's exit code and audit output:

- **Exit code `0` with no `[DROPPED]` items:** Proceed to Step 3.
- **Exit code `1` or `[DROPPED]` / `[PARTIAL]` warnings:**
  1. Read the flagged section(s) in `reworked.md` and the corresponding source section in `<input_file>`.
  2. Edit only the flagged section(s) in `reworked.md` to restore each missing fact or concrete detail in terse, active prose.
  3. Do **not** alter fenced code blocks, Markdown tables, or unrelated sections, and do **not** re-introduce points assigned to other sections.
  4. Re-verify that every previously flagged claim is now present in `reworked.md`.

### Step 3: Fallback Pure-Subagent Mode (Only if Python Is Unavailable)

If `python3` or `scripts/tighten.py` cannot be executed in the current environment, replicate the pipeline using isolated subagents so prose never accumulates in the main TUI context window:

1. Read `<input_file>` and split on top-level `##` headings (ignoring `#` inside fenced code blocks).
2. Extract atomic claims per section and produce a global deduplication map (`keep_claims` vs. `drop_duplicates` per section).
3. Dispatch a separate subagent per section to rewrite only that section's prose within `orig_prose_words * ratio` words, keeping code blocks and tables verbatim.
4. Assemble `reworked.md` and dispatch a final verification subagent to audit every `keep_claims` entry against `reworked.md`.

## Output Format

Report the result concisely in the TUI:
- Output file path (`reworked.md`) and overall prose word reduction.
- Per-section word count delta (`before -> after`) and preserved block count.
- Claim coverage audit status (confirming zero dropped facts, or listing any repaired items).