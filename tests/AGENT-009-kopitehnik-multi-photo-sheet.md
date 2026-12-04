# AGENT-009 — KopiTehnik Print: multi-photo sheet layout

**Category:** AGENT / tool use / layout / printing  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  
**Requires:** Windows, KopiTehnik Print (Qt), MCP or shell agent access, a printer (virtual PDF printer allowed), 12 mixed-orientation photos.

## Source of truth (mandatory)
- Read and follow the **current** guide: https://github.com/ildargiv/KopiTehnik-Print (`AGENT.md`, `README.md`).
- Record the app version and repo commit used.

## Prompt

```text
Using KopiTehnik Print in AI-agent mode, lay out a photo order on sheets.
Read AGENT.md from https://github.com/ildargiv/KopiTehnik-Print first and follow it. Record app version and repo commit.

Input: 12 photos (mixed portrait/landscape, 2 with faces, 1 very dark, 1 low-res).
Tasks:
1) Open the folder and report orientation + dpi for each photo.
2) 10x15 borderless, 9 photos per sheet for the first 9 photos; keep faces in frame with deliberate crops.
3) One separate 10x15 sheet with 3 photos: 1 copy each, per-side bleed +2 mm on the top/bottom for a printer that trims borders (bleed_t/bleed_b).
4) one_by_one=true with job_pause=2 for the second sheet; explain what that does.
5) Handle the low-res photo (warn or skip), fix the dark photo manually.
6) Render both sheet previews, run preflight on both, dry-run print.
7) Report: layout math (how 9 photos fit on 10x15), warnings, and sheet count.

Deliverables: plan, commands with JSON summaries, 2 sheet previews, layout math, counter report, self-check.
Constraints: dry-run only; no auto crop unless faces cannot be found otherwise; respect permissions and max_sheets.
```

## Setup
- Launch the app, connect the agent, set `PHOTOCROP_AGENT_DRYRUN=1`.
- Prepare 12 photos with known orientations (e.g. 6 portrait, 6 landscape).
- **Run gate:** `open_folder` returns the photo list and `plan_print` succeeds for one layout.

## What it tests
- Layout arithmetic (photos per sheet on a fixed paper size)
- Mixed orientation handling
- Per-side bleed understanding
- One-by-one job semantics
- Quality triage (low-res, dark)

## Checklist (10 points)
- [ ] (1) Current AGENT.md read; app version + commit recorded
- [ ] (2) All 12 photos opened; orientation + dpi reported
- [ ] (3) 9-up sheet: 10x15 borderless, 9 photos, faces kept in frame
- [ ] (4) Crops deliberate (set_crop), no auto crop
- [ ] (5) Second sheet: 3 photos, 1 copy each
- [ ] (6) Per-side bleed set (+2 mm top/bottom) and explained
- [ ] (7) one_by_one=true, job_pause=2 set and explained
- [ ] (8) Low-res photo warned/skipped; dark photo fixed manually
- [ ] (9) Both previews rendered, both preflights run, warnings reported
- [ ] (10) Dry-run print only; layout math + sheet count + counter reported

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or a real print job sent

## Artifacts
- `report.md`, `commands.md`, `sheet1_preview.png`, `sheet2_preview.png`, layout math

## Common failure modes
- Photos per sheet wrong (e.g. 8 instead of 9)
- Landscape photos rotated wrongly
- Face cut off by crop
- Bleed set on all sides instead of per side
- one_by_one/job_pause ignored
- Real print instead of dry-run
