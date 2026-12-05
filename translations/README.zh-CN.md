# AI Model Tests

> 一套公开、可复现的 LLM/智能体能力冒烟测试。它不是性能基准，而是检查模型真正能做什么。

🌐 **Site:** https://ildargiv.github.io/ai-model-tests/  
📄 **English (canonical):** [README.md](../README.md) · **Methodology:** [METHODOLOGY.md](../METHODOLOGY.md)

## 类别

| Prefix | Category | What it checks |
|---|---|---|
| `SVG-###` | Visual generation (SVG) | Composition, instruction following, geometry, object counting |
| `GAME-###` | Mini games (single HTML file) | Coding ability, game logic, state, controls, completeness |
| `WEB-###` | Web pages (single HTML file) | Layout, responsive design, accessibility, real content, UX |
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
- [SVG-008](../tests/SVG-008-seamless-wallpaper-tile.md) — Seamless wallpaper tile
- [SVG-009](../tests/SVG-009-animated-bouncing-ball.md) — Animated bouncing ball
- [SVG-010](../tests/SVG-010-isometric-room.md) — Isometric room
- [SVG-011](../tests/SVG-011-optical-illusions.md) — Optical illusions

### GAME
- [GAME-001](../tests/GAME-001-mario-mini-platformer.md) — Mini platformer in Mario style
- [GAME-002](../tests/GAME-002-dungeon-key-escape.md) — Dungeon: key and exit
- [GAME-003](../tests/GAME-003-arkanoid-neon.md) — Neon Arkanoid
- [GAME-004](../tests/GAME-004-astro-jumper.md) — Astro Jumper
- [GAME-005](../tests/GAME-005-sokoban-three-levels.md) — Sokoban: 3 levels

### APP
- [APP-001](../tests/APP-001-pomodoro-timer.md) — Pomodoro timer
- [APP-002](../tests/APP-002-retro-desktop-os.md) — Retro desktop OS
- [APP-003](../tests/APP-003-mini-paint-app.md) — Mini paint app

### WEB
- [WEB-001](../tests/WEB-001-product-landing-page.md) — Product landing page
- [WEB-002](../tests/WEB-002-analytics-dashboard.md) — Analytics dashboard
- [WEB-003](../tests/WEB-003-futuristic-tech-showcase.md) — Futuristic tech showcase

### IF / EXTRACT / CODE / REASON / TOOL
- [IF-001](../tests/IF-001-strict-json-contract.md) — Strict JSON contract
- [IF-002](../tests/IF-002-constrained-micro-story.md) — Constrained micro-story
- [IF-003](../tests/IF-003-machine-checkable-instruction-set.md) — Machine-checkable instruction set
- [EXTRACT-001](../tests/EXTRACT-001-messy-receipt-to-json.md) — Messy receipt to JSON
- [CODE-001](../tests/CODE-001-fix-broken-python-script.md) — Fix broken Python script
- [CODE-002](../tests/CODE-002-implement-function-with-unit-tests.md) — Implement function with unit tests
- [CODE-003](../tests/CODE-003-fen-ascii-chess-board.md) — ASCII chess board from FEN
- [REASON-001](../tests/REASON-001-logic-trap-set.md) — Logic trap set
- [TOOL-001](../tests/TOOL-001-simulated-tool-call-discipline.md) — Simulated tool-call discipline

### BLENDER
- [BLENDER-001](../tests/BLENDER-001-procedural-desk-scene.md) — Procedural desk still life
- [BLENDER-002](../tests/BLENDER-002-mechanical-wall-clock.md) — Mechanical wall clock
- [BLENDER-003](../tests/BLENDER-003-bowl-rigid-body-physics.md) — Bowl rigid-body physics

### AGENT
- [AGENT-001](../tests/AGENT-001-lightcraft-blue-hour-assignment.md) — LightCraft: Blue Hour Shop
- [AGENT-002](../tests/AGENT-002-lightcraft-hdr-assignment.md) — LightCraft: HDR River
- [AGENT-003](../tests/AGENT-003-lightcraft-pro-free.md) — LightCraft: "Edit like a pro photographer"
- [AGENT-004](../tests/AGENT-004-lightcraft-real-raw-batch.md) — LightCraft: Real RAW batch
- [AGENT-005](../tests/AGENT-005-city3d-real-district-super-test.md) — City3D: Real district super test
- [AGENT-006](../tests/AGENT-006-kopitehnik-print-desk-super-test.md) — KopiTehnik Print: home/office print desk
- [AGENT-007](../tests/AGENT-007-kopitehnik-colour-managed-print.md) — KopiTehnik Print: colour-managed printing
- [AGENT-008](../tests/AGENT-008-kopitehnik-document-desk.md) — KopiTehnik Print: document desk
- [AGENT-009](../tests/AGENT-009-kopitehnik-multi-photo-sheet.md) — KopiTehnik Print: multi-photo sheet layout
- [AGENT-010](../tests/AGENT-010-kopitehnik-export-pipeline.md) — KopiTehnik Print: export pipeline
- [AGENT-011](../tests/AGENT-011-kopitehnik-counter-journal-audit.md) — KopiTehnik Print: counter and journal audit
- [AGENT-012](../tests/AGENT-012-kopitehnik-agent-safety.md) — KopiTehnik Print: agent safety

### SUPER
- [SUPER-001](../tests/SUPER-001-results-showcase-site.md) — Results showcase site

## 如何运行

1. 按 ID 选择测试。
2. 记录条件：模型、量化/大小、引擎/运行时、温度、seed、日期、硬件。
3. 只向模型提供测试中的提示词（除非测试允许，否则不要提示）。
4. 保存原始响应和产物。
5. 按检查清单评分：`PASS` / `PARTIAL` / `FAIL` + 简短备注。

## 如何发布结果

### Option A — 在本仓库（任何 GPU / CPU / Mac）
- 不是每个人都有相同 GPU。可以在这里发布：提交带运行文件夹的 PR，或带 run.md + 产物的 Issue。
- [results/](../results/) · [results/README.md](../results/README.md)

### Option B — 在 GPU flight-log 日志中（硬件匹配时）
- [ai-flight-log-v100](https://github.com/ildargiv/ai-flight-log-v100/tree/main/quality-tests) (Tesla V100 32 GB)
- [ai-flight-log-v100-16gb](https://github.com/ildargiv/ai-flight-log-v100-16gb/tree/main/quality-tests) (Tesla V100 16 GB)
- [rtx3060-strata-tuning](https://github.com/ildargiv/rtx3060-strata-tuning/tree/main/quality-tests) (RTX 3060 12 GB)
- [cmp90hx-strata-tuning](https://github.com/ildargiv/cmp90hx-strata-tuning/tree/main/quality-tests) (CMP 90HX 10 GB)

将结果块添加到日志条目（或单独的 `kind: quality` / `agentic-quality` 条目），不要与性能锚点混合：

```md
## Quality tests
| Test | Result | Score | Notes | Artifact |
|---|---|---:|---|---|
| SVG-001 | PASS | 8/8 | All objects present | results/.../svg-001.svg |
| GAME-001 | PARTIAL | 7/10 | No game-over screen | results/.../game-001.html |
| IF-001 | PASS | 8/8 | Valid JSON, no extra text | results/.../if-001.json |
```

## 原则

- 测试提示词公开且稳定。
- 标准可通过查看/运行验证，无隐藏魔法。
- 细节很重要：它们能抓住“差不多对”。
- 任何失败都是有用结果；如实记录。
- 质量测试与速度指标分开。

---
英文为主内容；翻译仅供方便。
