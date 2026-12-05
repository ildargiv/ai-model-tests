"""Build web-001/test.html with an injected automated test, run headless Edge at 375/768/1440 widths."""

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
  function t(name, cond) { out.push((cond ? 'PASS ' : 'FAIL ') + name); }
  var header = document.querySelector('header.site');
  t('sticky-header', header && getComputedStyle(header).position === 'sticky');
  t('nav-3-links', document.querySelectorAll('nav.links a').length === 3);
  t('buy-button', !!document.querySelector('header .btn'));
  var hero = document.querySelector('.hero');
  t('hero-h1', !!hero.querySelector('h1'));
  t('hero-cta', !!hero.querySelector('.hero-cta .btn'));
  t('hero-inline-svg', !!hero.querySelector('svg'));
  t('proof-rating', document.body.textContent.includes('4.8/5 from 2,300+ homes'));
  t('proof-3-reviews', document.querySelectorAll('.proof .review').length === 3);
  var cards = document.querySelectorAll('#features .card');
  t('feature-cards-3', cards.length === 3);
  t('feature-each-icon-title-2sent', Array.prototype.every.call(cards, function (c) {
    var p = c.querySelector('p');
    return c.querySelector('svg') && c.querySelector('h3') && p && (p.textContent.match(/\./g) || []).length >= 2;
  }));
  var tiers = document.querySelectorAll('#pricing .tier');
  t('pricing-3-tiers', tiers.length === 3);
  t('pricing-middle-popular', tiers[1] && tiers[1].classList.contains('popular') && tiers[1].textContent.includes('Most popular'));
  t('tier-4-bullets', Array.prototype.every.call(tiers, function (x) { return x.querySelectorAll('li').length === 4; }));
  t('testimonials-3', document.querySelectorAll('#testimonials blockquote').length === 3);
  var qs = Array.prototype.slice.call(document.querySelectorAll('#faq-list .qa'));
  t('faq-5', qs.length === 5);
  var open0 = qs.filter(function (q) { return q.classList.contains('open'); }).length;
  qs[2].querySelector('button').click();
  var open1 = qs.filter(function (q) { return q.classList.contains('open'); }).length;
  var thirdOpen = qs[2].classList.contains('open');
  qs[4].querySelector('button').click();
  var onlyFifth = qs.filter(function (q) { return q.classList.contains('open'); }).map(function (q) { return q.querySelector('button').id; }).join(',');
  t('faq-one-open', open0 === 1 && open1 === 1 && thirdOpen && onlyFifth === 'q5');
  var email = document.getElementById('email');
  var form = document.getElementById('news-form');
  email.value = 'not-an-email';
  form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }));
  t('newsletter-invalid', email.getAttribute('aria-invalid') === 'true' && document.getElementById('news-msg').className.includes('err'));
  email.value = 'a@b.co';
  form.dispatchEvent(new Event('submit', { bubbles: true, cancelable: true }));
  t('newsletter-valid', document.getElementById('news-msg').className.includes('ok'));
  document.getElementById('theme-toggle').click();
  var theme = document.documentElement.dataset.theme;
  t('dark-toggle', theme === 'dark');
  t('dark-persist', (function () { try { return localStorage.getItem('kc-theme') === 'dark'; } catch (e) { return false; } })());
  document.getElementById('theme-toggle').click();
  t('theme-back', document.documentElement.dataset.theme === 'light');
  t('landmarks', !!document.querySelector('header') && !!document.querySelector('nav') && !!document.querySelector('main') && !!document.querySelector('footer'));
  t('buttons-labelled', Array.prototype.every.call(document.querySelectorAll('button'), function (b) {
    return (b.textContent.trim() || b.getAttribute('aria-label') || '').length > 0;
  }));
  t('input-labelled', !!document.querySelector('label[for="email"]'));
  t('no-horizontal-overflow', document.documentElement.scrollWidth <= window.innerWidth + 1);
  t('no-js-errors', (window.__errs || []).length === 0);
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

for width in (375, 768, 1440):
    proc = subprocess.run(
        [EDGE, "--headless=new", "--disable-gpu", "--dump-dom",
         f"--window-size={width},900", (BASE / "test.html").as_uri()],
        capture_output=True,
    )
    dom = proc.stdout.decode("utf-8", "replace")
    start = dom.find('id="testresult"')
    line = dom[start:].split(">", 1)[1].split("</pre>")[0] if start >= 0 else "(no testresult)"
    fails = [x for x in line.split(" | ") if x.startswith("FAIL")]
    print(f"--- width {width}: {len([x for x in line.split(' | ') if x.startswith('PASS')])} pass, {len(fails)} fail")
    if fails:
        print("   " + " | ".join(fails))
