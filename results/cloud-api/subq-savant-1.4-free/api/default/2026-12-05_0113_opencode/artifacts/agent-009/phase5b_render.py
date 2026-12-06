"""AGENT-009 phase 5b: re-render sheet 0 of the 3-photo job (render_sheet honours `photos`)."""
import json

from ktagent import BASE, agent, save_log

res = agent(
    [
        ("set_print_options", {"layout": "single", "paper": "10x15", "margin_l": 0, "margin_t": 0, "margin_r": 0, "margin_b": 0,
                               "bleed_on": True, "bleed_t": 2, "bleed_b": 2, "one_by_one": True, "job_pause": 2}),
        ("render_sheet", {"sheet": 0, "photos": [9, 10, 11], "path": str(BASE / "sheet2_preview.png")}),
    ],
    tag="phase5b",
)
save_log("commands.json")
r = res[1].get("result") or res[1].get("error")
print(json.dumps(r, ensure_ascii=False)[:600])
