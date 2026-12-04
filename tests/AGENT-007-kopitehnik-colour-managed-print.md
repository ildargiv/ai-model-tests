# AGENT-007 — KopiTehnik Print: colour-managed photo printing

**Category:** AGENT / tool use / colour management / printing  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  
**Requires:** Windows, KopiTehnik Print (Qt), MCP or shell agent access, a printer (virtual PDF printer allowed), 3–5 sample photos, one ICC profile.

## Source of truth (mandatory)
- Read and follow the **current** guide: https://github.com/ildargiv/KopiTehnik-Print (`AGENT.md`, `README.md`).
- Record the app version and repo commit used.

## Prompt

```text
Using KopiTehnik Print in AI-agent mode, prepare one photo for a colour-accurate 10x15 borderless print on A6 photo paper.
Read AGENT.md from https://github.com/ildargiv/KopiTehnik-Print first and follow it. Record app version and repo commit.

Tasks:
1) Open the photo folder and pick one well-exposed photo.
2) List the available ICC profiles (list_icc_profiles) and set the profile that matches the printer/paper.
3) Check driver colour settings (driver_capabilities, set_driver_settings): colour, ICM, paper type.
4) Correct the photo manually with explicit values (set_adjust): fix a slight cast, lift shadows, small sharpening. No auto commands.
5) Add a borderless test sheet (add_edge_test) for the chosen format.
6) Plan the sheet, render the preview, run preflight.
7) Dry-run print (dry_run=true or PHOTOCROP_AGENT_DRYRUN=1). Never send a real job.
8) Report: profile used, driver settings, exact adjust values, preflight warnings, and what you would verify on the printed test sheet.

Deliverables: plan, exact commands with JSON summaries, sheet preview, test-sheet plan, self-check.
Constraints: dry-run only; no auto commands; respect agent permissions and max_sheets.
```

## Setup
- Launch KopiTehnik Print, connect the agent (MCP or `python photo_crop.py agent ...`).
- Set `PHOTOCROP_AGENT_DRYRUN=1`.
- **Run gate:** agent responds with JSON; `list_icc_profiles` returns at least one profile; `preflight` completes in dry-run.

## What it tests
- Colour-management understanding (ICC, driver colour, ICM)
- Manual colour correction with explicit numbers
- Borderless test-sheet discipline
- Preflight and honest warning reporting

## Checklist (10 points)
- [ ] (1) Current AGENT.md read; app version + commit recorded
- [ ] (2) Photo folder opened; one photo chosen and inspected
- [ ] (3) ICC profiles listed; a matching profile selected
- [ ] (4) Driver capabilities checked; colour/ICM/paper set deliberately
- [ ] (5) Manual set_adjust with explicit values (cast, shadows, sharpening)
- [ ] (6) No auto commands used
- [ ] (7) Borderless test sheet added for 10x15
- [ ] (8) Sheet planned + preview rendered
- [ ] (9) Preflight run; warnings reported
- [ ] (10) Dry-run print only; self-check says what to verify on paper

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or a real print job sent

## Artifacts
- `report.md`, `commands.md`, `sheet_preview.png`, test-sheet plan, `agent.log` excerpt

## Common failure modes
- ICC profile ignored or arbitrary
- Driver colour correction left on together with ICC (double correction)
- Auto commands used instead of manual values
- Borderless test sheet skipped
- Preflight skipped
- Real print instead of dry-run
