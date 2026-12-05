# Commands executed (in order)

Photo IMG_20261115_161347.dng, virtual copy 162, source from the fixed RAW test set.

| # | command | params |
|---|---|---|
| 1 | `develop.reset` | `{"ids": [162]}` |
| 2 | `library.select` | `{"ids": [162], "active": 162}` |
| 3 | `develop.get` | `{"id": 162}` |
| 4 | `mask.add` | `{"kind": "linear", "name": "Sky gradient"}` |
| 5 | `mask.update` | `{"id": 1, "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.4}, "end": {"x": 0.5, "y": 0.0}, "invert": false}}` |
| 6 | `mask.add` | `{"kind": "radial", "name": "Subject lift"}` |
| 7 | `mask.update` | `{"id": 2, "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.62}, "rx": 0.42, "ry": 0.35, "angle": 0, "feather": 60, "invert": false}}` |
| 8 | `mask.adjust` | `{"id": 1, "values": {"temp": -10, "exposure": -0.15, "highlights": -25, "saturation": 6, "dehaze": 6}}` |
| 9 | `mask.adjust` | `{"id": 2, "values": {"exposure": 0.25, "shadows": 18, "clarity": 8, "temp": 6}}` |
| 10 | `develop.set` | `{"ids": [162], "values": {"wb.temp": 3150, "wb.tint": -10.0, "light.exposure": 0.15, "light.contrast": 10, "light.highlights": -20, "light.shadows": 20, "light.whites": 5, "light.blacks": -8, "color.vibrance": 12, "color.saturation": 2, "detail.sharpenAmount": 55, "detail.nrLuminance": 18, "detail.nrColor": 28, "grading.shadows.hue": 215, "grading.shadows.sat": 10, "grading.highlights.hue": 42, "grading.highlights.sat": 8}}` |
| 11 | `develop.get` | `{"id": 162}` |
| 12 | `app.export` | `{"ids": [162], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-003\\preview-after.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 13 | `app.export` | `{"ids": [162], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-003\\export.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}` |

Setup: `develop.reset` on the copy. No auto, preset, straighten, sync or AI-finder command was used.
