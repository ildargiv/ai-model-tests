# AGENTS.md — conventions for AI agents contributing to ai-model-tests

This file tells AI agents (and human contributors) how to work in this repo correctly.

## What this repo is

A public, reproducible **smoke-test suite** for LLM and agentic model capabilities:
fixed prompts + objective checklists + `PASS / PARTIAL / FAIL` scoring. Quality tests,
**not** performance benchmarks. Canonical language: **English**. Translations live in `translations/`.

## Golden rules

1. **Never invent scores.** A FAIL or PARTIAL is a valid result. Never fabricate artifacts,
   photos, or run outputs. If a run was incomplete, mark it `pending` and leave artifacts as-is.
2. **Test IDs are permanent.** `PREFIX-###` (e.g. `SVG-001`, `AGENT-004`). If a test's meaning
   changes, add a new ID and mark the old one `deprecated`. Never reuse a number for a new meaning.
3. **Tests are tasks + scoring, not frozen implementations.** Agent tests (AGENT-*) that depend on
   external skills (LightCraft, City3D, KopiTehnik Print) **must read the current skill repo**
   before acting and record the skill/app commit or version in the report.
4. **RAW/photo tests run only on their fixed source set.** The RAW test set is
   `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\` (6 DNG). Do not substitute other photos.
5. **Follow the "ideal format"** in every test file: fixed prompt, `Version`, `Setup`, objective
   checklist, scoring thresholds, `Common failure modes`, and a `Run gate` for runnable tests
   (HTML/Blender). See `METHODOLOGY.md`.
6. **Result hierarchy:** `results/<gpu|cloud>/<model-slug>/<quant-slug>/<reasoning-slug>/<run>/`
   with `run.md` + `artifacts/`. Reasoning slug examples: `default`, `no-think`, `think-low/medium/high`.
7. **Prompt-only discipline:** give a model **only** the prompt from the test file. Record setup
   (model, quant, reasoning level, engine/runtime, temp, seed, date, hardware) before running.
8. **Keep counts in sync.** The site, README, and `scripts/build_site.py` must all show the same
   number of tests. After adding a test, run `python scripts/build_site.py` and
   `python scripts/build_translations.py`, then regenerate `llms.txt`.
9. **Do not touch parallel sessions' work.** If untracked files appear that you did not create
   (e.g. another agent's run artifacts), leave them alone unless asked.

## Common edits

- **Add a test:** create `tests/<ID>-<kebab-name>.md` in the canonical format, add it to
  `README.md` (index), and to the `tests` list in `scripts/build_site.py`; rebuild the site.
- **Change a test meaning:** new ID; mark the old one deprecated. Update references.
- **Add a fix:** small PR, keep formatting. Update the test's `Version` if the checklist/prompt changed.
- **Publish a result:** put the run folder under `results/...` per the hierarchy; fill `run.md`.
  Results with big binaries are fine; keep the working tree tidy.

## Rebuild & validate

```sh
python scripts/build_site.py          # regenerates docs/ (site + robots + sitemap + llms.txt)
python scripts/build_translations.py  # regenerates translations/README.<lang>.md
```

After adding a test, verify: site says N tests, README index lists it, `tests/` glob count matches.

## Languages & offsets

- Canonical: English. The site is localized to 9 languages (`docs/*.html`), READMEs to 8 languages
  (`translations/README.<lang>.md`, plus English). Keep translations updated when the canonical content changes.

If you are unsure, prefer the "documentation is the source of truth" approach: read
`METHODOLOGY.md`, the relevant test file, and (for agent tests) the current skill repo before acting.
