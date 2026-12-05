# AGENT-003 — Notes & score

- Test: `AGENT-003-lightcraft-pro-free.md` (12-point checklist, PASS at 11–12)
- Source RAW: `examples/06-night-bokeh/original.dng` (lightcraft-manual-skill)
- Worked on: virtual copy 144 (of library photo 132), neutral reset before edit
- Skill commit: `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Tool: LightCraft 0.22.0 via MCP
- Attempts: 1 pass, then validation. No edit retries. (`mask.update` after `mask.add` is the documented geometry workflow, not a retry.)

## Checklist

- [x] (1) Current skill read; commit recorded; clear intent stated (subject, mood, emphasis) — `intent.md`, this file.
- [x] (2) Shot analysis covers light, WB, dynamic range, distractions, what to protect — `intent.md` §2.
- [x] (3) Ordered plan follows global → local → detail → output — `plan.md` stages 1–4.
- [x] (4) WB/crop/tone/color/detail are explicit numbers — WB 3020/−5; crop untouched with reason; tone/color/detail all numeric in `develop.json`.
- [x] (5) At least 2 masks with explicit geometry/purpose — linear sky (0.5,0)→(0.5,0.4); radial bokeh (0.5,0.78) rx .42 ry .28 feather 60.
- [x] (6) Each mask changes ≥3 sliders — mask 1: exposure, temp, highlights, saturation, dehaze (5); mask 2: exposure, temp, highlights, saturation, clarity, texture (6).
- [x] (7) Local adjustments support the stated intent — sky cooled/deepened, bokeh warmed/held back.
- [x] (8) No forbidden auto action/preset used — table in `self-check.md`.
- [x] (9) Export recipe is explicit and sensible — JPEG, longEdge 3000, quality 92, sRGB, metadata none, `export.jpg`.
- [x] (10) “What I did NOT change and why” is present — `self-check.md`.
- [x] (11) Deliverable is reproducible (JSON + commands) — `develop.json` (verbatim `get_develop`) + `commands.md` (ordered calls).
- [x] (12) Result shows restraint/coherence, no obvious clipping/overcooked look without justification — named style “warm intimate night bokeh”; preview p99 0.757, high clip 0.17 %, low clip 0.02 %; saturation lift is intentional and justified.

## Score: 12/12 → PASS

Item 12 is subjective; justification: the warm/cool split is deliberate and reads as a coherent night look, and the measured clipping is negligible.

## Failure modes

None observed. (Forbidden auto command: none. Missing masks: none. Non-reproducible deliverable: none.)
