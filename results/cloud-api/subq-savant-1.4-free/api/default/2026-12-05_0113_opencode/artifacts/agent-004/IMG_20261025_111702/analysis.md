# AGENT-004 / IMG_20261025_111702 (Mode A)

- Source: `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261025_111702.dng`
- Library photo id 146 → **virtual copy 152** (originals untouched)
- Tool: LightCraft 0.22.0 via control protocol (127.0.0.1:7980)
- Skill: `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Attempts: 1 (one edit pass; mask geometry corrected with `mask.update` inside the same pass)

## 1) Shot analysis
- **Light**: bright daylight exterior, portrait orientation (camera orientation "Rotated 90° CW" is applied by LightCraft), very large blue sky in the top half, scene in the lower half. Shot at 1/11676 s.
- **WB**: as shot 4770 K / tint −8; set explicitly to **5100 K / −2** to keep the sky blue but stop it going cyan.
- **Dynamic range**: 640 px preview before edit: luma mean 156.7/255 (bright), p1 66 (washed shadows), p99 246 (sky near clipping), highlight clipping 0.1 %, shadow clipping 0 %. The problem is high-key flatness, not crushed shadows.
- **Subject**: the structure in the lower half.
- **Distractions**: a very dominant sky pulling attention from the subject.

## 2) Exact develop settings (manual values only, full JSON in `develop.json`)
| Group | Values |
|---|---|
| WB | temp **5100**, tint **−2** |
| Light | exposure **−0.10**, contrast **+12**, highlights **−25**, shadows **+15**, whites **+8**, blacks **−10** |
| Color | vibrance **+15**, saturation **+2** |
| Detail | sharpenAmount **55**, nrLuminance **12**, nrColor **25** |
| Crop | explicitly skipped: angle 0, full frame; the horizon/verticals were checked and needed no straighten |

## 3) Local masks (2)
1. **Sky top cool-down** (`id 1`) — linear, start `(0.5, 0.35)` → end `(0.5, 0.0)` (strongest at the top edge). Purpose: recover the sky, keep it blue, stop it dominating.
   Sliders (4): `temp −10`, `exposure −0.2`, `highlights −20`, `saturation +10`.
2. **Lower subject lift** (`id 2`) — radial, centre `(0.5, 0.68)`, `rx 0.45`, `ry 0.30`, angle 0°, feather 55. Purpose: separate and open the subject against the sky.
   Sliders (4): `exposure +0.2`, `shadows +15`, `clarity +8`, `saturation +5`.

## 4) Main problem and fix
The image was a high-key blue-sky frame with a washed lower half; I pulled the sky back with a linear mask, lifted and clarified the subject with a radial mask, and added global contrast with explicit WB/tone values.

## 5) Export recipe
JPEG, long edge **1600**, quality **90**, metadata **none**, filename `export.jpg`. Validation previews: JPEG long edge 640, quality 85 (`before.jpg`, `preview-after.jpg`).

## 6) Quantitative validation (640 px before → 640 px after)
| Metric | Before | After |
|---|---|---|
| luma mean | 156.7 | 138.5 |
| p1 / p99 | 66 / 246 | 58 / 232 |
| highlight clip % | 0.10 | 0.01 |
| shadow clip % | 0.00 | 0.00 |
| saturation % | 25.0 | 31.8 |

Note: earlier `preview.jpg` of the original was discarded as a baseline because the master photo carried previous edits; `before.jpg` was re-exported from the reset virtual copy.

## Self-check
- Used only: `develop.reset` (setup), `library.select`, `mask.add`, `mask.update`, `mask.adjust`, `develop.set`, `develop.get`, `app.export`.
- **No** `develop.auto`, auto WB, `crop.autoStraighten`, `geometry.upright`, `spot.findDust/findBlemishes`, `lensBlur.findSubject`, `preset.apply`, `aiDefringe.*`, `develop.sync/autoSync`, `develop.matchExposure`.
- WB, tone, colour, sharpening and NR are explicit numbers; crop is explicitly skipped; export has `metadata:none`.
