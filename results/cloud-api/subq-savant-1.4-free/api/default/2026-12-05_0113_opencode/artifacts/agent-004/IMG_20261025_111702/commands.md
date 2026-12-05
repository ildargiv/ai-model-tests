# AGENT-004 / IMG_20261025_111702.dng (copy 146) — exact MCP calls in order

```js
// 0. Baseline: as-shot WB 4770 K / -8, exposure 0, raw default sharpen 40 / color NR 25
tools.lightcraft.get_develop({ id: 146 })

// 1. Global pass
tools.lightcraft.set_develop({
  id: 146,
  values: {
    "wb.temp": 5100, "wb.tint": -2,
    "light.exposure": -0.1, "light.contrast": 12, "light.highlights": -45,
    "light.shadows": 25, "light.whites": 5, "light.blacks": -8,
    "color.vibrance": 15,
    "effects.clarity": 8, "effects.dehaze": 12, "effects.texture": 8,
    "mixer.blue.sat": 6, "mixer.blue.lum": -6, "mixer.green.sat": 8, "mixer.green.lum": -4, "mixer.aqua.sat": 5,
    "grading.balance": -6, "grading.blending": 50,
    "grading.highlights.hue": 40, "grading.highlights.sat": 6,
    "grading.shadows.hue": 220, "grading.shadows.sat": 8,
    "vignette.amount": -10, "vignette.feather": 60, "vignette.midpoint": 50, "vignette.highlights": 20
  }
})

// 2. Mask 1: sky (linear, top 45%)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "sky" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 1, shape: { kind: "linear", start: { x: 0.5, y: 0 }, end: { x: 0.5, y: 0.45 } } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 1, values: { exposure: -0.2, highlights: -25, dehaze: 10, saturation: 8, temp: -5 } }
})

// 3. Mask 2: valley (linear from the bottom)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "valley" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 2, shape: { kind: "linear", start: { x: 0.5, y: 1 }, end: { x: 0.5, y: 0.55 } } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 2, values: { exposure: 0.1, shadows: 15, clarity: 8, texture: 6, temp: 6, saturation: 5 } }
})

// 4. Detail
tools.lightcraft.set_develop({
  id: 146,
  values: {
    "detail.sharpenAmount": 45, "detail.sharpenMasking": 45, "detail.sharpenDetail": 30,
    "detail.nrLuminance": 10, "detail.nrColor": 25
  }
})

// 5. Validate preview
tools.lightcraft.render_photo({ id: 146, size: 1600, format: "jpeg", path: "...\\agent-004\\IMG_20261025_111702\\preview.jpg" })

// 6. Final state → develop.json
tools.lightcraft.get_develop({ id: 146 })

// 7. Export
tools.lightcraft.export({
  id: 146, format: "jpeg", dir: "...\\agent-004\\IMG_20261025_111702",
  longEdge: 3000, quality: 92, metadata: "none", conflict: "overwrite", naming: "export"
})
```
