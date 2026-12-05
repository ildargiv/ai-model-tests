# Commands executed (in order)

Photo IMG_20261115_162848.dng, virtual copy 161, source from the fixed RAW test set.

| # | command | params |
|---|---|---|
| 1 | `develop.reset` | `{"ids": [161]}` |
| 2 | `library.select` | `{"ids": [161], "active": 161}` |
| 3 | `mask.add` | `{"kind": "linear", "name": "Sky gradient"}` |
| 4 | `mask.update` | `{"id": 1, "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.35}, "end": {"x": 0.5, "y": 0.0}, "invert": false}}` |
| 5 | `mask.add` | `{"kind": "radial", "name": "Foreground"}` |
| 6 | `mask.update` | `{"id": 2, "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.7}, "rx": 0.5, "ry": 0.4, "angle": 0, "feather": 60, "invert": false}}` |
| 7 | `mask.adjust` | `{"id": 1, "values": {"temp": -6, "exposure": -0.25, "highlights": -30, "saturation": 8, "dehaze": 8}}` |
| 8 | `mask.adjust` | `{"id": 2, "values": {"exposure": 0.2, "shadows": 20, "clarity": 8, "vibrance": 5}}` |
| 9 | `develop.set` | `{"ids": [161], "values": {"hdr.maxEv": 2.0, "hdr.sdrWhites": 25, "hdr.sdrBrightness": 5, "hdr.sdrContrast": 5, "hdr.sdrHighlights": -20, "hdr.sdrShadows": 15, "hdr.sdrClarity": 8}}` |
| 10 | `develop.set` | `{"ids": [161], "values": {"light.exposure": 0.2, "light.contrast": 8, "light.highlights": -25, "light.shadows": 20, "light.whites": 5, "light.blacks": -5, "color.vibrance": 12, "color.saturation": 4, "effects.clarity": 10, "effects.texture": 8, "effects.dehaze": 6, "detail.sharpenAmount": 50, "detail.nrLuminance": 15, "detail.nrColor": 25}}` |
| 11 | `develop.get` | `{"id": 161}` |
| 12 | `app.export` | `{"ids": [161], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-002\\preview-after.jpg", "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}` |
| 13 | `app.export` | `{"ids": [161], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-002\\export-sdr.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}` |
| 14 | `app.export` | `{"ids": [161], "path": "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-002\\export-hdr-gainmap.jpg", "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg", "hdr": true}` |

Setup: `develop.reset` on the copy before the edit. No auto, preset, straighten, sync or AI-finder command was used.

Retry (recorded): the first HDR export used metadata=none, which stripped the gain map (no hdrgm marker, identical bytes to the SDR). Re-exported with default metadata:

`app.export` `{"ids": [161], "path": "export-hdr-gainmap.jpg", "longEdge": 1600, "quality": 90, "format": "jpeg", "hdr": true}`

Retry 2 (recorded) - give the HDR rendition real headroom and lift the SDR look:

`develop.set` `{"ids": [161], "values": {"hdr.sdrWhites": -20, "hdr.sdrBrightness": 12}}`

Then `app.export` (preview, SDR, HDR without metadata override) and `develop.get` (develop.json updated).
