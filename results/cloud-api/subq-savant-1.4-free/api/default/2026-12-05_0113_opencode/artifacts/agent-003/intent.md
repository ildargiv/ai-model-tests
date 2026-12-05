# AGENT-003 — Intent & Shot Analysis

- Source RAW (tester-recorded): `examples/06-night-bokeh/original.dng` from lightcraft-manual-skill
- Worked on: virtual copy 144 (of library photo 132), reset to neutral before editing
- LightCraft 0.22.0 via MCP; skill commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`

## 1) Intent

The subject is a night scene where warm bokeh lights float above a dark foreground under a deep sky. I want the viewer to feel the intimacy and warmth of the lights while still sensing the cool night around them, so I will emphasize the bokeh field as the emotional center, keep its highlights from burning out, and let the sky go quietly blue instead of murky grey-brown.

## 2) Shot analysis

- **Light sources**: many small warm artificial lights (bokeh discs) in the lower/mid frame; the sky is lit only by ambient blue-hour/night skylight. The scene is low-key with a large dynamic range between the bokeh highlights and the dark foreground.
- **White balance**: as shot 2915 K, tint −7. The neutral render is slightly warm/muddy overall (r−g +0.025, b−g −0.028); the sky reads grey rather than blue. I keep the warm lights warm but nudge the global WB to 3020 K/−5 and cool only the sky locally.
- **Dynamic range problem**: bokeh highlights are the brightest content (p99 ≈ 0.72) while much of the frame sits below 0.3 luma. Lifting shadows risks flattening the night; pushing highlights risks clipping the discs.
- **Distractions**: a busy, slightly muddy sky gradient at the top; no geometric distractions worth cropping.
- **What to protect**: the bokeh highlight cores (no clipping), the night mood (no daylight-style shadow lift), and the natural falloff into the corners.

Metrics of the neutral source preview (`source-144.jpg`, 1600×1198): luma_mean 0.296, p99 0.716, sat_mean 0.301, no low clipping.
