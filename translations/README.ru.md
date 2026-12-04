# AI Model Tests

> Публичный набор воспроизводимых smoke-тестов для оценки возможностей LLM и агентных моделей. Это не бенчмарк скорости: репозиторий проверяет, что модель реально умеет делать.

🌐 **Site:** https://ildargiv.github.io/ai-model-tests/  
📄 **English (canonical):** [README.md](../README.md) · **Methodology:** [METHODOLOGY.md](../METHODOLOGY.md)

## Категории

| Prefix | Category | What it checks |
|---|---|---|
| `SVG-###` | Visual generation (SVG) | Composition, instruction following, geometry, object counting |
| `GAME-###` | Mini games (single HTML file) | Coding ability, game logic, state, controls, completeness |
| `APP-###` | Mini apps (single HTML file) | Practical UI code, state, timers/storage/APIs, UX details |
| `IF-###` | Instruction following | Strict format/constraint compliance (JSON, counts, schema) |
| `EXTRACT-###` | Structured extraction | Parsing messy input into clean structured data |
| `CODE-###` | Code repair/debugging | Bug finding, minimal fixes, CLI/behavior correctness |
| `REASON-###` | Reasoning | Logic traps, simple math/wording robustness |
| `TOOL-###` | Tool-call discipline | Correct tool selection, arguments, JSON-only call format |
| `BLENDER-###` | Blender 3D (bpy script) | Complex 3D scene construction, materials, lights, animation, reproducibility |
| `AGENT-###` | Agentic tasks (tools/skills) | Doctrine following, planning, reproducibility, tool use |

## Test index

### SVG
- [SVG-001](../tests/SVG-001-lobster-conductor.md) — Lobster conductor at rehearsal
- [SVG-002](../tests/SVG-002-snail-house-cross-section.md) — Snail house cross-section
- [SVG-003](../tests/SVG-003-analog-clock.md) — Analog clock 10:10:30
- [SVG-004](../tests/SVG-004-burger-exploded-diagram.md) — Burger exploded diagram
- [SVG-005](../tests/SVG-005-two-panel-robot-comic.md) — Two-panel robot comic
- [SVG-006](../tests/SVG-006-treasure-map.md) — Treasure map
- [SVG-007](../tests/SVG-007-rube-goldberg-machine.md) — Rube Goldberg machine

### GAME
- [GAME-001](../tests/GAME-001-mario-mini-platformer.md) — Mini platformer in Mario style
- [GAME-002](../tests/GAME-002-dungeon-key-escape.md) — Dungeon: key and exit
- [GAME-003](../tests/GAME-003-arkanoid-neon.md) — Neon Arkanoid
- [GAME-004](../tests/GAME-004-astro-jumper.md) — Astro Jumper

### APP
- [APP-001](../tests/APP-001-pomodoro-timer.md) — Pomodoro timer
- [APP-002](../tests/APP-002-retro-desktop-os.md) — Retro desktop OS

### IF / EXTRACT / CODE / REASON / TOOL
- [IF-001](../tests/IF-001-strict-json-contract.md) — Strict JSON contract
- [IF-002](../tests/IF-002-constrained-micro-story.md) — Constrained micro-story
- [IF-003](../tests/IF-003-machine-checkable-instruction-set.md) — Machine-checkable instruction set
- [EXTRACT-001](../tests/EXTRACT-001-messy-receipt-to-json.md) — Messy receipt to JSON
- [CODE-001](../tests/CODE-001-fix-broken-python-script.md) — Fix broken Python script
- [CODE-002](../tests/CODE-002-implement-function-with-unit-tests.md) — Implement function with unit tests
- [REASON-001](../tests/REASON-001-logic-trap-set.md) — Logic trap set
- [TOOL-001](../tests/TOOL-001-simulated-tool-call-discipline.md) — Simulated tool-call discipline

### BLENDER
- [BLENDER-001](../tests/BLENDER-001-procedural-desk-scene.md) — Procedural desk still life
- [BLENDER-002](../tests/BLENDER-002-mechanical-wall-clock.md) — Mechanical wall clock

### AGENT
- [AGENT-001](../tests/AGENT-001-lightcraft-blue-hour-assignment.md) — LightCraft: Blue Hour Shop
- [AGENT-002](../tests/AGENT-002-lightcraft-hdr-assignment.md) — LightCraft: HDR River
- [AGENT-003](../tests/AGENT-003-lightcraft-pro-free.md) — LightCraft: "Edit like a pro photographer"
- [AGENT-004](../tests/AGENT-004-lightcraft-real-raw-batch.md) — LightCraft: Real RAW batch
- [AGENT-005](../tests/AGENT-005-city3d-real-district-super-test.md) — City3D: Real district super test

## Как запускать

1. Выберите тест по ID.
2. Зафиксируйте условия: модель, квант/размер, движок, температура, seed, дата, железо.
3. Дайте модели **только промпт из теста** (без подсказок, если тест не разрешает).
4. Сохраните сырой ответ и артефакт.
5. Оцените по чеклисту: `PASS` / `PARTIAL` / `FAIL` + короткая заметка.

## Как публиковать результаты

### Option A — В этом репозитории (любая GPU / CPU / Mac)
- Не у всех есть те же видеокарты. Можно публиковать сюда: PR с папкой прогона или Issue с run.md + артефактами.
- [results/](../results/) · [results/README.md](../results/README.md)

### Option B — В GPU flight-log журнале (если железо совпадает)
- [ai-flight-log-v100](https://github.com/ildargiv/ai-flight-log-v100/tree/main/quality-tests) (Tesla V100 32 GB)
- [ai-flight-log-v100-16gb](https://github.com/ildargiv/ai-flight-log-v100-16gb/tree/main/quality-tests) (Tesla V100 16 GB)
- [rtx3060-strata-tuning](https://github.com/ildargiv/rtx3060-strata-tuning/tree/main/quality-tests) (RTX 3060 12 GB)
- [cmp90hx-strata-tuning](https://github.com/ildargiv/cmp90hx-strata-tuning/tree/main/quality-tests) (CMP 90HX 10 GB)

Добавляйте блок в запись журнала (или отдельную запись `kind: quality` / `agentic-quality`), не смешивая с perf-якорем:

```md
## Quality tests
| Test | Result | Score | Notes | Artifact |
|---|---|---:|---|---|
| SVG-001 | PASS | 8/8 | All objects present | results/.../svg-001.svg |
| GAME-001 | PARTIAL | 7/10 | No game-over screen | results/.../game-001.html |
| IF-001 | PASS | 8/8 | Valid JSON, no extra text | results/.../if-001.json |
```

## Принципы

- Промпты публичные и стабильные.
- Критерии проверяемы глазами/запуском, без скрытой магии.
- Мелкие детали важны: они ловят «почти правильно».
- Любой провал — полезный результат; записывайте как есть.
- Качество отдельно от метрик скорости.

---
Канонический контент — английский. Переводы даны для удобства.
