"""AGENT-002 redo on the fixed RAW set: manual HDR edit of virtual copy 161."""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
BASE = pathlib.Path(__file__).parent
PID = int((BASE / "copy-id.txt").read_text())
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\redo002")
TMP.mkdir(parents=True, exist_ok=True)
_seq = 0
_log = []

GLOBAL = {
    "light.exposure": 0.2, "light.contrast": 8, "light.highlights": -25,
    "light.shadows": 20, "light.whites": 5, "light.blacks": -5,
    "color.vibrance": 12, "color.saturation": 4,
    "effects.clarity": 10, "effects.texture": 8, "effects.dehaze": 6,
    "detail.sharpenAmount": 50, "detail.nrLuminance": 15, "detail.nrColor": 25,
}
HDR = {
    "hdr.maxEv": 2.0,
    "hdr.sdrWhites": 25, "hdr.sdrBrightness": 5, "hdr.sdrContrast": 5,
    "hdr.sdrHighlights": -20, "hdr.sdrShadows": 15, "hdr.sdrClarity": 8,
}
MASKS = [
    {
        "name": "Sky gradient",
        "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.35}, "end": {"x": 0.5, "y": 0.0}, "invert": False},
        "values": {"temp": -6, "exposure": -0.25, "highlights": -30, "saturation": 8, "dehaze": 8},
    },
    {
        "name": "Foreground",
        "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.7}, "rx": 0.5, "ry": 0.4, "angle": 0, "feather": 60, "invert": False},
        "values": {"exposure": 0.2, "shadows": 20, "clarity": 8, "vibrance": 5},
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
    ids = []
    for m in MASKS:
        mid = run([("mask.add", {"kind": m["shape"]["kind"], "name": m["name"]})])[0]["result"]["activeMask"]
        run([("mask.update", {"id": mid, "shape": m["shape"]})])
        ids.append(mid)
    run([("mask.adjust", {"id": mid, "values": m["values"]}) for m, mid in zip(MASKS, ids)])
    run([("develop.set", {"ids": [PID], "values": HDR})])
    run([("develop.set", {"ids": [PID], "values": GLOBAL})])

    dev = run([("develop.get", {"id": PID})])[0]["result"]
    (BASE / "develop.json").write_text(json.dumps(dev, ensure_ascii=False, indent=2), encoding="utf-8")

    run([
        ("app.export", {"ids": [PID], "path": str(BASE / "preview-after.jpg"), "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}),
        ("app.export", {"ids": [PID], "path": str(BASE / "export-sdr.jpg"), "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}),
        ("app.export", {"ids": [PID], "path": str(BASE / "export-hdr-gainmap.jpg"), "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg", "hdr": True}),
    ])

    lines = ["# Commands executed (in order)", "",
             f"Photo IMG_20261115_162848.dng, virtual copy {PID}, source from the fixed RAW test set.", "",
             "| # | command | params |", "|---|---|---|"]
    for i, c in enumerate(_log, 1):
        lines.append(f"| {i} | `{c['command']}` | `{json.dumps(c['params'], ensure_ascii=False)}` |")
    lines += ["", "Setup: `develop.reset` on the copy before the edit. No auto, preset, straighten, sync or AI-finder command was used.", ""]
    (BASE / "commands.md").write_text("\n".join(lines), encoding="utf-8")
    print("masks", ids, "-> HDR + SDR exports done")


if __name__ == "__main__":
    main()
