"""Build AGENT-008 office inputs: report.docx (3 pages, via LibreOffice) and table.xlsx (1 page)."""

import pathlib

from openpyxl import Workbook

BASE = pathlib.Path(__file__).parent / "documents"
BASE.mkdir(parents=True, exist_ok=True)

sections = [
    ("Quarterly report - Q4 2140", [
        "Fern &amp; Field closed the quarter with 12,480 orders, up 18.2% over Q3.",
        "Revenue reached 1.83 M EUR; the average order value rose to 146.50 EUR.",
        "Returns stayed flat at 2.1%. The kettle line remains the best seller.",
    ]),
    ("Operations", [
        "Two new packing lines went live in the Brno workshop in November.",
        "On-time shipping improved from 96.4% to 98.1% after the carrier switch.",
        "Warehouse stock is healthy: 41 days of cover for the tea box.",
    ]),
    ("Outlook", [
        "We expect a strong December driven by the family kettle bundle.",
        "Planned investment: 120 k EUR in a second colour-managed printer.",
        "Risks: shipping costs, and the ceramic cup supplier lead time.",
    ]),
]
rows = []
for i, (title, lines) in enumerate(sections):
    style = ' style="page-break-after: always"' if i < len(sections) - 1 else ""
    rows.append(f"<div{style}><h1>{title}</h1>" + "".join(f"<p>{ln}</p>" for ln in lines) + "</div>")
html = """<!doctype html><html><head><meta charset="utf-8"><style>
body { font-family: Georgia, serif; font-size: 16pt; margin: 40px; }
h1 { font-size: 24pt; } div { min-height: 900px; }
</style></head><body>""" + "".join(rows) + "</body></html>"
(BASE / "report.html").write_text(html, encoding="utf-8")

wb = Workbook()
ws = wb.active
ws.title = "Stock"
ws.append(["Product", "SKU", "Units", "Price EUR"])
for i, (name, units, price) in enumerate([("Kettle & Co", 412, 89.0), ("Tea box - 12", 866, 24.0), ("Ceramic cup", 640, 18.0), ("Glass teapot", 210, 39.0), ("Brew timer", 305, 15.0)]):
    ws.append([name, f"FF-{100 + i}", units, price])
wb.save(BASE / "table.xlsx")
print("report.html and table.xlsx written")
