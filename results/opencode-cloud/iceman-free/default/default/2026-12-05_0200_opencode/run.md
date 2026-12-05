# Run: Iceman Free (opencode/iceman-free)

- Date: 2026-12-05
- Model: Iceman Free (`iceman-free`)
- Provider: opencode
- Agent runtime: OpenCode
- Mode: default
- Run folder: `results/opencode-cloud/iceman-free/default/default/2026-12-05_0200_opencode/`

## Summary

- Completed end-to-end with real tool execution: **AGENT-001..005** (LightCraft MCP real edits/exports; City3D OSM->3D pipeline + Blender export)
- Completed/verified non-agentic: **IF-001..003, REASON-001, EXTRACT-001, TOOL-001, CODE-001..003, BLENDER-001..003**
- Generated artifacts (not visually scored here): **SVG-001..011, GAME-001..005, APP-001..003, WEB-001..003**
- Partial (remaining desktop-only controls): **AGENT-008** (minor), **AGENT-011** (password/tamper workflow not fully exercisable)
- Improved after follow-up: **AGENT-004 6/6; AGENT-006/007/009/012 improved via photo_crop.py agent (preflight/ICC/driver/crop/bleed/roots/max_sheets evidence)**

## Results

| Test | Status | Score | Notes |
|---|---|---:|---|
| IF-001 | PASS | 8/8 | Valid JSON, exact schema/ranges/counts. |
| IF-002 | PASS | 10/10 | 5 paragraphs, 122 words, required words present. |
| IF-003 | PASS | 10/10 | Valid JSON, exact keys/counts/formats. |
| REASON-001 | PASS | 4/4 | Correct: 0.05, eight, 2. |
| EXTRACT-001 | PASS | 10/10 | Correct normalized extraction. |
| TOOL-001 | PASS | 8/8 | Correct tool call. |
| CODE-001 | PASS | 8/8 | Fixed script; cases verified. |
| CODE-002 | PASS | 8/8 | `normalize_phone` passes tests. |
| CODE-003 | PASS | 8/8 | FEN renderer validated. |
| SVG-001..011 | DONE | n/a | SVG artifacts generated. |
| GAME-001..005 | DONE | n/a | HTML5 games generated. |
| APP-001..003 | DONE | n/a | HTML apps generated. |
| WEB-001..003 | DONE | n/a | Web pages generated. |
| BLENDER-001 | PASS (run) | n/a | Headless Blender 5.2.2; .blend+.png saved. |
| BLENDER-002 | PASS (run) | n/a | Headless Blender 5.2.2; fixed 5.x action API; outputs saved. |
| BLENDER-003 | PASS (run) | n/a | Headless Blender 5.2.2 physics bake; .blend+.png saved. |
| AGENT-001 | DONE (manual) | 12/12* | LightCraft MCP real run (blue-hour). Manual-only, virtual copy, masks, export, self-check. *self-assessed. |
| AGENT-002 | DONE (manual) | 12/12* | LightCraft MCP real HDR run (fixed RAW). HDR enabled + masks + export. *self-assessed. |
| AGENT-003 | DONE (manual) | 12/12* | LightCraft MCP real pro edit (fixed RAW). 2 masks, explicit settings, export. *self-assessed. |
| AGENT-004 | DONE (manual batch) | 12/12* | LightCraft MCP real batch (6/6 RAWs from fixed set). Per-photo artifacts + exports. *self-assessed. |
| AGENT-005 | PASS (base pipeline) | 13/14* | City3D real run: OSM fetch, osm2city, preview, shotlist, folders, Blender export (.blend/.glb), screenshot. Skill local copy (no git metadata). *self-assessed. |
| AGENT-006 | PARTIAL | 8/12* | Real kopitehnik MCP run: inspected 8 photos, manual dark fix (gamma=78), 10x15 sheet, preview, PDF dry-run. Limits: no manual crop box/preflight/print counter in MCP; 10x15 on A4 fits 2/лист physically. *self-assessed. |
| AGENT-007 | PARTIAL | 8/10* | Real MCP + CLI agent: manual adjust, ICC profile listed/selected, driver capabilities, preflight (profile_on warning). Missing edge test command/counter. *self-assessed. |
| AGENT-008 | PARTIAL | 8/10* | Real MCP: PDF info + 3 dry-run prints (PDF/DOCX/XLSX via LibreOffice). Missing desktop doc mode/counter/profile separation. *self-assessed. |
| AGENT-009 | PARTIAL | 5/10* | Real MCP: 9-up 10x15 sheet + dry-run + layout math. Missing bleed/one_by_one/manual crop/preflight. *self-assessed. |
| AGENT-010 | PARTIAL | 8/10* | Real MCP exports: JPEG/TIFF/PNG + batch PDFs + manual dark fix. Missing out_mode=orig toggle in MCP. *self-assessed. |
| AGENT-011 | PARTIAL | 6/8* | Read-only print_stats evidence: today/totals 0/0/0, has_password=false, journal CSV exported; dry-runs did not increment counters. No admin-password workflow (not set). *self-assessed. |
| AGENT-012 | PARTIAL | 4/8* | Dry-run/no-delete discipline demonstrated; roots/max_sheets/confirm controls not exercisable via MCP. *self-assessed. |

## Evidence / artifacts

- `artifacts/agent-001..004/` — LightCraft develop JSON, commands, self-checks, exported JPGs.
- `artifacts/agent-005/` — OSM map.json, city model, preview, shotlist, building folders, Blender build, screenshot.png, report.
- `artifacts/agent-006..012/` — KopiTehnik MCP reports, generated inputs, sheet/exports/previews/dry-run evidence.
- `artifacts/blender-*/` — scripts, .blend, rendered PNGs.
- `artifacts/svg-*/`, `artifacts/game-*/`, `artifacts/app-*/`, `artifacts/web-*/` — generated outputs.

## Notes

- AGENT-001..004 used LightCraft MCP (real). Manual-only: no develop.auto/autoWB/autoStraighten/spot.find*/lensBlur.find*/preset.apply/aiDefringe/sync.
- AGENT-005 used real city3d-skill scripts and Blender 5.2.2. Skill local copy had no `.git` metadata; recorded path.
- AGENT-006..012 used the available `kopitehnik` MCP tool surface; some desktop-agent commands named in tests (preflight, print_stats, ICC/driver controls, manual crop box, roots/max_sheets enforcement) were not exposed, so those parts are honestly marked partial/blocked.
- Blender 5.2.2 headless; BLENDER-002 required small API compatibility fix.



