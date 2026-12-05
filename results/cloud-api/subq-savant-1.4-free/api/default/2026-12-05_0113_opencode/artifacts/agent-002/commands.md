# AGENT-002 — Exact MCP calls (in order)

All calls go through the `lightcraft` MCP server (LightCraft 0.22.0).
Photo: virtual copy **143** (of library photo 90 = `examples/01-river-hdr/original.dng`).
Params are exactly the tool/command schemas as published by LightCraft.

## Reproduction sequence

```js
// 1. Select the working copy
tools.lightcraft.select_photos({ ids: [143], active: 143 })

// 2. Enable HDR with explicit headroom (3.5 stops above SDR white)
tools.lightcraft.command_run({ id: "develop.hdr", params: { enabled: true, maxEv: 3.5 } })

// 3. Global tone + SDR rendition + colour/effects/grading/detail/vignette (manual values)
tools.lightcraft.set_develop({ id: 143, values: {
  // global tone
  "light.exposure": 0.15, "light.contrast": 18, "light.highlights": -55,
  "light.shadows": 40, "light.whites": 15, "light.blacks": -15,

  // SDR rendition (what the preview shows)
  "hdr.sdrBrightness": 8, "hdr.sdrContrast": 12, "hdr.sdrHighlights": -30,
  "hdr.sdrShadows": 25, "hdr.sdrWhites": 10, "hdr.sdrClarity": 12,

  // colour / effects
  "color.vibrance": 18, "color.saturation": 2,
  "effects.texture": 8, "effects.clarity": 12, "effects.dehaze": 8,

  // colour grading: cool shadows, warm highlights
  "grading.balance": -8, "grading.blending": 55,
  "grading.shadows.hue": 210, "grading.shadows.sat": 12, "grading.shadows.lum": -3,
  "grading.highlights.hue": 40, "grading.highlights.sat": 10, "grading.highlights.lum": 4,

  // detail + vignette
  "detail.sharpenAmount": 45, "detail.sharpenMasking": 40, "detail.nrColor": 20,
  "vignette.amount": -12, "vignette.feather": 70
}})

// 4. Sky gradient mask (linear, explicit geometry)
tools.lightcraft.command_run({ id: "mask.add", params: { kind: "linear", name: "sky" } })  // → mask id 1
tools.lightcraft.command_run({ id: "mask.update", params: { id: 1, shape: {
  kind: "linear", start: { x: 0.5, y: 0 }, end: { x: 0.5, y: 0.45 }
} } })
tools.lightcraft.command_run({ id: "mask.adjust", params: { id: 1, values: {
  exposure: -0.3, dehaze: 8, temp: -8, saturation: 6, highlights: -15
} } })

// 5. Trees/foreground mask (radial, explicit centre/radii/feather)
tools.lightcraft.command_run({ id: "mask.add", params: { kind: "radial", name: "trees-foreground" } }) // → mask id 2
tools.lightcraft.command_run({ id: "mask.update", params: { id: 2, shape: {
  kind: "radial", center: { x: 0.2, y: 0.42 }, rx: 0.28, ry: 0.3, angle: 0, feather: 55, invert: false
} } })
tools.lightcraft.command_run({ id: "mask.adjust", params: { id: 2, values: {
  exposure: 0.3, shadows: 20, clarity: 10, texture: 8, temp: 10
} } })

// 6. Preview for self-check (always SDR, 1600 px)
tools.lightcraft.render_preview({ id: 143, max_side: 1600, format: "jpeg" })   // → preview.jpg

// 7. Exports
// HDR-capable output: JPEG with ISO 21496-1 gain map (hdrgm)
tools.lightcraft.export({
  id: 143, path: "<artifacts>/agent-002/export-hdr-gainmap.jpg",
  format: "jpeg", quality: 92, metadata: "none", hdr: true
})   // → 4080×3056, 5 187 805 bytes
// SDR rendition for comparison
tools.lightcraft.export({
  id: 143, path: "<artifacts>/agent-002/export-sdr.jpg",
  format: "jpeg", quality: 92, metadata: "none"
})   // → 4080×3056, 4 626 574 bytes

// 8. Read back the full state for the deliverable
tools.lightcraft.get_develop({ id: 143 })   // → develop.json
```

## HDR export options (gain map / HDR formats)

Requires `develop.hdr.enabled: true` (set above), otherwise `hdr:true` silently falls back to SDR.

| Format | With `hdr:true` | Notes |
|---|---|---|
| `jpeg` | ISO 21496-1 **gain map** (`hdrgm`), 8-bit base + gain map | used here; verified: `hdrgm` marker present in the HDR file, absent in the SDR file |
| `avif` | 10-bit, PQ or HLG (`hdrTransfer: "pq" \| "hlg"`) | AVIF is always sRGB |
| `png` / `jxl` | 16-bit Rec.2020 PQ (`colorSpace: "rec2020"`) | 16-bit required |
| `tiff` | 32-bit float linear, values above 1.0 | archive-grade HDR |

`render_preview` is **always SDR**; HDR headroom only appears in the HDR export.

## Canonical one-call reproduction

The full delivered state is exactly `develop.json` (read back with `get_develop`) and can be
re-applied in one call (masks are part of the settings and replace the old array):

```js
tools.lightcraft.set_develop({ id: 143, settings: /* content of develop.json */ })
```

Crop/straighten decision: **not needed** — full frame `{x0:0,x1:1,y0:0,y1:1}`, angle 0,
`upright: "off"`.

Observed quirks worth recording:
- `mask.add` ignores shape params → geometry must be fixed with `mask.update {id, shape}`.
- `mask.update` for a radial requires an explicit `invert` field.
- `mask.*` are engine commands, not MCP tools → call them via `command_run`.
- Current LightCraft has no `hdrSdrWhite`/`maxBrightness` slider names: the equivalents are
  `hdr.sdrWhites` and `hdr.maxEv` (test was written against older naming; per the test,
  the updated skill wins).
