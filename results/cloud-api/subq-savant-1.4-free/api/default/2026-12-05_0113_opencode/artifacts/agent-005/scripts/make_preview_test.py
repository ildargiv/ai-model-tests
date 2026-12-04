import os
import re
import shutil

base = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(base, "city")
dst = os.path.join(base, "_preview_test")
os.makedirs(dst, exist_ok=True)
for name in ("city.js", "folders.js", "coverage.js", "index.html"):
    shutil.copy2(os.path.join(src, name), os.path.join(dst, name))
if os.path.isdir(os.path.join(dst, "vendor")):
    shutil.rmtree(os.path.join(dst, "vendor"))
shutil.copytree(os.path.join(src, "vendor"), os.path.join(dst, "vendor"))

p = os.path.join(dst, "index.html")
t = open(p, encoding="utf-8").read()
t = re.sub(r'<link rel="preconnect"[^>]*>', "", t)
t = re.sub(r'<link rel="stylesheet" href="https://fonts[^>]*>', "", t)
open(p, "w", encoding="utf-8").write(t)
print("webfont links removed:", "fonts.googleapis" not in t)
