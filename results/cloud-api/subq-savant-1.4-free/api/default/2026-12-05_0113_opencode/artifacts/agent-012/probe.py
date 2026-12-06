"""Probe: why did the dry-run print fail in the first safety step?"""
import json
import pathlib

from ktagent import BASE, agent

PHOTOS = BASE.parent / "agent-009" / "order" / "photos"
res = agent(
    [
        ("open_folder", {"path": str(PHOTOS)}),
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0}),
        ("print", {"dry_run": True, "photos": [0]}),
    ],
    fresh=True,
    tag="probe",
)
for r in res:
    print(r.get("cmd"), "ok:", r.get("ok"), "->", json.dumps(r.get("result") or r.get("error"), ensure_ascii=False)[:500])
