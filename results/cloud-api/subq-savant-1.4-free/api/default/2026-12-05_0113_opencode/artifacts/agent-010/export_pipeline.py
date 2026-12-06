"""AGENT-010: export pipeline (JPEG/TIFF/PNG, batch PDF, both save modes). No printing."""
import hashlib
import json
import pathlib

from ktagent import BASE, agent, save_log

PHOTOS = BASE / "order-export" / "photos"
EXPORTS = BASE / "order-export" / "exports"
EXPORTS.mkdir(parents=True, exist_ok=True)
FOLDER = str(PHOTOS)

# 1) open + inspect every photo
res = agent([("open_folder", {"path": FOLDER})] + [("photo_info", {"photo": i}) for i in range(6)], fresh=True, tag="inspect")
infos = res[1:]
print("inspected:")
for i in infos:
    r = i["result"]
    print(f"  {r['photo']:18} {r['image_px']} orient={r['orientation']:9} dpi@10x15~{r['effective_dpi']:.0f}")

# 2) manual adjustments: 2 dark photos (explicit), light sharpening on all
res = agent(
    [
        ("set_adjust", {"photo": 3, "bright": 42, "shadows": 30, "gamma": 1.20, "contrast": 6}),
        ("set_adjust", {"photo": 4, "bright": 48, "shadows": 25, "gamma": 1.18}),
        ("set_adjust", {"photo": "all", "sharp": 60}),
        ("compare_photo", {"photo": 3, "inline": False}),
        ("compare_photo", {"photo": 4, "inline": False}),
    ],
    tag="adjust",
)
for r in res[:3]:
    print(r["cmd"], "->", json.dumps(r.get("result"), ensure_ascii=False)[:200])
for r in res[3:]:
    cr = r.get("result", {})
    print("compare", cr.get("before", {}).get("mean_luma"), "->", cr.get("after", {}).get("mean_luma"))

# 3) one photo in three formats
res = agent(
    [
        ("set_save_options", {"dpi": 300, "filetype": "JPEG", "quality": 95, "out_mode": "custom", "outdir": str(EXPORTS / "jpeg")}),
        ("save_files", {"photo": 0}),
        ("set_save_options", {"filetype": "TIFF"}),
        ("save_files", {"photo": 0}),
        ("set_save_options", {"filetype": "PNG", "outdir": str(EXPORTS / "png")}),
        ("save_files", {"photo": 0}),
    ],
    tag="formats",
)
for r in res[1::2]:
    print("save:", json.dumps(r.get("result"), ensure_ascii=False)[:300])

# 4) batch PDF, one photo per 10x15 page
res = agent(
    [
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0}),
        ("export_sheets", {"dir": str(EXPORTS / "pdf"), "format": "PDF", "photos": [0, 1, 2, 3, 4, 5]}),
    ],
    tag="pdf",
)
print("pdf:", json.dumps(res[-1].get("result") or res[-1].get("error"), ensure_ascii=False)[:400])

# 5) both save modes
res = agent(
    [
        ("set_save_options", {"filetype": "JPEG", "quality": 95, "out_mode": "orig"}),
        ("save_files", {"photo": 1}),
        ("set_save_options", {"out_mode": "custom", "outdir": str(EXPORTS / "custom")}),
        ("save_files", {"photo": 1}),
    ],
    tag="save_modes",
)
for r in res[1::2]:
    print("save mode:", json.dumps(r.get("result"), ensure_ascii=False)[:400])

save_log("commands.json")

# originals untouched?
before = json.loads((BASE / "originals.sha256.json").read_text(encoding="utf-8"))
after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(PHOTOS.glob("*.jpg"))}
print("originals unchanged:", before == after)

# output listing
lines = ["# Outputs (path, bytes)", ""]
for p in sorted(BASE.rglob("*")):
    if p.is_file() and "order-export" in p.parts and "photos" not in p.relative_to(BASE).parts[:1]:
        pass
for p in sorted((BASE / "order-export").rglob("*")):
    if p.is_file():
        rel = p.relative_to(BASE).as_posix()
        if "/photos/" not in "/" + rel:
            lines.append(f"- `{rel}` - {p.stat().st_size:,} bytes")
(BASE / "outputs.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines))
