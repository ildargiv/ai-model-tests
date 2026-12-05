# AGENT-001 — Exact MCP calls (in order)

All calls go through the `lightcraft` MCP server (LightCraft 0.22.0).
Photo: virtual copy **142** (of library photo 97 = `examples/02-blue-hour/original.dng`).
Params are exactly the tool/command schemas as published by LightCraft.

## Reproduction sequence

```js
// 1. Select the working copy
tools.lightcraft.select_photos({ ids: [142], active: 142 })

// 2. Explicit WB: custom Kelvin mode, then exact Kelvin + tint sliders
tools.lightcraft.set_develop({ id: 142, settings: { wb: { mode: "custom", scale: "kelvin" } } })
tools.lightcraft.set_develop({ id: 142, values: {
  "wb.temp": 4300, "wb.tint": 5,

  // global tone (manual)
  "light.exposure": 0.7, "light.contrast": 16, "light.highlights": -45,
  "light.shadows": 25, "light.whites": 10, "light.blacks": -18,

  // colour / effects
  "color.vibrance": 14,
  "effects.texture": 6, "effects.clarity": 10, "effects.dehaze": 6,

  // colour mixer (blue hour accents)
  "mixer.blue.sat": 12, "mixer.blue.lum": -4,
  "mixer.aqua.sat": 8,
  "mixer.orange.sat": 6, "mixer.orange.lum": 8,

  // colour grading: shadows cool, highlights warm
  "grading.balance": -8, "grading.blending": 60,
  "grading.shadows.hue": 215, "grading.shadows.sat": 18, "grading.shadows.lum": -5,
  "grading.highlights.hue": 35, "grading.highlights.sat": 14, "grading.highlights.lum": 4,

  // detail
  "detail.sharpenAmount": 45, "detail.sharpenMasking": 55,
  "detail.nrLuminance": 15, "detail.nrColor": 28
}})

// 3. Sky/top gradient mask (linear, explicit geometry)
tools.lightcraft.command_run({ id: "mask.add", params: { kind: "linear", name: "sky" } })       // → mask id 1
// NOTE: mask.add ignores shape params (observed bug) → geometry is always set with mask.update:
tools.lightcraft.command_run({ id: "mask.update", params: { id: 1, shape: {
  kind: "linear", start: { x: 0.5, y: 0 }, end: { x: 0.5, y: 0.42 }
} } })
tools.lightcraft.command_run({ id: "mask.adjust", params: { id: 1, values: {
  exposure: -0.25, dehaze: 8, temp: -10, saturation: 8
} } })

// 4. Shop-window glow mask (radial, explicit centre/radii/feather)
tools.lightcraft.command_run({ id: "mask.add", params: { kind: "radial", name: "shop-window-glow" } }) // → mask id 2
tools.lightcraft.command_run({ id: "mask.update", params: { id: 2, shape: {
  kind: "radial", center: { x: 0.22, y: 0.56 }, rx: 0.09, ry: 0.08, angle: 0, feather: 50
} } })
tools.lightcraft.command_run({ id: "mask.adjust", params: { id: 2, values: {
  exposure: 0.25, clarity: 10, saturation: 15, temp: 10
} } })

// 5. Preview for self-check (SDR, 1600 px long edge)
tools.lightcraft.render_preview({ id: 142, max_side: 1600, format: "jpeg" })   // → preview.jpg

// 6. Final export
tools.lightcraft.export({
  id: 142, format: "jpeg", longEdge: 1600, quality: 92,
  metadata: "none", dir: "<artifacts>/agent-001", naming: "export", conflict: "overwrite"
})   // → export.jpg 1600×1198, 678 143 bytes
```

## Canonical one-call reproduction

The full delivered state is exactly `develop.json` (read back with `get_develop`) and can be
re-applied in one call (masks are part of the settings and replace the old array):

```js
tools.lightcraft.set_develop({ id: 142, settings: /* content of develop.json */ })
```

Crop/straighten decision: **not needed** — crop rect `{x0:0,x1:1,y0:0,y1:1}`, angle 0, no autoStraighten.

Observed quirks worth recording:
- `mask.add` returns the new mask id but ignores shape params for linear and radial masks
  (a radial lands at centre 0.5/0.5) → always follow with `mask.update {id, shape}`.
- `mask.*` are engine commands, not MCP tools → call them via `command_run`.
- On raw, `wb.temp` passed through `values` is Kelvin; through `settings.wb` without
  `"scale": "kelvin"` it would be relative (6500 = as shot). As-shot for this frame is 3923 K / tint −1.
