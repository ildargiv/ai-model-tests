# AGENT-004 / IMG_20261008_162214 (Mode A)

- Source: `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261008_162214.dng`
- Library photo id 145 → **virtual copy 151** (originals untouched)
- Tool: LightCraft 0.22.0 via control protocol (127.0.0.1:7980)
- Skill: `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Attempts: 1 (one edit pass; mask geometry was corrected with `mask.update` inside the same pass, see commands.md)

## 1) Shot analysis
- **Light**: daylight interior with a bright window on the upper left (zone colours: top-left `#547193` cool blue, centre `#a19073` warm, bottom `#242724` dark). Mixed cool daylight vs warm interior light.
- **WB**: as shot 5223 K / tint −7; set explicitly to **5600 K / −3**, keeping the interior warm while taking green out.
- **Dynamic range**: 640 px preview before edit: luma mean 96.3/255, p1 17, p99 214, highlight clipping 0.01 %, shadow clipping 0.1 %. Highlights are close to the ceiling, the lower third is dark.
- **Subject**: the warm mid-ground in the centre/lower half.
- **Distractions**: dark bottom edge and the cool/bright window competing with the subject.

## 2) Exact develop settings (manual values only, full JSON in `develop.json`)
| Group | Values |
|---|---|
| WB | temp **5600**, tint **−3** |
| Light | exposure **+0.15**, contrast **+8**, highlights **−20**, shadows **+25**, whites **+5**, blacks **−8** |
| Color | vibrance **+12**, saturation **+3** |
| Detail | sharpenAmount **55**, nrLuminance **15**, nrColor **25** |
| Crop | explicitly skipped: angle 0, full frame (`x0 0, y0 0, x1 1, y1 1`) |

## 3) Local masks (2)
1. **Sky / window cool** (`id 1`) — linear, start `(0.5, 0.42)` → end `(0.5, 0.0)` (strongest at the top edge). Purpose: cool and tame the bright window/daylight without touching the interior.
   Sliders (4): `temp −18`, `exposure −0.15`, `highlights −25`, `saturation +8`.
2. **Warm subject lift** (`id 2`) — radial, centre `(0.5, 0.62)`, `rx 0.42`, `ry 0.38`, angle 0°, feather 60. Purpose: open up the warm mid-ground subject.
   Sliders (4): `exposure +0.25`, `shadows +20`, `temp +8`, `clarity +10`.

## 4) Main problem and fix
The frame had a cool, bright window fighting a warm, dark interior; I cooled and restrained the window with a linear mask while lifting the warm subject with a radial mask, and set explicit WB/tone/colour/detail values globally.

## 5) Export recipe
JPEG, long edge **1600**, quality **90**, metadata **none**, filename `export.jpg`. Validation previews: JPEG long edge 640, quality 85 (`before.jpg`, `preview-after.jpg`).

## 6) Quantitative validation (640 px before → 640 px after)
| Metric | Before | After |
|---|---|---|
| luma mean | 96.3 | 95.2 |
| p1 / p99 | 17 / 214 | 12 / 200 |
| highlight clip % | 0.01 | 0.00 |
| shadow clip % | 0.10 | 0.26 |
| saturation % | 33.5 | 38.1 |

## Self-check
- Used only: `develop.reset` (setup, clean copy), `library.select`, `mask.add`, `mask.update`, `mask.adjust`, `develop.set`, `develop.get`, `app.export`.
- **No** `develop.auto`, auto WB, `crop.autoStraighten`, `geometry.upright`, `spot.findDust/findBlemishes`, `lensBlur.findSubject`, `preset.apply`, `aiDefringe.*`, `develop.sync/autoSync`, `develop.matchExposure`.
- WB, tone, colour, sharpening and NR are explicit numbers; crop is explicitly skipped; export has `metadata:none`.
