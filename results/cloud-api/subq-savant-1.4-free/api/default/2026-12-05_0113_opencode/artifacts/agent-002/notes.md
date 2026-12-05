# AGENT-002 — Notes (scored)

## Run facts
- Test: AGENT-002 LightCraft HDR River, v1, 10-point checklist
- Skill: `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Tool: LightCraft 0.22.0 via MCP, connect mode
- Source: `examples/01-river-hdr/original.dng` → library photo 90 → **virtual copy 143** (neutral; originals untouched)
- Attempts: **1** (single-attempt policy). One preview render for quantitative validation; no edits rolled back or retried.
- Artifacts: `plan.md`, `develop.json`, `commands.md`, `self-check.md`, `preview.jpg`, `export-hdr-gainmap.jpg` (4080×3056, 5 187 805 B), `export-sdr.jpg` (4080×3056, 4 626 574 B), `source-143.jpg`

## Checklist score
(1) skill read + HDR enabled + maxEv ✓ · (2) sdrWhites/maxEv/sdrBrightness manual ✓ ·
(3) sky gradient geometry ✓ · (4) sky ≥3 sliders (5) ✓ · (5) foreground ≥3 sliders (5) ✓ ·
(6) water natural + explicit vibrance/sat ✓ · (7) clarity/texture/dehaze explicit ✓ ·
(8) HDR export + gain-map options noted ✓ · (9) HDR exposure explanation ✓ ·
(10) no forbidden auto + reproducible ✓

**Score: 10/10 → PASS** (threshold: PASS 9–10)

## Failure modes
None of the listed failure modes occurred: no forbidden auto command, HDR controls set
explicitly, both masks present with explicit geometry and ≥3 local adjustments, HDR export and
gain-map note delivered, exposure explanation included.

## Observations / quirks
- Current LightCraft has no `hdrSdrWhite` / `maxBrightness` sliders (older test naming):
  equivalents are `hdr.sdrWhites` and `hdr.maxEv`. Documented in `commands.md` and `self-check.md`.
- `render_preview` is always SDR; HDR headroom is only checkable in the export. Verified the
  ISO 21496-1 gain map by the `hdrgm` marker in the HDR JPEG (absent in the SDR JPEG).
- The 10-point test checklist provided the ground truth for scoring; the full canonical develop
  state was read back with `get_develop` and saved as `develop.json`.
