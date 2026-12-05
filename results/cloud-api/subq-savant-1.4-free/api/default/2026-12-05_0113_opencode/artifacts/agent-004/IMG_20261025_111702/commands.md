# Commands executed (in order)

Photo IMG_20261025_111702 (library id 152; virtual copy of the imported RAW).
Executed through `lightcraft-cli run --connect 127.0.0.1:7980 --script <jsonl>` against the running LightCraft 0.22.0 app.

| # | command | params |
|---|---|---|
| 1 | `develop.reset` | `{"ids": [152]}` |
| 2 | `library.select` | `{"ids": [152], "active": 152}` |
| 3 | `app.export` | `{"ids": [152], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261025_111702\\before.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 4 | `mask.add` | `{"kind": "linear", "name": "Sky top cool-down"}` |
| 5 | `mask.update` | `{"id": 1, "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.35}, "end": {"x": 0.5, "y": 0.0}, "invert": false}}` |
| 6 | `mask.add` | `{"kind": "radial", "name": "Lower subject lift"}` |
| 7 | `mask.update` | `{"id": 2, "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.68}, "rx": 0.45, "ry": 0.3, "angle": 0, "feather": 55, "invert": false}}` |
| 8 | `mask.adjust` | `{"id": 1, "values": {"temp": -10, "exposure": -0.2, "highlights": -20, "saturation": 10}}` |
| 9 | `mask.adjust` | `{"id": 2, "values": {"exposure": 0.2, "shadows": 15, "clarity": 8, "saturation": 5}}` |
| 10 | `develop.set` | `{"ids": [152], "values": {"wb.temp": 5100, "wb.tint": -2, "light.exposure": -0.1, "light.contrast": 12, "light.highlights": -25, "light.shadows": 15, "light.whites": 8, "light.blacks": -10, "color.vibrance": 15, "color.saturation": 2, "detail.sharpenAmount": 55, "detail.nrLuminance": 12, "detail.nrColor": 25}}` |
| 11 | `develop.get` | `{"id": 152}` |
| 12 | `app.export` | `{"ids": [152], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261025_111702\\preview-after.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 13 | `app.export` | `{"ids": [152], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-004\\IMG_20261025_111702\\export.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}` |

No auto, preset, straighten, sync or AI-finder command was used. The leading `develop.reset` is setup so the virtual copy starts neutral; the originals are untouched.
