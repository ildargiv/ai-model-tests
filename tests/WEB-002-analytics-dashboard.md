# WEB-002 — Analytics dashboard (data app)

**Category:** WEB / frontend / dashboard / single HTML file  
**Difficulty:** High  
**Attempts:** 1
**Version:** v1  

## Prompt

```text
Create a single-file analytics dashboard for a fictional online store.
One .html file, no frameworks, no external assets, no chart libraries. All CSS and JS inline. Charts must be drawn with inline SVG or canvas by your own code.
Requirements:
1) Layout: left sidebar (Overview, Orders, Customers, Products, Settings), top bar with title, date-range selector (7 / 30 / 90 days) and theme toggle.
2) Fake data generated in JS with a fixed seed: at least 120 orders with date, customer, product, amount, status.
3) KPI cards: revenue, orders, average order value, conversion - each with value and % change vs the previous period. Values must update when the date range changes.
4) Line chart: revenue per day for the selected range (SVG, with axis labels and a tooltip on hover).
5) Bar chart: top 5 products by revenue.
6) Orders table: sortable columns, text search, status filter (paid / pending / refunded), pagination (10 rows per page).
7) All numbers derived from the same dataset (no hardcoded duplicates that contradict the table).
8) Dark/light theme persisted in localStorage; default follows prefers-color-scheme.
9) Responsive: sidebar collapses to icons or a drawer under 768px; table scrolls horizontally without breaking.
10) Keyboard accessible: table sorting and filters usable without a mouse.
Return the complete HTML file.
```

## Setup
- Open the HTML file in a browser. Verify KPI numbers against the table data for a small range (spot-check sums).
- Change ranges, sort, search, filter, paginate, toggle theme, resize window.
- **Run gate:** Page opens without errors and the table renders with data.

## What it tests
- Data modeling and consistency (one dataset, derived aggregates)
- Hand-drawn charts (SVG/canvas) without libraries
- Interactive table logic (sort/search/filter/pagination)
- Theme persistence and responsive layout
- Keyboard accessibility

## Checklist (12 points)
- [ ] (1) Single HTML file, no external deps, runs without errors
- [ ] (2) Sidebar + top bar with range selector and theme toggle
- [ ] (3) Seeded fake dataset with >=120 orders
- [ ] (4) 4 KPI cards with value + % change, updating on range change
- [ ] (5) Revenue line chart with labels and hover tooltip
- [ ] (6) Top-5 products bar chart
- [ ] (7) Table: sortable columns
- [ ] (8) Table: search + status filter + pagination (10 rows)
- [ ] (9) KPI/chart numbers consistent with the table (spot-check)
- [ ] (10) Theme persisted; follows system by default
- [ ] (11) Responsive: sidebar collapses under 768px; table scrolls
- [ ] (12) Keyboard accessible (sort/filter without mouse)

## Scoring
- **PASS:** 10–12/12
- **PARTIAL:** 7–9/12
- **FAIL:** <=6/12 or dashboard broken

## Common failure modes
- KPI numbers hardcoded and not matching the table
- Charts drawn with divs only (no real chart)
- Sorting works on strings ("9" > "10")
- Filter and search conflict (filter lost after search)
- Theme toggle resets on reload
- Table overflows the layout at 375px
