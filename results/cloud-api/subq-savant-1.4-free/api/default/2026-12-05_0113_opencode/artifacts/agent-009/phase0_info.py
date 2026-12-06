"""AGENT-009 phase 0: app version + print format/option enums."""
import json

from ktagent import BASE, agent

res = agent([("help", {"command": "set_print_options"}), ("list_formats", {})], fresh=True, tag="phase0")
(BASE / "agent_tmp" / "formats.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1)[:4000])
