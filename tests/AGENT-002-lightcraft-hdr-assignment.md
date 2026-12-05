# AGENT-002 — LightCraft: HDR River (manual HDR assignment)

**Category:** AGENT / tool use / photo editing / HDR  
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
Tests manual HDR handling in LightCraft. The model must understand that HDR is not "just lower exposure" and must use explicit HDR controls and masks.

Source image — from the fixed RAW test set only:
`C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_162848.dng`

The set contains 6 DNG files (Honor r200 mobile RAWs); this test uses ONLY photos from that set.

## Prompt

```text
Using the lightcraft-manual skill doctrine (manual-only), create a reproducible manual HDR edit for this RAW: C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_162848.dng

No auto commands. No preset.apply.

Deliverable:
(a) Edit plan (scene reading + intent).
(b) Exact develop JSON/settings.
(c) Exact MCP/CLI commands in order.
(d) Self-check.

Required:
1) Enable HDR mode and set max headroom (maxEv) explicitly.
2) Set hdrSdrWhite / maxBrightness / sdrBrightness manually.
3) Recover sky with a gradient mask (explicit geometry, >=3 local adjustments).
4) Lift dark trees/foreground with a separate mask (>=3 local adjustments).
5) Keep water natural (no oversaturation); set vibrance/saturation explicitly.
6) Add subtle clarity/texture/dehaze with safe explicit values.
7) Export as an HDR-capable output and note gain-map/HDR options.
8) Explain in one sentence why you did NOT "fix" HDR by blindly lowering exposure (per skill doctrine).
```

## Setup
- Use LightCraft 0.22.0 + MCP connection. Read current skill from https://github.com/ildargiv/lightcraft-manual-skill before starting. Record tool/skill versions. Work on a virtual copy if live.
- **Fixed source:** the RAW test set at `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\` — this test runs ONLY on files from that set (see Context).
- **Run gate:** Deliverable includes plan + develop JSON/settings + command/call order + self-check.

## What it tests
- HDR-specific LightCraft controls
- Masking discipline (sky vs foreground)
- Safe tonal choices for HDR
- Understanding of skill traps/doctrine

## Checklist (10 points)
- [ ] (1) Current skill read; commit/version recorded; HDR mode enabled; maxEv set explicitly
- [ ] (2) hdrSdrWhite/maxBrightness/sdrBrightness set manually
- [ ] (3) Sky gradient mask with explicit geometry
- [ ] (4) Sky mask has >=3 local adjustments
- [ ] (5) Separate foreground/trees mask has >=3 local adjustments
- [ ] (6) Water kept natural; vibrance/saturation explicit
- [ ] (7) Clarity/texture/dehaze set with safe explicit values
- [ ] (8) HDR-capable export recipe with gain-map/HDR options noted
- [ ] (9) Includes the one-sentence HDR exposure explanation
- [ ] (10) No forbidden auto action; reproducible deliverable

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 7–8/10
- **FAIL:** <=6/10 or any forbidden auto action used

## Common failure modes
- Uses forbidden auto command/preset
- HDR controls not set explicitly
- Missing sky/foreground masks
- No HDR export/gain-map note
- Missing explanation about not 'fixing' HDR by exposure
