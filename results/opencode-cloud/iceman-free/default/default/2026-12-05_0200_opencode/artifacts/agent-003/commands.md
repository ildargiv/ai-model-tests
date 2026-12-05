# AGENT-003 — Commands / MCP calls

1. `import({paths:[".../agent-003/source_IMG_20261115_161347.dng"]})` -> existing id 149
2. `select_photos({ids:[149], active:149})`
3. `run_command({command:"photo.virtualCopy", params:{}})` -> {ids:[156]}
4. `select_photos({ids:[156], active:156})`
5. `run_command({command:"develop.reset", params:{ids:[156]}})`
6. `run_command({command:"mask.deleteAll", params:{}})`
7. `run_command({command:"develop.wb", params:{mode:"custom", temp:3400, tint:-2}})` (explicit, no Auto)
8. `set_develop({id:156, values:{"light.exposure":0.20,"light.contrast":15,"light.highlights":-55,"light.shadows":35,"light.whites":-10,"light.blacks":-12,"color.vibrance":14,"color.saturation":-2,"effects.texture":10,"effects.clarity":8,"effects.dehaze":3,"detail.sharpenAmount":45,"detail.sharpenRadius":1.0,"detail.sharpenDetail":25,"detail.sharpenMasking":55,"detail.nrLuminance":12,"detail.nrColor":25}, label:"Global"})`
9. `set_develop({id:156, settings:{grading:{balance:0,blending:50,shadows:{hue:220,sat:6,lum:-3},midtones:{hue:0,sat:0,lum:0},highlights:{hue:45,sat:8,lum:2},global:{hue:0,sat:0,lum:0}}}, label:"Grading"})`
10. `run_command({command:"mask.add", params:{kind:"radial", center:{x:0.5,y:0.5}, rx:0.28, ry:0.35, angle:0, feather:70, invert:false, name:"Subject lift"}})` -> activeMask 1
11. `run_command({command:"mask.adjust", params:{id:1, values:{exposure:0.25, contrast:6, clarity:6, saturation:4}}})`
12. `run_command({command:"mask.add", params:{kind:"radial", center:{x:0.5,y:0.5}, rx:0.45, ry:0.55, angle:0, feather:80, invert:true, name:"Background falloff"}})` -> activeMask 2
13. `run_command({command:"mask.adjust", params:{id:2, values:{exposure:-0.20, saturation:-8, dehaze:4, texture:-5}}})`
14. `export({id:156, path:".../agent-003/pro-edit.jpg", format:"jpeg", longEdge:2400, quality:92, metadata:"none", colorSpace:"srgb"})`
15. `get_develop({id:156})` captured final state.

No forbidden auto commands used.
