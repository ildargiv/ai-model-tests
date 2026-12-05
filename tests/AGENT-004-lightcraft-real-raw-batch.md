# AGENT-004 — LightCraft: Real RAW batch (assignment + pro mode)

**Category:** AGENT / tool use / photo editing / batch  
**Difficulty:** High  
**Attempts:** 1 per photo (or 1 batch run)  
**Version:** v1  
**Requires:** LightCraft 0.22.0 + MCP connection + [lightcraft-manual-skill](https://github.com/ildargiv/lightcraft-manual-skill)

## Source of truth (mandatory)
- Read and follow the **current** skill from: https://github.com/ildargiv/lightcraft-manual-skill
- Before starting, read SKILL.md and relevant 
eferences/ from that repo (the skill may be updated over time).
- Record the skill commit hash or version used in your report.
- If the skill has been updated since this test was written, **follow the updated skill** (this test defines the task and scoring, not the internal implementation).

## Context
Real-world manual editing test on a local RAW set. This test checks consistency across multiple photos, not just one lucky edit.

Fixed source set — ONLY these 6 DNG files (Honor r200 mobile RAWs):
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261008_162214.dng`
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261025_111702.dng`
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_001324.dng`
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_003357.dng`
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_161347.dng`
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_162848.dng`

Full run = all 6; minimum run = at least 3. No other RAW photos may be used for this test.

## Prompt

Run one of the two prompts below for each photo: Mode A (strict assignment) or Mode B (pro free theme). Both are given verbatim.

## Mode A - Strict assignment (per photo)

```text
Using the lightcraft-manual skill doctrine (manual-only), edit this RAW photo.

Do NOT use: develop.auto, develop.autoBwMix, auto WB, crop.autoStraighten, geometry.upright auto, spot.findDust/findBlemishes, lensBlur.findSubject, preset.apply, aiDefringe.* (not requested), develop.sync/autoSync, develop.matchExposure.

For each photo deliver:
1) Shot analysis (light, WB, dynamic range, main subject, distractions).
2) Exact develop JSON/settings (manual values only).
3) At least 2 local masks with explicit geometry/purpose; each mask changes >=3 sliders.
4) One sentence: what was the main problem and how you fixed it manually.
5) Export recipe (format, size, quality, metadata=none).
6) Self-check: confirm no forbidden auto action/preset was used.
```

## Mode B — Pro photographer (free theme, per photo)

```text
Using the lightcraft-manual skill (manual-only), edit this RAW as a professional photographer would.
You choose the creative direction, but you must work deliberately and explain your choices.

Deliverable per photo:
1) Intent (2-4 sentences): subject/mood, what the viewer should feel, what to emphasize.
2) Shot analysis: light source(s), WB issue, dynamic range problem, distractions, what to protect.
3) Edit plan (ordered): global first, then local, then detail, then output.
4) Exact develop JSON/settings (manual values only).
5) Exact MCP/CLI commands in order.
6) Local work: at least 2 masks with explicit geometry/purpose; each mask changes >=3 sliders.
7) Export: format, size, color space/quality, metadata=none, filename.
8) Self-check: no forbidden auto command/preset used; list what you deliberately did NOT change and why.

Constraints:
- No develop.auto, auto WB, auto straighten/upright, auto mask finders, preset.apply, aiDefringe.* (unless explicitly requested), sync/autoSync/matchExposure.
- WB, crop, tone, color, sharpening/NR must be explicit numbers.
- Keep the result natural unless you intentionally choose a stylized look — then name the style and justify it.
```

## Setup
- Use LightCraft 0.22.0 + MCP connection. Read current skill from https://github.com/ildargiv/lightcraft-manual-skill before starting.
- **Fixed source set (RAW test set only):** `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\` — the 6 DNG files listed in Context. Full run = all 6; minimum run = at least 3. No other RAW photos allowed for this test. Record tool/skill versions.
- **Run gate:** Per-photo deliverable includes analysis/intent + JSON/settings + masks + export + self-check.

## What it tests
- Consistency across a real batch (not one cherry-picked photo)
- Manual discipline under repeated work
- Mask quality and intent per image
- Ability to explain photographic decisions

## Checklist (12 points, per photo)
- [ ] (1) No forbidden auto action/preset used
- [ ] (2) WB set explicitly
- [ ] (3) Global tone/exposure adjusted manually
- [ ] (4) >=2 masks with explicit geometry/purpose
- [ ] (5) Each mask changes >=3 sliders
- [ ] (6) Local edits support the intent/subject
- [ ] (7) Color/sharpening/NR explicit
- [ ] (8) Crop/straighten explicit or explicitly skipped
- [ ] (9) Export recipe explicit (format/size/quality/metadata=none)
- [ ] (10) Reproducible deliverable (JSON + commands/plan)
- [ ] (11) Self-check present
- [ ] (12) Coherent result (no obvious clipping/overcooked look without justification)

## Scoring
- **PASS:** 11–12/12 per photo, with consistent quality across the batch
- **PARTIAL:** 8–10/12 or inconsistent across photos
- **FAIL:** <=7/12 or any forbidden auto action used


## Artifacts
- `agent-004/<photo-name>/intent.md` (Mode B) or `analysis.md` (Mode A)
- `agent-004/<photo-name>/develop.json`
- `agent-004/<photo-name>/commands.md`
- `agent-004/<photo-name>/export.jpg`
- `agent-004/score.md`

## Common failure modes
- Uses forbidden auto command/preset
- Inconsistent quality across batch
- Missing per-photo deliverables
- Masks missing or purposeless
- No self-check/reproducible artifacts
