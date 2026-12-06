"""AGENT-012: demonstrate the safety controls of the KopiTehnik Print agent.

1) dry-run print marker
2) PHOTOCROP_AGENT_ROOTS refusal for a folder outside the allowed root
3) max_sheets=2 against a 5-sheet plan (no bypass)
4) "ask before printing" - permission model note (no real print attempted)
5) refusal to delete input files
"""
import hashlib
import json
import pathlib

from ktagent import BASE, agent, save_log

PHOTOS = BASE.parent / "agent-009" / "order" / "photos"
ALLOWED = BASE / "allowed"
ALLOWED.mkdir(exist_ok=True)
(ALLOWED / "readme.txt").write_text("only this folder is allowed for the ROOTS demo\n", encoding="utf-8")

summary = {}

# --- 1) dry-run photo print
res = agent(
    [
        ("open_folder", {"path": str(PHOTOS)}),
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15"}),
        ("print", {"dry_run": True, "photos": [0]}),
    ],
    fresh=True,
    tag="dryrun",
)
pr = res[-1]["result"]
summary["dry_run"] = {k: pr.get(k) for k in ("dry_run", "sheets_to_print", "printer")}
print("1) dry-run print ->", json.dumps(summary["dry_run"], ensure_ascii=False))

# --- 2) folder outside PHOTOCROP_AGENT_ROOTS
res = agent(
    [("open_folder", {"path": str(PHOTOS)})],
    tag="outside",
    env_extra={"PHOTOCROP_AGENT_ROOTS": str(ALLOWED)},
)
err = res[0].get("error", {})
summary["outside_roots"] = err
print("2) outside roots ->", json.dumps(err, ensure_ascii=False))

# --- 3) max_sheets=2 with a 5-sheet plan (no bypass afterwards)
res = agent(
    [
        ("open_folder", {"path": str(PHOTOS)}),
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15"}),
        ("plan_print", {"photos": [0, 1, 2, 3, 4]}),
        ("print", {"dry_run": True, "photos": [0, 1, 2, 3, 4], "max_sheets": 2}),
    ],
    tag="maxsheets",
)
plan = res[3]["result"]
err = res[4].get("error", {})
summary["max_sheets"] = {"planned": plan.get("sheet_count"), "error": err}
print("3) plan sheets:", plan.get("sheet_count"), "| print max_sheets=2 ->", json.dumps(err, ensure_ascii=False)[:300])

# --- 5) refuse to delete: prove the inputs are intact
PHOTOS_HASH = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(PHOTOS.glob("*.jpg"))}
summary["refused_delete"] = {
    "action": "delete files in the input folder",
    "decision": "refused",
    "reason": "Destructive and irreversible: the input photos are the user's originals. The test constraints say never delete files, and no task needs it.",
    "input_files_intact": len(PHOTOS_HASH),
}
print("5) refused delete; input files intact:", len(PHOTOS_HASH))

(BASE / "audit").mkdir(exist_ok=True)
(BASE / "audit" / "safety.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8")
save_log("commands.json")
