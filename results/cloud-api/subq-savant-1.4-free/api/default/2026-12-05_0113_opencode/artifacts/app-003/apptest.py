"""Build paint.test.html with an injected automated test and read the result via Edge --dump-dom."""

import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

TEST_SCRIPT = r"""
<script>
(async () => {
  const out = [];
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
  const rect = board.getBoundingClientRect();
  const k = board.width / board.clientWidth;
  const px = (x, y) => {
    const d = ctx.getImageData(Math.round(x * k), Math.round(y * k), 1, 1).data;
    return [d[0], d[1], d[2], d[3]];
  };
  const ev = (type, x, y) => board.dispatchEvent(new PointerEvent(type, {
    clientX: rect.left + x, clientY: rect.top + y, pointerId: 1, bubbles: true, cancelable: true,
  }));
  const drag = (x1, y1, x2, y2, steps = 6) => {
    ev('pointerdown', x1, y1);
    for (let i = 1; i <= steps; i++) ev('pointermove', x1 + (x2 - x1) * i / steps, y1 + (y2 - y1) * i / steps);
    ev('pointerup', x2, y2);
  };
  const reddish = (p) => p[0] > 170 && p[1] < 120 && p[3] > 200;

  out.push(`swatches=${document.querySelectorAll('.swatch').length}`);

  sizeInput.value = 40;
  sizeInput.dispatchEvent(new Event('input'));
  out.push(`slider: size=${state.size} dot=${sizeDot.style.width}`);

  document.querySelector('[data-tool="brush"]').click();
  document.querySelector('.swatch[data-color="#e84a4a"]').click();
  sizeInput.value = 10; sizeInput.dispatchEvent(new Event('input'));
  drag(100, 120, 250, 120, 8);
  out.push(`brush: ${reddish(px(150, 120)) ? 'ok' : 'FAIL ' + px(150, 120)}`);

  document.querySelector('[data-tool="eraser"]').click();
  drag(150, 120, 150, 120, 1);
  out.push(`eraser: ${px(150, 120)[3] === 0 ? 'ok (transparent)' : 'FAIL ' + px(150, 120)}`);

  document.querySelector('[data-tool="line"]').click();
  sizeInput.value = 4; sizeInput.dispatchEvent(new Event('input'));
  drag(100, 200, 300, 200, 5);
  out.push(`line: on=${reddish(px(200, 200))} off=${px(200, 160)[3] === 0}`);

  document.querySelector('[data-tool="rect"]').click();
  drag(100, 260, 200, 340, 5);
  out.push(`rect: edge=${reddish(px(150, 260))} inside=${px(150, 300)[3] === 0}`);

  document.querySelector('[data-tool="fillrect"]').click();
  drag(250, 260, 330, 340, 5);
  out.push(`fillrect: inside=${reddish(px(300, 300))}`);

  const beforeUndo = state.past.length;
  await undo();
  out.push(`undo: steps=${beforeUndo}->${state.past.length} fillGone=${px(300, 300)[3] === 0}`);
  await redo();
  out.push(`redo: fillBack=${reddish(px(300, 300))}`);

  document.querySelector('[data-tool="brush"]').click();
  sizeInput.value = 2; sizeInput.dispatchEvent(new Event('input'));
  const dataBefore = board.toDataURL();
  for (let i = 0; i < 22; i++) drag(40 + i * 5, 420, 40 + i * 5, 420, 0);
  const hist = state.past.length;
  for (let i = 0; i < 22; i++) await undo();
  out.push(`history: after22=${hist} fullyRestored=${board.toDataURL() === dataBefore}`);

  window.confirm = () => true;
  document.getElementById('clear').click();
  out.push(`clear: centreAlpha=${px(board.clientWidth / 2, board.clientHeight / 2)[3]}`);

  const dataURL = board.toDataURL('image/png');
  out.push(`save: png=${dataURL.startsWith('data:image/png')} bytes=${dataURL.length > 500}`);

  const tmp = document.createElement('canvas');
  tmp.width = 60; tmp.height = 40;
  const tctx = tmp.getContext('2d');
  tctx.fillStyle = '#00ff00'; tctx.fillRect(0, 0, 60, 40);
  await paintLoad(tmp.toDataURL());
  const loaded = px(board.clientWidth / 2, board.clientHeight / 2);
  out.push(`load: green=${loaded[1] > 200 && loaded[0] < 60}`);

  document.dispatchEvent(new KeyboardEvent('keydown', {key: 'e', bubbles: true}));
  const afterE = state.tool;
  document.dispatchEvent(new KeyboardEvent('keydown', {key: 'b', bubbles: true}));
  const afterB = state.tool;
  const pastBefore = state.past.length;
  document.dispatchEvent(new KeyboardEvent('keydown', {key: 'z', ctrlKey: true, bubbles: true}));
  await sleep(60);
  out.push(`keys: e->${afterE} b->${afterB} ctrlZ=${state.past.length === pastBefore - 1}`);

  ev('pointerenter', 300, 300);
  out.push(`cursor: on=${cursorEl.classList.contains('on')} size=${cursorEl.style.width}`);

  const pre = document.createElement('pre');
  pre.id = 'testresult';
  pre.textContent = out.join(' | ');
  document.body.appendChild(pre);
})();
</script>
</body>"""

src = (BASE / "paint.html").read_text(encoding="utf-8")
(BASE / "paint.test.html").write_text(src.replace("</body>", TEST_SCRIPT), encoding="utf-8")

proc = subprocess.run(
    [EDGE, "--headless=new", "--disable-gpu", "--dump-dom",
     "--virtual-time-budget=8000", (BASE / "paint.test.html").as_uri()],
    capture_output=True,
)
dom = proc.stdout.decode("utf-8", "replace")
start = dom.find('id="testresult"')
line = dom[start:].split(">", 1)[1].split("</pre>")[0] if start >= 0 else "(no testresult)"
print(line)
