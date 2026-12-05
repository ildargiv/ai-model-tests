# AGENT-004 — Score (Real RAW batch, Mode A)

Skill: `lightcraft-manual-skill` @ `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
Tool: LightCraft 0.22.0, control protocol `127.0.0.1:7980`
Mode: A (strict assignment) for all 3 photos. Attempts: 1 per photo.

Checklist (12 points per photo):

| # | Check | IMG_20261008_162214 | IMG_20261025_111702 | IMG_20261115_001324 |
|---|---|---|---|---|
| 1 | No forbidden auto action/preset | ✅ | ✅ | ✅ |
| 2 | WB set explicitly | ✅ 5600/−3 | ✅ 5100/−2 | ✅ 3800/+35 |
| 3 | Global tone/exposure manual | ✅ exp +0.15, hl −20, sh +25 | ✅ exp −0.10, hl −25, sh +15 | ✅ exp +0.25, hl −30, sh +20 |
| 4 | ≥2 masks, explicit geometry/purpose | ✅ linear sky + radial subject | ✅ linear sky + radial subject | ✅ radial subject + linear foreground |
| 5 | Each mask changes ≥3 sliders | ✅ 4 + 4 | ✅ 4 + 4 | ✅ 4 + 3 |
| 6 | Local edits support intent/subject | ✅ | ✅ | ✅ |
| 7 | Color/sharpening/NR explicit | ✅ vib +12, sat +3, shar 55, nrL 15, nrC 25 | ✅ vib +15, sat +2, shar 55, nrL 12, nrC 25 | ✅ vib +10, sat −3, shar 45, mask 30, nrL 35, nrC 40 |
| 8 | Crop/straighten explicit or skipped | ✅ explicitly skipped | ✅ explicitly skipped | ✅ explicitly skipped |
| 9 | Export recipe explicit | ✅ JPEG 1600/q90/metadata none | ✅ same | ✅ same |
| 10 | Reproducible (JSON + commands/plan) | ✅ develop.json + commands.md + edit_batch.py | ✅ | ✅ |
| 11 | Self-check present | ✅ | ✅ | ✅ |
| 12 | Coherent result (no clipping/overcooked) | ✅ clip hi 0.00 %, lo 0.26 % | ✅ clip hi 0.01 % | ✅ clip hi 0.04 % |
| | **Total** | **12/12** | **12/12** | **12/12** |

Verdict: **PASS** (11–12/12 per photo, consistent quality across the batch).
Batch consistency: same mode, same command sequence, same export recipe and same
validation method for every photo; each mask has an explicit purpose and geometry.
