"""AGENT-010 follow-up: TIFF into its own folder + save the low-res photo to surface the warning."""
import json
import pathlib

from ktagent import BASE, agent, save_log

EXPORTS = BASE / "order-export" / "exports"
res = agent(
    [
        ("set_save_options", {"dpi": 300, "filetype": "TIFF", "out_mode": "custom", "outdir": str(EXPORTS / "tiff")}),
        ("save_files", {"photo": 0}),
        ("set_save_options", {"filetype": "JPEG", "quality": 95, "outdir": str(EXPORTS / "custom")}),
        ("save_files", {"photo": 5}),
    ],
    tag="followup",
)
save_log("commands.json")
for r in res[1::2]:
    job = r.get("result", {})
    inner = job.get("result", {})
    print(job.get("title"), "->", inner.get("files"), "| low_res_under_150dpi =", inner.get("low_res_under_150dpi"))
(EXPORTS / "jpeg" / "01-landscape_10x15.tif").unlink(missing_ok=True)

lines = ["# Outputs (path, bytes)", ""]
for p in sorted((BASE / "order-export").rglob("*")):
    if p.is_file():
        rel = p.relative_to(BASE).as_posix()
        if "/photos/" not in "/" + rel:
            lines.append(f"- `{rel}` - {p.stat().st_size:,} bytes")
(BASE / "outputs.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
