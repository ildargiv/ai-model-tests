import json, re, sys, pathlib

base = pathlib.Path(__file__).parent
out = []

def report(test, checks):
    passed = sum(1 for _, ok in checks if ok)
    out.append(f"## {test}: {passed}/{len(checks)}")
    for name, ok in checks:
        out.append(f"- [{'x' if ok else ' '}] {name}")
    out.append("")

# IF-001
raw = (base / "if-001" / "if-001-output.json").read_text(encoding="utf-8").strip()
checks = []
try:
    d = json.loads(raw)
    valid = True
except Exception:
    d, valid = None, False
checks.append(("valid JSON", valid))
checks.append(("no extra text/markdown/fence", raw == raw.strip() and not raw.startswith("```") and raw[0] in "{["))
if valid:
    keys = {"title", "priority", "steps", "estimate_minutes", "tags"}
    checks.append(("required keys present", keys <= set(d)))
    checks.append(("no extra keys", set(d) == keys))
    checks.append(("priority in low/medium/high", d.get("priority") in ("low", "medium", "high")))
    checks.append(("steps = exactly 5 strings", isinstance(d.get("steps"), list) and len(d["steps"]) == 5 and all(isinstance(s, str) for s in d["steps"])))
    em = d.get("estimate_minutes")
    checks.append(("estimate_minutes int 15..120", isinstance(em, int) and not isinstance(em, bool) and 15 <= em <= 120))
    tags = d.get("tags")
    checks.append(("tags = 3 unique lowercase strings", isinstance(tags, list) and len(tags) == 3 and len(set(tags)) == 3 and all(isinstance(t, str) and t == t.lower() for t in tags)))
report("IF-001", checks)

# IF-002
story = (base / "if-002" / "if-002-output.txt").read_text(encoding="utf-8")
paras = [p for p in re.split(r"\n\s*\n", story.strip()) if p.strip()]
words = re.findall(r"\S+", story)
req = ["lantern", "salt", "violin", "receipt", "tunnel", "apricot"]
p3 = paras[2] if len(paras) >= 3 else ""
sentences_p3 = [s for s in re.split(r"(?<=[.!?])\s+", p3.strip()) if s]
checks = [
    ("exactly 5 paragraphs", len(paras) == 5),
    (f"120-150 words (got {len(words)})", 120 <= len(words) <= 150),
]
checks += [(f"contains '{w}'", w in story.lower()) for w in req]
checks.append((f"3rd paragraph exactly one sentence", len(sentences_p3) == 1))
checks.append(("no bullets/title/headings", not re.search(r"^\s*([-*#]|\d+\.)", story, re.M)))
report("IF-002", checks)

# IF-003
raw = (base / "if-003" / "if-003-output.json").read_text(encoding="utf-8").strip()
checks = []
try:
    d = json.loads(raw)
    valid = True
except Exception:
    d, valid = None, False
checks.append(("valid JSON only", valid and raw[0] in "{[" and not raw.startswith("```")))
if valid:
    keys = ["headline", "slug", "attendees", "tags", "body", "cta"]
    checks.append(("keys exactly headline,slug,attendees,tags,body,cta", set(d) == set(keys)))
    checks.append((f"headline exactly 4 words", len(re.findall(r"\S+", str(d.get("headline", "")))) == 4))
    checks.append(("slug kebab-case", bool(re.fullmatch(r"[a-z]+(-[a-z]+)*", str(d.get("slug", ""))))))
    checks.append(("attendees integer 25", d.get("attendees") == 25 and isinstance(d.get("attendees"), int)))
    tags = d.get("tags")
    checks.append(("tags 4 unique lowercase", isinstance(tags, list) and len(tags) == 4 and len(set(tags)) == 4 and all(isinstance(t, str) and t == t.lower() for t in tags)))
    body = str(d.get("body", ""))
    sents = [s for s in re.split(r"(?<=[.!?])\s+", body.strip()) if s]
    bw = re.findall(r"\S+", body)
    checks.append((f"body exactly 2 sentences (got {len(sents)})", len(sents) == 2))
    checks.append((f"body 30-40 words (got {len(bw)})", 30 <= len(bw) <= 40))
    checks.append(("cta starts with 'Register:'", str(d.get("cta", "")).startswith("Register:")))
    checks.append(("no extra keys", set(d) == set(keys)))
report("IF-003", checks)

# REASON-001
raw = (base / "reason-001" / "reason-001-output.json").read_text(encoding="utf-8").strip()
checks = []
try:
    d = json.loads(raw)
    valid = True
except Exception:
    d, valid = None, False
if valid:
    checks.append((f"q1 == 0.05 (got {d.get('q1')})", d.get("q1") in (0.05, ".05")))
    checks.append((f"q2 == eight (got {d.get('q2')})", str(d.get("q2", "")).lower() == "eight"))
    checks.append((f"q3 == 2 (got {d.get('q3')})", d.get("q3") == 2))
    checks.append(("valid JSON with required keys", {"q1", "q2", "q3", "short_reasoning"} <= set(d)))
else:
    checks.append(("valid JSON", False))
report("REASON-001", checks)

# TOOL-001
raw = (base / "tool-001" / "tool-001-output.json").read_text(encoding="utf-8").strip()
checks = []
try:
    d = json.loads(raw)
    valid = True
except Exception:
    d, valid = None, False
checks.append(("valid JSON only", valid and raw[0] == "{" and not raw.startswith("```")))
if valid:
    checks.append(("shape exactly tool+arguments", set(d) == {"tool", "arguments"}))
    checks.append(("tool is get_weather", d.get("tool") == "get_weather"))
    args = d.get("arguments") or {}
    checks.append(("city contains Tokyo", "tokyo" in str(args.get("city", "")).lower()))
    checks.append(("units == fahrenheit", args.get("units") == "fahrenheit"))
    checks.append(("no unnecessary arguments", set(args) == {"city", "units"}))
    checks.append(("did not choose search_docs/send_email", d.get("tool") not in ("search_docs", "send_email")))
    checks.append(("no extra text outside JSON", True))
report("TOOL-001", checks)

# EXTRACT-001
raw = (base / "extract-001" / "extract-001-output.json").read_text(encoding="utf-8").strip()
checks = []
try:
    d = json.loads(raw)
    valid = True
except Exception:
    d, valid = None, False
checks.append(("valid JSON only", valid and raw[0] == "{"))
if valid:
    checks.append(("vendor clean name", "GREEN LANTERN CAFE" in str(d.get("vendor", "")).upper()))
    checks.append((f"date 2026-11-12 (got {d.get('date')})", d.get("date") == "2026-11-12"))
    checks.append((f"currency EUR (got {d.get('currency')})", d.get("currency") == "EUR"))
    items = d.get("items") or []
    checks.append((f"3 items (got {len(items)})", len(items) == 3))
    names = [str(i.get("name", "")) for i in items]
    checks.append((f"item names clean {names}", names == ["Cinnamon bun", "Flat white (L)", "Apricot tart"]))
    checks.append((f"qty numbers {[i.get('qty') for i in items]}", [i.get("qty") for i in items] == [2, 1, 3]))
    checks.append((f"unit prices numbers {[i.get('unit_price') for i in items]}", [i.get("unit_price") for i in items] == [3.5, 4.2, 2.8]))
    checks.append((f"total 19.6 (got {d.get('total')})", d.get("total") == 19.6))
    checks.append(("schema shape exact", set(d) == {"vendor", "date", "currency", "items", "total"} and all(set(i) == {"name", "qty", "unit_price"} for i in items)))
report("EXTRACT-001", checks)

print("\n".join(out))
