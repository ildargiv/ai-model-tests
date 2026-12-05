import pathlib
root = pathlib.Path(r"C:\Программы\ai-model-tests")
tr = root/"translations"
tr.mkdir(exist_ok=True)
repo = "https://github.com/ildargiv/ai-model-tests"

langs = [
 ("ru","Русский","README.ru.md"),
 ("zh-CN","简体中文","README.zh-CN.md"),
 ("es","Español","README.es.md"),
 ("pt-BR","Português (BR)","README.pt-BR.md"),
 ("de","Deutsch","README.de.md"),
 ("fr","Français","README.fr.md"),
 ("ja","日本語","README.ja.md"),
 ("ko","한국어","README.ko.md"),
]

# reuse same T dict logic manually minimal
data = {
"ru": {"lead":"Публичный набор воспроизводимых smoke-тестов для оценки возможностей LLM и агентных моделей. Это не бенчмарк скорости: репозиторий проверяет, что модель реально умеет делать.","how":"Как запускать","how_items":["Выберите тест по ID.","Зафиксируйте условия: модель, квант/размер, движок, температура, seed, дата, железо.","Дайте модели **только промпт из теста** (без подсказок, если тест не разрешает).","Сохраните сырой ответ и артефакт.","Оцените по чеклисту: `PASS` / `PARTIAL` / `FAIL` + короткая заметка."],"cats":"Категории","principles":"Принципы","principles_items":["Промпты публичные и стабильные.","Критерии проверяемы глазами/запуском, без скрытой магии.","Мелкие детали важны: они ловят «почти правильно».","Любой провал — полезный результат; записывайте как есть.","Качество отдельно от метрик скорости."],"report":"Как публиковать результаты","opt_a":"В этом репозитории (любая GPU / CPU / Mac)","opt_a_text":"Не у всех есть те же видеокарты. Можно публиковать сюда: PR с папкой прогона или Issue с run.md + артефактами.","opt_b":"В GPU flight-log журнале (если железо совпадает)","report_text":"Добавляйте блок в запись журнала (или отдельную запись `kind: quality` / `agentic-quality`), не смешивая с perf-якорем:","footer":"Канонический контент — английский. Переводы даны для удобства."},
"zh-CN": {"lead":"一套公开、可复现的 LLM/智能体能力冒烟测试。它不是性能基准，而是检查模型真正能做什么。","how":"如何运行","how_items":["按 ID 选择测试。","记录条件：模型、量化/大小、引擎/运行时、温度、seed、日期、硬件。","只向模型提供测试中的提示词（除非测试允许，否则不要提示）。","保存原始响应和产物。","按检查清单评分：`PASS` / `PARTIAL` / `FAIL` + 简短备注。"],"cats":"类别","principles":"原则","principles_items":["测试提示词公开且稳定。","标准可通过查看/运行验证，无隐藏魔法。","细节很重要：它们能抓住“差不多对”。","任何失败都是有用结果；如实记录。","质量测试与速度指标分开。"],"report":"如何发布结果","opt_a":"在本仓库（任何 GPU / CPU / Mac）","opt_a_text":"不是每个人都有相同 GPU。可以在这里发布：提交带运行文件夹的 PR，或带 run.md + 产物的 Issue。","opt_b":"在 GPU flight-log 日志中（硬件匹配时）","report_text":"将结果块添加到日志条目（或单独的 `kind: quality` / `agentic-quality` 条目），不要与性能锚点混合：","footer":"英文为主内容；翻译仅供方便。"},
"es": {"lead":"Un conjunto público de pruebas smoke reproducibles para evaluar capacidades de LLMs y agentes. No es un benchmark de rendimiento: comprueba lo que el modelo realmente sabe hacer.","how":"Cómo ejecutar","how_items":["Elige una prueba por ID.","Registra condiciones: modelo, cuantización/tamaño, motor/runtime, temperatura, seed, fecha, hardware.","Da al modelo **solo el prompt del test** (sin pistas salvo que el test lo permita).","Guarda la respuesta bruta y el artefacto.","Puntúa con checklist: `PASS` / `PARTIAL` / `FAIL` + nota corta."],"cats":"Categorías","principles":"Principios","principles_items":["Los prompts son públicos y estables.","Los criterios se pueden verificar a simple vista o ejecutando.","Los detalles importan: detectan el “casi correcto”.","Cualquier fallo es útil; regístralo tal cual.","Las pruebas de calidad se separan de las métricas de velocidad."],"report":"Cómo publicar resultados","opt_a":"En este repositorio (cualquier GPU / CPU / Mac)","opt_a_text":"No todos tienen la misma GPU. Puedes publicar aquí: PR con tu carpeta de ejecución o Issue con run.md + artefactos.","opt_b":"En un flight-log de GPU (si el hardware coincide)","report_text":"Añade un bloque a una entrada del journal (o una entrada separada `kind: quality` / `agentic-quality`), sin mezclar con anchors de rendimiento:","footer":"El contenido canónico está en inglés; las traducciones son de conveniencia."},
"pt-BR": {"lead":"Um conjunto público de smoke tests reproduzíveis para avaliar capacidades de LLMs e agentes. Não é benchmark de desempenho: verifica o que o modelo realmente consegue fazer.","how":"Como executar","how_items":["Escolha um teste por ID.","Registre condições: modelo, quantização/tamanho, engine/runtime, temperatura, seed, data, hardware.","Dê ao modelo **apenas o prompt do teste** (sem dicas, a menos que o teste permita).","Salve a resposta bruta e o artefato.","Avalie pelo checklist: `PASS` / `PARTIAL` / `FAIL` + nota curta."],"cats":"Categorias","principles":"Princípios","principles_items":["Prompts são públicos e estáveis.","Critérios são verificáveis por inspeção/execução.","Detalhes importam: pegam o “quase certo”.","Qualquer falha é útil; registre como aconteceu.","Testes de qualidade são separados de métricas de velocidade."],"report":"Como publicar resultados","opt_a":"Neste repositório (qualquer GPU / CPU / Mac)","opt_a_text":"Nem todo mundo tem a mesma GPU. Publique aqui: PR com sua pasta de execução ou Issue com run.md + artefatos.","opt_b":"Em um flight-log de GPU (se o hardware coincidir)","report_text":"Adicione um bloco em uma entrada do journal (ou uma entrada separada `kind: quality` / `agentic-quality`), sem misturar com anchors de desempenho:","footer":"O conteúdo canônico está em inglês; traduções são por conveniência."},
"de": {"lead":"Ein öffentlicher Satz reproduzierbarer Smoke-Tests zur Bewertung von LLM- und Agenten-Fähigkeiten. Kein Performance-Benchmark: Dieses Repo prüft, was ein Modell tatsächlich kann.","how":"Ausführen","how_items":["Test per ID auswählen.","Bedingungen notieren: Modell, Quant/Größe, Engine/Runtime, Temperatur, Seed, Datum, Hardware.","Dem Modell **nur den Prompt aus dem Test** geben (keine Hinweise, außer der Test erlaubt es).","Rohausgabe und Artefakt speichern.","Per Checkliste bewerten: `PASS` / `PARTIAL` / `FAIL` + kurze Notiz."],"cats":"Kategorien","principles":"Prinzipien","principles_items":["Prompts sind öffentlich und stabil.","Kriterien sind per Sicht/Run prüfbar.","Details zählen: sie erkennen “fast richtig”.","Jeder Fehler ist nützlich; wie gesehen dokumentieren.","Qualitätstests getrennt von Speed-Metriken."],"report":"Ergebnisse veröffentlichen","opt_a":"In diesem Repo (jede GPU / CPU / Mac)","opt_a_text":"Nicht jeder hat dieselbe GPU. Hier veröffentlichen: PR mit Run-Ordner oder Issue mit run.md + Artefakten.","opt_b":"In einem GPU-Flight-Log (wenn Hardware passt)","report_text":"Block in einen Journal-Eintrag einfügen (oder separater `kind: quality` / `agentic-quality` Eintrag), nicht mit Perf-Ankern mischen:","footer":"Kanonischer Inhalt ist Englisch; Übersetzungen dienen der Bequemlichkeit."},
"fr": {"lead":"Un ensemble public de smoke tests reproductibles pour évaluer les capacités des LLM et agents. Ce n'est pas un benchmark de performance : il vérifie ce qu'un modèle sait réellement faire.","how":"Comment exécuter","how_items":["Choisissez un test par ID.","Enregistrez les conditions : modèle, quant/taille, moteur/runtime, température, seed, date, matériel.","Donnez au modèle **uniquement le prompt du test** (sans indices sauf si le test l'autorise).","Sauvegardez la réponse brute et l'artefact.","Évaluez avec la checklist : `PASS` / `PARTIAL` / `FAIL` + note courte."],"cats":"Catégories","principles":"Principes","principles_items":["Prompts publics et stables.","Critères vérifiables à l'œil ou à l'exécution.","Les détails comptent : ils détectent le « presque bon ».","Tout échec est utile ; enregistrez-le tel quel.","Tests de qualité séparés des métriques de vitesse."],"report":"Publier les résultats","opt_a":"Dans ce dépôt (tout GPU / CPU / Mac)","opt_a_text":"Tout le monde n'a pas le même GPU. Publiez ici : PR avec votre dossier de run ou Issue avec run.md + artefacts.","opt_b":"Dans un flight-log GPU (si le matériel correspond)","report_text":"Ajoutez un bloc dans une entrée de journal (ou une entrée séparée `kind: quality` / `agentic-quality`), sans mélanger avec les anchors de perf :","footer":"Le contenu canonique est en anglais ; les traductions sont fournies pour plus de confort."},
"ja": {"lead":"LLM/エージェントの能力を評価するための、公開・再現可能なスモークテスト集です。性能ベンチマークではなく、モデルが実際に何をできるかを確認します。","how":"実行方法","how_items":["IDでテストを選ぶ。","条件を記録：モデル、量子化/サイズ、エンジン/ランタイム、温度、seed、日付、ハードウェア。","モデルには**テストのプロンプトだけ**を渡す（テストが許可しない限りヒントなし）。","生の応答と成果物を保存する。","チェックリストで採点：`PASS` / `PARTIAL` / `FAIL` + 短いメモ。"],"cats":"カテゴリ","principles":"原則","principles_items":["プロンプトは公開・安定。","基準は目視/実行で確認可能。","細部が重要：「ほぼ正しい」を見抜く。","失敗も有用な結果。そのまま記録する。","品質テストは速度指標と分離する。"],"report":"結果の公開","opt_a":"このリポジトリ（任意のGPU / CPU / Mac）","opt_a_text":"同じGPUを持つ人ばかりではありません。ここで公開できます：runフォルダのPR、またはrun.md+成果物のIssue。","opt_b":"GPU flight-log（ハードウェアが一致する場合）","report_text":"perf アンカーと混ぜず、ジャーナル項目（または別の `kind: quality` / `agentic-quality` 項目）にブロックを追加：","footer":"正本は英語。翻訳は便宜のため提供。"},
"ko": {"lead":"LLM 및 에이전트 모델 능력을 평가하기 위한 공개 재현 가능 스모크 테스트 모음입니다. 성능 벤치마크가 아니라 모델이 실제로 무엇을 할 수 있는지 확인합니다.","how":"실행 방법","how_items":["ID로 테스트를 선택합니다.","조건 기록: 모델, 양자화/크기, 엔진/런타임, temperature, seed, 날짜, 하드웨어.","모델에 **테스트 프롬프트만** 제공합니다(테스트가 허용하지 않으면 힌트 없음).","원본 응답과 산출물을 저장합니다.","체크리스트로 점수: `PASS` / `PARTIAL` / `FAIL` + 짧은 메모."],"cats":"카테고리","principles":"원칙","principles_items":["프롬프트는 공개되고 안정적입니다.","기준은 눈/실행으로 확인 가능합니다.","세부 사항이 중요합니다: \"거의 맞음\"을 잡아냅니다.","실패도 유용한 결과입니다; 있는 그대로 기록하세요.","품질 테스트는 속도 지표와 분리됩니다."],"report":"결과 게시","opt_a":"이 저장소(모든 GPU / CPU / Mac)","opt_a_text":"모두가 같은 GPU를 가진 것은 아닙니다. 여기에도 게시 가능: run 폴더 PR 또는 run.md + 산출물 Issue.","opt_b":"GPU flight-log(하드웨어가 일치할 때)","report_text":"성능 앵커와 섞지 말고 저널 항목(또는 별도 `kind: quality` / `agentic-quality` 항목)에 블록 추가:","footer":"정본은 영어이며 번역은 편의를 위해 제공됩니다."},
}

cat_table = """| Prefix | Category | What it checks |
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
| `AGENT-###` | Agentic tasks (tools/skills) | Doctrine following, planning, reproducibility, tool use |"""

index_block = """### SVG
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
- [SUPER-001](../tests/SUPER-001-results-showcase-site.md) — Results showcase site"""

for code, name, fname in langs:
    d = data[code]
    how = "\n".join([f"{i+1}. {x}" for i,x in enumerate(d["how_items"])])
    principles = "\n".join([f"- {x}" for x in d["principles_items"]])
    content = f"""# AI Model Tests

> {d['lead']}

🌐 **Site:** https://ildargiv.github.io/ai-model-tests/  
📄 **English (canonical):** [README.md](../README.md) · **Methodology:** [METHODOLOGY.md](../METHODOLOGY.md)

## {d['cats']}

{cat_table}

## Test index

{index_block}

## {d['how']}

{how}

## {d['report']}

### Option A — {d['opt_a']}
- {d['opt_a_text']}
- [results/](../results/) · [results/README.md](../results/README.md)

### Option B — {d['opt_b']}
- [ai-flight-log-v100](https://github.com/ildargiv/ai-flight-log-v100/tree/main/quality-tests) (Tesla V100 32 GB)
- [ai-flight-log-v100-16gb](https://github.com/ildargiv/ai-flight-log-v100-16gb/tree/main/quality-tests) (Tesla V100 16 GB)
- [rtx3060-strata-tuning](https://github.com/ildargiv/rtx3060-strata-tuning/tree/main/quality-tests) (RTX 3060 12 GB)
- [cmp90hx-strata-tuning](https://github.com/ildargiv/cmp90hx-strata-tuning/tree/main/quality-tests) (CMP 90HX 10 GB)

{d['report_text']}

```md
## Quality tests
| Test | Result | Score | Notes | Artifact |
|---|---|---:|---|---|
| SVG-001 | PASS | 8/8 | All objects present | results/.../svg-001.svg |
| GAME-001 | PARTIAL | 7/10 | No game-over screen | results/.../game-001.html |
| IF-001 | PASS | 8/8 | Valid JSON, no extra text | results/.../if-001.json |
```

## {d['principles']}

{principles}

---
{d['footer']}
"""
    (tr/fname).write_text(content, encoding='utf-8')
    print('wrote', fname)
