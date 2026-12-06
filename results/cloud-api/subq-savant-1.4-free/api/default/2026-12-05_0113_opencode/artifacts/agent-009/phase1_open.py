"""AGENT-009 phase 1: open the 12-photo order, report orientation + dpi + stats.

Headless shell agent of KopiTehnik Print (photo_crop.py agent), dry-run enforced.
"""
import json

from ktagent import BASE, agent, save_log

FOLDER = str(BASE / "order" / "photos")

res = agent(
    [
        ("status", {}),
        ("open_folder", {"path": FOLDER}),
        ("list_photos", {}),
        ("analyze_photos", {"photo": "all"}),
    ],
    fresh=True,
    tag="phase1",
)

status, opened, photos, stats = res
(BASE / "agent_tmp" / "phase1.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
save_log("commands.json")


def result(r):
    """Unwrap {'ok':..., 'result': ...} (or {'ok':False,'error':...})."""
    if not r.get("ok"):
        print("ERROR:", r.get("cmd"), r.get("error"))
        return {}
    return r.get("result", r)


print("agent ok flags:", [r.get("ok") for r in res])
print("opened:", json.dumps(result(opened), ensure_ascii=False)[:600])
rows = result(photos).get("photos", [])
print(f"{'photo':22} {'px':12} {'orient':10} {'dpi':>8} {'copies':>6}")
for p in rows:
    print(f"{p.get('name',''):22} {str(p.get('size','')):12} {str(p.get('orient','')):10} {str(p.get('dpi','')):>8} {str(p.get('copies','')):>6}")
print("--- analyze ---")
print(json.dumps(result(stats), ensure_ascii=False)[:2500])
