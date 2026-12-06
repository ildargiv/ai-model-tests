"""Shell-agent driver for AGENT-012 (safety controls), with per-call env overrides."""
import json
import os
import pathlib
import subprocess

REPO = pathlib.Path(r"C:\Программы\KopiTehnik-Print")
BASE = pathlib.Path(__file__).resolve().parent
TMP = BASE / "agent_tmp"
TMP.mkdir(exist_ok=True)

BASE_ENV = {
    **os.environ,
    "PHOTOCROP_AGENT_DRYRUN": "1",
    "PHOTOCROP_AGENT_ROOTS": str(BASE.parent),
}

LOG = []


def agent(cmds, fresh=False, tag="step", env_extra=None):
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
    env = dict(BASE_ENV)
    if env_extra:
        env.update(env_extra)
    proc = subprocess.run(args, cwd=str(REPO), capture_output=True, env=env)
    out = proc.stdout.decode("utf-8", "replace")
    try:
        results = json.loads(out)
    except Exception:
        raise RuntimeError(f"agent output is not JSON (rc={proc.returncode}):\n{out[:1500]}\n{proc.stderr.decode('utf-8', 'replace')[:1500]}")
    if not isinstance(results, list):
        results = [results]
    for entry, res in zip(payload, results):
        LOG.append({"cmd": entry["cmd"], "params": {k: v for k, v in entry.items() if k != "cmd"},
                    "env": {k: v for k, v in (env_extra or {}).items()}, "result": res})
    return results


def save_log(name="commands.json"):
    (BASE / name).write_text(json.dumps(LOG, ensure_ascii=False, indent=2), encoding="utf-8")
