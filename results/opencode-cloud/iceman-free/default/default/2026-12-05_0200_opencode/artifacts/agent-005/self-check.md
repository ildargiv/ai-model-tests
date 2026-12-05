# AGENT-005 — Self-check

## Checklist
- [x] Skill read (SKILL.md + legal/engines/capture refs + scripts list); local copy used; commit not available in local copy (documented).
- [x] Exact target recorded: Spasskaya Tower, Yoshkar-Ola, Russia; lat 56.632496 lon 47.908975; radius 150m; lang en.
- [x] OSM data fetched (map.json).
- [x] Base model generated (buildings.csv, city.json, city.obj).
- [x] Browser preview exists (city/index.html + city.js/vendor).
- [x] Shot list generated.
- [x] Per-building folders + TO_SHOOT.md generated (16 folders).
- [x] Blender scene/export produced (city.blend, buildings_real.glb, landscape_real.glb, placement.json, sources.json).
- [x] Buildings are separate objects; footprints/placement preserved by pipeline.
- [x] Counts reported: 27 CSV rows (16 buildings + 11 parts), 10 named, 80 roads, 17 areas, 15 trees.
- [x] OSM attribution preserved by skill outputs.
- [x] Only allowed data sources used (OSM/Overpass/Nominatim only).
- [x] Reproducible commands/artifact list provided.
- [x] Blockers/next photogrammetry step documented.

## Notes
- fetch_osm printed a transient 502 line but completed and saved map.json (exit code artifact noted).
- Blender full path used because `blender` was not on PATH.
- Screenshot rendered from exported .blend for visual proof.
