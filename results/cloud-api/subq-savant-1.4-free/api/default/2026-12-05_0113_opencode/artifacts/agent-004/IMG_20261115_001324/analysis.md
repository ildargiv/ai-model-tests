# AGENT-004 / IMG_20261115_001324 (Mode A)

- Source: `C:\Users\User\Desktop\Honor r200\Новая папка\ТЕСТ\IMG_20261115_001324.dng`
- Library photo id 147 → **virtual copy 153** (originals untouched)
- Tool: LightCraft 0.22.0 via control protocol (127.0.0.1:7980)
- Skill: `lightcraft-manual-skill` @ commit `0e1891812e3dc0b5a86e607e5f93f2a493c78bc9`
- Attempts: 1 (one edit pass; mask geometry corrected with `mask.update` inside the same pass)

## 1) Shot analysis
- **Light**: night/low-light, shutter 1/20 s, warm artificial light sources, dark foreground. Portrait orientation.
- **WB**: as shot 4060 K / tint **+66** (very magenta, typical of mixed sodium/LED night light); set explicitly to **3800 K / +35**, keeping a warm night mood while halving the magenta cast.
- **Dynamic range**: 640 px preview before edit: luma mean 88.7/255, p1 40, p99 218, highlight clipping 0.14 %, shadow clipping 0.01 %. Lights are the clipping risk; shadows are dark but not crushed.
- **Subject**: the lit centre of the frame.
- **Distractions**: the dark foreground pulling weight to the bottom; sensor noise in shadows.

## 2) Exact develop settings (manual values only, full JSON in `develop.json`)
| Group | Values |
|---|---|
| WB | temp **3800**, tint **+35** |
| Light | exposure **+0.25**, contrast **+10**, highlights **−30**, shadows **+20**, whites **+5**, blacks **−5** |
| Color | vibrance **+10**, saturation **−3** (keeps night colours from getting noisy) |
| Detail | sharpenAmount **45**, sharpenMasking **30**, nrLuminance **35**, nrColor **40** |
| Crop | explicitly skipped: angle 0, full frame; no horizon re-alignment needed |

## 3) Local masks (2)
1. **Night subject glow** (`id 1`) — radial, centre `(0.5, 0.45)`, `rx 0.40`, `ry 0.35`, angle 0°, feather 70. Purpose: open the lit subject without blowing the lamps.
   Sliders (4): `exposure +0.3`, `shadows +15`, `clarity +10`, `temp −5`.
2. **Foreground calm** (`id 2`) — linear, start `(0.5, 0.75)` → end `(0.5, 1.0)` (strongest at the bottom edge). Purpose: hold the dark foreground down so it does not compete with the subject.
   Sliders (3): `exposure −0.2`, `blacks −10`, `saturation −5`.

## 4) Main problem and fix
The night shot had a heavy magenta cast and hot lights over a noisy, heavy foreground; I corrected WB explicitly, protected highlights globally, lifted the centre with a radial mask and calmed the bottom with a linear mask, adding explicit luminance/colour noise reduction.

## 5) Export recipe
JPEG, long edge **1600**, quality **90**, metadata **none**, filename `export.jpg`. Validation previews: JPEG long edge 640, quality 85 (`before.jpg`, `preview-after.jpg`).

## 6) Quantitative validation (640 px before → 640 px after)
| Metric | Before | After |
|---|---|---|
| luma mean | 88.7 | 88.2 |
| p1 / p99 | 40 / 218 | 37 / 211 |
| highlight clip % | 0.14 | 0.04 |
| shadow clip % | 0.01 | 0.01 |
| saturation % | 15.8 | 19.1 |

## Self-check
- Used only: `develop.reset` (setup), `library.select`, `mask.add`, `mask.update`, `mask.adjust`, `develop.set`, `develop.get`, `app.export`.
- **No** `develop.auto`, auto WB, `crop.autoStraighten`, `geometry.upright`, `spot.findDust/findBlemishes`, `lensBlur.findSubject`, `preset.apply`, `aiDefringe.*`, `develop.sync/autoSync`, `develop.matchExposure`.
- WB, tone, colour, sharpening and NR are explicit numbers; crop is explicitly skipped; export has `metadata:none`.
