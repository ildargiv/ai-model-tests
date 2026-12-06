"""AGENT-011: two dry-run photo sheets through the print agent, one document page dry-run."""
import json
import pathlib

from ktagent import BASE, agent, save_log

PHOTOS = BASE.parent / "agent-009" / "order" / "photos"
res = agent(
    [
        ("open_folder", {"path": str(PHOTOS)}),
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0}),
        ("plan_print", {"photos": [0, 1]}),
        ("print", {"dry_run": True, "photos": [0, 1]}),
    ],
    fresh=True,
    tag="photo_dryrun",
)
save_log("commands.json")
plan = res[3].get("result", {})
pr = res[4].get("result") or res[4].get("error")
print("photo plan sheets:", plan.get("sheet_count"), "| dry-run:", json.dumps(pr, ensure_ascii=False)[:220])
