"""AGENT-002 retry: HDR export without metadata=none (gain map lives in metadata)."""

import json
import pathlib
import subprocess

CLI = r"C:\Users\User\AppData\Local\Programs\ArtCraft\LightCraft\lightcraft-cli.exe"
BASE = pathlib.Path(__file__).parent
PID = int((BASE / "copy-id.txt").read_text())
TMP = pathlib.Path(r"C:\Users\User\AppData\Local\Temp\opencode\redo002")

cmds = [("app.export", {"ids": [PID], "path": str(BASE / "export-hdr-gainmap.jpg"), "longEdge": 1600, "quality": 90, "format": "jpeg", "hdr": True})]
script = TMP / "hdr.jsonl"
script.write_text("\n".join(json.dumps({"command": c, "params": p}, ensure_ascii=False) for c, p in cmds) + "\n", encoding="utf-8")
raw = subprocess.run([CLI, "run", "--connect", "127.0.0.1:7980", "--script", str(script)], capture_output=True).stdout
text = raw.decode("utf-16") if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else raw.decode("utf-8", "replace")
print([json.loads(l).get("ok") for l in text.splitlines() if l.strip().startswith("{")])
data = (BASE / "export-hdr-gainmap.jpg").read_bytes()
print("hdrgm marker:", b"hdrgm" in data, "| bytes:", len(data), "| sdr bytes:", (BASE / "export-sdr.jpg").stat().st_size)

with (BASE / "commands.md").open("a", encoding="utf-8") as fh:
    fh.write("\nRetry (recorded): the first HDR export used metadata=none, which stripped the gain map (no hdrgm marker, identical bytes to the SDR). Re-exported with default metadata:\n\n")
    fh.write("`app.export` `" + json.dumps({"ids": [PID], "path": "export-hdr-gainmap.jpg", "longEdge": 1600, "quality": 90, "format": "jpeg", "hdr": True}) + "`\n")
