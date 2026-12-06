"""Inspect photo_info results from phase 3, then re-run the two face crops inside the frame."""
import json

from ktagent import BASE, agent, save_log

log = json.loads((BASE / "commands.json").read_text(encoding="utf-8"))
infos = [e for e in log if e["cmd"] == "photo_info"]
print(json.dumps(infos[0]["result"], ensure_ascii=False, indent=1)[:1200])
print("...")
print("outside_pct per photo:", [(e["result"].get("name"), e["result"].get("outside_pct")) for e in infos])

res = agent(
    [
        ("set_crop", {"photo": 2, "cx": 0.38, "cy": 0.42, "scale": 0.82}),
        ("set_crop", {"photo": 5, "cx": 0.63, "cy": 0.56, "scale": 0.82}),
    ],
    tag="phase3b",
)
save_log("commands.json")
for r in res:
    x = r.get("result") or r.get("error")
    print(r.get("cmd"), "-> outside_pct", x.get("outside_pct"), "| inside:", x.get("frame_inside_photo"), "| frame", x.get("frame_px"))
