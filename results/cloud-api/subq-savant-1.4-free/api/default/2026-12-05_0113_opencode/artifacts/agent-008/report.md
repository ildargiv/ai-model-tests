# AGENT-008 - KopiTehnik document desk (PDF / DOCX / XLSX)

**Model:** SubQ Savant 1.4 Free (opencode) - **Date:** 2026-12-05 - **Attempts:** 1

**Tools:** KopiTehnik Converter MCP 3.5.2 (document mode); KopiTehnik Print repo `ba94a13` for the AGENT.md doctrine (the shell print agent has no `doc_*` commands, the converter is the document path).
**Inputs:** `documents/invoice.pdf` (2 pages A4), `documents/report.docx` (from report.html via LibreOffice), `documents/table.xlsx` (openpyxl).

## Plan
pdf_pages merge (2-page invoice) -> inspect every document -> per-document print settings -> dry-run each -> report sheets and warnings.

## Commands (exact, summarized)
1. `pdf_pages {operation:"merge", files:[invoice.pdf, invoice.pdf], output: documents/invoice.pdf}` -> 2 pages.
2. `pdf_info documents/invoice.pdf` -> 2 pages, 210x297 mm each, image-only (no text layer; edit as image).
3. `inspect_file documents/report.docx` -> docx, 6.2 KB, supported, page 1 rendered 827x1169, mean luma 246.
4. `inspect_file documents/table.xlsx` -> xlsx, 4.9 KB, supported, 1 page rendered.
5. `print_files {files:[invoice.pdf], paper:"a4", pages:"1-2", copies:1, scale:"fit", dry_run:true}` -> 2 sheets, A4 portrait, no errors, nothing sent.
6. `print_files {files:[report.docx], paper:"a4", copies:2, scale:"fit", dry_run:true}` -> 1 sheet x 2 copies, A4, no errors, nothing sent.
7. `print_files {files:[table.xlsx], paper:"a3", copies:1, scale:"fill", rotate_to_fit:true, dry_run:true}` -> 1 sheet, A3, no errors, nothing sent.

## Per-document settings
| document | paper | pages | copies | scale | result |
|---|---|---|---|---|---|
| invoice.pdf | A4 portrait | 1-2 | 1 | fit | 2 sheets, dry-run |
| report.docx | A4 portrait | all | 2 | fit | 1 sheet x 2, dry-run |
| table.xlsx | A3 | all | 1 | fill | 1 sheet, dry-run |

## Counter
- Photos (print agent): unchanged in this test (no photo job).
- Documents (converter): planned sheets **2 + 2 + 1 = 5** (invoice 2, report 1 x 2 copies, table 1). The dry run sends nothing, so the spooler counter stays at 0. This build exposes no persistent print counter (`print_stats` is not available), so the planned sheet counts above are the counter report.

## Warnings
- invoice.pdf: no text layer (image-only) - normal for a scanned invoice; edit it as an image if needed.
- report.docx: the inspection renders page 1 only; the document was generated from a 3-section HTML and may paginate differently - a human should check the page count before printing.
- table.xlsx: `rotate_to_fit` chose **portrait** because the small table fits; the API has no forced-landscape switch for documents (landscape is exposed only in sheet mode). A3 was honoured.

## Self-check - what a human should confirm before real printing
- That the DOCX really has the expected number of pages.
- Whether the spreadsheet should be landscape (needs the GUI or a sheet-mode job).
- Paper trays loaded with A4 and A3.
- Dry-run only: no real job was sent in this test.

## Checklist (10 points)
- [x] (1) AGENT.md read; app/repo recorded (KopiTehnik Converter 3.5.2, Print repo ba94a13)
- [x] (2) All 3 documents opened and info reported
- [x] (3) invoice.pdf A4, pages 1-2, 1 copy, fit
- [x] (4) report.docx A4, 2 copies
- [x] (5) table.xlsx A3, 1 copy, fill (orientation auto - explained)
- [x] (6) Document paper settings set per job, separate from photo mode
- [x] (7) All prints dry-run only
- [ ] (8) Counter before/after - partial: no counter API; planned sheets reported per document (2+2+1), spooler remains 0
- [x] (9) Warnings reported (no text layer, page-1-only inspection, orientation)
- [x] (10) Self-check present

## Score: 9/10
## Verdict: PASS (threshold 9-10)
