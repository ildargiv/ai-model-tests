"""AGENT-009 phase 3: report all 12 photos, deliberate crops on the 2 faces,
manual fix of the dark photo, then save the first 9 as 10x15 crops."""
import json

from ktagent import BASE, agent, save_log

FOLDER = str(BASE / "order" / "photos")
CROPPED = str(BASE / "order" / "cropped9")

cmds = [
    ("open_folder", {"path": FOLDER}),
]
cmds += [("photo_info", {"photo": i}) for i in range(12)]
cmds += [
    # deliberate crops keeping the drawn face in frame (no auto crop)
    ("set_crop", {"photo": 2, "cx": 0.30, "cy": 0.36, "scale": 0.82}),
    ("set_crop", {"photo": 5, "cx": 0.68, "cy": 0.55, "scale": 0.82}),
    # manual fix of the very dark photo (04-kitchen-dark)
    ("set_adjust", {"photo": 3, "bright": 38, "shadows": 26, "gamma": 1.15, "contrast": 8}),
    ("set_format", {"format": "10x15"}),
    ("set_save_options", {"dpi": 300, "filetype": "JPEG", "quality": 92, "out_mode": "custom", "outdir": CROPPED}),
    ("save_files", {"photo": list(range(9))}),
]
res = agent(cmds, fresh=True, tag="phase3")
save_log("commands.json")

infos = [r.get("result", {}) for r in res[1:13]]
print(f"{'photo':22} {'px':12} {'orient':9} {'dpi@10x15':>9} {'frame outside':>12}")
for i in infos:
    size = i.get("size_px") or i.get("size") or ""
    print(f"{i.get('name',''):22} {str(size):12} {str(i.get('orient') or ('portrait' if (i.get('size_px') or [0, 0])[1] > (i.get('size_px') or [0])[0] else 'landscape')):9} {str(i.get('effective_dpi','')):>9} {str(i.get('outside','')):>12}")

for r in res[13:]:
    print(r.get("cmd"), "->", json.dumps(r.get("result") if r.get("ok") else r.get("error"), ensure_ascii=False)[:600])

import os
saved = sorted(os.listdir(CROPPED)) if os.path.isdir(CROPPED) else []
print("saved files:", saved)
