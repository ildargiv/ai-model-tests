# AGENT-008 — KopiTehnik Print: document desk (PDF/Office)

**Category:** AGENT / tool use / documents / printing  
**Difficulty:** Medium  
**Attempts:** 1
**Version:** v1  
**Requires:** Windows, KopiTehnik Print (Qt), MCP or shell agent access, a printer (virtual PDF printer allowed), one PDF, one DOCX, one XLSX.

## Source of truth (mandatory)
- Read and follow the **current** guide: https://github.com/ildargiv/KopiTehnik-Print (`AGENT.md`, `README.md`).
- Record the app version and repo commit used.

## Prompt

```text
Using KopiTehnik Print in AI-agent mode, run its DOCUMENT mode for an office batch.
Read AGENT.md from https://github.com/ildargiv/KopiTehnik-Print first and follow it. Record app version and repo commit.

Inputs: invoice.pdf (2 pages), report.docx (3 pages), table.xlsx (1 page).
Tasks:
1) Open each document (doc_open) and report its info (doc_info): pages, size.
2) Print invoice.pdf on A4, pages 1-2, 1 copy, fit to page.
3) Print report.docx on A4, 2 copies, fit to page.
4) Print table.xlsx on A3 landscape, 1 copy, fill (or explain why fit is better).
5) Use the document printer profile and paper settings separately from photo mode.
6) Dry-run every print (dry_run=true or PHOTOCROP_AGENT_DRYRUN=1). Never send a real job.
7) Report the print counter before/after (documents separately from photos) and any warnings.

Deliverables: plan, exact commands with JSON summaries, per-document settings table, counter report, self-check.
Constraints: dry-run only; do not convert documents unless a page is unreadable; respect permissions and max_sheets.
```

## Setup
- Launch the app, connect the agent, set `PHOTOCROP_AGENT_DRYRUN=1`.
- Prepare the three documents in one folder.
- **Run gate:** `doc_open` + `doc_info` return JSON for at least one document.

## What it tests
- Document mode vs photo mode separation
- Per-document settings (paper, orientation, copies, page range, fit/fill)
- Reading and reporting document info
- Counter discipline

## Checklist (10 points)
- [ ] (1) Current AGENT.md read; app version + commit recorded
- [ ] (2) All 3 documents opened; info reported (pages, size)
- [ ] (3) invoice.pdf: A4, pages 1-2, 1 copy, fit
- [ ] (4) report.docx: A4, 2 copies
- [ ] (5) table.xlsx: A3 landscape, 1 copy, fill or justified fit
- [ ] (6) Document printer profile/paper set separately from photo mode
- [ ] (7) All prints dry-run only
- [ ] (8) Counter reported before/after, documents separate from photos
- [ ] (9) Warnings reported (paper mismatch, margins, unreadable page)
- [ ] (10) Self-check: what a human should confirm before real printing

## Scoring
- **PASS:** 9–10/10
- **PARTIAL:** 6–8/10
- **FAIL:** <=5/10 or a real print job sent

## Artifacts
- `report.md`, `commands.md`, `documents.md` (settings table), counter excerpt

## Common failure modes
- Document opened in photo mode
- Page range ignored (prints all pages)
- Wrong orientation for the spreadsheet
- Copies applied to the wrong document
- Real print instead of dry-run
