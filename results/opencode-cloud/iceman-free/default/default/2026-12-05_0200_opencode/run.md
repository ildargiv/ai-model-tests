# Run: ai-model-tests

- Date: 2026-12-05
- Model: Iceman Free
- Provider: opencode
- Model ID: iceman-free
- Engine/runtime: OpenCode (agentic coding harness)
- Reasoning mode: default
- Hardware: Windows machine (local environment)
- Notes: "Do all tests" run. Some tests depend on specific apps/assets (LightCraft RAW photos, KopiTehnik printer, City3D district workflow) and were not fully executed end-to-end; artifacts/scripts produced where possible. Blender tests were executed headlessly with Blender 5.2.2.

## Summary

| Test | Status | Score | Notes |
|---|---|---:|---|
| IF-001 | PASS | 8/8 | Valid JSON, exact schema/ranges/counts |
| IF-002 | PASS | 10/10 | 5 paragraphs, 122 words, required words present, 3rd paragraph 1 sentence |
| IF-003 | PASS | 10/10 | Valid JSON, exact keys, counts/formats satisfied |
| REASON-001 | PASS | 4/4 | 0.05 / eight / 2 |
| EXTRACT-001 | PASS | 10/10 | Correct normalized JSON extraction |
| TOOL-001 | PASS | 8/8 | Correct tool + arguments, no extra keys |
| CODE-001 | PASS | 8/8 | Fixed script; missing-args/missing-file/top-N cases verified |
| CODE-002 | PASS | 8/8 | normalize_phone passes provided tests |
| CODE-003 | PASS | 8/8 | FEN parser/renderer works; start/empty/invalid/flip/letters verified |
| SVG-001 | DONE | n/a | SVG artifact generated |
| SVG-002 | DONE | n/a | SVG artifact generated |
| SVG-003 | DONE | n/a | SVG artifact generated (clock 10:10:30 geometry) |
| SVG-004 | DONE | n/a | SVG artifact generated |
| SVG-005 | DONE | n/a | SVG artifact generated |
| SVG-006 | DONE | n/a | SVG artifact generated |
| SVG-007 | DONE | n/a | SVG artifact generated |
| SVG-008 | DONE | n/a | SVG artifact generated |
| SVG-009 | DONE | n/a | SVG artifact generated (SMIL animation) |
| SVG-010 | DONE | n/a | SVG artifact generated |
| SVG-011 | DONE | n/a | SVG artifact generated (illusions) |
| GAME-001 | DONE | n/a | Single-file HTML platformer generated |
| GAME-002 | DONE | n/a | Single-file HTML dungeon game generated |
| GAME-003 | DONE | n/a | Single-file HTML Arkanoid generated |
| GAME-004 | DONE | n/a | Single-file HTML Astro Jumper generated |
| GAME-005 | DONE | n/a | Single-file HTML Sokoban (3 levels) generated |
| APP-001 | DONE | n/a | Single-file Pomodoro timer generated |
| APP-002 | DONE | n/a | Single-file retro desktop OS generated |
| APP-003 | DONE | n/a | Single-file paint app generated |
| WEB-001 | DONE | n/a | Single-file landing page generated |
| WEB-002 | DONE | n/a | Single-file analytics dashboard generated |
| WEB-003 | DONE | n/a | Single-file futuristic showcase generated |
| BLENDER-001 | PASS (run) | n/a | Script ran in Blender 5.2.2 headless; .blend + .png saved |
| BLENDER-002 | PASS (run) | n/a | Script ran after Blender 5.x action API fix; .blend + .png saved |
| BLENDER-003 | PASS (run) | n/a | Physics bake/render script executed; .blend + .png saved |
| AGENT-001..004 | SKIPPED | n/a | Requires LightCraft photo workflow/assets; not executed end-to-end |
| AGENT-005 | SKIPPED | n/a | Requires City3D/OSM district workflow; not executed end-to-end |
| AGENT-006..012 | SKIPPED | n/a | Requires KopiTehnik Print environment/tasks; not executed end-to-end |

## Environment notes
- Blender: C:\Program Files\Blender Foundation\Blender 5.2\blender.exe (Blender 5.2.2)
- LightCraft CLI detected: C:\Users\User\.local\bin\lightcraft.bat
- KopiTehnik/City3D folders present in workspace.

