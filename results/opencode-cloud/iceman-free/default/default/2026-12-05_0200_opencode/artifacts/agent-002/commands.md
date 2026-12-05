# AGENT-002 — Commands / MCP calls

1. `import({paths:[".../agent-002/source_IMG_20261115_162848.dng"]})` -> duplicate existing id 150
2. `select_photos({ids:[150], active:150})`
3. `run_command({command:"photo.virtualCopy", params:{}})` -> {ids:[155]}
4. `select_photos({ids:[155], active:155})`
5. `run_command({command:"develop.reset", params:{ids:[155]}})`
6. `run_command({command:"mask.deleteAll", params:{}})`
7. `run_command({command:"develop.hdr", params:{enabled:true, maxEv:3.5}})`
8. `run_command({command:"develop.wb", params:{mode:"custom", temp:5200, tint:6}})`
9. `set_develop({id:155, values:{"light.exposure":-0.10,"light.contrast":10,"light.highlights":-70,"light.shadows":45,"light.whites":-20,"light.blacks":-15,"color.vibrance":12,"color.saturation":0,"effects.texture":8,"effects.clarity":8,"effects.dehaze":6,"detail.sharpenAmount":45,"detail.sharpenRadius":1.0,"detail.sharpenDetail":25,"detail.sharpenMasking":50,"detail.nrLuminance":10,"detail.nrColor":20}, label:"Global HDR base"})`
10. `set_develop({id:155, settings:{grading:{balance:0,blending:50,shadows:{hue:210,sat:8,lum:-5},midtones:{hue:0,sat:0,lum:0},highlights:{hue:35,sat:10,lum:2},global:{hue:0,sat:0,lum:0}}}, label:"Color grading"})`
11. `run_command({command:"mask.add", params:{kind:"linear", start:{x:0.5,y:0.0}, end:{x:0.5,y:0.55}, name:"Sky highlights"}})` -> activeMask 1
12. `run_command({command:"mask.adjust", params:{id:1, values:{exposure:-0.35, highlights:-25, dehaze:8, temp:-8}}})`
13. `run_command({command:"mask.add", params:{kind:"linear", start:{x:0.5,y:1.0}, end:{x:0.5,y:0.45}, name:"Foreground ground"}})` -> activeMask 2
14. `run_command({command:"mask.adjust", params:{id:2, values:{exposure:0.15, shadows:15, contrast:8, texture:10}}})`
15. `export({id:155, path:".../agent-002/hdr-edit.jpg", format:"jpeg", longEdge:2400, quality:92, metadata:"none", colorSpace:"srgb"})`
16. `get_develop({id:155})` — captured final settings (saved in develop.json)

No forbidden auto commands used.
