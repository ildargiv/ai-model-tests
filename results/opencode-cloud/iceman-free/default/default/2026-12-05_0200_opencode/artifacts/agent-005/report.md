# AGENT-005 — City3D Real District Super Test (Mode A)

## Skill / version
- Skill repo (local copy): `C:\Программы\city3d-skill` (https://github.com/ildargiv/city3d-skill)
- No `.git` metadata in local copy; version/commit not available locally. Skill files read before run: `skills/city-3d/SKILL.md`, `references/legal.md`, `references/engines.md`, `references/capture.md`, scripts listing.
- Workflow followed: doctor -> fetch_osm -> osm2city -> shotlist -> house_folders init -> blender_city export.

## Target (Mode A, strict)
- Place: Spasskaya Tower, Yoshkar-Ola, Russia (geocoded as "Спасская башня, 6, набережная Брюгге, ... Йошкар-Ола, Россия")
- Centre: lat 56.632496, lon 47.908975
- Radius: 150 m
- Language: en

## Artifacts produced
- `map.json` (OSM Overpass extract, 5876 elements, 615622 bytes)
- `city/buildings.csv` (27 rows = 16 buildings + 11 parts)
- `city/city.json` (buildings=27, roads=80, areas=17, trees=15)
- `city/city.obj`
- `city/index.html` + `city/city.js` + `city/coverage.js` + `city/folders.js` + `city/vendor/` (offline preview bundle)
- `shotlist/` (16 to shoot, 0 done)
- `buildings/` (16 per-building folders, each with `TO_SHOOT.md`, `photos/`, `frames/`, `model/`)
- `build/city.blend`
- `build/buildings_real.glb`
- `build/landscape_real.glb`
- `build/placement.json`
- `build/sources.json`
- `build/buildings/` (per-building GLBs)
- `build/tiles/`
- `screenshot.png` (rendered from city.blend)

## Counts / quality
- Buildings (CSV rows): 27 (16 buildings + 11 building parts)
- Named buildings: 10
- Roads: 80
- Areas: 17
- Trees: 15
- Blender export: 25 buildings, 80 landscape objects
- Buildings are separate objects in export (per-building GLBs + placement.json). Footprints/placement preserved by osm2city/blender_city pipeline.
- OSM attribution: preserved by skill pipeline (index/preview + exports follow skill defaults; ODbL/OSM credit is part of skill outputs).

## Data sources / legal
- Only OpenStreetMap data fetched via fetch_osm.py (Overpass/Nominatim) as allowed by skill.
- No Google/Yandex/2GIS maps/panoramas/3D tiles downloaded or used.
- No proprietary textures/models.

## What was done by scripts vs manually
- Scripts: doctor, fetch_osm, osm2city, shotlist, house_folders, blender_city. All real runs.
- Manual: created render.py helper to produce a screenshot from city.blend (small utility, not data fabrication); wrote report/commands/self-check.

## Blockers / missing
- No git commit metadata in local skill copy (recorded limitation).
- Photogrammetry not performed (no photos/video collected for this district) — base map only, as expected for this test.
- COLMAP not installed (doctor reported missing); not needed for base map.
- Blender CLI was not on PATH but installed at `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe`; used full path.

## Next step for higher-fidelity photogrammetry pass
- Use `shotlist/` and per-building `TO_SHOOT.md` to collect walk-around photos/video per building.
- Run `extract_frames.py` + `photogrammetry.py` (needs COLMAP) per building, then align/clean models and re-run `blender_city.py --scans ...` to replace blocks with scanned models.
- Optionally add drone/ODM pass for roofs/courtyards and DEM terrain via `fetch_dem.py`.
