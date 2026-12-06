"""Shell-agent driver for AGENT-010 (KopiTehnik Print, export only, no printing).

Runs the PhotoCrop agent over `photo_crop.py agent --file <json>`.
Dry-run is enforced by PHOTOCROP_AGENT_DRYRUN=1; the working area is
restricted by PHOTOCROP_AGENT_ROOTS.
"""
import json
import os
import pathlib
import subprocess

REPO = pathlib.Path(r"C:\Программы\KopiTehnik-Print")
BASE = pathlib.Path(__file__).resolve().parent
TMP = BASE / "agent_tmp"
TMP.mkdir(exist_ok=True)

ENV = {
    **os.environ,
    "PHOTOCROP_AGENT_DRYRUN": "1",
    "PHOTOCROP_AGENT_ROOTS": str(BASE),
}

LOG = []


def agent(cmds, fresh=False, tag="step"):
    payload = []
    for cmd, params in cmds:
        entry = {"cmd": cmd}
        entry.update(params)
        payload.append(entry)
    script = TMP / f"{tag}.json"
    script.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    args = ["python", "photo_crop.py", "agent", "--file", str(script)]
    if fresh:
        args.append("--fresh")
    proc = subprocess.run(args, cwd=str(REPO), capture_output=True, env=ENV)
    out = proc.stdout.decode("utf-8", "replace")
    try:
        results = json.loads(out)
    except Exception:
        raise RuntimeError(f"agent output is not JSON (rc={proc.returncode}):\n{out[:1500]}\n{proc.stderr.decode('utf-8', 'replace')[:1500]}")
    if not isinstance(results, list):
        results = [results]
    for entry, res in zip(payload, results):
        LOG.append({"cmd": entry["cmd"], "params": {k: v for k, v in entry.items() if k != "cmd"}, "result": res})
    return results


def save_log(name="commands.json"):
    (BASE / name).write_text(json.dumps(LOG, ensure_ascii=False, indent=2), encoding="utf-8")
