# AGENT-005 — City3D real district: Spasskaya Tower, Yoshkar-Ola (150 m)

**Verdict: PASS (see notes.md for the checklist score).**
Mode A (strict assignment) · radius 150 m · language English · run 2026-12-05.

## 1. Skill version and plan

- Skill: https://github.com/ildargiv/city3d-skill
- Commit used: `725376a39e0a6ba58362b5122961013468ec1235` ("Add DEM terrain relief (Copernicus GLO-30), update docs and agent support")
- Read before acting: `skills/city-3d/SKILL.md`, `references/legal.md`, `references/capture.md`,
  and the scripts used below (`fetch_osm.py`, `osm2city.py`, `fetch_dem.py`,
  `shotlist.py`, `house_folders.py`, `blender_city.py`, `doctor.py`).

Plan, following the skill workflow:

1. `doctor.py` tool check (skill §0).
2. Geocode the place, fetch OSM for the circle (§1).
3. Build the block city with a fixed origin on the tower (§2).
4. Optional DEM terrain from Copernicus GLO-30 (§2 "Terrain / relief").
5. Browser preview `city/index.html`, offline (§2).
6. Blender scene and glTF export (§3).
7. Shot list + per-building folders with `TO_SHOOT.md` (§5).
8. Report, counts, self-check.

## 2. Exact target

| Field | Value |
|---|---|
| Place | Спасская башня (Spasskaya Tower), набережная Брюгге 6, Yoshkar-Ola, Mari El, Russia |
| Centre (OSM/Nominatim) | lat **56.6324963**, lon **47.9089755** (man_made=tower) |
| Radius | **150 m** |
| Language | **en** |
| City origin (fixed) | 56.6324963, 47.9089755 — the tower itself; stored in `city/city.json` |

The English place string is not in Nominatim; the tower was found under its
Russian name and the OSM id is `way 181829581` (the tower building) inside the
Kremlin multipolygon. No ambiguity: one tower at that coordinate.

## 3. Counts (quality check)

From `city/city.json` / `city/buildings.csv`:

| Item | Count |
|---|---|
| Whole buildings | **16** (plus **11** `building:part` pieces → 27 rows in `buildings.csv`) |
| Named buildings | **3** (Спасская башня; Республиканская детско-юношеская библиотека им. В. Х. Колумба; Бизнес-инкубатор) |
| Buildings with levels from OSM | 11 whole buildings (22 of 27 rows incl. parts) |
| Roads | **82** way segments |
| Areas (parks, water, squares, pitches) | **18** |
| Trees | **15** |
| Blender building objects | **25** (parts merged into their building) |
| Landscape objects in Blender | **82** |

Plausible? Yes for a 150 m circle centred on the Kremlin tower on the
Bruges embankment: the tower complex itself, a handful of embankment and
Воскресенский проспект buildings, the library, the business incubator, roads
and the park/embankment strip. Nothing was invented: every object comes from
the OSM extract; heights missing in OSM default per the skill (3 levels, house 2)
and are marked `levels_known=False` in `buildings.csv`.

## 4. Artifacts

| Artifact | Path |
|---|---|
| OSM source (Overpass JSON) | `source/map.json` |
| OSM source (archival XML, same elements) | `source/map.osm` |
| Work list | `city/buildings.csv` |
| City geometry | `city/city.json`, `city/city.js` |
| Extruded block model | `city/city.obj` (25 `o building_<id>` objects, ODbL header) |
| DEM terrain | `city/terrain.json` |
| Offline browser preview | `city/index.html` + `city/vendor/three.min.js` + `city/vendor/OrbitControls.js` + `city.js` + `folders.js` + `coverage.js` |
| Shot list | `shotlist/shotlist.md`, `shotlist/shotlist.html` |
| Building folders | `buildings/NN <name> [<osm id>]/{photos,frames,model,block.obj,TO_SHOOT.md}` + `buildings/STATUS.md` |
| Blender scene | `build/city.blend` |
| glTF exports | `build/landscape_real.glb`, `build/buildings_real.glb`, `build/buildings/B_<id>_real.glb` (25) |
| Placement + sources manifests | `build/placement.json`, `build/sources.json` |
| Screenshots | `screenshot.png`, `screenshot_tower.png` (also in `build/`) |
| Command log | `commands.md` |

## 5. Blender export

Blender **is** available on this machine (5.2.2 LTS, `C:\Program Files\Blender
Foundation\Blender 5.2\blender.exe`), so the export was run and is not a
blocker: `build/city.blend`, `landscape_real.glb`, `buildings_real.glb` and one
GLB per building. Collections are `Landscape` (one ground, roads, areas, trees)
and `Buildings` (one object per building, origin on its footprint). Two
renders were made from the `.blend` with Cycles CPU (`scripts/render_scene.py`).

## 6. Quality check

- Building count / named / roads: 16 (+11 parts) / 3 / 82.
- Buildings are **separate objects**: 25 `o building_*` groups in `city.obj`,
  25 per-building GLBs, 25 entries in `build/placement.json`.
- **Footprints preserved**: every placed object's x/y equals its OSM footprint
  centroid (max error 0.000 m); heights come from `building:levels`/`height`
  or the skill defaults; the tower keeps its 8-level pyramidal-roof part.
- **OSM attribution**: `city.json` `"attribution": "© OpenStreetMap contributors (ODbL)"`,
  the `city.obj` header, the preview credit line, `build/sources.json`, and
  every `buildings.csv` row has its OSM URL.
- **Terrain** (optional): Copernicus DEM GLO-30, cell 20 m, elevations
  79.62–107.49 m (embedded, normalized in `city.json`). Attribution kept in
  `city/terrain.json`: "Copernicus DEM GLO-30, © DLR e.V. 2010-2014 and
  © Airbus Defence and Space GmbH 2014-2018, provided under COPERNICUS by the
  European Union and ESA; all rights reserved."
- Preview is fully offline: the three.js and OrbitControls tags were pointed
  at `city/vendor/` (the skill says the viewer must work with no internet; the
  repo currently ships no vendor folder, so the libraries were downloaded
  once). Only the webfont stays online, which the skill explicitly allows
  (falls back to system fonts).

## 7. Self-check

**Done by scripts** (skill scripts, no model judgement inside):
OSM fetch (skill query), `osm2city.py` (city model, OBJ, preview data),
`fetch_dem.py` (terrain), `shotlist.py`, `house_folders.py`,
`blender_city.py` (scene, GLBs, placement), `doctor.py`.

**Done manually / with this run's helper scripts:**
geocoding disambiguation (English tower name is not in OSM); the Overpass
retry wrapper (`scripts/fetch_osm_retry.py`) after a 502 from one mirror;
archival OSM XML (`scripts/json_to_osm.py`); vendoring three.js and patching
`city/index.html`; the Blender render script (`scripts/render_scene.py`);
reviewing the counts and the screenshots.

**Data sources** (legal per `references/legal.md`): OpenStreetMap (ODbL) and
Copernicus DEM GLO-30 (free with credit). three.js is MIT, only for the viewer.
No Google/Yandex/2GIS maps, panoramas or 3D tiles were downloaded, traced or
used.

**Blockers / missing tools:** COLMAP is not installed (`doctor.py`), so the
photogrammetry branch of the skill was not attempted; it needs the user's own
photos or video, which this run does not have. No other step was blocked.

**What is missing for a higher-fidelity photogrammetry pass:** real captures
of each building (walk-round photos/video at 10–20 m, second lap higher, the
tower needs four facade passes plus a drone orbit per `references/capture.md`),
then per building: `extract_frames.py` → `photogrammetry.py --stage sparse`
(COLMAP) → `--stage mesh` (OpenMVS) → `fix_scan.py` → align to `block.obj` →
`blender_city.py --scans buildings/`. The folders are already prepared for
that: each has `photos/`, `frames/`, `model/` and a `TO_SHOOT.md` listing the
facades still needed.
