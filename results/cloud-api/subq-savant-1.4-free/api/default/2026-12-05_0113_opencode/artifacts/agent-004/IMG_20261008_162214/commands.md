# AGENT-004 / IMG_20261008_162214.dng (copy 145) — exact MCP calls in order

```js
// 0. Baseline read: as-shot WB 5223 K / -7, exposure 0, raw default sharpen 40 / color NR 25
tools.lightcraft.get_develop({ id: 145 })

// 1. Global pass
tools.lightcraft.set_develop({
  id: 145,
  values: {
    "wb.temp": 5150, "wb.tint": -5,
    "light.exposure": 0.3, "light.contrast": 10, "light.highlights": -35,
    "light.shadows": 30, "light.whites": 5, "light.blacks": -10,
    "color.vibrance": 10,
    "effects.texture": 5, "effects.clarity": 5, "effects.dehaze": 3,
    "mixer.orange.sat": 6, "mixer.blue.sat": 8, "mixer.blue.lum": -4,
    "grading.balance": -5, "grading.blending": 50,
    "grading.shadows.hue": 225, "grading.shadows.sat": 10, "grading.shadows.lum": -3,
    "grading.highlights.hue": 40, "grading.highlights.sat": 8, "grading.highlights.lum": 2,
    "vignette.amount": -12, "vignette.feather": 55, "vignette.midpoint": 50, "vignette.highlights": 15
  }
})

// 2. Mask 1: background cool (linear, top 35%)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "background cool" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 1, shape: { kind: "linear", start: { x: 0.5, y: 0 }, end: { x: 0.5, y: 0.35 } } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 1, values: { exposure: -0.15, temp: -10, highlights: -10, saturation: 6, dehaze: 4 } }
})

// 3. Mask 2: bokeh glow (radial)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "bokeh glow" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 2, shape: { kind: "radial", center: { x: 0.5, y: 0.75 }, rx: 0.4, ry: 0.3, angle: 0, feather: 60, invert: false } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 2, values: { exposure: 0.15, temp: 8, highlights: -12, saturation: 8, clarity: 6, texture: 6 } }
})

// 4. Detail pass
tools.lightcraft.set_develop({
  id: 145,
  values: {
    "detail.sharpenAmount": 42, "detail.sharpenMasking": 40, "detail.sharpenDetail": 25,
    "detail.nrLuminance": 25, "detail.nrColor": 30
  }
})

// 5. Validate preview (1600 px)
tools.lightcraft.render_photo({ id: 145, size: 1600, format: "jpeg", path: "...\\agent-004\\IMG_20261008_162214\\preview.jpg" })

// 6. Final state captured into develop.json
tools.lightcraft.get_develop({ id: 145 })

// 7. Export
tools.lightcraft.export({
  id: 145, format: "jpeg", dir: "...\\agent-004\\IMG_20261008_162214",
  longEdge: 3000, quality: 92, metadata: "none", conflict: "overwrite", naming: "export"
})
```

Notes: `mask.adjust` takes `values` (not `adjust`). `mask.update` is required for mask geometry because `mask.add` does not apply shape parameters.
