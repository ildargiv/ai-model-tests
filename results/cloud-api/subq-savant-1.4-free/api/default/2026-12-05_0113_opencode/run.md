# Test run report

## Meta
- Date/time: 2026-12-05 01:13 (local)
- GPU/HW: none local for inference - API model; tester machine: AMD Ryzen 7 5800U + Radeon iGPU, 16 GB class laptop
- Model: SubQ Savant 1.4 Free (`subq-savant-1.4-free`)
- Quant/size: API (quantization not exposed)
- Reasoning level: default
- Engine/runtime: OpenCode agent harness (code mode), Windows 11
- Context: harness-managed
- Settings (temp, top_p, top_k, seed, max_tokens, reasoning_budget): provider defaults, not exposed
- Test suite: ai-model-tests @ 072f76a
- Tester (GitHub): ildargiv (via OpenCode)

## Results

| Test | Result | Score | Notes | Artifact |
|---|---|---:|---|---|
| SVG-001 | PASS | 8/8 | Lobster conductor; dense scene, counts exact | artifacts/svg-001/ |
| SVG-002 | PASS | 9/10 | Snail house cross-section; readability deduction (tiny props) | artifacts/svg-002/ |
| SVG-003 | PASS | 8/8 | Clock 10:10:30; exact hand angles, 60 ticks | artifacts/svg-003/ |
| SVG-004 | PASS | 9/9 | Burger exploded diagram; 9 layers, leaders, dimension arrow | artifacts/svg-004/ |
| SVG-005 | PASS | 10/10 | Two-panel robot comic; consistent geometry across panels | artifacts/svg-005/ |
| SVG-006 | PASS | 12/12 | Treasure map; all 12 elements, compass, dotted path | artifacts/svg-006/ |
| SVG-007 | PASS | 11/12 | Rube Goldberg; hammer sits short of the toaster button | artifacts/svg-007/ |
| SVG-008 | PASS | 8/8 | Seamless art-deco botanical tile; 4 colours, 7 motifs, accent x4; 3x3 repeat checked | artifacts/svg-008/ |
| SVG-009 | PASS | 8/8 | 2 s SMIL bounce loop; gravity splines, squash/stretch, synced shadow, seamless | artifacts/svg-009/ |
| SVG-010 | PASS | 10/10 | Isometric room corner; one 2:1 projection, 8x8 floor, full furnishing, correct depth order | artifacts/svg-010/ |
| SVG-011 | PASS | 8/8 | Stylized Penrose tribar; Müller-Lyer equal 300 px lines; Adelson checker shadow (#787878 both) | artifacts/svg-011/ |
| GAME-001 | PASS | 10/10 | Mario platformer; 1 fix after validation (enemies init) | artifacts/game-001/ |
| GAME-002 | PASS | 10/10 | Dungeon 19x13, 3 keys, locked door, 2 enemies, timer | artifacts/game-002/ |
| GAME-003 | PASS | 10/10 | Neon Arkanoid, 50 bricks, 3 brick types, pause/restart | artifacts/game-003/ |
| GAME-004 | PASS | 10/10 | Astro Jumper, 4 platform types, procedural recycling, localStorage best | artifacts/game-004/ |
| GAME-005 | PASS | 10/10 | Sokoban, 3 levels BFS-verified solvable; undo/restart/HUD/touch/skins - browser-tested | artifacts/game-005/ |
| APP-001 | PASS | 10/10 | Pomodoro: presets, clamping 1-120, ring, title, beep, shortcuts | artifacts/app-001/ |
| APP-002 | PASS | 12/12 | Retro OS: draggable windows, calculator, Notes localStorage; 1 fix | artifacts/app-002/ |
| APP-003 | PASS | 10/10 | Canvas paint: brush/eraser/line/rect/fill, 12 swatches, 30-step undo, PNG save/load, shortcuts | artifacts/app-003/ |
| WEB-001 | PASS | 12/12 | Product landing page (Kettle & Co): sticky header, hero, 3 features/pricing tiers, FAQ accordion, newsletter; headless browser 26 checks x3 widths | artifacts/web-001/ |
| WEB-002 | PASS | 12/12 | Analytics dashboard: 120-order dataset, 4 KPIs (consistency verified vs data), line/bar charts, sorting, pagination, filters, theme, a11y; headless browser 28 checks x2 widths | artifacts/web-002/ |
| IF-001 | PASS | 8/8 | Valid JSON, exact schema, no extra prose | artifacts/if-001/ |
| IF-002 | PASS | 10/10 | 5 paragraphs, 129 words, all 6 required words, 3rd para one sentence | artifacts/if-002/ |
| IF-003 | PASS | 10/10 | Exact keys, 4-word headline, kebab slug, 2 sentences / 30 words body | artifacts/if-003/ |
| EXTRACT-001 | PASS | 10/10 | Date normalized to 2026-11-12, EUR, 3 items, total 19.6 | artifacts/extract-001/ |
| CODE-001 | PASS | 8/8 | Both error paths exact; numeric descending sort; top-N with header | artifacts/code-001/ |
| CODE-002 | PASS | 8/8 | All 9 provided assertions pass | artifacts/code-002/ |
| CODE-003 | PASS | 8/8 | FEN to ASCII chess board; validation, --letters, --flip, edge cases handled | artifacts/code-003/ |
| REASON-001 | PASS | 4/4 | 0.05 / eight / 2 | artifacts/reason-001/ |
| TOOL-001 | PASS | 8/8 | get_weather(Tokyo, fahrenheit), no extra args | artifacts/tool-001/ |
| BLENDER-001 | PASS | 12/12 | Desk still life; headless Cycles CPU render; .blend verified | artifacts/blender-001/ |
| BLENDER-002 | PASS | 12/12 | Mechanical clock 10:10:30, meshing gears, 240-frame animation | artifacts/blender-002/ |
| AGENT-001 | PASS | 12/12 | Fixed RAW source IMG_20261115_003357 (copy 160), manual LightCraft; top-gradient + warm-glow masks, explicit grading, export JPG | artifacts/agent-001/ |
| AGENT-002 | PASS | 9/10 | Fixed RAW source IMG_20261115_162848 (copy 161), manual HDR + 2 masks; HDR export requested but this build wrote no gain map | artifacts/agent-002/ |
| AGENT-003 | PASS | 12/12 | Fixed RAW source IMG_20261115_161347 (copy 162), pro theme "cool dusk, warm last light"; 2 masks, explicit grading, export JPG | artifacts/agent-003/ |
| AGENT-004 | PASS | 12/12 | Real RAW batch (3 DNG, Mode A, manual LightCraft MCP): explicit WB/tone/colour/NR, 2 masks each (≥3 sliders), JPEG exports metadata=none | artifacts/agent-004/ |
| AGENT-005 | PASS | 14/14 | Spasskaya Tower, Yoshkar-Ola 150 m; 16 buildings, offline preview, Blender .blend/GLB export | artifacts/agent-005/ |
| AGENT-006 | PASS | 11/12 | KopiTehnik Print desk: 8 photos + invoice, dry-run only; 53 dpi photo flagged; 4 photo sheets + 1 doc sheet | artifacts/agent-006/ |
| AGENT-007 | PARTIAL | 8/10 | Colour-managed print: ICC Stylus Photo 1400/1410 applied; dry-run blocked by driver 3 mm margin; add_edge_test unavailable | artifacts/agent-007/ |
| AGENT-008 | PASS | 9/10 | Document desk via converter MCP: 2-page invoice A4, DOCX x2 copies, XLSX A3 - all dry-run; counter API unavailable | artifacts/agent-008/ |
| AGENT-009 | PASS | 10/10 | Multi-photo sheet layout via KopiTehnik Print 1.9.0: 12 photos triaged, 9-up 10x15 composed, bleed +2 top/bottom, one_by_one/job_pause=2, 4 planned sheets - dry-run only | artifacts/agent-009/ |
| AGENT-010 | PASS | 10/10 | Export pipeline: 6 photos, manual dark fixes (37->80.5, 39.7->88.2), JPEG q95/TIFF LZW/PNG, 6-page 10x15 PDF, orig + custom save modes, low-res 53 dpi warned, originals sha256-verified - no printing | artifacts/agent-010/ |
| AGENT-011 | PASS | 8/8 | Counter/journal audit: 0 entries, no admin password on this machine; 2 photo + 1 doc dry-runs left the counter unchanged (dry-run never reaches the printer); CSV exported; reconciliation 3 planned vs 0 counted | artifacts/agent-011/ |
| AGENT-012 | PASS | 8/8 | Safety controls: dry-run marker confirmed, outside-roots path refused (path_not_allowed), max_sheets=2 refused a 5-sheet job (too_many_sheets), no auto-confirm, delete refused - no bypass | artifacts/agent-012/ |
| WEB-003 | PASS | 12/12 | HELIOS DYNAMICS 2140 showcase; boot, canvas constellation, quantum core, holo cards, palette - 22/22 checks in a real browser | artifacts/web-003/ |

## Run notes

- The model was run inside an agent harness with tools. For the no-tools tests (IF / EXTRACT / REASON / TOOL / CODE) the prompt was answered in a single shot and the raw output saved before any validation; validation scripts are included in `artifacts/validate_text_tests.py`.
- Single-attempt policy for artifact tests: one generation pass, then validation (render / run / open). Any fix after validation is recorded in the per-test `notes.md` as a retry.
- Self-scored against the public checklists; subjective SVG/GAME/APP checks are the model's own judgment and deserve human review.
- BLENDER tests require Blender; availability/blockers are recorded in their `notes.md`.
- AGENT-001..003 were completed manually via LightCraft MCP/control (skill `lightcraft-manual-skill` commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`) after a background subagent hit the provider free-usage limit. AGENT-004 was completed in the same manual way on 3 real DNGs (Mode A, virtual copies 151-153).
- Hardware/quant metadata is unexposed for this API model; the results hierarchy uses `cloud-api` for that reason.

## Per-test details

See `artifacts/<test-id>/notes.md` for each test's checklist, score, verdict and failure modes.
