# AGENT-001 — Commands / MCP calls (in order)

All calls made via LightCraft MCP (Code Mode `tools.lightcraft.*`), connected to running LightCraft.

1. `doc_inspect()` — confirmed connection/library state.
2. `import({paths:["C:/Программы/lightcraft-manual-skill/examples/02-blue-hour/original.dng"]})`
   - Result: duplicate by content, existing id 142.
3. `select_photos({ids:[142], active:142})`
4. `run_command({command:"photo.virtualCopy", params:{}})` → `{ids:[154]}`
5. `select_photos({ids:[154], active:154})`
6. `get_develop({id:154})` — inspected existing state (had 2 masks, custom WB).
7. `run_command({command:"develop.reset", params:{ids:[154]}})`
8. `run_command({command:"mask.deleteAll", params:{}})`
9. Global base (manual):
   - `set_develop({id:154, values:{
       "light.exposure":0.15,
       "light.contrast":12,
       "light.highlights":-60,
       "light.shadows":30,
       "light.whites":-15,
       "light.blacks":-10,
       "color.vibrance":10,
       "color.saturation":2,
       "effects.texture":6,
       "effects.clarity":5,
       "effects.dehaze":4,
       "detail.sharpenAmount":40,
       "detail.sharpenRadius":1.0,
       "detail.sharpenDetail":25,
       "detail.sharpenMasking":40,
       "detail.nrLuminance":15,
       "detail.nrColor":20
     }, label:"Global base"})`
10. WB explicit (no Auto):
    - `run_command({command:"develop.wb", params:{mode:"custom", temp:4800, tint:5}})`
11. Color grading explicit:
    - `set_develop({id:154, settings:{grading:{balance:0, blending:50,
        shadows:{hue:215,sat:12,lum:-5},
        midtones:{hue:0,sat:0,lum:0},
        highlights:{hue:40,sat:14,lum:3},
        global:{hue:0,sat:0,lum:0}}}, label:"Color grading"})`
12. Mask 1 (sky/top linear gradient):
    - `run_command({command:"mask.add", params:{kind:"linear", start:{x:0.5,y:0.0}, end:{x:0.5,y:0.45}, name:"Sky gradient"}})` → activeMask 1
    - `run_command({command:"mask.adjust", params:{id:1, values:{exposure:-0.25, temp:-10, dehaze:10, saturation:-5}}})`
13. Mask 2 (shop window/glow radial):
    - `run_command({command:"mask.add", params:{kind:"radial", center:{x:0.52,y:0.62}, rx:0.18, ry:0.22, angle:0, feather:60, invert:false, name:"Shop window glow"}})` → activeMask 2
    - `run_command({command:"mask.adjust", params:{id:2, values:{exposure:0.20, temp:15, highlights:-20, clarity:-5, saturation:5}}})`
14. Crop/straighten: NOT NEEDED (no crop command applied; angle 0, rect full frame).
15. Export:
    - `export({id:154, path:".../agent-001/blue-hour-edit.jpg", format:"jpeg", longEdge:2400, quality:90, metadata:"none", colorSpace:"srgb"})`
16. `get_develop({id:154})` — captured final settings (saved as develop.json).
