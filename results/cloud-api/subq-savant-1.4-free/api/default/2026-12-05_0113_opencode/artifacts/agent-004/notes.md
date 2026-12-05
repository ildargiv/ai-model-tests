# AGENT-004 — Notes

- Test: AGENT-004 LightCraft Real RAW batch (assignment + pro mode), v1, 12-point checklist, Mode A.
- Skill: `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9` (SKILL.md + references/masks-spots.md + commands-edit.md read).
- Tool: LightCraft 0.22.0, control protocol on `127.0.0.1:7980`.
- Source set: `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\` (6 DNG). Tested 3 of 6:
  - IMG_20261008_162214 → photo 145 → virtual copy **151**
  - IMG_20261025_111702 → photo 146 → virtual copy **152**
  - IMG_20261115_001324 → photo 147 → virtual copy **153**
  Originals untouched; each copy was reset first so the edit starts from neutral.
- Deliverables per photo: `analysis.md`, `develop.json`, `commands.md`, `before.jpg`, `preview-after.jpg`, `export.jpg`.
- Batch tooling: `edit_batch.py` (reproducible driver), `compare.py` (before/after metrics), `metrics.json`.

## Deviations / notes
- `mask.add` for linear masks ignores `start/end` in 0.22.0 (documented in the skill), and radial `center` was also not honoured on add; all mask geometry was set with `mask.update` in the same edit pass. This is a tooling correction, not a second attempt.
- `feather` for radial masks is on the 0..100 scale (60/55/70 used).
- The earlier `preview.jpg` files exported from the master photos were discarded as before/after baselines because those masters carried prior edits; `before.jpg` was re-exported after the reset.
- No auto, preset, straighten, sync or AI-finder command was used in any photo.
- `IMG_20261115_161347/`: exploratory export from the preparation phase; it is not part of this scored batch (no reset/validation pass) and is kept for reference only.

Score: see `score.md` (12/12 on all three photos → PASS).
