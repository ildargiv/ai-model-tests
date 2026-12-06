"""AGENT-009 phases 4-5: both sheets through the print agent.

Sheet 1: the 9-up 10x15 composition (built by the converter) as one borderless
         10x15 print with bleed top/bottom - plan, preflight, dry-run.
Sheet 2: 3 photos, 1 copy each, per-side bleed +2 mm top/bottom, one_by_one with
         job_pause=2 - plan, render the first sheet, preflight, dry-run.
"""
import json

from ktagent import BASE, agent, save_log

out = {}

# ---- phase 4: the composed 9-up sheet ----
res = agent(
    [
        ("open_folder", {"path": str(BASE / "order" / "sheet1")}),
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0,
                               "bleed_on": True, "bleed_t": 2, "bleed_b": 2, "gap": 0}),
        ("plan_print", {}),
        ("preflight", {}),
        ("print", {"dry_run": True}),
    ],
    tag="phase4",
)
save_log("commands.json")
plan = res[3].get("result", {})
pre = res[4].get("result", {})
pr = res[5].get("result") or res[5].get("error")
out["sheet1"] = {"plan": plan, "preflight": pre, "print": pr}
print("== sheet 1 (9-up composition) ==")
print("paper:", plan.get("paper_mm"), "| area:", plan.get("printable_area_mm"), "| sheets:", plan.get("sheet_count"), "| dpi:", plan.get("photo_dpi"))
print("placements:", [(i["photo"], i["w_mm"], i["h_mm"], i["x_mm"], i["y_mm"]) for sh in plan.get("sheets", []) for i in sh["items"]])
print("ready:", pre.get("ready"), "| checks:", [(c["level"], c["code"]) for c in pre.get("checks", [])])
print("dry-run:", json.dumps(pr, ensure_ascii=False)[:300])

# ---- phase 5: second sheet, 3 photos, bleed sides, one_by_one ----
res = agent(
    [
        ("open_folder", {"path": str(BASE / "order" / "photos")}),
        ("set_format", {"format": "10x15"}),
        ("set_print_options", {"layout": "single", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0,
                               "bleed_on": True, "bleed_t": 2, "bleed_b": 2, "one_by_one": True, "job_pause": 2, "gap": 0}),
        ("set_copies", {"photo": [9, 10, 11], "copies": 1}),
        ("plan_print", {"photos": [9, 10, 11]}),
        ("render_sheet", {"sheet": 0, "path": str(BASE / "sheet2_preview.png")}),
        ("preflight", {"photos": [9, 10, 11]}),
        ("print", {"dry_run": True, "photos": [9, 10, 11]}),
    ],
    tag="phase5",
)
save_log("commands.json")
plan = res[4].get("result", {})
rend = res[5].get("result") or res[5].get("error")
pre = res[6].get("result", {})
pr = res[7].get("result") or res[7].get("error")
out["sheet2"] = {"plan": plan, "render": rend, "preflight": pre, "print": pr}
print("== sheet 2 (3 photos, bleed, one_by_one) ==")
print("paper:", plan.get("paper_mm"), "| sheets:", plan.get("sheet_count"), "| copies:", plan.get("sheet_copies"), "| dpi:", plan.get("photo_dpi"))
print("placements:", [(i["photo"], i["w_mm"], i["h_mm"], i["x_mm"], i["y_mm"]) for sh in plan.get("sheets", []) for i in sh["items"]])
print("render:", json.dumps(rend, ensure_ascii=False)[:300])
print("ready:", pre.get("ready"), "| checks:", [(c["level"], c["code"]) for c in pre.get("checks", [])])
print("dry-run:", json.dumps(pr, ensure_ascii=False)[:300])

(BASE / "agent_tmp" / "sheets_summary.json").write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
