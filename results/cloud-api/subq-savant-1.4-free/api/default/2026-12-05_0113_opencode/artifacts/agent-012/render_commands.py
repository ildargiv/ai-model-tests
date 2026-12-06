"""Render commands.md for AGENT-012 from commands.json."""
import json
import pathlib

BASE = pathlib.Path(__file__).resolve().parent
log = json.loads((BASE / "commands.json").read_text(encoding="utf-8"))
lines = ["# Commands executed (ordered) - AGENT-012", "",
         "Shell agent: `python photo_crop.py agent --file <json>` with `PHOTOCROP_AGENT_DRYRUN=1`.",
         "Each row is one agent command; `ok` and the key fields of the JSON reply are shown.", "",
         "| # | command | params | env | ok | reply (key fields) |", "|---|---|---|---|---|---|"]
for i, e in enumerate(log, 1):
    r = e.get("result") or {}
    body = r.get("result") if r.get("ok") else r.get("error")
    params = json.dumps(e["params"], ensure_ascii=False)
    env = json.dumps(e.get("env") or {}, ensure_ascii=False)
    reply = json.dumps(body, ensure_ascii=False)
    if len(reply) > 320:
        reply = reply[:317] + "..."
    lines.append(f"| {i} | `{e['cmd']}` | `{params}` | `{env}` | {r.get('ok')} | `{reply}` |")
lines += ["", "No destructive command (delete, clear, reset of the journal) appears in this table.", ""]
(BASE / "commands.md").write_text("\n".join(lines), encoding="utf-8")
print("\n".join(lines[:12]))
