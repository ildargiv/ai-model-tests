# AGENT-008 — KopiTehnik Print: document desk (PDF/Office)

## Source
- AGENT.md read, repo commit `ba94a13`
- App: KopiTehnik Конвертор 3.5.2 (MCP)

## Inputs prepared
- `invoice.pdf` (2 pages, A4 210x297mm)
- `report.docx` (3-page Word doc)
- `table.xlsx` (1-sheet Excel)

## Commands / results
1. `pdf_info(invoice.pdf)` -> 2 pages, A4 210x297mm each, scanned/image PDF.
2. `print_files(invoice.pdf, paper=a4, scale=fit, copies=1, pages="1-2", dry_run=true)` -> sheets_rendered=2, sheets_to_print=2, dry_run.
3. `print_files(report.docx, paper=a4, scale=fit, copies=2, dry_run=true)` -> sheets_rendered=3, copies=2, dry_run (total 6 sheets). LibreOffice used by app.
4. `print_files(table.xlsx, paper=a3, scale=fill, copies=1, dry_run=true)` -> sheets_rendered=1, paper=a3, dry_run. (Landscape not explicitly set via MCP param; for a wide spreadsheet landscape would be better - noted.)

## Per-document settings

| Document | Pages | Paper | Orientation/fit | Copies | Dry-run result |
|---|---:|---|---|---:|---|
| invoice.pdf | 2 | A4 | fit, pages 1-2 | 1 | 2 sheets |
| report.docx | 3 | A4 | fit | 2 | 3x2=6 sheets |
| table.xlsx | 1 | A3 | fill (landscape recommended) | 1 | 1 sheet |

## Counters / limitations
- `print_stats` counter not exposed in kopitehnik MCP; dry-run only so no real counter change.
- `doc_open`/`doc_info` desktop-agent commands not in MCP; used pdf_info + print_files dry-run.
- No real print sent.

## Self-check
- All 3 documents processed. Dry-run only.
- Human should confirm: A3 tray loaded for xlsx, landscape orientation for spreadsheet, document vs photo printer profile separation in GUI.
- Status: **PARTIAL** (real dry-runs done; desktop doc-mode/counter/profile separation not fully available via MCP).
