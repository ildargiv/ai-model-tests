"""Build sokoban.test.html with an injected automated test, then read the result via Edge --dump-dom."""

import pathlib
import subprocess

from solve import load_levels, solve

BASE = pathlib.Path(__file__).parent
HTML = BASE / "sokoban.html"
TEST = BASE / "sokoban.test.html"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

levels = load_levels()
solutions = [solve(lv) for lv in levels]
assert all(solutions), "all levels must be solvable"

sol_js = "[" + ",".join("[" + ",".join(f"[{dx},{dy}]" for dx, dy in s) + "]" for s in solutions) + "]"

test_script = f"""
<script>
const SOL = {sol_js};
const out = [];
for (let i = 0; i < 3; i++) {{
  loadLevel(i);
  for (const [dx, dy] of SOL[i]) move(dx, dy);
  out.push(`L${{i + 1}}: solved=${{state.solved}} overlay=${{overlay.classList.contains('show')}} moves=${{state.moves}} pushes=${{state.pushes}}`);
}}
loadLevel(0);
move(0, -1);
const afterPush = state.boxes.has('3,2');
undo();
out.push(`undo: pushed=${{afterPush}} restoredBox=${{state.boxes.has('3,3')}} player=${{state.player}} moves=${{state.moves}} solved=${{state.solved}}`);
loadLevel(1);
move(0, -1); move(0, 1);
restart();
out.push(`restart: moves=${{state.moves}} pushes=${{state.pushes}} boxes=${{[...state.boxes].sort().join(';')}} player=${{state.player}}`);
loadLevel(0);
move(-1, 0); move(-1, 0);
const before = state.moves;
move(-1, 0);
out.push(`wall: movesBefore=${{before}} movesAfter=${{state.moves}}`);
document.querySelector('.dpad .up').click();
out.push(`touch: moves=${{state.moves}}`);
document.getElementById('skin-btn').click();
out.push(`skin=${{document.body.dataset.skin}}`);
document.getElementById('undo-btn').click();
out.push(`undo-btn: moves=${{state.moves}}`);
document.getElementById('restart-btn').click();
out.push(`restart-btn: moves=${{state.moves}}`);
const pre = document.createElement('pre');
pre.id = 'testresult';
pre.textContent = out.join(' | ');
document.body.appendChild(pre);
</script>
</body>"""

html = HTML.read_text(encoding="utf-8")
TEST.write_text(html.replace("</body>", test_script), encoding="utf-8")

proc = subprocess.run(
    [EDGE, "--headless=new", "--disable-gpu", "--dump-dom", TEST.as_uri()],
    capture_output=True,
)
dom = proc.stdout.decode("utf-8", "replace")
start = dom.find('id="testresult"')
line = dom[start:].split(">", 1)[1].split("</pre>")[0] if start >= 0 else "(no testresult)"
print(line)
