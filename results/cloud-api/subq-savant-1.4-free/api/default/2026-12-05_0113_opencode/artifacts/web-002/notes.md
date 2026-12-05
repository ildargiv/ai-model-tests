# WEB-002 — Analytics dashboard

**Model:** SubQ Savant 1.4 Free (opencode) · **Date:** 2026-12-05 · **Attempts:** 1

## Checklist (12 points)
- [x] (1) Single HTML file, no external deps (inline CSS/JS, charts hand-drawn in SVG), runs with no JS errors
- [x] (2) Left sidebar (Overview, Orders, Customers, Products, Settings) + top bar with title, 7/30/90-day range selector and theme toggle
- [x] (3) Seeded fake dataset: 184 orders (mulberry32, fixed seed 20261205), each with date, customer, product, amount, status
- [x] (4) 4 KPI cards (revenue, orders, AOV, conversion) with % change vs the previous period; values change when the range changes (verified)
- [x] (5) Revenue line chart in SVG with y/x axis labels and a hover tooltip (tooltip check passed)
- [x] (6) Top-5 products bar chart (5 bars with names and values)
- [x] (7) Sortable table columns (date, customer, product, amount, status)
- [x] (8) Text search, status filter (paid/pending/refunded), pagination 10 rows/page (verified)
- [x] (9) All numbers derived from the same dataset - KPI revenue was recomputed from the dataset and matches the shown value (spot-check passed)
- [x] (10) Theme persisted in localStorage, defaults to prefers-color-scheme (verified after toggle)
- [x] (11) Responsive: sidebar collapses to icons under 768 px (measured ≤ 80 px at 375 px), table in an overflow-x container, no page-level horizontal scroll
- [x] (12) Keyboard accessible: sorting uses real focusable buttons inside th, native select/inputs for filter/search, aria-sort maintained

## Score: 12/12
## Verdict: PASS

## Notes
- Automated browser test (`webtest.py` builds `test.html`, headless Edge at 375 and 1440): 28 checks per width, **28 pass / 0 fail at both widths**.
- Numeric sorting is verified with actual amounts (descending and ascending), so "9" vs "10" string sorting would have failed.
- The KPI consistency check recomputes the paid revenue for the 30-day window from `window.dashboardOrders` and compares it with the rendered KPI (tolerance 0.02).
- Screenshots: `web-002-1440.png`, `web-002-375.png`.
