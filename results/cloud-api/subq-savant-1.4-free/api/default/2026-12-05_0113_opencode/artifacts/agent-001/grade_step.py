"""Final step of the AGENT-001 redo: colour grading + final exports."""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
BASE = pathlib.Path(__file__).parent
PID = int((BASE / "copy-id.txt").read_text())
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\redo001")

grade = {
    "grading.shadows.hue": 220, "grading.shadows.sat": 12,
    "grading.highlights.hue": 40, "grading.highlights.sat": 10,
    "grading.blending": 55, "grading.balance": 0,
}
cmds = [
    ("develop.set", {"ids": [PID], "values": grade}),
    ("develop.get", {"id": PID}),
    ("app.export", {"ids": [PID], "path": str(BASE / "preview-after.jpg"), "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}),
    ("app.export", {"ids": [PID], "path": str(BASE / "export.jpg"), "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}),
]
script = TMP / "grade.jsonl"
script.write_text("\n".join(json.dumps({"command": c, "params": p}, ensure_ascii=False) for c, p in cmds) + "\n", encoding="utf-8")
raw = subprocess.run([CLI, "run", "--connect", "127.0.0.1:7980", "--script", str(script)], capture_output=True).stdout
text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
results = [json.loads(l) for l in text.splitlines() if l.strip().startswith("{")]
print([r.get("ok") for r in results])
dev = results[1]["result"]
(BASE / "develop.json").write_text(json.dumps(dev, ensure_ascii=False, indent=2), encoding="utf-8")

with (BASE / "commands.md").open("a", encoding="utf-8") as fh:
    fh.write("\n## Retry and grading (same edit pass, recorded)\n\n")
    fh.write("Retry 1 after validation - shadow clipping had worsened (10.7% -> 16.1%):\n\n")
    fh.write("`develop.set` `{\"ids\":[" + str(PID) + "],\"values\":{\"light.exposure\":1.3,\"light.shadows\":50,\"light.blacks\":-2,\"light.highlights\":-45}}`\n\n")
    fh.write("Colour grading (shadows cool, highlights warm):\n\n")
    fh.write("`develop.set` `" + json.dumps({"ids": [PID], "values": grade}) + "`\n\n")
    fh.write("Then `develop.get` (saved as develop.json) and two exports (preview 640/q85, final 1600/q90, metadata none).\n")
print("develop.json + commands.md updated")
