# Commands executed (in order)

Photo IMG_20261008_162214 (library id 151; virtual copy of the imported RAW).
Executed through `lightcraft-cli run --connect 127.0.0.1:7980 --script <jsonl>` against the running LightCraft 0.22.0 app.

| # | command | params |
|---|---|---|
| 1 | `develop.reset` | `{"ids": [151]}` |
| 2 | `library.select` | `{"ids": [151], "active": 151}` |
| 3 | `app.export` | `{"ids": [151], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261008_162214\\before.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 4 | `mask.add` | `{"kind": "linear", "name": "Sky / window cool"}` |
| 5 | `mask.update` | `{"id": 1, "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.42}, "end": {"x": 0.5, "y": 0.0}, "invert": false}}` |
| 6 | `mask.add` | `{"kind": "radial", "name": "Warm subject lift"}` |
| 7 | `mask.update` | `{"id": 2, "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.62}, "rx": 0.42, "ry": 0.38, "angle": 0, "feather": 60, "invert": false}}` |
| 8 | `mask.adjust` | `{"id": 1, "values": {"temp": -18, "exposure": -0.15, "highlights": -25, "saturation": 8}}` |
| 9 | `mask.adjust` | `{"id": 2, "values": {"exposure": 0.25, "shadows": 20, "temp": 8, "clarity": 10}}` |
| 10 | `develop.set` | `{"ids": [151], "values": {"wb.temp": 5600, "wb.tint": -3, "light.exposure": 0.15, "light.contrast": 8, "light.highlights": -20, "light.shadows": 25, "light.whites": 5, "light.blacks": -8, "color.vibrance": 12, "color.saturation": 3, "detail.sharpenAmount": 55, "detail.nrLuminance": 15, "detail.nrColor": 25}}` |
| 11 | `develop.get` | `{"id": 151}` |
| 12 | `app.export` | `{"ids": [151], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261008_162214\\preview-after.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 13 | `app.export` | `{"ids": [151], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261008_162214\\export.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}` |

No auto, preset, straighten, sync or AI-finder command was used. The leading `develop.reset` is setup so the virtual copy starts neutral; the originals are untouched.
