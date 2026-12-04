# AGENT-005 — commands run (in order)

Environment: Windows, PowerShell, Python 3.12.10, Node 24, Blender 5.2.2 LTS
(`C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`), ffmpeg present.
Skill clone: `C:\Users\User\AppData\Local\Temp\opencode\city3d-skill`
Run folder (`$D`): this agent-005 artifact folder.

```powershell
# 0. Skill source of truth
git clone https://github.com/ildargiv/city3d-skill C:\Users\User\AppData\Local\Temp\opencode\city3d-skill
cd C:\Users\User\AppData\Local\Temp\opencode\city3d-skill
git rev-parse HEAD
# -> 725376a39e0a6ba58362b5122961013468ec1235
# READ skills/city-3d/SKILL.md, references/legal.md, references/capture.md,
#      scripts/fetch_osm.py, osm2city.py, fetch_dem.py, shotlist.py, house_folders.py, blender_city.py

# 1. Tool check (skill ground rule)
python C:\Users\User\AppData\Local\Temp\opencode\city3d-skill\skills\city-3d\scripts\doctor.py
# -> python OK, blender OK (5.2.2 LTS), ffmpeg OK, openmvs OK, rasterio/numpy OK; colmap missing (not needed)

# 2. Geocode the Mode A target
cd $D
python ...\scripts\fetch_osm.py --place "Spasskaya Tower, Yoshkar-Ola, Russia" --radius 150 --out source/map.json
# -> "Nothing found for: Spasskaya Tower, Yoshkar-Ola, Russia"
# Nominatim variation search (English name is not in OSM; the tower is "Спасская башня"):
#   "Спасская башня, Йошкар-Ола" -> 56.6324963, 47.9089755  (man_made=tower, набережная Брюгге 6)
# Exact target used from here on: lat 56.6324963 lon 47.9089755, radius 150 m, language en.

# 3. OSM fetch (Overpass). The skill script hit a 502 and saved an error page,
#    so the retry wrapper (same query, several mirrors, JSON validated) was used:
python scripts\fetch_osm_retry.py source/map.json
# -> https://overpass-api.de/api/interpreter: 5906 elements -> source/map.json

# 4. Archival OSM XML copy of the same extract (test artifact list names source/map.osm):
python scripts\json_to_osm.py source/map.json source/map.osm

# 5. Block city (fixed origin = the tower, never changed afterwards)
python ...\scripts\osm2city.py source/map.json --lat 56.6324963 --lon 47.9089755 --radius 150 `
    --origin 56.6324963,47.9089755 --name "Yoshkar-Ola, Spasskaya Tower (150 m)" `
    --lang en --focus "Спасская башня" --out city/
# -> buildings: 16 + parts: 11 (levels from OSM: 11), roads: 82, areas: 18, trees: 15

# 6. Optional terrain (Copernicus DEM GLO-30, cell 20 m) and rebuild with it embedded
python ...\scripts\fetch_dem.py city/city.json --out city/terrain.json --cell 20
# -> terrain 77x162 cell=20.0m z=[79.62, 107.49] m
python ...\scripts\osm2city.py source/map.json --lat 56.6324963 --lon 47.9089755 --radius 150 `
    --origin 56.6324963,47.9089755 --name "Yoshkar-Ola, Spasskaya Tower (150 m)" `
    --lang en --focus "Спасская башня" --terrain city/terrain.json --out city/

# 7. Shot list and per-building folders
python ...\scripts\shotlist.py city/city.json --out shotlist/ --lang en
# -> shot list: 16 to shoot, 0 done
python ...\scripts\house_folders.py init city/city.json --root buildings --lang en
# -> folders: 16 new, 0 existing

# 8. Blender scene and export
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b `
    -P C:\Users\User\AppData\Local\Temp\opencode\city3d-skill\skills\city-3d\scripts\blender_city.py `
    -- city/city.json --out build/
# -> city3d: 25 buildings, 82 landscape objects -> build/

# 9. Screenshot renders from the .blend (Cycles CPU, headless)
& "C:\Program Files\Blender Foundation\Blender 5.2\blender.exe" -b build\city.blend -P scripts\render_scene.py
# -> build/screenshot.png (district overview), build/screenshot_tower.png (tower close-up)
# copies also at the run root: screenshot.png, screenshot_tower.png

# 10. Offline preview: the repo has no scripts/vendor/, index.html loaded three.js from a CDN,
#     so the two libraries were downloaded once and the tags pointed at them:
Invoke-WebRequest https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js -OutFile city\vendor\three.min.js
Invoke-WebRequest https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js -OutFile city\vendor\OrbitControls.js
# city/index.html: <script src="vendor/three.min.js"> and <script src="vendor/OrbitControls.js">
# (only the webfont stays online, the skill allows that: it falls back to system fonts)

# 11. Offline preview smoke test (headless Edge screenshot of file:// index.html)
#     The deliverable keeps the webfont link (the skill allows it, it falls back to system
#     fonts); headless Edge stalls on that network request, so the test copy drops it:
python scripts\make_preview_test.py
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" --headless=new --disable-gpu `
    --enable-unsafe-swiftshader --allow-file-access-from-files --window-size=1400,900 `
    --virtual-time-budget=10000 --screenshot="$D\_preview_test\preview_check.png" `
    "file:///$D/_preview_test/index.html"
# -> preview_check.png (kept at the run root as evidence), test copy deleted afterwards
```

Helper scripts written for this run (all inside the run folder):

- `scripts/fetch_osm_retry.py` — Overpass retry across mirrors, JSON validated,
  falls back to the official OSM API; same query as the skill's fetch_osm.py.
- `scripts/json_to_osm.py` — Overpass JSON → OSM XML (same elements, archival).
- `scripts/render_scene.py` — Cycles CPU camera/sun/render of `build/city.blend`.
