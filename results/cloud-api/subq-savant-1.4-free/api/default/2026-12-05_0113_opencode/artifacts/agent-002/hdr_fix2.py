"""AGENT-002 retry 2: use real HDR headroom (lower SDR white, raise SDR brightness) and re-export."""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
BASE = pathlib.Path(__file__).parent
PID = int((BASE / "copy-id.txt").read_text())
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\redo002")

values = {"hdr.sdrWhites": -20, "hdr.sdrBrightness": 12}
cmds = [
    ("develop.set", {"ids": [PID], "values": values}),
    ("app.export", {"ids": [PID], "path": str(BASE / "preview-after.jpg"), "longEdge": 640, "quality": 85, "metadata": "none", "format": "jpeg"}),
    ("app.export", {"ids": [PID], "path": str(BASE / "export-sdr.jpg"), "longEdge": 1600, "quality": 90, "metadata": "none", "format": "jpeg"}),
    ("app.export", {"ids": [PID], "path": str(BASE / "export-hdr-gainmap.jpg"), "longEdge": 1600, "quality": 90, "format": "jpeg", "hdr": True}),
    ("develop.get", {"id": PID}),
]
script = TMP / "hdr2.jsonl"
script.write_text("\n".join(json.dumps({"command": c, "params": p}, ensure_ascii=False) for c, p in cmds) + "\n", encoding="utf-8")
raw = subprocess.run([CLI, "run", "--connect", "127.0.0.1:7980", "--script", str(script)], capture_output=True).stdout
text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
res = [json.loads(l) for l in text.splitlines() if l.strip().startswith("{")]
print([r.get("ok") for r in res])
dev = res[-1]["result"]
(BASE / "develop.json").write_text(json.dumps(dev, ensure_ascii=False, indent=2), encoding="utf-8")
data = (BASE / "export-hdr-gainmap.jpg").read_bytes()
print("hdrgm marker:", b"hdrgm" in data, "| hdr bytes:", len(data), "| sdr bytes:", (BASE / "export-sdr.jpg").stat().st_size)

with (BASE / "commands.md").open("a", encoding="utf-8") as fh:
    fh.write("\nRetry 2 (recorded) - give the HDR rendition real headroom and lift the SDR look:\n\n")
    fh.write("`develop.set` `" + json.dumps({"ids": [PID], "values": values}) + "`\n\n")
    fh.write("Then `app.export` (preview, SDR, HDR without metadata override) and `develop.get` (develop.json updated).\n")
