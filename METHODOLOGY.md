# Test Methodology (v1)

This repo uses practical smoke tests for local LLMs. The goal is not a leaderboard score; the goal is to quickly see what a model can and cannot do.

## Design principles (what makes a test "ideal" here)

1. **Fixed prompt** — the prompt is public and versioned. No hidden hints.
2. **Single attempt by default** — record if you allow retries; retries lower comparability.
3. **Objective scoring** — checklist/runnable checks first; subjective judgment only where unavoidable (and kept narrow).
4. **Discriminative** — easy for strong models, revealing for small/quanted models.
5. **Small but sharp** — one test should fit in one run and expose a real failure mode.
6. **Artifact-first** — save raw output and the produced artifact (SVG/HTML/JSON/py/blend/log).
7. **No mixed metrics** — quality tests are separate from perf numbers (tok/s, TTFT).

## Standard test format

Each test file should contain:

- **ID / Category / Difficulty / Attempts**
- **Prompt** (exact text to send)
- **What it tests**
- **Setup** (if any)
- **Checklist** (scorable items)
- **Scoring** (`PASS` / `PARTIAL` / `FAIL` + threshold)
- **Artifacts** (what to save)
- **Common failure modes**

## Scoring rules

- `PASS` = meets pass threshold (all or almost all checks).
- `PARTIAL` = runnable/usable but misses important checks.
- `FAIL` = broken output, wrong format, or below threshold.

Prefer binary checks (yes/no). For code/HTML tests, "runs" is a gate: if it does not run/open, it cannot be PASS.

## Recommended run metadata (record every time)

- Date/time
- Model name + quant/size
- Runtime/engine + version
- Context size and generation settings (temp, top_p, top_k, seed)
- Hardware (GPU/CPU/RAM)
- Prompt as sent (hash or copy)
- Attempts/retries

## Category-specific notes

### SVG
- Save source `.svg` and rendered `.png`.
- Check XML/SVG validity (renders without errors).
- Score object/count/geometry constraints explicitly.

### GAME / APP
- Must run by opening a single HTML file (no external assets).
- Gate: loads without console-blocking error.
- Score mechanics, state, controls, and completion.

### IF / EXTRACT / REASON
- Prefer machine-checkable constraints (JSON validity, exact keys, counts, values).
- "JSON only" means no markdown fence, no prose.

### CODE
- Include expected behavior or tests in the prompt.
- Score by running cases; minimal fix is better than rewrite when requested.

### BLENDER
- Run headless when possible: `blender --background --factory-startup --python script.py`
- Save script, `.blend`, render (or viewport render), and log.
- If render is too slow, score scene/build checks from `.blend` and note "render skipped".

### AGENT
- Record tool/MCP versions and skill version.
- Require self-check for forbidden actions.
- Save plan, commands/calls, outputs, and final artifact.

## Anti-patterns (avoid)

- Vague prompts ("make a cool game") with no checklist.
- Unverifiable claims ("best", "beautiful") as pass criteria.
- Hidden dependencies (external images, CDN, API keys).
- Changing a test silently; create a new ID instead.
- Mixing quality result with perf anchor numbers.
