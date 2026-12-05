# Commands executed (in order)

Photo IMG_20261115_001324 (library id 153; virtual copy of the imported RAW).
Executed through `lightcraft-cli run --connect 127.0.0.1:7980 --script <jsonl>` against the running LightCraft 0.22.0 app.

| # | command | params |
|---|---|---|
| 1 | `develop.reset` | `{"ids": [153]}` |
| 2 | `library.select` | `{"ids": [153], "active": 153}` |
| 3 | `app.export` | `{"ids": [153], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261115_001324\\before.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 4 | `mask.add` | `{"kind": "radial", "name": "Night subject glow"}` |
| 5 | `mask.update` | `{"id": 1, "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.45}, "rx": 0.4, "ry": 0.35, "angle": 0, "feather": 70, "invert": false}}` |
| 6 | `mask.add` | `{"kind": "linear", "name": "Foreground calm"}` |
| 7 | `mask.update` | `{"id": 2, "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.75}, "end": {"x": 0.5, "y": 1.0}, "invert": false}}` |
| 8 | `mask.adjust` | `{"id": 1, "values": {"exposure": 0.3, "shadows": 15, "clarity": 10, "temp": -5}}` |
| 9 | `mask.adjust` | `{"id": 2, "values": {"exposure": -0.2, "blacks": -10, "saturation": -5}}` |
| 10 | `develop.set` | `{"ids": [153], "values": {"wb.temp": 3800, "wb.tint": 35, "light.exposure": 0.25, "light.contrast": 10, "light.highlights": -30, "light.shadows": 20, "light.whites": 5, "light.blacks": -5, "color.vibrance": 10, "color.saturation": -3, "detail.sharpenAmount": 45, "detail.sharpenMasking": 30, "detail.nrLuminance": 35, "detail.nrColor": 40}}` |
| 11 | `develop.get` | `{"id": 153}` |
| 12 | `app.export` | `{"ids": [153], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261115_001324\\preview-after.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 13 | `app.export` | `{"ids": [153], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261115_001324\\export.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}` |

No auto, preset, straighten, sync or AI-finder command was used. The leading `develop.reset` is setup so the virtual copy starts neutral; the originals are untouched.
