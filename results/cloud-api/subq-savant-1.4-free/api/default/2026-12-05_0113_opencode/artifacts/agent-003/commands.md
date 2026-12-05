# AGENT-003 — Exact MCP calls in order

All calls go through the LightCraft MCP (LightCraft 0.22.0). Photo id: **144** (virtual copy of library photo 132). `mask.*` are engine commands, so they are invoked through `tools.lightcraft.command_run({id, params})`.

The sequence below reproduces the final `develop.json` from a neutral copy. No auto command, preset, auto WB, upright/straighten, auto mask finder, aiDefringe, sync or matchExposure appears anywhere in it.

```js
// 0. Baseline read (as-shot WB 2915 K / -7, exposure 0, raw default sharpen 40, color NR 25)
tools.lightcraft.get_develop({ id: 144 })

// 1. Global pass: WB, tone, color, HSL, grading, vignette
tools.lightcraft.set_develop({
  id: 144,
  values: {
    "wb.temp": 3020, "wb.tint": -5,
    "light.exposure": 0.25, "light.contrast": 12, "light.highlights": -30,
    "light.shadows": 25, "light.whites": 8, "light.blacks": -12,
    "color.vibrance": 12,
    "effects.texture": 5, "effects.clarity": 6, "effects.dehaze": 4,
    "mixer.blue.sat": 10, "mixer.blue.lum": -5,
    "mixer.orange.sat": 8, "mixer.orange.lum": 5,
    "mixer.yellow.sat": 5,
    "grading.balance": -10, "grading.blending": 55,
    "grading.shadows.hue": 225, "grading.shadows.sat": 14, "grading.shadows.lum": -4,
    "grading.highlights.hue": 40, "grading.highlights.sat": 10, "grading.highlights.lum": 3,
    "grading.midtones.hue": 30, "grading.midtones.sat": 4,
    "vignette.amount": -15, "vignette.feather": 60,
    "vignette.midpoint": 55, "vignette.highlights": 10
  }
})

// 2. Mask 1: night sky gradient (linear)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "night sky gradient" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 1, shape: { kind: "linear", start: { x: 0.5, y: 0 }, end: { x: 0.5, y: 0.4 } } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 1, adjust: { exposure: -0.2, highlights: -12, temp: -12, saturation: 8, dehaze: 5 } }
})

// 3. Mask 2: bokeh glow (radial)
tools.lightcraft.command_run({ id: "mask.add", params: { name: "bokeh glow" } })
tools.lightcraft.command_run({
  id: "mask.update",
  params: { id: 2, shape: { kind: "radial", center: { x: 0.5, y: 0.78 }, rx: 0.42, ry: 0.28, angle: 0, feather: 60, invert: false } }
})
tools.lightcraft.command_run({
  id: "mask.adjust",
  params: { id: 2, adjust: { exposure: 0.2, highlights: -15, temp: 10, saturation: 10, clarity: 8, texture: 8 } }
})

// 4. Detail pass
tools.lightcraft.set_develop({
  id: 144,
  values: {
    "detail.sharpenAmount": 45, "detail.sharpenMasking": 45, "detail.sharpenDetail": 30,
    "detail.nrLuminance": 20, "detail.nrColor": 25
  }
})

// 5. Validate: SDR preview saved for quantitative check (1600 px long edge)
tools.lightcraft.render_photo({ id: 144, size: 1600, format: "jpeg", path: "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-003\\preview-144.jpg" })

// 6. Final develop state captured into develop.json
tools.lightcraft.get_develop({ id: 144 })

// 7. Export
tools.lightcraft.export({
  id: 144, format: "jpeg", dir: "C:\\Программы\\ai-model-tests\\results\\cloud-api\\subq-savant-1.4-free\\api\\default\\2026-12-05_0113_opencode\\artifacts\\agent-003",
  longEdge: 3000, quality: 92, metadata: "none", conflict: "overwrite", naming: "export"
})
```

Notes:
- `mask.update` is required for geometry: `mask.add` does not apply shape parameters (radial masks otherwise land at 0.5/0.5). `invert` belongs inside the `shape` object for radial masks.
- `set_develop` uses camelCase slider ids; `develop.json` is the engine's settings JSON (snake_case), captured verbatim from `get_develop`.
