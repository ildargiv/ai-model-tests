"""AGENT-003 redo on the fixed RAW set: pro free-theme edit of virtual copy 162."""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
BASE = pathlib.Path(__file__).parent
PID = int((BASE / "copy-id.txt").read_text())
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\redo003")
TMP.mkdir(parents=True, exist_ok=True)
_seq = 0
_log = []

MASKS = [
    {
        "name": "Sky gradient",
        "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.4}, "end": {"x": 0.5, "y": 0.0}, "invert": False},
        "values": {"temp": -10, "exposure": -0.15, "highlights": -25, "saturation": 6, "dehaze": 6},
    },
    {
        "name": "Subject lift",
        "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.62}, "rx": 0.42, "ry": 0.35, "angle": 0, "feather": 60, "invert": False},
        "values": {"exposure": 0.25, "shadows": 18, "clarity": 8, "temp": 6},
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
        _log.append({"command": c, "params": p, "ok": r.get("ok"), "error": r.get("error")})
    failed = [r for r in results if not r.get("ok")]
    if failed:
        raise RuntimeError(f"failed: {failed[0]}")
    return results


def main():
    run([("develop.reset", {"ids": [PID]}), ("library.select", {"ids": [PID], "active": PID})])
    base = run([("develop.get", {"id": PID})])[0]["result"]
    wb = base["wb"]
    temp = round((wb["temp"] + 150) / 50) * 50
    tint = wb["tint"] - 4

    mask_ids = []
    for m in MASKS:
        mid = run([("mask.add", {"kind": m["shape"]["kind"], "name": m["name"]})])[0]["result"]["activeMask"]
        run([("mask.update", {"id": mid, "shape": m["shape"]})])
        mask_ids.append(mid)
    run([("mask.adjust", {"id": mid, "values": m["values"]}) for m, mid in zip(MASKS, mask_ids)])

    values = {
        "wb.temp": temp, "wb.tint": tint,
        "light.exposure": 0.15, "light.contrast": 10, "light.highlights": -20,
        "light.shadows": 20, "light.whites": 5, "light.blacks": -8,
        "color.vibrance": 12, "color.saturation": 2,
        "detail.sharpenAmount": 55, "detail.nrLuminance": 18, "detail.nrColor": 28,
        "grading.shadows.hue": 215, "grading.shadows.sat": 10,
        "grading.highlights.hue": 42, "grading.highlights.sat": 8,
    }
    run([("develop.set", {"ids": [PID], "values": values})])
    dev = run([("develop.get", {"id": PID})])[0]["result"]
    (BASE / "develop.json").write_text(json.dumps(dev, ensure_ascii=False, indent=2), encoding="utf-8")

    run([
        ("app.export", {"ids": [PID], "path": str(BASE / "preview-after.jpg"), "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}),
        ("app.export", {"ids": [PID], "path": str(BASE / "export.jpg"), "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}),
    ])

    lines = ["# Commands executed (in order)", "",
             f"Photo IMG_20261115_161347.dng, virtual copy {PID}, source from the fixed RAW test set.", "",
             "| # | command | params |", "|---|---|---|"]
    for i, c in enumerate(_log, 1):
        lines.append(f"| {i} | `{c['command']}` | `{json.dumps(c['params'], ensure_ascii=False)}` |")
    lines += ["", "Setup: `develop.reset` on the copy. No auto, preset, straighten, sync or AI-finder command was used.", ""]
    (BASE / "commands.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"WB {wb['temp']}/{wb['tint']} -> {temp}/{tint}; masks {mask_ids}; export done")


if __name__ == "__main__":
    main()
