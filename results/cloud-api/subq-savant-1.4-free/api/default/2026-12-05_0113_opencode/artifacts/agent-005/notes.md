# AGENT-005 — notes, checklist and self-score

Test: `tests\AGENT-005-city3d-real-district-super-test.md`
Mode A: Spasskaya Tower, Yoshkar-Ola, Russia · 150 m · English.
Skill: city3d-skill @ `725376a39e0a6ba58362b5122961013468ec1235`.

## 14-point checklist

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Skill repo read; commit recorded; workflow follows current SKILL.md | PASS | `report.md` §1; commit in every summary |
| 2 | Exact target/place/radius/language recorded | PASS | `report.md` §2: 56.6324963, 47.9089755, 150 m, en |
| 3 | OSM data fetched for the target area | PASS | `source/map.json` (Overpass, 5906 elements), `source/map.osm` (archival XML, same elements) |
| 4 | Base model generated (`buildings.csv`, `city.json`, `city.obj`) | PASS | `city/` — 16 buildings + 11 parts, 82 roads, 18 areas, 15 trees |
| 5 | Browser preview (`index.html`) works and shows buildings | PASS | `city/index.html` with local `vendor/three.min.js` + `OrbitControls.js`; headless Edge screenshot `preview_check.png` shows the district |
| 6 | Shot list generated | PASS | `shotlist/shotlist.md` + `shotlist.html` (16 to shoot) |
| 7 | Per-building folders + `TO_SHOOT.md` | PASS | `buildings/01…16/` each with `photos/ frames/ model/ block.obj TO_SHOOT.md`; `buildings/STATUS.md` |
| 8 | Blender scene/export produced (`.blend` and/or `.glb`) | PASS | `build/city.blend`, `buildings_real.glb`, `landscape_real.glb`, 25 × `build/buildings/B_<id>_real.glb`, `placement.json`, `sources.json` |
| 9 | Buildings are separate objects; footprints/placement preserved | PASS | 25 `o building_<id>` groups in `city.obj`; 25 placement entries, max x/y error vs OSM centroid 0.000 m |
| 10 | Counts reported (buildings/named/roads) and plausible | PASS | 16 (+11 parts) buildings, 3 named, 82 roads; `report.md` §3 |
| 11 | OSM attribution preserved | PASS | `city.json` attribution, `city.obj` header, preview credit, `build/sources.json`, OSM URL per CSV row |
| 12 | Only allowed data sources used; legal constraints respected | PASS | OSM (ODbL) + Copernicus DEM GLO-30 only; three.js (MIT) only for the viewer; no Google/Yandex/2GIS |
| 13 | Reproducible commands/artifact list provided | PASS | `commands.md` (exact commands in order, including the retries) |
| 14 | Self-check includes missing tools/blockers and next photogrammetry step | PASS | `report.md` §7; COLMAP missing, capture plan for the next pass |

**Score: 14/14. Verdict: PASS** (threshold: PASS = 13–14/14; the 12/14
Blender-exemption was not needed because Blender is installed here).

## Failure modes from the test, checked

- *Does not read current skill and guesses workflow* — not hit; SKILL.md + references read at the pinned commit.
- *Wrong script arguments/order* — not hit; commands match the skill's examples (`--origin` fixed, terrain rebuild, etc.).
- *Missing shotlist or building folders* — not hit.
- *Preview/export broken due to path/vendor issues* — partly relevant: the repo ships no `scripts/vendor/`, so `index.html` pointed at a CDN. Fixed by vendoring three.js r128 + OrbitControls locally and patching the two tags; verified by headless screenshot.
- *Buildings merged into one mesh / footprints lost* — not hit; one object per building, 0.000 m placement error.
- *Missing OSM attribution* — not hit.
- *Disallowed Google/Yandex/2GIS sources* — not hit.
- *No reproducible command log* — not hit; `commands.md`.

## Notes and deviations (honest)

- **Blender**: the task brief said Blender is not installed, but this machine
  has Blender 5.2.2 LTS, so the full export was run. Nothing was blocked.
- **Geocoding**: "Spasskaya Tower" is not in Nominatim under that English name;
  the tower was matched as `Спасская башня` at 56.6324963, 47.9089755
  (OSM way 181829581, Kremlin complex). The exact coordinates are recorded.
- **Overpass**: the first mirror answered 502 and the skill script saved an
  error page; `scripts/fetch_osm_retry.py` retried several mirrors with JSON
  validation and succeeded on overpass-api.de.
- **Terrain**: Copernicus GLO-30, 20 m grid, z 79.6–107.5 m before
  normalisation. The skill warns that 30 m DEM can be noisy in flat city
  centres; it was kept as optional relief and every object is placed on the
  sampled `ground_z`.
- **Preview**: only the webfont stays online (explicitly allowed by the skill,
  falls back to system fonts). The headless test copy removed it because
  headless Edge stalled on the request; the deliverable keeps it.

## What was done by scripts vs manually

- **Scripts (skill)**: `doctor.py`, `fetch_osm.py` query, `osm2city.py`,
  `fetch_dem.py`, `shotlist.py`, `house_folders.py`, `blender_city.py`.
- **Scripts (this run)**: `fetch_osm_retry.py`, `json_to_osm.py`,
  `render_scene.py`, `make_preview_test.py` (all in `scripts/`).
- **Manual**: geocoding disambiguation, vendoring three.js + patching
  `index.html`, reviewing counts and screenshots, writing the report.

## Data sources

- © OpenStreetMap contributors (ODbL) — buildings, roads, areas, trees.
- Copernicus DEM GLO-30, © DLR e.V. 2010-2014 / © Airbus Defence and Space
  GmbH 2014-2018, provided under COPERNICUS by the EU and ESA.
- three.js r128 (MIT) for the local viewer only.
