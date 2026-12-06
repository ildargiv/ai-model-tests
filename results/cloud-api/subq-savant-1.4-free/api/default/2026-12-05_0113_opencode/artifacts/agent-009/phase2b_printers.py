"""AGENT-009 phase 2b: printers available + driver capabilities for 10x15."""
import json

from ktagent import BASE, agent, save_log

res = agent(
    [
        ("list_printers", {}),
        ("driver_capabilities", {}),
    ],
    tag="phase2b",
)
save_log("commands.json")
for r in res:
    print(r.get("cmd"), "->", json.dumps(r.get("result") or r.get("error"), ensure_ascii=False)[:1800])
    print()
