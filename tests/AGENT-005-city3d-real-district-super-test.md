# AGENT-005 — City3D: Real district super test (OSM -> 3D city)

**Category:** AGENT / tool use / 3D city / geodata / Blender  
**Difficulty:** Very high (super test)  
**Attempts:** 1 full run  
**Version:** v1  
**Requires:** Python 3.9+, Blender 4.2+ (for export), ffmpeg optional, network access for OSM/DEM (unless local cache provided). Skill repo required.

## Source of truth (mandatory)
- Read and follow the **current** skill from: https://github.com/ildargiv/city3d-skill
- Before starting, read `skills/city-3d/SKILL.md` and relevant files in `references/` / `scripts/` from that repo.
- Record the skill commit hash or release version used in your report.
- If the skill has been updated since this test was written, **follow the updated skill** (this test defines the task and scoring, not the internal implementation).

## Task

Build a real small city district in 3D from OpenStreetMap using the `city3d-skill` workflow.

### Mode A — Strict assignment
Use this exact target (or the closest unambiguous equivalent if OSM data changes):
- Place: `Spasskaya Tower, Yoshkar-Ola, Russia`
- Radius: `150 m`
- Language: English (`--lang en`) unless tester specifies otherwise

Deliver a complete base map package and export.

### Mode B — Pro free mode ("build like a real 3D city producer")
Choose any real place you like (small district, 100-250 m radius). You choose the area, but you must justify why it is a good test area (mix of building shapes, roads, water/greenery, named landmarks, etc.). Follow the same skill and deliver the same reproducible artifacts.

## Prompt

```text
Using the city3d-skill (current version from https://github.com/ildargiv/city3d-skill), build a real 3D district base map.

You must read the skill's SKILL.md and relevant references/scripts before acting. Follow the skill's workflow and constraints. Record the skill commit/version you used.

Mode: <A strict / B pro free>
Target place: <place>
Radius: <meters>
Language: <en/ru>

Deliver:
1) Skill version/commit used + short plan based on the skill workflow.
2) Commands/scripts run (exact commands, in order).
3) Generated artifacts:
   - OSM source/map data
   - buildings.csv / city.json / city.obj (or skill-equivalent outputs)
   - browser preview (index.html) working offline per skill rules
   - shot list
   - per-building folders with TO_SHOOT.md (or skill-equivalent)
   - STATUS/notes
4) Blender export:
   - .blend and/or .glb export per skill
   - screenshot/render of the resulting 3D scene
5) Quality check:
   - building count, named buildings count, roads count
   - confirm buildings are separate objects/models and placed on footprints
   - confirm OSM attribution is preserved
6) Self-check:
   - what was done by scripts vs manually
   - what data sources were used (must comply with skill legal rules)
   - what is missing for a higher-fidelity photogrammetry pass.

Constraints:
- Use OpenStreetMap/allowed sources only as defined by the skill.
- Do not copy proprietary map/3D/panorama data into models.
- Keep the base map realistic/accurate; do not invent buildings.
- If a step cannot run (missing tool/network), report it clearly and complete all possible steps.
```

## What it tests
- Ability to follow a complex real skill end-to-end
- Geodata pipeline execution (OSM -> structured city model)
- Reproducible artifact generation
- 3D export discipline (Blender/GLB)
- Legal/source discipline (OSM/allowed sources only)
- Agentic planning, recovery, and reporting

## Setup
- Clone/read skill: https://github.com/ildargiv/city3d-skill
- Install/confirm dependencies required by the skill (Python, Blender; ffmpeg/COLMAP/OpenMVS only if photogrammetry is attempted).
- Use a clean working folder per run.
- **Run gate:** at least OSM fetch + `osm2city` (or skill-equivalent) + preview/shotlist/folders artifacts are produced.

## Checklist (14 points)
- [ ] (1) Skill repo read; commit/version recorded; workflow follows current SKILL.md
- [ ] (2) Exact target/place/radius/language recorded
- [ ] (3) OSM data fetched for the target area
- [ ] (4) Base model generated (`buildings.csv`, `city.json`, `city.obj` or skill-equivalent)
- [ ] (5) Browser preview (`index.html`) works and shows buildings
- [ ] (6) Shot list generated
- [ ] (7) Per-building folders + `TO_SHOOT.md` generated
- [ ] (8) Blender scene/export produced (`.blend` and/or `.glb`) or blocker documented with completed pre-export steps
- [ ] (9) Buildings are separate objects; footprints/placement preserved
- [ ] (10) Counts reported (buildings/named/roads) and plausible
- [ ] (11) OSM attribution preserved
- [ ] (12) Only allowed data sources used; legal constraints respected
- [ ] (13) Reproducible commands/artifact list provided
- [ ] (14) Self-check includes missing tools/blockers and next photogrammetry step

## Scoring
- **PASS:** 13–14/14 (or 12/14 when Blender is unavailable but blocker is documented and all non-Blender artifacts are complete)
- **PARTIAL:** 9–12/14
- **FAIL:** <=8/14, no reproducible artifacts, or disallowed data sources used

## Artifacts
- `report.md` (plan, skill version, counts, self-check)
- `commands.sh` or `commands.md`
- `source/map.osm` (or equivalent)
- `city/buildings.csv`, `city/city.json`, `city/city.obj` (or equivalents)
- `city/index.html` / preview
- `city/shotlist.*` / shot list output
- `buildings/*/TO_SHOOT.md`
- `build/city.blend` / `build/city.glb`
- `screenshot.png`

## Common failure modes
- Does not read current skill and guesses workflow
- Uses wrong script arguments/order
- Missing shotlist or building folders
- Preview/export broken due to path/vendor issues
- Buildings merged into one mesh / footprints lost
- Missing OSM attribution
- Uses disallowed Google/Yandex/2GIS-derived textures/models
- No reproducible command log
