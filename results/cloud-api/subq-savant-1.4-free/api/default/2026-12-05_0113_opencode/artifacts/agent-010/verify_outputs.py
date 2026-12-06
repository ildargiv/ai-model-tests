"""AGENT-010: pull low_res warnings from the log and check the PDF page boxes."""
import json
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent
log = json.loads((BASE / "commands.json").read_text(encoding="utf-8"))

for e in log:
    r = e.get("result") or {}
    job = r.get("result") if isinstance(r, dict) else None
    if e["cmd"] == "save_files" and isinstance(job, dict):
        inner = job.get("result", {})
        print(f"save_files [{job.get('title')}]: saved={inner.get('saved')} | low_res_under_150dpi = {inner.get('low_res_under_150dpi')} | errors = {inner.get('errors')}")

pdf = BASE / "order-export" / "exports" / "pdf" / "Листы.pdf"
data = pdf.read_bytes()
boxes = re.findall(rb"/MediaBox\s*\[([^\]]+)\]", data)
print("PDF:", pdf.name, len(data), "bytes | MediaBox count:", len(boxes))
for b in boxes[:8]:
    x0, y0, x1, y1 = [float(v) for v in b.split()]
    print("  page", round((x1 - x0) / 72 * 25.4, 1), "x", round((y1 - y0) / 72 * 25.4, 1), "mm")
print("pages (/Type /Page):", len(re.findall(rb"/Type\s*/Page[^s]", data)))
