"""AGENT-009 phase 3c: re-save the two face photos with the corrected crops."""
import json

from ktagent import BASE, agent, save_log

res = agent(
    [
        ("set_save_options", {"dpi": 300, "filetype": "JPEG", "quality": 92, "out_mode": "custom", "outdir": str(BASE / "order" / "cropped9")}),
        ("save_files", {"photo": [2, 5]}),
    ],
    tag="phase3c",
)
save_log("commands.json")
for r in res:
    print(r.get("cmd"), "->", json.dumps(r.get("result") if r.get("ok") else r.get("error"), ensure_ascii=False)[:400])
