# AGENT-003 — Self-check

## Forbidden auto commands / presets check

| Forbidden item | Used? |
|---|---|
| `develop.auto` | No |
| `develop.autoBwMix` | No |
| Auto white balance | No — WB set explicitly to 3020 K / −5 |
| Auto straighten / `crop.autoStraighten` / `geometry.upright` auto | No — `upright` stays `"off"`, angle 0 |
| Auto mask finders (subject/sky finder) | No — both masks are hand-built geometry |
| `preset.apply` | No |
| `aiDefringe.*` | No |
| `develop.sync` / `autoSync` / `matchExposure` | No |

Every WB, tone, color, mask and detail value is an explicit number. Crop was left at the full frame (rect 0,0→1,1) with angle 0.

## What I deliberately did NOT change, and why

- **Crop / geometry** (rect full frame, angle 0, upright off): there is no horizon or architectural line that needs straightening, and no distracting edge content worth cropping; changing geometry would only lose pixels.
- **Curves** (master/R/G/B empty): the tone sliders plus grading already shape the contrast, and a curve would duplicate that work.
- **Saturation** (`color.saturation` 0): I used vibrance (+12) instead, which protects already-saturated bokeh lights from clipping while lifting the muted sky.
- **Grain** (0): the night sky is already noisy after the shadow lift; adding grain would only mask detail.
- **Spots / red-eye / point colors**: none needed; there is no dust or blemish visible at this size, and no faces.
- **Lens blur**: this is real optical bokeh, not a blur to be simulated; adding lens blur would fight the actual out-of-focus rendering.
- **Lens profile/correction** left at defaults (no distortion/CA correction): the frame shows no visible geometric distortion or fringing worth correcting.
- **Color noise reduction** left at the raw default 25 (not raised further): raising it would smear the bokeh color transitions.
- **HDR headroom**: not used; this is a low-key SDR-intent edit and I wanted a normal SDR rendition.
- **Sharpening** kept moderate (45 with masking 45) rather than aggressive: night highlights and noise punish over-sharpening.

## Style statement (item 12 justification)

The look is a **warm intimate night bokeh** style: elevated saturation and warmth in the light field with a cooled sky. It is intentional, named, and justified by the intent above. Measured on the edited preview (1600×1198): luma_mean 0.303 (source 0.296), p99 0.757 (source 0.716), highlight clipping 0.17 %, low clipping 0.02 % — no burned highlights and no crushed blacks.
