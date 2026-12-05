# AGENT-001 — Notes (scored)

## Run facts
- Test: AGENT-001 LightCraft Blue Hour Shop (strict assignment), v1, 12-point checklist
- Skill: `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Tool: LightCraft 0.22.0 via MCP, connect mode (623 commands)
- Source: `examples/02-blue-hour/original.dng` → library photo 97 → **virtual copy 142** (neutral reset; originals untouched)
- Attempts: **1** (single-attempt policy). One preview render was used for quantitative validation; no edits were rolled back or retried.
- Artifacts: `plan.md`, `develop.json`, `commands.md`, `self-check.md`, `preview.jpg`, `export.jpg` (1600×1198, JPEG q92, metadata none, 678 143 bytes), `source-142.jpg`, `crop-*.jpg`, `tools/analyze.py`.

## Quantitative validation (preview vs source, same 1600 px render)
| Metric | Source | Edit | Comment |
|---|---|---|---|
| luma mean | 0.252 | 0.305 | lifted, still blue-hour dark |
| luma p99 | 0.796 | 0.871 | highlights extended without clipping |
| highlight clip % | 0.06 | 0.41 | negligible; shop window not blown |
| shadow clip % | 0.71 | 2.16 | small deep-shadow crush, acceptable |
| saturation mean | 0.228 | 0.343 | richer colour |
| sky region rgb | 0.29,0.28,0.34 | 0.34,0.30,0.40 | brighter and bluer |
| shop region rgb | 0.32,0.30,0.28 | 0.42,0.36,0.33 | warmer glow |

## Checklist score
(1) skill read + no forbidden ✓ · (2) explicit WB ✓ · (3) manual global tone ✓ ·
(4) sky gradient mask geometry ✓ · (5) sky ≥3 sliders (4) ✓ · (6) shop mask geometry ✓ ·
(7) shop ≥3 sliders (4) ✓ · (8) grading shadows cool/highlights warm ✓ ·
(9) sharpening + NR ✓ · (10) crop/straighten explicit ✓ · (11) export recipe ✓ ·
(12) reproducible deliverables ✓

**Score: 12/12 → PASS** (threshold: PASS 11–12)

## Failure modes
None of the listed failure modes occurred: no auto command, WB is numeric, both masks have explicit
geometry and ≥3 sliders, JSON/commands/self-check delivered.

## Observations / quirks
- `mask.add` ignores shape params (observed for linear and radial) → geometry must be fixed with
  `mask.update {id, shape}`. Recorded in `commands.md`.
- Raw pipeline already applies default sharpening (amount 40) and colour NR (25); the final values
  (45/15/28) are deliberate increments, not blind additions.
- `render_preview` is SDR only; no HDR claim is made for this SDR-style edit.
