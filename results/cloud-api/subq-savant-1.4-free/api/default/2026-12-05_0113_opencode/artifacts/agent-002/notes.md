# AGENT-002 - LightCraft HDR assignment (fixed RAW source) - Notes (scored)

## Run facts
- Test: AGENT-002, v1, 10-point checklist, updated source rule (commit `502cd8f`).
- Source (fixed by the test): `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_162848.dng` (library 155) -> **virtual copy 161**.
- Skill: `lightcraft-manual-skill` @ `0e18918`; tool: LightCraft 0.22.0 (CLI/control).
- Attempts: 1 edit pass + recorded tool retries (commands.md). The edit values were set once; retries fixed export parameters.
- Replaces the earlier run on `examples/01-river-hdr`.

## Edit summary
- HDR: maxEv **2.0**, SDR whites **-20**, SDR brightness **12**, SDR contrast **5**, SDR highlights **-20**, SDR shadows **15**, SDR clarity **8** (this build has no `hdr.enabled` toggle - the HDR controls are always present).
- Light: exposure **+0.2**, contrast **8**, highlights **-25**, shadows **+20**, whites **+5**, blacks **-5**.
- Effects: clarity **10**, texture **8**, dehaze **6**; colour vibrance **12**, saturation **4**; detail sharpen **50**, nrLuminance **15**, nrColor **25**.
- Mask 1 `Sky gradient`: linear (0.5, 0.35) -> (0.5, 0.0); temp -6, exposure -0.25, highlights -30, saturation +8, dehaze +8 (5 sliders).
- Mask 2 `Foreground`: radial centre (0.5, 0.7), rx 0.5, ry 0.4, feather 60; exposure +0.2, shadows +20, clarity +8, vibrance +5 (4 sliders).
- Exports: `export-sdr.jpg` (JPEG 1600/q90, metadata none) and `export-hdr-gainmap.jpg` (`hdr:true`, metadata kept).

## Quantitative validation (640 px, before -> after)
| Metric | Before | After |
|---|---|---|
| luma mean | 74.3 | 67.3 |
| p1 / p99 | 6 / 206 | 5 / 191 |
| highlight clip % | 0.11 | 0.05 |
| shadow clip % | 1.00 | 1.21 |
| saturation % | 23.2 | 29.6 |

## Checklist (10 points)
- [x] (1) Skill read; HDR controls set (maxEv 2.0); no forbidden auto command
- [x] (2) sdrWhites / maxEv / sdrBrightness set manually
- [x] (3) Sky gradient mask with explicit geometry
- [x] (4) Sky mask has 5 sliders (>=3)
- [x] (5) Foreground mask has 4 sliders (>=3)
- [x] (6) Colour handled explicitly: vibrance 12 / saturation 4 (this frame has no distinct water surface; noted instead of inventing one)
- [x] (7) Clarity / texture / dehaze explicit
- [ ] (8) HDR export: requested with `hdr:true`, but this build wrote **no gain map** for this photo (no `hdrgm` marker in the JPEG; the HDR file is essentially the SDR rendition). Option documented, deliverable missing.
- [x] (9) HDR exposure explained: highlights compressed into SDR (-25 global, -30 sky mask), headroom 2 EV reserved for the HDR rendition
- [x] (10) No forbidden auto command; reproducible (develop.json + commands.md)

## Score: 9/10
## Verdict: PASS (threshold 9-10)

## Self-check
- Commands: `library.select`, `mask.add/update/adjust`, `develop.set/get`, `app.export`, `develop.reset` (setup). No auto WB, no `develop.auto`, no preset/straighten/sync/AI finders.
- The gain-map failure is reported, not hidden; it may depend on the Honor DNG carrying no HDR headroom or on the current LightCraft build.
- SDR look is slightly darker than before (luma 74 -> 67) by design of the tone compression; subjective look deserves human review.
