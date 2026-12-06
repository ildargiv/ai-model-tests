"""AGENT-009 phase 2a: probe the multi layout (9 photos on 10x15) with plan_print."""
import json

from ktagent import BASE, agent, save_log

nine = list(range(9))
res = agent(
    [
        ("set_format", {"format": "10x15"}),
        ("set_mode", {"mode": "crop"}),
        ("set_print_options", {"layout": "multi", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0, "gap": 0}),
        ("plan_print", {"photos": nine}),
    ],
    tag="phase2a",
)
save_log("commands.json")
plan = res[-1]
(BASE / "agent_tmp" / "plan9up.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2), encoding="utf-8")
if plan.get("ok"):
    r = plan["result"]
    print("orientation:", r["orientation"], "| paper:", r["paper_mm"], "| area:", r["printable_area_mm"])
    print("sheet_count:", r["sheet_count"], "| fill %:", r["fill_pct"], "| warnings:", r["warnings"])
    for sh in r["sheets"]:
        print("sheet", sh["sheet"], "items:", [(i["photo"], i["w_mm"], i["h_mm"], i["x_mm"], i["y_mm"]) for i in sh["items"]])
else:
    print("ERROR:", json.dumps(plan, ensure_ascii=False)[:1200])
