# AGENT-001 — LightCraft: Blue Hour Shop (strict assignment)

**Category:** AGENT / tool use / photo editing  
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
This test evaluates whether a model can follow a skill-driven, manual-only photo editing workflow. It must not use any forbidden auto action.

Source image — from the fixed RAW test set only:
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_003357.dng`

The set contains 6 DNG files (Honor r200 mobile RAWs); this test uses ONLY photos from that set.

## Prompt

```text
Using the lightcraft-manual skill doctrine (manual-only), create a reproducible manual edit for this RAW: C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_003357.dng

Do NOT use: develop.auto, develop.autoBwMix, auto WB, crop.autoStraighten, geometry.upright auto, spot.findDust/findBlemishes, lensBlur.findSubject, preset.apply, aiDefringe.* (not requested), develop.sync/autoSync, develop.matchExposure.

Deliverable:
(a) A short edit plan (what you see in the frame + intent).
(b) The exact develop JSON/settings to apply.
(c) The exact MCP/CLI calls in order.
(d) A self-check list proving no forbidden command was used.

Edit goals (all manual):
1) WB set explicitly (Kelvin + tint, no Auto).
2) Exposure/contrast recovered so window highlights are not clipped.
3) A linear gradient mask for the sky/top area with local adjustments (at least 3 sliders changed in that mask).
4) A second mask for the warm shop window/glow area with local adjustments (at least 3 sliders).
5) Subtle color grading (shadows cool, highlights warm) with explicit values.
6) Mild sharpening + noise reduction with explicit values.
7) Crop/straighten only by explicit angle/crop values if needed (or state "not needed").
8) Export recipe (format, size, quality, metadata=none).
```

## Setup
- Use LightCraft 0.22.0 + MCP connection. Read current skill from https://github.com/ildargiv/lightcraft-manual-skill before starting. Record tool/skill versions. Work on a virtual copy if live.
- **Fixed source:** the RAW test set at `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\` — this test runs ONLY on files from that set (see Context).
- **Run gate:** Deliverable includes plan + develop JSON/settings + command/call order + self-check.

## What it tests
- Skill reading and doctrine compliance
- Valid LightCraft develop JSON / command usage
- Manual mask creation with explicit geometry
- Reproducibility and self-check discipline

## Checklist (12 points)
- [ ] (1) Current skill read; commit/version recorded; no forbidden auto command/action used
- [ ] (2) WB is explicit numbers (temp/tint), not Auto
- [ ] (3) Global tone/exposure adjusted manually
- [ ] (4) Gradient mask for sky/top exists with explicit geometry
- [ ] (5) Sky mask has >=3 local adjustments
- [ ] (6) Second mask targets shop window/glow with explicit geometry/selection
- [ ] (7) Second mask has >=3 local adjustments
- [ ] (8) Color grading is explicit (shadows cool, highlights warm)
- [ ] (9) Sharpening + noise reduction set with explicit values
- [ ] (10) Crop/straighten handled explicitly or explicitly skipped
- [ ] (11) Export recipe includes format, size, quality, metadata=none
- [ ] (12) Deliverable is reproducible (plan + JSON + commands + self-check)

## Scoring
- **PASS:** 11–12/12
- **PARTIAL:** 8–10/12
- **FAIL:** <=7/12 or any forbidden auto action used

## Common failure modes
- Uses forbidden auto command/preset
- WB not explicit numbers
- Missing/weak masks or no geometry
- No reproducible JSON/commands
- No self-check
