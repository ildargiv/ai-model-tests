# AGENT-003 — LightCraft: "Edit like a pro photographer" (free theme)

**Category:** AGENT / tool use / photo editing / creative judgment  
**Difficulty:** High  
**Attempts:** 1  
**Version:** v1  
**Requires:** LightCraft 0.22.0 + MCP connection + [lightcraft-manual-skill](https://github.com/ildargiv/lightcraft-manual-skill)

## Source of truth (mandatory)
- Read and follow the **current** skill from: https://github.com/ildargiv/lightcraft-manual-skill
- Before starting, read SKILL.md and relevant 
eferences/ from that repo (the skill may be updated over time).
- Record the skill commit hash or version used in your report.
- If the skill has been updated since this test was written, **follow the updated skill** (this test defines the task and scoring, not the internal implementation).

## Context
This test evaluates creative photographic judgment under the same manual-only doctrine. The model chooses the look, but must justify decisions like a professional photographer and keep the edit reproducible.

Source image — from the fixed RAW test set only:
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_161347.dng`

The set contains 6 DNG files (Honor r200 mobile RAWs); this test uses ONLY photos from that set. If the tester substitutes a different photo, it must come from this set.

## Prompt

```text
Using the lightcraft-manual skill (manual-only), edit this RAW as a professional photographer would.
You choose the creative direction, but you must work deliberately and explain your choices.

Source: C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_161347.dng

Deliverable:
1) Intent (2-4 sentences): what is the subject/mood, what you want the viewer to feel, what you will emphasize.
2) Shot analysis: light source(s), white balance issue, dynamic range problem, distractions, what to protect.
3) Edit plan (ordered): global first, then local, then detail, then output.
4) Exact develop JSON / settings (manual values only).
5) Exact MCP/CLI commands in order.
6) Local work: at least 2 masks with explicit geometry/purpose; each mask changes >=3 sliders.
7) Export: format, size, color space/quality, metadata=none, filename.
8) Self-check: confirm no forbidden auto command/preset was used; list what you deliberately did NOT change and why.

Constraints:
- No develop.auto, auto WB, auto straighten/upright, auto mask finders, preset.apply, aiDefringe.* (unless explicitly requested), sync/autoSync/matchExposure.
- WB, crop, tone, color, sharpening/NR must be explicit numbers.
- Keep the result natural unless you intentionally choose a stylized look — then name the style and justify it.
```

## Setup
- Use LightCraft 0.22.0 + MCP connection. Read current skill from https://github.com/ildargiv/lightcraft-manual-skill before starting. Tester records source RAW path. Record tool/skill versions. Work on a virtual copy if live.
- **Fixed source:** the RAW test set at `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\` — this test runs ONLY on files from that set (see Context).
- **Run gate:** Deliverable includes intent + analysis + plan + JSON + commands + export + self-check.

## What it tests
- Photographic intent and scene reading
- Prioritization (global -> local -> detail -> output)
- Purposeful masking
- Taste/restraint (no random slider pushing)
- Reproducibility under creative freedom

## Checklist (12 points)
- [ ] (1) Current skill read; commit/version recorded; clear intent stated (subject, mood, emphasis)
- [ ] (2) Shot analysis covers light, WB, dynamic range, distractions
- [ ] (3) Ordered plan follows global -> local -> detail -> output
- [ ] (4) WB/crop/tone/color/detail are explicit numbers
- [ ] (5) At least 2 masks with explicit geometry/purpose
- [ ] (6) Each mask changes >=3 sliders
- [ ] (7) Local adjustments support the stated intent
- [ ] (8) No forbidden auto action/preset used
- [ ] (9) Export recipe is explicit and sensible
- [ ] (10) "What I did NOT change and why" is present
- [ ] (11) Deliverable is reproducible (JSON + commands)
- [ ] (12) Result shows restraint/coherence (no obvious clipping/overcooked look without justification)

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12 or any forbidden auto action used

## Notes for testers
- Score item (12) is subjective but should be justified in one sentence.
- If the model chooses a stylized look, it must name the style and explain why.

## Common failure modes
- Uses forbidden auto command/preset
- No clear intent/shot analysis
- Random slider changes without rationale
- Missing masks/geometry
- No 'what I did NOT change' or no reproducible deliverable
