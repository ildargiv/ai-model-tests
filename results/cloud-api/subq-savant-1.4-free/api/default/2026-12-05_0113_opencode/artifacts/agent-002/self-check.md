# AGENT-002 — Self-check

Skill commit: `lightcraft-manual-skill` @ `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
Tool: LightCraft 0.22.0 via MCP (connect mode).

## Quantitative validation (1600 px SDR preview vs source render)

| Metric | Source 143 | Edit | Comment |
|---|---|---|---|
| luma mean | 0.352 | 0.318 | slightly darker overall |
| luma p50 (median) | 0.283 | 0.282 | midtones unchanged — the curve works at the extremes |
| luma p99 | 0.794 | 0.704 | highlights compressed → HDR headroom, no clipping |
| highlight clip % | 0.0 | 0.0 | no blown highlights |
| shadow clip % | 0.0 | 0.26 | slight crush in the vignetted bottom-right corner (2 % of that cell) |
| saturation mean | 0.263 | 0.361 | richer colour; water not pushed via HSL |
| sky region (top-left) | 0.55,0.67,0.81 | 0.42,0.55,0.68 | held back, still blue |
| trees region (mid-left) | 0.35,0.31,0.26 | 0.40,0.34,0.28 | lifted, warmer |

Gain-map verification: `hdrgm` marker present in `export-hdr-gainmap.jpg`, absent in `export-sdr.jpg`.
ffprobe on the base stream: `yuvj444p`, 8-bit (expected — the gain map lives in the JPEG APP segment,
so the base stream is plain SDR).

## Checklist (10 points)

- [x] **(1)** Current skill read; commit `0e18918…` recorded; HDR mode enabled (`develop.hdr {enabled:true}`); `maxEv 3.5` set explicitly. ✓
- [x] **(2)** SDR-white / headroom / brightness set manually: `hdr.maxEv 3.5` (= maxBrightness/headroom), `hdr.sdrWhites 10` (= hdrSdrWhite in current naming), `hdr.sdrBrightness 8`, plus sdrContrast 12, sdrHighlights −30, sdrShadows 25, sdrClarity 12. ✓
- [x] **(3)** Sky gradient mask with explicit geometry: linear, start (0.5, 0) → end (0.5, 0.45). ✓
- [x] **(4)** Sky mask ≥3 local adjustments: exposure −0.3, dehaze 8, temp −8, saturation 6, highlights −15 (5). ✓
- [x] **(5)** Separate trees/foreground mask ≥3 local adjustments: radial centre (0.2, 0.42), rx 0.28, ry 0.30, feather 55; exposure 0.3, shadows 20, clarity 10, texture 8, temp 10 (5). ✓
- [x] **(6)** Water kept natural; vibrance/saturation explicit: vibrance 18, saturation 2; no HSL blue/aqua push; no saturation on any water mask. ✓
- [x] **(7)** Clarity/texture/dehaze with safe explicit values: clarity 12, texture 8, dehaze 8 (plus sdrClarity 12). ✓
- [x] **(8)** HDR-capable export recipe with gain-map/HDR options noted: `export {hdr:true, format:"jpeg"}` → ISO 21496-1 gain map (verified); AVIF 10-bit PQ/HLG, PNG/JXL 16-bit Rec.2020 PQ, TIFF 32-bit float noted in `commands.md`. ✓
- [x] **(9)** One-sentence HDR exposure explanation: see below. ✓
- [x] **(10)** No forbidden auto action (no develop.auto, auto WB, preset.apply, crop.autoStraighten, upright auto, findDust/findBlemishes, findSubject, sync/autoSync, matchExposure); reproducible via `develop.json` + `commands.md`. ✓

## (9) Why I did NOT "fix" HDR by blindly lowering exposure

Because `render_preview` is SDR-only, lowering exposure would just darken the visible SDR
rendition and crush the trees and water shadows while the HDR highlights above SDR white stay
invisible either way; instead I enabled HDR with an explicit `maxEv 3.5` headroom, tuned the
separate SDR rendition controls so the preview looks finished, and did the tonal work locally
with a sky mask and a foreground mask rather than one global exposure cut.

## Honest weaknesses

- Vignette −12 + blacks −15 cause a small shadow crush in the bottom-right corner (0.26 % of the
  frame). Kept deliberately: the vignette is part of the look, and no detail of the subject sits there.
- HDR headroom is only verifiable in the exported gain-map file, not in the SDR preview.

**Self-assessment: 10/10 → PASS** (threshold: PASS 9–10).
