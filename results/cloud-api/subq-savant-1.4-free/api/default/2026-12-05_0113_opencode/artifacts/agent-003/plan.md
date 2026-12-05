# AGENT-003 — Edit plan (ordered)

Doctrine: manual-only. Global first, then local, then detail, then output. All values are explicit numbers; no auto command, preset, auto WB, upright/straighten, auto mask finder, aiDefringe, sync or matchExposure is used.

## Stage 1 — Global

1. Read the neutral state with `get_develop` (as-shot WB 2915 K/−7, exposure 0, default raw sharpening 40 / color NR 25).
2. White balance: `wb.temp` 3020 K, `wb.tint` −5 (keep the lights warm, clean the greenish cast; no auto WB).
3. Tone: `light.exposure` +0.25, `contrast` +12, `highlights` −30, `shadows` +25, `whites` +8, `blacks` −12 (open the night without turning it into daylight; pull highlights down before any lift).
4. Color: `color.vibrance` +12, `effects.texture` +5, `clarity` +6, `dehaze` +4.
5. HSL: `mixer.blue.sat` +10 / `lum` −5 (sky depth), `mixer.orange.sat` +8 / `lum` +5 (warm lights), `mixer.yellow.sat` +5.
6. Color grading: `grading.balance` −10, `blending` 55; shadows hue 225 / sat 14 / lum −4; highlights hue 40 / sat 10 / lum +3; midtones hue 30 / sat 4.
7. Vignette: `vignette.amount` −15, `feather` 60, `midpoint` 55, `highlights` +10 (subtle corner falloff, protected highlights).

## Stage 2 — Local (2 masks)

8. Mask 1 “night sky gradient” — linear mask from top-center (0.5, 0) to (0.5, 0.40): `exposure` −0.2, `temp` −12, `highlights` −12, `saturation` +8, `dehaze` +5. Purpose: cool and deepen only the sky, not the lights.
9. Mask 2 “bokeh glow” — radial mask centered at (0.5, 0.78), rx 0.42, ry 0.28, angle 0, feather 60, not inverted: `exposure` +0.2, `temp` +10, `clarity` +8, `texture` +8, `highlights` −15, `saturation` +10. Purpose: make the bokeh field the warm focal point while holding its highlights back.

Note: `mask.update` is used to set the geometry, because `mask.add` does not apply shape parameters.

## Stage 3 — Detail

10. Sharpening: `detail.sharpenAmount` 45, `sharpenMasking` 45, `sharpenDetail` 30.
11. Noise reduction: `detail.nrLuminance` 20, `detail.nrColor` 25 (color NR already at the raw default 25; luminance NR added for the lifted night shadows).

## Stage 4 — Output

12. Validate the edited preview against the source metrics (no clipping, intent supported).
13. `get_develop` for the final JSON; export JPEG, longEdge 3000, quality 92, metadata none, naming `export`.
