"""Build a self-contained gallery.html from all rendered result images."""
import base64
import pathlib

run = pathlib.Path(__file__).resolve().parent.parent
artifacts = run / "artifacts"

order = [
    "svg-001", "svg-002", "svg-003", "svg-004", "svg-005", "svg-006", "svg-007",
    "svg-008", "svg-009", "svg-010", "svg-011",
    "game-001", "game-002", "game-003", "game-004", "game-005",
    "app-001", "app-002", "app-003",
    "blender-001", "blender-002", "blender-003",
    "agent-001", "agent-002", "agent-003", "agent-004", "agent-005",
    "agent-006", "agent-007", "agent-008", "agent-009", "agent-010", "agent-011", "agent-012",
]

# Tests that are not published yet (run pending) are skipped in the gallery.
pending = {"agent-009"}  # sheet layout run still in progress, no verdict yet
MAX_BYTES = 900_000  # keep the single-file gallery a sane size
MAX_PER_TEST = 6

sections = []
for tid in order:
    if tid in pending:
        continue
    folder = artifacts / tid
    imgs = sorted(p for ext in ("*.png", "*.jpg") for p in folder.rglob(ext)) if folder.is_dir() else []
    imgs = [p for p in imgs if not ({"photos", "order", "inputs"} & set(p.parts))]
    imgs = [p for p in imgs if p.stat().st_size <= MAX_BYTES][:MAX_PER_TEST]
    if not imgs:
        continue
    cards = []
    for img in imgs:
        b64 = base64.b64encode(img.read_bytes()).decode()
        mime = "image/png" if img.suffix == ".png" else "image/jpeg"
        rel = img.relative_to(folder).as_posix()
        cards.append(
            f'<figure><img src="data:image/{mime};base64,{b64}" alt="{rel}">'
            f"<figcaption>{tid} / {rel}</figcaption></figure>"
        )
    sections.append(f'<h2>{tid}</h2><div class="row">{"".join(cards)}</div>')

html = f"""<!doctype html><html><head><meta charset="utf-8">
<title>ai-model-tests results - SubQ Savant 1.4 Free</title>
<style>
body{{font-family:system-ui,sans-serif;margin:24px;background:#111;color:#eee}}
h1{{font-size:20px}} h2{{font-size:15px;margin:28px 0 8px;color:#8cf}}
.row{{display:flex;flex-wrap:wrap;gap:16px}}
figure{{margin:0;background:#1c1c1c;padding:8px;border-radius:8px;max-width:640px}}
img{{max-width:100%;display:block;border-radius:4px;background:#fff}}
figcaption{{font-size:12px;color:#aaa;margin-top:6px}}
</style></head><body>
<h1>ai-model-tests - SubQ Savant 1.4 Free - {run.name}</h1>
{''.join(sections) if sections else '<p>No rendered images yet.</p>'}
</body></html>"""

out = run / "gallery.html"
out.write_text(html, encoding="utf-8")
print(out)
