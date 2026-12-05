"""Driver for the KopiTehnik Print shell agent: run commands, keep full JSON, print compact summaries."""

import json
import os
import pathlib
import subprocess
import sys

APP = pathlib.Path(r"C:\Программы\KopiTehnik-Print")
BASE = pathlib.Path(__file__).parent
ORDER = BASE / "order"
LOG = BASE / "commands.log.jsonl"

ENV = dict(os.environ, PHOTOCROP_AGENT_DRYRUN="1", PHOTOCROP_AGENT_ROOTS=str(ORDER))


def run(command, params=None, summarize=True):
    payload = {"cmd": command}
    if params:
        payload.update(params)
    proc = subprocess.run(
        [sys.executable, "photo_crop.py", "agent", json.dumps(payload, ensure_ascii=False)],
        cwd=APP, env=ENV, capture_output=True,
    )
    raw = proc.stdout.decode("utf-8", "replace").strip() or proc.stderr.decode("utf-8", "replace").strip()
    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        data = {"ok": False, "raw": raw}
    if isinstance(data.get("result"), str):
        try:
            data["result"] = json.loads(data["result"])
        except json.JSONDecodeError:
            pass
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps({"input": payload, "output": data}, ensure_ascii=False) + "\n")
    if summarize:
        print(f"== {command} {json.dumps(params or {}, ensure_ascii=False)}")
        print(short(data))
    return data


def short(d, depth=0):
    """Compact one-line-ish view of a JSON reply."""
    if isinstance(d, dict):
        keep = {}
        for k, v in d.items():
            if k in ("photos", "items") and isinstance(v, list) and len(v) > 4:
                keep[k] = f"[{len(v)} items] " + json.dumps(v[:2], ensure_ascii=False)[:400] + " ..."
            elif isinstance(v, (dict, list)):
                s = json.dumps(v, ensure_ascii=False)
                keep[k] = s[:500] + ("..." if len(s) > 500 else "")
            else:
                keep[k] = v
        return json.dumps(keep, ensure_ascii=False, indent=1)
    return json.dumps(d, ensure_ascii=False)


if __name__ == "__main__":
    run("set_print_options", {"border": 3, "border_color": "white"})
    run("plan_print", {"photos": [0]})
    run("preflight", {"photos": [0]})
    run("print", {"dry_run": True, "photos": [0]})
