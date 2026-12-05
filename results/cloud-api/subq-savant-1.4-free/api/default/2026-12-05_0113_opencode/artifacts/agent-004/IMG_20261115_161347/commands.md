# AGENT-004 / IMG_20261115_161347.dng (copy 149) — exact MCP calls in order

```js
// 0. Baseline: as-shot WB 3019 K / -6, exposure 0, raw default sharpen 40 / color NR 25
tools.lightcraft.get_develop({ id: 149 })

// 1. Global pass
tools.lightcraft.set_develop({
  id: 149,
  values: {
    "wb.temp": 3150, "wb.tint": -4,
    "light.exposure": 0.35, "light.contrast": 10, "light.highlights": -30,
    "light.shadows": 30, "light.whites": 5, "light.blacks": -8,
    "color.vibrance": 12,
    "effects.clarity": 5, "effects.texture": 5, "effects.dehaze": 2,
    "mixer.orange.sat": 8, "mixer.orange.lum": 4, "mixer.blue.sat": 8, "mixer.blue.lum": -4, "mixer.yellow.sat": 4,
    "grading.balance": -5, "grading.blending": 50,
    "grading.shadows.hue": 225, "grading.shadows.sat": 10, "grading.shadows.lum": -3,
    "grading.highlights.hue": 40, "grading.highlights.sat": 8, "grading.highlights.lum": 2,
    "vignette.amount": -12, "vignette.feather": 55, "vignette.midpoint": 50, "vignette.highlights": 15
  }
})

// 2. Mask 1: upper cool (linear, top 40%)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "upper cool" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 1, shape: { kind: "linear", start: { x: 0.5, y: 0 }, end: { x: 0.5, y: 0.4 } } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 1, values: { exposure: -0.1, temp: -10, highlights: -10, saturation: 5, dehaze: 3 } }
})

// 3. Mask 2: warm subject (radial)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "warm subject" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 2, shape: { kind: "radial", center: { x: 0.5, y: 0.7 }, rx: 0.45, ry: 0.3, angle: 0, feather: 60, invert: false } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 2, values: { exposure: 0.15, temp: 8, highlights: -10, saturation: 8, clarity: 6, texture: 6 } }
})

// 4. Detail
tools.lightcraft.set_develop({
  id: 149,
  values: {
    "detail.sharpenAmount": 42, "detail.sharpenMasking": 40, "detail.sharpenDetail": 25,
    "detail.nrLuminance": 20, "detail.nrColor": 28
  }
})

// 5. Validate preview
tools.lightcraft.render_photo({ id: 149, size: 1600, format: "jpeg", path: "...\\agent-004\\IMG_20261115_161347\\preview.jpg" })

// 6. Final state → develop.json
tools.lightcraft.get_develop({ id: 149 })

// 7. Export
tools.lightcraft.export({
  id: 149, format: "jpeg", dir: "...\\agent-004\\IMG_20261115_161347",
  longEdge: 3000, quality: 92, metadata: "none", conflict: "overwrite", naming: "export"
})
```
