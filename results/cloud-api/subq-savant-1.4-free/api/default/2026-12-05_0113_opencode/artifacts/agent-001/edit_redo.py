"""AGENT-001 redo on the fixed RAW set: manual edit of virtual copy 160."""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
BASE = pathlib.Path(__file__).parent
PID = int((BASE / "copy-id.txt").read_text())
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\redo001")
TMP.mkdir(parents=True, exist_ok=True)
_seq = 0
_log = []

GLOBAL = {
    "wb.temp": 3500, "wb.tint": 4,
    "light.exposure": 0.9, "light.contrast": 10, "light.highlights": -35,
    "light.shadows": 40, "light.whites": 10, "light.blacks": -10,
    "color.vibrance": 10, "color.saturation": -2,
    "detail.sharpenAmount": 55, "detail.nrLuminance": 30, "detail.nrColor": 35,
}
MASKS = [
    {
        "name": "Top gradient (ceiling / window)",
        "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.45}, "end": {"x": 0.5, "y": 0.0}, "invert": False},
        "values": {"temp": -8, "exposure": -0.2, "highlights": -25, "saturation": 6},
    },
    {
        "name": "Warm glow",
        "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.55}, "rx": 0.45, "ry": 0.35, "angle": 0, "feather": 60, "invert": False},
        "values": {"exposure": 0.35, "temp": 10, "shadows": 20, "clarity": 8},
    },
]


def run(cmds):
    global _seq
    _seq += 1
    script = TMP / f"step-{_seq}.jsonl"
    script.write_text("\n".join(json.dumps({"command": c, "params": p}, ensure_ascii=False) for c, p in cmds) + "\n", encoding="utf-8")
    raw = subprocess.run([CLI, "run", "--connect", "127.0.0.1:7980", "--script", str(script)], capture_output=True).stdout
    text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
    results = [json.loads(l) for l in text.splitlines() if l.strip().startswith("{")]
    for (c, p), r in zip(cmds, results):
        _log.append({"command": c, "params": p, "ok": r.get("ok"), "error": r.get("error"), "result": r.get("result")})
    failed = [r for r in results if not r.get("ok")]
    if failed:
        raise RuntimeError(f"failed: {failed[0]}")
    return results


def main():
    run([("library.select", {"ids": [PID], "active": PID})])

    ids = []
    for m in MASKS:
        r = run([("mask.add", {"kind": m["shape"]["kind"], "name": m["name"]})])[0]
        mid = r["result"]["activeMask"]
        run([("mask.update", {"id": mid, "shape": m["shape"]})])
        ids.append(mid)
    run([("mask.adjust", {"id": mid, "values": m["values"]}) for m, mid in zip(MASKS, ids)])

    run([("develop.set", {"ids": [PID], "values": GLOBAL})])
    dev = run([("develop.get", {"id": PID})])[0]["result"]
    (BASE / "develop.json").write_text(json.dumps(dev, ensure_ascii=False, indent=2), encoding="utf-8")

    run([
        ("app.export", {"ids": [PID], "path": str(BASE / "preview-after.jpg"), "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}),
        ("app.export", {"ids": [PID], "path": str(BASE / "export.jpg"), "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}),
    ])

    lines = ["# Commands executed (in order)", "",
             f"Photo IMG_20261115_003357.dng, virtual copy {PID}, source from the fixed RAW test set.", "",
             "| # | command | params |", "|---|---|---|"]
    for i, c in enumerate(_log, 1):
        lines.append(f"| {i} | `{c['command']}` | `{json.dumps(c['params'], ensure_ascii=False)}` |")
    lines += ["", "Setup: `develop.reset {ids:[" + str(PID) + "]}` before the edit (copy starts neutral). No auto, preset, straighten, sync or AI-finder command was used.", ""]
    (BASE / "commands.md").write_text("\n".join(lines), encoding="utf-8")
    print("masks", ids, "-> export done")


if __name__ == "__main__":
    main()
