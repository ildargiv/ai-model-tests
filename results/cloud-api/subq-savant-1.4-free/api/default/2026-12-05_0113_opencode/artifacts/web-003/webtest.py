"""Build web-003 test copies with an injected automated test, run headless Edge."""

import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

ERR_COLLECTOR = """<script>
window.__errs = [];
window.addEventListener('error', function (e) { window.__errs.push(String(e.message)); });
</script>
"""

RM_STUB = """<script>
/* test-only: pretend the user asked for reduced motion */
window.matchMedia = function (q) {
  return { matches: /prefers-reduced-motion/.test(q), media: q, addEventListener: function () {}, removeEventListener: function () {}, addListener: function () {}, removeListener: function () {} };
};
</script>
"""

TEST_SCRIPT = r"""
<script>
(async () => {
  const out = [];
  const RM = window.helios.reduced;
  const t = (name, cond, extra) => out.push((cond ? 'PASS ' : 'FAIL ') + name + (extra ? ' [' + extra + ']' : ''));
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  const boot = document.getElementById('boot');
  if (!RM) t('boot-present', !!boot && !boot.classList.contains('done'));
  window.dispatchEvent(new KeyboardEvent('keydown', { key: 'x' }));
  await sleep(80);
  t('boot-skippable', boot.classList.contains('done'));

  await sleep(150);
  const c = document.getElementById('hero-canvas');
  const data = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
  let painted = false;
  for (let i = 3; i < data.length; i += 4) if (data[i]) { painted = true; break; }
  t('canvas-particle-field', c.width > 100 && painted);

  let glitchOk = false;
  for (let i = 0; i < 40 && !glitchOk; i++) { glitchOk = document.getElementById('glitch-1').textContent === 'HELIOS'; if (!glitchOk) await sleep(100); }
  t('glitch-headline', glitchOk);

  const flux0 = document.getElementById('tel-flux').textContent;
  await sleep(1100);
  t('telemetry-updates', document.getElementById('tel-flux').textContent !== flux0);

  const core = document.getElementById('core-svg');
  core.dispatchEvent(new MouseEvent('click', { bubbles: true }));
  await sleep(600);
  const p1 = Number(document.getElementById('core-pct').textContent);
  t('core-charging', p1 > 0, 'pct=' + p1);
  await sleep(4500);
  t('core-stabilized', document.getElementById('core-pct').textContent === '100' && document.getElementById('core-status-text').textContent.includes('STABLE'));

  const holos = document.querySelectorAll('[data-holo]');
  t('holo-4-cards', holos.length === 4);
  const card = holos[0];
  const r = card.getBoundingClientRect();
  card.dispatchEvent(new PointerEvent('pointermove', { clientX: r.left + r.width * 0.8, clientY: r.top + r.height * 0.2, bubbles: true }));
  const ry = card.style.getPropertyValue('--ry');
  t('holo-tilt', RM ? true : (ry !== '' && ry !== '0deg'), RM ? 'n/a reduced' : ry);

  document.getElementById('deck').scrollIntoView({ behavior: 'instant', block: 'center' });
  await sleep(2200);
  const counters = Array.from(document.querySelectorAll('.counter')).map((e) => e.textContent);
  t('counters-animated', counters.length === 3 && counters.every((v) => Number(v) > 0), counters.join(','));
  t('waveform', !!document.querySelector('.wave path'));
  t('gauge', Number(document.getElementById('gauge-arc').getAttribute('stroke-dashoffset')) < 251.3);

  const tls = Array.from(document.querySelectorAll('.tl-item'));
  for (const el of tls) { el.scrollIntoView({ behavior: 'instant', block: 'center' }); await sleep(120); }
  await sleep(400);
  t('timeline-6-revealed', tls.length === 6 && tls.every((e) => e.classList.contains('in')));

  document.dispatchEvent(new KeyboardEvent('keydown', { key: 'k', ctrlKey: true, bubbles: true }));
  t('palette-opens-ctrlk', document.getElementById('palette').classList.contains('open'));
  const input = document.getElementById('palette-input');
  input.value = 'core';
  input.dispatchEvent(new Event('input', { bubbles: true }));
  const labels = Array.from(document.querySelectorAll('#palette-list li')).map((li) => li.textContent);
  t('palette-fuzzy', labels.length >= 1 && labels.every((l) => /core/i.test(l)), labels.join(' / '));
  document.dispatchEvent(new KeyboardEvent('keydown', { key: 'ArrowDown', bubbles: true }));
  document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Enter', bubbles: true }));
  await sleep(80);
  t('palette-enter-runs', !document.getElementById('palette').classList.contains('open'));
  document.dispatchEvent(new KeyboardEvent('keydown', { key: '/', bubbles: true }));
  t('palette-slash', document.getElementById('palette').classList.contains('open'));
  document.dispatchEvent(new KeyboardEvent('keydown', { key: 'Escape', bubbles: true }));
  t('palette-esc', !document.getElementById('palette').classList.contains('open'));

  const clock = document.getElementById('utc-clock').textContent;
  await sleep(1100);
  t('utc-clock', /UTC$/.test(clock) && document.getElementById('utc-clock').textContent !== clock);
  t('uplink', document.querySelector('.uplink b').textContent === 'STABLE');

  t('no-overflow', document.documentElement.scrollWidth <= window.innerWidth + 1, 'scroll=' + document.documentElement.scrollWidth + ' vw=' + window.innerWidth);
  t('no-js-errors', (window.__errs || []).length === 0, (window.__errs || []).join(';'));

  const pre = document.createElement('pre');
  pre.id = 'testresult';
  pre.textContent = 'vw=' + window.innerWidth + ' reduced=' + RM + ' | ' + out.join(' | ');
  document.body.appendChild(pre);
})();
</script>
</body>"""

src = (BASE / "index.html").read_text(encoding="utf-8")
plain = src.replace("<body>", "<body>\n" + ERR_COLLECTOR, 1).replace("</body>", TEST_SCRIPT)
(BASE / "test.html").write_text(plain, encoding="utf-8")

rm = src.replace("<head>", "<head>\n" + RM_STUB, 1).replace("<body>", "<body>\n" + ERR_COLLECTOR, 1).replace("</body>", TEST_SCRIPT)
(BASE / "test-rm.html").write_text(rm, encoding="utf-8")

runs = [
    ("375", "test.html", 375),
    ("768", "test.html", 768),
    ("1440", "test.html", 1440),
    ("1440 reduced-motion", "test-rm.html", 1440),
]
for label, page, width in runs:
    proc = subprocess.run(
        [EDGE, "--headless=new", "--disable-gpu", "--dump-dom",
         "--virtual-time-budget=25000", "--run-all-compositor-stages-before-draw", "--disable-background-timer-throttling", "--disable-backgrounding-occluded-windows", "--disable-renderer-backgrounding", f"--window-size={width},900", (BASE / page).as_uri()],
        capture_output=True,
    )
    dom = proc.stdout.decode("utf-8", "replace")
    start = dom.find('id="testresult"')
    line = dom[start:].split(">", 1)[1].split("</pre>")[0] if start >= 0 else "(no testresult)"
    items = line.split(" | ")
    fails = [x for x in items if x.startswith("FAIL")]
    print(f"--- {label}: {len([x for x in items if x.startswith('PASS')])} pass, {len(fails)} fail")
    for f in fails:
        print("   " + f)
