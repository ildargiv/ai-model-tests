# Commands executed (in order)

Photo IMG_20261115_003357.dng, virtual copy 160, source from the fixed RAW test set.

| # | command | params |
|---|---|---|
| 1 | `library.select` | `{"ids": [160], "active": 160}` |
| 2 | `mask.add` | `{"kind": "linear", "name": "Top gradient (ceiling / window)"}` |
| 3 | `mask.update` | `{"id": 1, "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.45}, "end": {"x": 0.5, "y": 0.0}, "invert": false}}` |
| 4 | `mask.add` | `{"kind": "radial", "name": "Warm glow"}` |
| 5 | `mask.update` | `{"id": 2, "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.55}, "rx": 0.45, "ry": 0.35, "angle": 0, "feather": 60, "invert": false}}` |
| 6 | `mask.adjust` | `{"id": 1, "values": {"temp": -8, "exposure": -0.2, "highlights": -25, "saturation": 6}}` |
| 7 | `mask.adjust` | `{"id": 2, "values": {"exposure": 0.35, "temp": 10, "shadows": 20, "clarity": 8}}` |
| 8 | `develop.set` | `{"ids": [160], "values": {"wb.temp": 3500, "wb.tint": 4, "light.exposure": 0.9, "light.contrast": 10, "light.highlights": -35, "light.shadows": 40, "light.whites": 10, "light.blacks": -10, "color.vibrance": 10, "color.saturation": -2, "detail.sharpenAmount": 55, "detail.nrLuminance": 30, "detail.nrColor": 35}}` |
| 9 | `develop.get` | `{"id": 160}` |
| 10 | `app.export` | `{"ids": [160], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-001\\preview-after.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 11 | `app.export` | `{"ids": [160], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-001\\export.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}` |

Setup: `develop.reset {ids:[160]}` before the edit (copy starts neutral). No auto, preset, straighten, sync or AI-finder command was used.

## Retry and grading (same edit pass, recorded)

Retry 1 after validation - shadow clipping had worsened (10.7% -> 16.1%):

`develop.set` `{"ids":[160],"values":{"light.exposure":1.3,"light.shadows":50,"light.blacks":-2,"light.highlights":-45}}`

Colour grading (shadows cool, highlights warm):

`develop.set` `{"ids": [160], "values": {"grading.shadows.hue": 220, "grading.shadows.sat": 12, "grading.highlights.hue": 40, "grading.highlights.sat": 10, "grading.blending": 55, "grading.balance": 0}}`

Then `develop.get` (saved as develop.json) and two exports (preview 640/q85, final 1600/q90, metadata none).
