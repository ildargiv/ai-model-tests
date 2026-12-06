"""Inspect what list_photos / photo_info returned in phase 1."""
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
res = json.loads((BASE / "agent_tmp" / "phase1.json").read_text(encoding="utf-8"))
photos = res[2]
print(json.dumps(photos, ensure_ascii=False, indent=1)[:3000])
