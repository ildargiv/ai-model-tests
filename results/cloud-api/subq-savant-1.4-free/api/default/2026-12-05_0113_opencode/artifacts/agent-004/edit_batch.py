"""AGENT-004 batch driver: manual LightCraft edits for 3 real RAWs.

Runs the lightcraft-cli against the running app (control protocol) and records
every executed command so the edit is reproducible. No auto/preset commands.
"""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
ADDR = "127.0.0.1:7980"
BASE = pathlib.Path(
    r"C:\Программы\ai-model-tests\results\cloud-api\subq-savant-1.4-free\api\default\2026-12-05_0113_opencode\artifacts\agent-004"
)
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\agent004")
TMP.mkdir(parents=True, exist_ok=True)

_seq = 0
_log = []


def run(cmds):
    """Run [(command, params), ...]; returns parsed JSON-line results."""
    global _seq
    _seq += 1
    script = TMP / f"drv-{_seq:02d}.jsonl"
    script.write_text(
        "\n".join(json.dumps({"command": c, "params": p}, ensure_ascii=False) for c, p in cmds) + "\n",
        encoding="utf-8",
    )
    proc = subprocess.run(
        [CLI, "run", "--connect", ADDR, "--script", str(script)],
        capture_output=True,
    )
    raw = proc.stdout
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        text = raw.decode("utf-16")
    else:
        text = raw.decode("utf-8", "replace")
    results = []
    for line in text.splitlines():
        line = line.strip()
        if not line.startswith("{"):
            continue
        try:
            results.append(json.loads(line))
        except json.JSONDecodeError:
            pass
    for (cmd, params), res in zip(cmds, results):
        _log.append({"command": cmd, "params": params, "ok": res.get("ok"), "error": res.get("error"), "result": res.get("result")})
    failures = [r for r in results if not r.get("ok")]
    if failures:
        raise RuntimeError(f"command failed: {failures[0]}")
    return results


PHOTOS = [
    {
        "id": 151,
        "name": "IMG_20261008_162214",
        "global": {
            "wb.temp": 5600, "wb.tint": -3,
            "light.exposure": 0.15, "light.contrast": 8, "light.highlights": -20,
            "light.shadows": 25, "light.whites": 5, "light.blacks": -8,
            "color.vibrance": 12, "color.saturation": 3,
            "detail.sharpenAmount": 55, "detail.nrLuminance": 15, "detail.nrColor": 25,
        },
        "masks": [
            {
                "name": "Sky / window cool",
                "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.42}, "end": {"x": 0.5, "y": 0.0}},
                "values": {"temp": -18, "exposure": -0.15, "highlights": -25, "saturation": 8},
            },
            {
                "name": "Warm subject lift",
                "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.62}, "rx": 0.42, "ry": 0.38, "angle": 0, "feather": 60},
                "values": {"exposure": 0.25, "shadows": 20, "temp": 8, "clarity": 10},
            },
        ],
    },
    {
        "id": 152,
        "name": "IMG_20261025_111702",
        "global": {
            "wb.temp": 5100, "wb.tint": -2,
            "light.exposure": -0.1, "light.contrast": 12, "light.highlights": -25,
            "light.shadows": 15, "light.whites": 8, "light.blacks": -10,
            "color.vibrance": 15, "color.saturation": 2,
            "detail.sharpenAmount": 55, "detail.nrLuminance": 12, "detail.nrColor": 25,
        },
        "masks": [
            {
                "name": "Sky top cool-down",
                "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.35}, "end": {"x": 0.5, "y": 0.0}},
                "values": {"temp": -10, "exposure": -0.2, "highlights": -20, "saturation": 10},
            },
            {
                "name": "Lower subject lift",
                "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.68}, "rx": 0.45, "ry": 0.3, "angle": 0, "feather": 55},
                "values": {"exposure": 0.2, "shadows": 15, "clarity": 8, "saturation": 5},
            },
        ],
    },
    {
        "id": 153,
        "name": "IMG_20261115_001324",
        "global": {
            "wb.temp": 3800, "wb.tint": 35,
            "light.exposure": 0.25, "light.contrast": 10, "light.highlights": -30,
            "light.shadows": 20, "light.whites": 5, "light.blacks": -5,
            "color.vibrance": 10, "color.saturation": -3,
            "detail.sharpenAmount": 45, "detail.sharpenMasking": 30,
            "detail.nrLuminance": 35, "detail.nrColor": 40,
        },
        "masks": [
            {
                "name": "Night subject glow",
                "shape": {"kind": "radial", "center": {"x": 0.5, "y": 0.45}, "rx": 0.4, "ry": 0.35, "angle": 0, "feather": 70},
                "values": {"exposure": 0.3, "shadows": 15, "clarity": 10, "temp": -5},
            },
            {
                "name": "Foreground calm",
                "shape": {"kind": "linear", "start": {"x": 0.5, "y": 0.75}, "end": {"x": 0.5, "y": 1.0}},
                "values": {"exposure": -0.2, "blacks": -10, "saturation": -5},
            },
        ],
    },
]


def mask_id(result):
    if isinstance(result, dict):
        for key in ("activeMask", "id", "mask", "maskId"):
            if key in result:
                return result[key]
    if isinstance(result, int):
        return result
    raise RuntimeError(f"cannot read mask id from {result!r}")


def edit(photo):
    pid = photo["id"]
    out = BASE / photo["name"]
    out.mkdir(parents=True, exist_ok=True)
    commands = []

    def do(cmds):
        commands.extend({"command": c, "params": p} for c, p in cmds)
        return run(cmds)

    do([("develop.reset", {"ids": [pid]})])
    do([("library.select", {"ids": [pid], "active": pid})])
    do([("app.export", {"ids": [pid], "path": str(out / "before.jpg"), "longEdge": 640,
                        "quality": 85, "metadata": "none", "format": "jpeg"})])

    ids = []
    for m in photo["masks"]:
        res = do([("mask.add", {"kind": m["shape"]["kind"], "name": m["name"]})])[0]
        mid = mask_id(res["result"])
        shape = dict(m["shape"])
        shape.setdefault("invert", False)
        do([("mask.update", {"id": mid, "shape": shape})])
        ids.append(mid)

    adjust_cmds = []
    for m, mid in zip(photo["masks"], ids):
        adjust_cmds.append(("mask.adjust", {"id": mid, "values": m["values"]}))
    do(adjust_cmds)

    do([("develop.set", {"ids": [pid], "values": photo["global"]})])

    dev = do([("develop.get", {"id": pid})])[0]["result"]
    (out / "develop.json").write_text(json.dumps(dev, ensure_ascii=False, indent=2), encoding="utf-8")

    do([
        ("app.export", {"ids": [pid], "path": str(out / "preview-after.jpg"), "longEdge": 640,
                        "quality": 85, "metadata": "none", "format": "jpeg"}),
        ("app.export", {"ids": [pid], "path": str(out / "export.jpg"), "longEdge": 1600,
                        "quality": 90, "metadata": "none", "format": "jpeg"}),
    ])

    lines = ["# Commands executed (in order)", "",
             f"Photo {photo['name']} (library id {pid}; virtual copy of the imported RAW).",
             "Executed through `lightcraft-cli run --connect 127.0.0.1:7980 --script <jsonl>` against the running LightCraft 0.22.0 app.", "",
             "| # | command | params |", "|---|---|---|"]
    for i, c in enumerate(commands, 1):
        params = json.dumps(c["params"], ensure_ascii=False)
        lines.append(f"| {i} | `{c['command']}` | `{params}` |")
    lines += ["", "No auto, preset, straighten, sync or AI-finder command was used. The leading `develop.reset` is setup so the virtual copy starts neutral; the originals are untouched.", ""]
    (out / "commands.md").write_text("\n".join(lines), encoding="utf-8")

    print(f"{photo['name']}: masks {ids} -> export done")


def main():
    for photo in PHOTOS:
        edit(photo)
    (TMP / "driver-log.json").write_text(json.dumps(_log, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
