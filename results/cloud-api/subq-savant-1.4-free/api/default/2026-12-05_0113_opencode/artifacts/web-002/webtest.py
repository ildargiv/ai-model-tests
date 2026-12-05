"""Build web-002/test.html with an injected automated test, run headless Edge at 375 and 1440 widths."""

import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

ERR_COLLECTOR = """<script>
window.__errs = [];
window.addEventListener('error', function (e) { window.__errs.push(String(e.message)); });
</script>
"""

TEST_SCRIPT = r"""
<script>
(function () {
  var out = [];
  function t(name, cond, extra) { out.push((cond ? 'PASS ' : 'FAIL ') + name + (extra ? ' [' + extra + ']' : '')); }
  var moneyNum = function (s) { return Number(s.replace(/[^0-9.]/g, '')); };

  t('sidebar-5-links', document.querySelectorAll('aside a').length === 5);
  t('range-3-buttons', document.querySelectorAll('[data-range]').length === 3);
  t('theme-toggle', !!document.getElementById('theme-toggle'));
  t('dataset-120', window.dashboardOrders.length >= 120, 'n=' + window.dashboardOrders.length);
  t('dataset-fields', window.dashboardOrders.every(function (o) { return o.date && o.customer && o.product && typeof o.amount === 'number' && o.status; }));
  t('kpi-4-cards', document.querySelectorAll('#kpis .card').length === 4);
  t('kpi-have-values', Array.prototype.every.call(document.querySelectorAll('#kpis .value'), function (v) { return v.textContent.trim() && v.textContent !== '-'; }));

  // consistency: KPI revenue == sum of paid orders in the last 30 days computed from the dataset
  var TODAY = new Date(2026, 11, 5), DAY = 86400000;
  var from = new Date(TODAY.getTime() - 29 * DAY);
  var expected = window.dashboardOrders.filter(function (o) { return o.date >= from && o.status === 'paid'; }).reduce(function (s, o) { return s + o.amount; }, 0);
  var shown = moneyNum(document.getElementById('kpi-revenue').textContent);
  t('kpi-consistent', Math.abs(expected - shown) < 0.02, 'expected=' + expected.toFixed(2) + ' shown=' + shown);

  var rev30 = document.getElementById('kpi-revenue').textContent;
  document.querySelector('[data-range="7"]').click();
  var rev7 = document.getElementById('kpi-revenue').textContent;
  t('kpi-updates-range', rev30 !== rev7, rev30 + ' -> ' + rev7);
  document.querySelector('[data-range="30"]').click();

  var line = document.querySelector('#lineChart polyline');
  t('line-chart-drawn', !!line && line.getAttribute('points').split(' ').length > 5);
  t('line-axis-labels', document.querySelectorAll('#lineChart text').length >= 5);
  var hit = document.querySelector('#lineChart rect[fill="transparent"]');
  hit.dispatchEvent(new MouseEvent('mouseenter', { bubbles: true }));
  t('line-tooltip', document.getElementById('lineTip').style.display === 'block' && document.getElementById('lineTip').textContent.length > 5);
  t('bar-chart-5-bars', document.querySelectorAll('#barChart rect').length === 5);

  // sorting (numeric, not string)
  var rows = function () { return Array.prototype.map.call(document.querySelectorAll('#tbody tr'), function (tr) { return tr.children[3].textContent; }).map(moneyNum); };
  document.querySelector('[data-sort="amount"]').click();
  var desc = rows();
  t('sort-amount-desc', desc.every(function (v, i) { return i === 0 || desc[i - 1] >= v; }), desc.slice(0, 4).join(','));
  document.querySelector('[data-sort="amount"]').click();
  var asc = rows();
  t('sort-amount-asc', asc.every(function (v, i) { return i === 0 || asc[i - 1] <= v; }), asc.slice(0, 4).join(','));

  // pagination
  var firstP1 = document.querySelector('#tbody tr').textContent;
  t('rows-per-page-10', document.querySelectorAll('#tbody tr').length === 10);
  document.getElementById('next').click();
  var firstP2 = document.querySelector('#tbody tr').textContent;
  t('pagination-next', firstP1 !== firstP2 && document.getElementById('pages').textContent.includes('Page 2'));
  document.getElementById('prev').click();
  t('pagination-prev', document.querySelector('#tbody tr').textContent === firstP1);
  t('prev-disabled-p1', document.getElementById('prev').disabled === true);

  // status filter
  var sel = document.getElementById('status');
  sel.value = 'paid';
  sel.dispatchEvent(new Event('change', { bubbles: true }));
  t('filter-paid', Array.prototype.every.call(document.querySelectorAll('#tbody .pill'), function (p) { return p.textContent === 'paid'; }));
  sel.value = 'refunded';
  sel.dispatchEvent(new Event('change', { bubbles: true }));
  t('filter-refunded', Array.prototype.every.call(document.querySelectorAll('#tbody .pill'), function (p) { return p.textContent === 'refunded'; }));
  sel.value = 'all';
  sel.dispatchEvent(new Event('change', { bubbles: true }));

  // search
  var s = document.getElementById('search');
  s.value = 'Mira';
  s.dispatchEvent(new Event('input', { bubbles: true }));
  t('search-mira', Array.prototype.every.call(document.querySelectorAll('#tbody tr'), function (tr) { return tr.textContent.includes('Mira'); }) && document.querySelectorAll('#tbody tr').length > 0);
  s.value = '';
  s.dispatchEvent(new Event('input', { bubbles: true }));

  // theme
  document.getElementById('theme-toggle').click();
  t('theme-toggle-persist', (function () { try { return localStorage.getItem('ff-theme') === document.documentElement.dataset.theme; } catch (e) { return false; } })());
  document.getElementById('theme-toggle').click();

  // responsive
  var asideW = document.querySelector('aside').getBoundingClientRect().width;
  if (window.innerWidth < 768) t('sidebar-collapsed', asideW <= 80, 'w=' + asideW);
  else t('sidebar-full', asideW > 150, 'w=' + asideW);
  t('table-scroll-container', getComputedStyle(document.querySelector('.table-scroll')).overflowX === 'auto');
  t('no-horizontal-overflow', document.documentElement.scrollWidth <= window.innerWidth + 1, 'scroll=' + document.documentElement.scrollWidth + ' vw=' + window.innerWidth);

  // keyboard accessibility: real buttons inside th
  t('sort-buttons-focusable', Array.prototype.every.call(document.querySelectorAll('th button'), function (b) { return b.tabIndex >= 0; }));
  t('no-js-errors', (window.__errs || []).length === 0, (window.__errs || []).join(';'));

  var pre = document.createElement('pre');
  pre.id = 'testresult';
  pre.textContent = 'vw=' + window.innerWidth + ' | ' + out.join(' | ');
  document.body.appendChild(pre);
})();
</script>
</body>"""

src = (BASE / "index.html").read_text(encoding="utf-8")
test = src.replace("<body>", "<body>\n" + ERR_COLLECTOR, 1).replace("</body>", TEST_SCRIPT)
(BASE / "test.html").write_text(test, encoding="utf-8")

for width in (375, 1440):
    proc = subprocess.run(
        [EDGE, "--headless=new", "--disable-gpu", "--dump-dom",
         f"--window-size={width},900", (BASE / "test.html").as_uri()],
        capture_output=True,
    )
    dom = proc.stdout.decode("utf-8", "replace")
    start = dom.find('id="testresult"')
    line = dom[start:].split(">", 1)[1].split("</pre>")[0] if start >= 0 else "(no testresult)"
    items = line.split(" | ")
    fails = [x for x in items if x.startswith("FAIL")]
    print(f"--- width {width}: {len([x for x in items if x.startswith('PASS')])} pass, {len(fails)} fail")
    for f in fails:
        print("   " + f)
