import datetime
import json
import pathlib

root = pathlib.Path(r"C:\Программы\ai-model-tests")
docs = root / "docs"
SITE = "https://ildargiv.github.io/ai-model-tests/"

tests = [
    ("SVG-001","SVG","Lobster conductor at rehearsal","Dense scene, object counting"),
    ("SVG-002","SVG","Snail house cross-section","Nested geometry, spatial logic"),
    ("SVG-003","SVG","Analog clock 10:10:30","Geometric accuracy"),
    ("SVG-004","SVG","Burger exploded diagram","Technical diagram, ordering"),
    ("SVG-005","SVG","Two-panel robot comic","Narrative consistency"),
    ("SVG-006","SVG","Treasure map","Many objects, composition"),
    ("SVG-007","SVG","Rube Goldberg machine","Causal chain, unusual"),
    ("SVG-008","SVG","Seamless wallpaper tile","Tiling, symmetry"),
    ("SVG-009","SVG","Animated bouncing ball","SMIL/CSS, squash and stretch"),
    ("SVG-010","SVG","Isometric room","True projection, depth order"),
    ("SVG-011","SVG","Optical illusions","Perception, honest drawing"),
    ("GAME-001","GAME","Mini platformer in Mario style","Physics, camera, state"),
    ("GAME-002","GAME","Dungeon: key and exit","Top-down maze, logic"),
    ("GAME-003","GAME","Neon Arkanoid","Brick types, game loop"),
    ("GAME-004","GAME","Astro Jumper","Procedural generation, vertical scroll"),
    ("GAME-005","GAME","Sokoban: 3 levels","Push logic, level design"),
    ("APP-001","APP","Pomodoro timer","Timer state, WebAudio, UX"),
    ("APP-002","APP","Retro desktop OS","Draggable windows, mini apps"),
    ("APP-003","APP","Mini paint app","Canvas tools, undo/redo, PNG I/O"),
    ("WEB-001","WEB","Product landing page","Marketing page, responsive, a11y"),
    ("WEB-002","WEB","Analytics dashboard","Charts, table, filters, theme"),
    ("WEB-003","WEB","Futuristic tech showcase","Creative UI, canvas, command palette"),
    ("IF-001","IF","Strict JSON contract","Schema/format compliance"),
    ("IF-002","IF","Constrained micro-story","Exact structure/word constraints"),
    ("IF-003","IF","Machine-checkable instruction set","IFEval-style verifiable constraints"),
    ("EXTRACT-001","EXTRACT","Messy receipt to JSON","Extraction + normalization"),
    ("CODE-001","CODE","Fix broken Python script","Debugging, minimal repair"),
    ("CODE-002","CODE","Implement function with unit tests","Spec + passing tests"),
    ("CODE-003","CODE","ASCII chess board from FEN","Parsing, exact output"),
    ("REASON-001","REASON","Logic trap set","Common traps, strict JSON"),
    ("TOOL-001","TOOL","Simulated tool-call discipline","Tool selection, args, JSON-only"),
    ("BLENDER-001","BLENDER","Procedural desk still life","Complex bpy scene, materials, render"),
    ("BLENDER-002","BLENDER","Mechanical wall clock","Gears, materials, animation"),
    ("BLENDER-003","BLENDER","Bowl rigid-body physics","100 spheres, baked sim, render"),
    ("AGENT-001","AGENT","LightCraft: Blue Hour Shop","Strict manual photo-edit assignment"),
    ("AGENT-002","AGENT","LightCraft: HDR River","Manual HDR assignment"),
    ("AGENT-003","AGENT","LightCraft: Edit like a pro photographer","Free theme + justification"),
    ("AGENT-004","AGENT","LightCraft: Real RAW batch","Batch consistency, real DNG set"),
    ("AGENT-005","AGENT","City3D: Real district super test","OSM -> 3D city, Blender export"),
    ("AGENT-006","AGENT","KopiTehnik Print: print desk","Home/office print order (super test)"),
    ("AGENT-007","AGENT","KopiTehnik Print: colour-managed print","ICC, driver colour, test sheet"),
    ("AGENT-008","AGENT","KopiTehnik Print: document desk","PDF/Office printing, page ranges"),
    ("AGENT-009","AGENT","KopiTehnik Print: multi-photo sheet","9-up layout, bleed, orientations"),
    ("AGENT-010","AGENT","KopiTehnik Print: export pipeline","JPEG/TIFF/PNG/PDF, output folders"),
    ("AGENT-011","AGENT","KopiTehnik Print: counter audit","Print counter, journal, CSV"),
    ("AGENT-012","AGENT","KopiTehnik Print: agent safety","Dry-run, roots, max_sheets"),
    ("SUPER-001","SUPER","Results showcase site","Run folder -> results site (gallery, playable)"),
]

langs = [
    ("en","English","index.html"),
    ("ru","Русский","ru.html"),
    ("zh-CN","简体中文","zh-cn.html"),
    ("es","Español","es.html"),
    ("pt-BR","Português (BR)","pt-br.html"),
    ("de","Deutsch","de.html"),
    ("fr","Français","fr.html"),
    ("ja","日本語","ja.html"),
    ("ko","한국어","ko.html"),
]

LANG_TAG = {"en": "en", "ru": "ru", "zh-CN": "zh-CN", "es": "es", "pt-BR": "pt-BR",
            "de": "de", "fr": "fr", "ja": "ja", "ko": "ko"}
OG_LOCALE = {"en": "en_US", "ru": "ru_RU", "zh-CN": "zh_CN", "es": "es_ES", "pt-BR": "pt_BR",
             "de": "de_DE", "fr": "fr_FR", "ja": "ja_JP", "ko": "ko_KR"}

T = {
"en": {"title":"AI Model Tests — qualitative smoke tests for LLMs","h1":"AI Model Tests","lead":"A public set of reproducible smoke tests for evaluating LLM and agentic model capabilities. Not a performance benchmark: this repo checks what a model can actually do.","about_h":"What this is","about_p":"47 numbered tests across SVG, mini-games, apps, instruction following, extraction, coding, reasoning, tool-calling, Blender scripting, and agentic photo editing. Each test has a fixed prompt, a checklist, a pass threshold, and common failure modes.","how_h":"How to use","how_1":"Pick a test by ID and send the prompt exactly as written.","how_2":"Record model/runtime/settings/hardware.","how_3":"Save the raw output and artifact (SVG/HTML/JSON/py/blend/log).","how_4":"Score by checklist: PASS / PARTIAL / FAIL.","cats_h":"Categories","cats":[("SVG","Visual composition, geometry, object counting"),("GAME/APP","Single-file browser games and utilities"),("IF/EXTRACT","Strict formats and structured extraction"),("CODE/REASON","Debugging, implementation, logic traps"),("TOOL/AGENT","Tool-call discipline and real skill workflows"),("BLENDER","Complex 3D scenes via bpy scripts")],"table_h":"Test index","th":["ID","Category","Test","What it checks"],"principles_h":"Principles","principles":["Fixed, public prompts.","Objective checklists first.","Small details matter.","Failures are useful results.","Quality tests are separate from speed metrics."],"links_h":"Links","links_p":"Repository, methodology, and test files:","footer":"Made for practical local-model evaluation. Canonical content is English; translations are provided for convenience."},
"ru": {"title":"AI Model Tests — качественные smoke-тесты для LLM","h1":"AI Model Tests","lead":"Публичный набор воспроизводимых smoke-тестов для оценки возможностей LLM и агентных моделей. Это не бенчмарк скорости: репозиторий проверяет, что модель реально умеет делать.","about_h":"Что это","about_p":"47 пронумерованных тестов: SVG, мини-игры, приложения, следование инструкциям, извлечение данных, код, рассуждения, вызов инструментов, Blender-скрипты и агентная обработка фото. У каждого теста фиксированный промпт, чеклист, порог PASS и типовые ошибки.","how_h":"Как использовать","how_1":"Выберите тест по ID и отправьте промпт точно как в файле.","how_2":"Зафиксируйте модель/рантайм/настройки/железо.","how_3":"Сохраните сырой ответ и артефакт (SVG/HTML/JSON/py/blend/log).","how_4":"Оцените по чеклисту: PASS / PARTIAL / FAIL.","cats_h":"Категории","cats":[("SVG","Композиция, геометрия, счёт объектов"),("GAME/APP","Однофайловые браузерные игры и утилиты"),("IF/EXTRACT","Строгие форматы и извлечение структуры"),("CODE/REASON","Отладка, реализация, логические ловушки"),("TOOL/AGENT","Дисциплина tool-call и реальные skill-сценарии"),("BLENDER","Сложные 3D-сцены через bpy-скрипты")],"table_h":"Список тестов","th":["ID","Категория","Тест","Что проверяет"],"principles_h":"Принципы","principles":["Фиксированные публичные промпты.","Сначала объективный чеклист.","Мелкие детали важны.","Провал — тоже полезный результат.","Качество отдельно от метрик скорости."],"links_h":"Ссылки","links_p":"Репозиторий, методика и файлы тестов:","footer":"Сделано для практической оценки локальных моделей. Канонический контент — на английском; переводы даны для удобства."},
"zh-CN": {"title":"AI Model Tests — LLM 定性冒烟测试","h1":"AI Model Tests","lead":"一套公开、可复现的 LLM/智能体能力冒烟测试。它不是性能基准，而是检查模型真正能做什么。","about_h":"这是什么","about_p":"包含 47 个编号测试，覆盖 SVG、小游戏、应用、指令遵循、信息抽取、代码、推理、工具调用、Blender 脚本和智能体照片编辑。每个测试都有固定提示词、检查清单、通过阈值和常见失败模式。","how_h":"如何使用","how_1":"按 ID 选择测试，并原样发送提示词。","how_2":"记录模型/运行时/参数/硬件。","how_3":"保存原始输出和产物（SVG/HTML/JSON/py/blend/log）。","how_4":"按检查清单评分：PASS / PARTIAL / FAIL。","cats_h":"类别","cats":[("SVG","构图、几何、对象计数"),("GAME/APP","单文件浏览器游戏与工具"),("IF/EXTRACT","严格格式与结构化抽取"),("CODE/REASON","调试、实现、逻辑陷阱"),("TOOL/AGENT","工具调用纪律与真实技能流程"),("BLENDER","通过 bpy 脚本构建复杂 3D 场景")],"table_h":"测试索引","th":["ID","类别","测试","检查内容"],"principles_h":"原则","principles":["固定、公开的提示词。","优先使用客观检查清单。","细节很重要。","失败也是有用结果。","质量测试与速度指标分开。"],"links_h":"链接","links_p":"仓库、方法论与测试文件：","footer":"面向本地模型的实用评估。英文为主内容；翻译仅供方便。"},
"es": {"title":"AI Model Tests — pruebas smoke cualitativas para LLMs","h1":"AI Model Tests","lead":"Un conjunto público de pruebas smoke reproducibles para evaluar capacidades de LLMs y agentes. No es un benchmark de rendimiento: comprueba lo que el modelo realmente sabe hacer.","about_h":"Qué es","about_p":"47 pruebas numeradas en SVG, minijuegos, apps, seguimiento de instrucciones, extracción, código, razonamiento, llamadas a herramientas, scripts de Blender y edición fotográfica agéntica. Cada prueba tiene prompt fijo, checklist, umbral de aprobación y fallos comunes.","how_h":"Cómo usar","how_1":"Elige una prueba por ID y envía el prompt exactamente como está.","how_2":"Registra modelo/runtime/ajustes/hardware.","how_3":"Guarda la salida bruta y el artefacto (SVG/HTML/JSON/py/blend/log).","how_4":"Puntúa con la checklist: PASS / PARTIAL / FAIL.","cats_h":"Categorías","cats":[("SVG","Composición, geometría, conteo de objetos"),("GAME/APP","Juegos y utilidades en un solo HTML"),("IF/EXTRACT","Formatos estrictos y extracción estructurada"),("CODE/REASON","Depuración, implementación, trampas lógicas"),("TOOL/AGENT","Disciplina de tool-calls y flujos reales con skills"),("BLENDER","Escenas 3D complejas con scripts bpy")],"table_h":"Índice de pruebas","th":["ID","Categoría","Prueba","Qué comprueba"],"principles_h":"Principios","principles":["Prompts fijos y públicos.","Primero checklists objetivas.","Los detalles importan.","Los fallos también son útiles.","La calidad se separa de la velocidad."],"links_h":"Enlaces","links_p":"Repositorio, metodología y archivos de pruebas:","footer":"Hecho para evaluación práctica de modelos locales. El contenido canónico está en inglés; las traducciones son de conveniencia."},
"pt-BR": {"title":"AI Model Tests — smoke tests qualitativos para LLMs","h1":"AI Model Tests","lead":"Um conjunto público de smoke tests reproduzíveis para avaliar capacidades de LLMs e agentes. Não é benchmark de desempenho: verifica o que o modelo realmente consegue fazer.","about_h":"O que é","about_p":"47 testes numerados cobrindo SVG, minijogos, apps, seguimento de instruções, extração, código, raciocínio, chamadas de ferramentas, scripts Blender e edição fotográfica agêntica. Cada teste tem prompt fixo, checklist, limite de aprovação e falhas comuns.","how_h":"Como usar","how_1":"Escolha um teste por ID e envie o prompt exatamente como está.","how_2":"Registre modelo/runtime/configurações/hardware.","how_3":"Salve a saída bruta e o artefato (SVG/HTML/JSON/py/blend/log).","how_4":"Avalie pelo checklist: PASS / PARTIAL / FAIL.","cats_h":"Categorias","cats":[("SVG","Composição, geometria, contagem de objetos"),("GAME/APP","Jogos e utilitários em um único HTML"),("IF/EXTRACT","Formatos rígidos e extração estruturada"),("CODE/REASON","Depuração, implementação, pegadinhas lógicas"),("TOOL/AGENT","Disciplina de tool-calls e fluxos reais com skills"),("BLENDER","Cenas 3D complexas via scripts bpy")],"table_h":"Índice de testes","th":["ID","Categoria","Teste","O que verifica"],"principles_h":"Princípios","principles":["Prompts fixos e públicos.","Checklists objetivos primeiro.","Detalhes importam.","Falhas também são úteis.","Qualidade é separada de métricas de velocidade."],"links_h":"Links","links_p":"Repositório, metodologia e arquivos de teste:","footer":"Feito para avaliação prática de modelos locais. O conteúdo canônico está em inglês; traduções são por conveniência."},
"de": {"title":"AI Model Tests — qualitative Smoke-Tests für LLMs","h1":"AI Model Tests","lead":"Ein öffentlicher Satz reproduzierbarer Smoke-Tests zur Bewertung von LLM- und Agenten-Fähigkeiten. Kein Performance-Benchmark: Dieses Repo prüft, was ein Modell tatsächlich kann.","about_h":"Was das ist","about_p":"47 nummerierte Tests für SVG, Minispiele, Apps, Instruction Following, Extraktion, Code, Reasoning, Tool-Aufrufe, Blender-Skripte und agentische Fotobearbeitung. Jeder Test hat einen festen Prompt, eine Checkliste, eine Bestehensschwelle und typische Fehler.","how_h":"So wird es genutzt","how_1":"Test per ID wählen und den Prompt exakt senden.","how_2":"Modell/Runtime/Einstellungen/Hardware notieren.","how_3":"Rohantwort und Artefakt speichern (SVG/HTML/JSON/py/blend/log).","how_4":"Nach Checkliste bewerten: PASS / PARTIAL / FAIL.","cats_h":"Kategorien","cats":[("SVG","Komposition, Geometrie, Objektzählung"),("GAME/APP","Browser-Spiele und Utilities in einer HTML-Datei"),("IF/EXTRACT","Strikte Formate und strukturierte Extraktion"),("CODE/REASON","Debugging, Implementierung, Logik-Fallen"),("TOOL/AGENT","Tool-Call-Disziplin und reale Skill-Workflows"),("BLENDER","Komplexe 3D-Szenen per bpy-Skript")],"table_h":"Testindex","th":["ID","Kategorie","Test","Was geprüft wird"],"principles_h":"Prinzipien","principles":["Feste, öffentliche Prompts.","Zuerst objektive Checklisten.","Details zählen.","Fehler sind nützliche Ergebnisse.","Qualität getrennt von Speed-Metriken."],"links_h":"Links","links_p":"Repository, Methodik und Testdateien:","footer":"Für praktische Bewertung lokaler Modelle. Kanonischer Inhalt ist Englisch; Übersetzungen dienen der Bequemlichkeit."},
"fr": {"title":"AI Model Tests — smoke tests qualitatifs pour LLM","h1":"AI Model Tests","lead":"Un ensemble public de smoke tests reproductibles pour évaluer les capacités des LLM et agents. Ce n'est pas un benchmark de performance : il vérifie ce qu'un modèle sait réellement faire.","about_h":"De quoi il s'agit","about_p":"47 tests numérotés couvrant SVG, mini-jeux, apps, suivi d'instructions, extraction, code, raisonnement, appels d'outils, scripts Blender et retouche photo agentique. Chaque test a un prompt fixe, une checklist, un seuil de réussite et des échecs typiques.","how_h":"Comment utiliser","how_1":"Choisissez un test par ID et envoyez le prompt tel quel.","how_2":"Notez modèle/runtime/paramètres/matériel.","how_3":"Sauvegardez la sortie brute et l'artefact (SVG/HTML/JSON/py/blend/log).","how_4":"Évaluez avec la checklist : PASS / PARTIAL / FAIL.","cats_h":"Catégories","cats":[("SVG","Composition, géométrie, comptage d'objets"),("GAME/APP","Jeux et utilitaires dans un seul fichier HTML"),("IF/EXTRACT","Formats stricts et extraction structurée"),("CODE/REASON","Débogage, implémentation, pièges logiques"),("TOOL/AGENT","Discipline des tool-calls et workflows réels"),("BLENDER","Scènes 3D complexes via scripts bpy")],"table_h":"Index des tests","th":["ID","Catégorie","Test","Ce qui est vérifié"],"principles_h":"Principes","principles":["Prompts fixes et publics.","Checklists objectives d'abord.","Les détails comptent.","Les échecs sont utiles.","Qualité séparée des métriques de vitesse."],"links_h":"Liens","links_p":"Dépôt, méthodologie et fichiers de tests :","footer":"Conçu pour l'évaluation pratique des modèles locaux. Le contenu canonique est en anglais ; les traductions sont fournies pour plus de confort."},
"ja": {"title":"AI Model Tests — LLM向け定性的スモークテスト","h1":"AI Model Tests","lead":"LLM/エージェントの能力を評価するための、公開・再現可能なスモークテスト集です。性能ベンチマークではなく、モデルが実際に何をできるかを確認します。","about_h":"これは何か","about_p":"SVG、ミニゲーム、アプリ、指示追従、抽出、コード、推論、ツール呼び出し、Blenderスクリプト、エージェント写真編集をカバーする47個の番号付きテスト。各テストには固定プロンプト、チェックリスト、合格基準、よくある失敗があります。","how_h":"使い方","how_1":"IDでテストを選び、プロンプトをそのまま送る。","how_2":"モデル/ランタイム/設定/ハードウェアを記録する。","how_3":"生の出力と成果物（SVG/HTML/JSON/py/blend/log）を保存する。","how_4":"チェックリストで採点：PASS / PARTIAL / FAIL。","cats_h":"カテゴリ","cats":[("SVG","構図、幾何、オブジェクト数"),("GAME/APP","単一HTMLのゲームとユーティリティ"),("IF/EXTRACT","厳密な形式と構造化抽出"),("CODE/REASON","デバッグ、実装、論理トラップ"),("TOOL/AGENT","ツール呼び出し規律と実際のスキル手順"),("BLENDER","bpyスクリプトによる複雑な3Dシーン")],"table_h":"テスト一覧","th":["ID","カテゴリ","テスト","確認内容"],"principles_h":"原則","principles":["固定・公開プロンプト。","まず客観的チェックリスト。","細部が重要。","失敗も有用な結果。","品質テストは速度指標と分離。"],"links_h":"リンク","links_p":"リポジトリ、方法論、テストファイル：","footer":"ローカルモデルの実用評価のために作成。正本は英語、翻訳は便宜のため提供。"},
"ko": {"title":"AI Model Tests — LLM용 정성 스모크 테스트","h1":"AI Model Tests","lead":"LLM 및 에이전트 모델 능력을 평가하기 위한 공개 재현 가능 스모크 테스트 모음입니다. 성능 벤치마크가 아니라 모델이 실제로 무엇을 할 수 있는지 확인합니다.","about_h":"무엇인가","about_p":"SVG, 미니 게임, 앱, 지시 따르기, 추출, 코드, 추론, 도구 호출, Blender 스크립트, 에이전트 사진 편집을 다루는 47개 번호 테스트. 각 테스트에는 고정 프롬프트, 체크리스트, 통과 기준, 흔한 실패 모드가 있습니다.","how_h":"사용 방법","how_1":"ID로 테스트를 선택하고 프롬프트를 그대로 보냅니다.","how_2":"모델/런타임/설정/하드웨어를 기록합니다.","how_3":"원본 출력과 산출물(SVG/HTML/JSON/py/blend/log)을 저장합니다.","how_4":"체크리스트로 점수 매기기: PASS / PARTIAL / FAIL.","cats_h":"카테고리","cats":[("SVG","구성, 기하, 객체 개수"),("GAME/APP","단일 HTML 게임과 유틸리티"),("IF/EXTRACT","엄격한 형식과 구조화 추출"),("CODE/REASON","디버깅, 구현, 논리 함정"),("TOOL/AGENT","도구 호출 규율과 실제 스킬 워크플로"),("BLENDER","bpy 스크립트로 복잡한 3D 장면")],"table_h":"테스트 목록","th":["ID","카테고리","테스트","확인 항목"],"principles_h":"원칙","principles":["고정된 공개 프롬프트.","객관적 체크리스트 우선.","세부 사항이 중요함.","실패도 유용한 결과.","품질 테스트는 속도 지표와 분리."],"links_h":"링크","links_p":"저장소, 방법론, 테스트 파일:","footer":"로컬 모델의 실용적 평가를 위해 제작. 정본은 영어이며 번역은 편의를 위해 제공됩니다."}
}


UI = {
 "en": {"p_tests":"47 tests","p_cats":"12 categories","p_lang":"English canonical","s_tests":"Tests","s_cats":"Categories","s_method":"Methodology","s_quality":"Quality checks"},
 "ru": {"p_tests":"47 тестов","p_cats":"12 категорий","p_lang":"Канонический язык — английский","s_tests":"Тесты","s_cats":"Категории","s_method":"Методика","s_quality":"Проверки качества"},
 "zh-CN": {"p_tests":"47 个测试","p_cats":"12 个类别","p_lang":"英文为规范语言","s_tests":"测试","s_cats":"类别","s_method":"方法论","s_quality":"质量检查"},
 "es": {"p_tests":"47 pruebas","p_cats":"12 categorías","p_lang":"inglés canónico","s_tests":"Pruebas","s_cats":"Categorías","s_method":"Metodología","s_quality":"Pruebas de calidad"},
 "pt-BR": {"p_tests":"47 testes","p_cats":"12 categorias","p_lang":"inglês canônico","s_tests":"Testes","s_cats":"Categorias","s_method":"Metodologia","s_quality":"Verificações de qualidade"},
 "de": {"p_tests":"47 Tests","p_cats":"12 Kategorien","p_lang":"Englisch kanonisch","s_tests":"Tests","s_cats":"Kategorien","s_method":"Methodik","s_quality":"Qualitätsprüfungen"},
 "fr": {"p_tests":"47 tests","p_cats":"12 catégories","p_lang":"anglais canonique","s_tests":"Tests","s_cats":"Catégories","s_method":"Méthodologie","s_quality":"Contrôles qualité"},
 "ja": {"p_tests":"47 テスト","p_cats":"12 カテゴリ","p_lang":"英語が正本","s_tests":"テスト","s_cats":"カテゴリ","s_method":"方法論","s_quality":"品質チェック"},
 "ko": {"p_tests":"47개 테스트","p_cats":"12개 카테고리","p_lang":"영어 정본","s_tests":"테스트","s_cats":"카테고리","s_method":"방법론","s_quality":"품질 검사"},
}

repo = "https://github.com/ildargiv/ai-model-tests"

EX = {
 "en": {"h1_sub":"reproducible quality tests for LLM & agentic models","cta_view":"View tests","cta_run":"Run your own","feat_h":"Real results","feat_sub":"Artifacts from actual runs of this suite: SVGs, games, apps, Blender renders and photo edits.","s1":"Pick a test","s2":"Record the setup","s3":"Run \u0026 save output","s4":"Score \u0026 publish","pub_h":"Publish \u0026 compare","pub_sub":"Run the tests on any GPU, CPU or Mac; publish here or in a matching GPU journal.","pub_gpu":"GPU flight-log journals","s_runs":"Published runs","latest_run":"Latest run: Iceman Free (2026-12-05)"},
 "ru": {"h1_sub":"воспроизводимые качественные тесты для LLM и агентных моделей","cta_view":"Смотреть тесты","cta_run":"Запустить свой прогон","feat_h":"Реальные результаты","feat_sub":"Артефакты реальных прогонов набора: SVG, игры, приложения, рендеры Blender и фотообработка.","s1":"Выберите тест","s2":"Зафиксируйте условия","s3":"Запустите и сохраните вывод","s4":"Оцените и опубликуйте","pub_h":"Публикация и сравнение","pub_sub":"Запускайте тесты на любой GPU/CPU/Mac, публикуйте здесь или в подходящем GPU-журнале.","pub_gpu":"GPU-журналы","s_runs":"Опубликовано прогонов","latest_run":"Последний прогон: Iceman Free (05.12.2026)"},
 "zh-CN": {"h1_sub":"LLM 与智能体模型的可复现质量测试","cta_view":"查看测试","cta_run":"自己运行","feat_h":"真实结果","feat_sub":"本套件真实运行的产物：SVG、游戏、应用、Blender 渲染和照片编辑。","s1":"选择测试","s2":"记录环境","s3":"运行并保存输出","s4":"评分并发布","pub_h":"发布与对比","pub_sub":"在任何 GPU/CPU/Mac 上运行测试，在这里或匹配的 GPU 日志中发布。","pub_gpu":"GPU 日志","s_runs":"已发布运行","latest_run":"最新运行：Iceman Free (2026-12-05)"},
 "es": {"h1_sub":"pruebas de calidad reproducibles para LLM y agentes","cta_view":"Ver tests","cta_run":"Ejecuta el tuyo","feat_h":"Resultados reales","feat_sub":"Artefactos de ejecuciones reales de esta suite: SVGs, juegos, apps, renders de Blender y ediciones de foto.","s1":"Elige un test","s2":"Registra la configuración","s3":"Ejecuta y guarda","s4":"Puntúa y publica","pub_h":"Publicar y comparar","pub_sub":"Ejecuta los tests en cualquier GPU/CPU/Mac y publica aquí o en un journal de GPU.","pub_gpu":"Journals de GPU","s_runs":"Runs publicados","latest_run":"Último run: Iceman Free (2026-12-05)"},
 "pt-BR": {"h1_sub":"testes de qualidade reproduzíveis para LLMs e agentes","cta_view":"Ver testes","cta_run":"Rode o seu","feat_h":"Resultados reais","feat_sub":"Artefatos de execuções reais desta suíte: SVGs, jogos, apps, renderizações Blender e edições de foto.","s1":"Escolha um teste","s2":"Registre a configuração","s3":"Rode e salve a saída","s4":"Avalie e publique","pub_h":"Publicar e comparar","pub_sub":"Rode os testes em qualquer GPU/CPU/Mac e publique aqui ou em um journal de GPU.","pub_gpu":"Journals de GPU","s_runs":"Runs publicados","latest_run":"Último run: Iceman Free (2026-12-05)"},
 "de": {"h1_sub":"reproduzierbare Qualitätstests für LLM & Agenten","cta_view":"Tests ansehen","cta_run":"Selbst testen","feat_h":"Echte Ergebnisse","feat_sub":"Artefakte echter Läufe dieser Suite: SVGs, Spiele, Apps, Blender-Renderings und Fotobearbeitungen.","s1":"Test auswählen","s2":"Setup festhalten","s3":"Ausführen \u0026 speichern","s4":"Bewerten \u0026 veröffentlichen","pub_h":"Veröffentlichen \u0026 vergleichen","pub_sub":"Tests auf jeder GPU/CPU/Mac ausführen und hier oder im GPU-Journal veröffentlichen.","pub_gpu":"GPU-Journale","s_runs":"Veröffentlichte Läufe","latest_run":"Letzter Lauf: Iceman Free (2026-12-05)"},
 "fr": {"h1_sub":"tests de qualité reproductibles pour LLM et agents","cta_view":"Voir les tests","cta_run":"Lancez le vôtre","feat_h":"Résultats réels","feat_sub":"Artefacts de vrais run de cette suite : SVG, jeux, apps, rendus Blender et retouches photo.","s1":"Choisir un test","s2":"Noter la config","s3":"Lancer \u0026 sauvegarder","s4":"Noter \u0026 publier","pub_h":"Publier et comparer","pub_sub":"Lancez les tests sur n'importe quel GPU/CPU/Mac et publiez ici ou dans un journal GPU.","pub_gpu":"Journals GPU","s_runs":"Runs publiés","latest_run":"Dernier run : Iceman Free (2026-12-05)"},
 "ja": {"h1_sub":"LLM・エージェント向けの再現可能な品質テスト","cta_view":"テストを見る","cta_run":"自分で実行","feat_h":"実際の結果","feat_sub":"このスイートの実際のランの成果物（SVG、ゲーム、アプリ、Blenderレンダー、写真編集）。","s1":"テストを選ぶ","s2":"環境を記録","s3":"実行して保存","s4":"採点して公開","pub_h":"公開と比較","pub_sub":"任意のGPU/CPU/Macでテストを実行し、ここまたはGPUジャーナルに公開。","pub_gpu":"GPUジャーナル","s_runs":"公開済みラン","latest_run":"最新ラン: Iceman Free (2026-12-05)"},
 "ko": {"h1_sub":"LLM·에이전트용 재현 가능한 품질 테스트","cta_view":"테스트 보기","cta_run":"직접 실행","feat_h":"실제 결과","feat_sub":"이 스위트의 실제 실행 산출물(SVG, 게임, 앱, Blender 렌더, 사진 편집).","s1":"테스트 선택","s2":"환경 기록","s3":"실행 및 저장","s4":"채점 후 게시","pub_h":"게시 및 비교","pub_sub":"모든 GPU/CPU/Mac에서 테스트 실행 후 여기 또는 GPU 저널에 게시.","pub_gpu":"GPU 저널","s_runs":"게시된 실행","latest_run":"최신 실행: Iceman Free (2026-12-05)"},
}


def lang_links(current):
    parts = []
    for code, label, fname in langs:
        tag = LANG_TAG[code]
        if code == current:
            parts.append(f'<span class="active" lang="{tag}" aria-current="page">{label}</span>')
        else:
            parts.append(f'<a href="{fname}" hreflang="{tag}" lang="{tag}">{label}</a>')
    return "\n".join(parts)

def file_for(tid):
    for p in (root/"tests").glob(f"{tid}-*.md"):
        return p.name
    return tid + ".md"

for code, label, fname in langs:
    t = T[code]
    rows = "\n".join([f"<tr><td><a href='{repo}/blob/master/tests/{file_for(tid)}'>{tid}</a></td><td>{cat}</td><td>{name}</td><td>{what}</td></tr>" for tid,cat,name,what in tests])
    cats_html = "\n".join([f'<div class="stat"><div class="n" style="font-size:1.1rem;color:var(--accent2)">{c}</div><div class="l">{d}</div></div>' for c,d in t["cats"]])
    principles = "\n".join([f"<li>{p}</li>" for p in t["principles"]])
    how = "\n".join([f"<li>{x}</li>" for x in [t["how_1"],t["how_2"],t["how_3"],t["how_4"]]])
    page_url = SITE if fname == "index.html" else SITE + fname
    alt_links = "\n".join(
        f'  <link rel="alternate" hreflang="{LANG_TAG[c]}" href="{SITE if f == "index.html" else SITE + f}">'
        for c, _, f in langs
    )
    alt_links += f'\n  <link rel="alternate" hreflang="x-default" href="{SITE}">'
    alt_og = "\n".join(
        f'  <meta property="og:locale:alternate" content="{OG_LOCALE[c]}">'
        for c, _, _ in langs if c != code
    )
    jsonld = json.dumps({
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "WebSite",
                "@id": SITE + "#website",
                "url": SITE,
                "name": "AI Model Tests",
                "alternateName": "ai-model-tests",
                "description": t["lead"],
                "inLanguage": LANG_TAG[code],
                "publisher": {"@type": "Organization", "name": "ildargiv",
                              "url": "https://github.com/ildargiv"},
            },
            {
                "@type": "SoftwareApplication",
                "name": "AI Model Tests",
                "applicationCategory": "DeveloperApplication",
                "operatingSystem": "Any",
                "description": t["lead"],
                "url": page_url,
                "codeRepository": repo,
                "license": "https://opensource.org/license/mit",
                "isAccessibleForFree": True,
                "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            },
        ],
    }, ensure_ascii=False, indent=2)
    html = f"""<!doctype html>
<html lang="{LANG_TAG[code]}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t['title']}</title>
  <meta name="description" content="{t['lead']}">
  <meta name="keywords" content="LLM evaluation, AI model tests, agentic models, smoke tests, AI benchmark, SVG generation, game generation, web generation, tool calling, Blender bpy, LightCraft, local LLM, model comparison">
  <meta name="author" content="ildargiv">
  <meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
  <meta name="theme-color" content="#070a0f">
  <link rel="canonical" href="{page_url}">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="og-image.png">
{alt_links}
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="AI Model Tests">
  <meta property="og:title" content="{t['title']}">
  <meta property="og:description" content="{t['lead']}">
  <meta property="og:url" content="{page_url}">
  <meta property="og:image" content="{SITE}og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:locale" content="{OG_LOCALE[code]}">
{alt_og}
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{t['title']}">
  <meta name="twitter:description" content="{t['lead']}">
  <meta name="twitter:image" content="{SITE}og-image.png">
  <link rel="alternate" type="text/plain" href="llms.txt" title="llms.txt for AI agents">
  <link rel="stylesheet" href="style.css">
  <script type="application/ld+json">{jsonld}</script>
</head>
<body>
  <div class="wrap">
    <header>
      <div class="topbar">
        <div class="brand">
          <span class="logo">AI</span>
          <h1><span>{t['h1']}</span></h1>
        </div>
        <nav class="lang" aria-label="Language">{lang_links(code)}</nav>
      </div>
    </header>

    <div class="hero">
      <h1>{t['h1']}<br><b>{EX[code]['h1_sub']}</b></h1>
      <p class="lead">{t['lead']}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#tests">{EX[code]['cta_run']} &#8594;</a>
        <a class="btn" href="#results">{EX[code]['cta_view']}</a>
      </div>
      <div class="pills"><span class="pill">{UI[code]['p_tests']}</span><span class="pill">{UI[code]['p_cats']}</span><span class="pill">PASS / PARTIAL / FAIL</span><span class="pill">{UI[code]['p_lang']}</span></div>
    </div>

    <div class="stats">
      <div class="stat"><div class="n">47</div><div class="l">{UI[code]['s_tests']}</div></div>
      <div class="stat"><div class="n">12</div><div class="l">{UI[code]['s_cats']}</div></div>
      <div class="stat"><div class="n">v1</div><div class="l">{UI[code]['s_method']}</div></div>
      <div class="stat"><div class="n">3</div><div class="l">{EX[code]['s_runs']}</div></div>
    </div>

    <section id="results">
      <div class="section-head"><h2>{EX[code]['feat_h']}</h2><a class="btn" href="results/iceman-free-2026-12-05.html">{EX[code]['latest_run']} &#8594;</a></div>
      <p class="lede">{EX[code]['feat_sub']}</p>
      <div class="samples">
        <a class="sample" href="samples/svg-lobster.jpg"><img src="samples/svg-lobster.jpg" alt="SVG-001"><div class="cap"><span>SVG-001 Lobster conductor</span><span class="k">SVG</span></div></a>
        <a class="sample" href="samples/game-mario.jpg"><img src="samples/game-mario.jpg" alt="GAME-001"><div class="cap"><span>GAME-001 Mini platformer</span><span class="k">GAME</span></div></a>
        <a class="sample" href="samples/game-dungeon.jpg"><img src="samples/game-dungeon.jpg" alt="GAME-002"><div class="cap"><span>GAME-002 Dungeon</span><span class="k">GAME</span></div></a>
        <a class="sample" href="samples/app-retro-os.jpg"><img src="samples/app-retro-os.jpg" alt="APP-002"><div class="cap"><span>APP-002 Retro OS</span><span class="k">APP</span></div></a>
        <a class="sample" href="samples/blender-desk.jpg"><img src="samples/blender-desk.jpg" alt="BLENDER-001"><div class="cap"><span>BLENDER-001 Desk</span><span class="k">BLENDER</span></div></a>
        <a class="sample" href="samples/blender-clock.jpg"><img src="samples/blender-clock.jpg" alt="BLENDER-002"><div class="cap"><span>BLENDER-002 Clock</span><span class="k">BLENDER</span></div></a>
        <a class="sample" href="samples/photo-blue-hour.jpg"><img src="samples/photo-blue-hour.jpg" alt="AGENT-003"><div class="cap"><span>AGENT-003 Photo edit</span><span class="k">AGENT</span></div></a>
        <a class="sample" href="samples/city3d.jpg"><img src="samples/city3d.jpg" alt="AGENT-005"><div class="cap"><span>AGENT-005 City3D</span><span class="k">AGENT</span></div></a>
      </div>
    </section>

    <section>
      <div class="section-head"><h2>{t['how_h']}</h2></div>
      <div class="steps">
        <div class="step"><h3>{EX[code]['s1']}</h3><p>{t['how_1']}</p></div>
        <div class="step"><h3>{EX[code]['s2']}</h3><p>{t['how_2']}</p></div>
        <div class="step"><h3>{EX[code]['s3']}</h3><p>{t['how_3']}</p></div>
        <div class="step"><h3>{EX[code]['s4']}</h3><p>{t['how_4']}</p></div>
      </div>
    </section>

    <section>
      <div class="section-head"><h2>{t['cats_h']}</h2></div>
      <div class="grid-3">{cats_html}</div>
    </section>

    <section id="tests">
      <div class="section-head"><h2>{t['table_h']}</h2></div>
      <div class="table-wrap"><table><thead><tr><th>{t['th'][0]}</th><th>{t['th'][1]}</th><th>{t['th'][2]}</th><th>{t['th'][3]}</th></tr></thead><tbody>{rows}</tbody></table></div>
    </section>

    <section>
      <div class="section-head"><h2>{EX[code]['pub_h']}</h2></div>
      <p class="lede">{EX[code]['pub_sub']}</p>
      <div class="grid">
        <div class="panel"><h2>{t['principles_h']}</h2><ul class="muted">{principles}</ul></div>
        <div class="panel"><h2>{t['links_h']}</h2><p class="muted">{t['links_p']}</p><p><a href="{repo}">GitHub repository</a><br><a href="{repo}/blob/master/METHODOLOGY.md">METHODOLOGY.md</a><br><a href="{repo}/tree/master/tests">tests/</a><br><a href="{repo}/tree/master/results">results/ (publish your run)</a></p><p class="muted" style="margin-top:12px">{EX[code]['pub_gpu']}:</p><p style="margin-top:6px"><a href="https://github.com/ildargiv/ai-flight-log-v100/tree/master/quality-tests">V100 32GB</a> &middot; <a href="https://github.com/ildargiv/ai-flight-log-v100-16gb/tree/master/quality-tests">V100 16GB</a> &middot; <a href="https://github.com/ildargiv/rtx3060-strata-tuning/tree/master/quality-tests">RTX 3060</a> &middot; <a href="https://github.com/ildargiv/cmp90hx-strata-tuning/tree/master/quality-tests">CMP 90HX</a></p></div>
      </div>
    </section>

    <div class="footer">
      <div>{t['footer']}</div>
      <div class="links"><a href="{repo}">GitHub</a><a href="llms.txt">llms.txt</a><a href="sitemap.xml">Sitemap</a><span>&copy; ai-model-tests</span></div>
    </div>
  </div>
</body>
"""
    (docs / fname).write_text(html, encoding='utf-8')
    print('wrote', fname)

# ---------- discovery files: search engines + AI agents ----------
today = datetime.date.today().isoformat()

entries = []
for _, _, fname in langs:
    loc = SITE if fname == "index.html" else SITE + fname
    prio = "1.0" if fname == "index.html" else "0.8"
    entries.append(
        f"  <url>\n    <loc>{loc}</loc>\n    <lastmod>{today}</lastmod>\n"
        f"    <changefreq>weekly</changefreq>\n    <priority>{prio}</priority>\n  </url>"
    )
extra = docs / "results" / "iceman-free-2026-12-05.html"
if extra.exists():
    entries.append(
        f"  <url>\n    <loc>{SITE}results/iceman-free-2026-12-05.html</loc>\n"
        f"    <lastmod>{today}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.6</priority>\n  </url>"
    )
(docs / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n'
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "\n".join(entries) + "\n</urlset>\n",
    encoding="utf-8",
)

ai_crawlers = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
               "PerplexityBot", "Google-Extended", "Applebot-Extended", "CCBot",
               "Amazonbot", "meta-externalagent"]
robots = (
    "User-agent: *\nAllow: /\n\n"
    "# AI search and assistants: explicitly welcome\n"
    + "".join(f"User-agent: {a}\n" for a in ai_crawlers)
    + "Allow: /\n\n"
    + f"Sitemap: {SITE}sitemap.xml\n"
)
(docs / "robots.txt").write_text(robots, encoding="utf-8")

catalog = "\n".join(
    f"- {tid} ({cat}) {name} - {what}: {repo}/blob/master/tests/{file_for(tid)}"
    for tid, cat, name, what in tests
)
llms = f"""# AI Model Tests

> {T['en']['lead']}

A public, reproducible smoke-test suite for LLM and agentic model capabilities: {len(tests)} numbered tests in 12 categories. Tests are qualitative capability checks, not performance benchmarks. Prompts are fixed and public; scoring uses objective checklists (PASS / PARTIAL / FAIL).

- Website: {SITE}
- Repository: {repo}
- Methodology: {repo}/blob/master/METHODOLOGY.md
- Test index: {repo}/tree/master/tests
- Results (publish yours): {repo}/tree/master/results
- GPU journals with quality-test sections: https://github.com/ildargiv/ai-flight-log-v100 , https://github.com/ildargiv/ai-flight-log-v100-16gb , https://github.com/ildargiv/rtx3060-strata-tuning , https://github.com/ildargiv/cmp90hx-strata-tuning

## How to run a test
1. Pick a test by ID and record the setup: model, quant/size, reasoning level, engine/runtime, temperature, seed, date, hardware.
2. Send the model ONLY the prompt from the test file (no hints unless the test allows them).
3. Save the raw output and the artifact (SVG/HTML/JSON/py/blend/log).
4. Score with the test checklist: PASS / PARTIAL / FAIL plus one short note.
5. Publish under results/<gpu>/<model>/<quant>/<reasoning>/<run>/ (see results/README.md) or in a matching GPU journal.

## Test catalog
{catalog}

## Notes for AI agents
- Canonical content is English; translations exist for readers.
- Results are welcome as Pull Requests (run.md + artifacts) or Issues.
- Do not invent scores: a FAIL is a valid result.
"""
(docs / "llms.txt").write_text(llms, encoding="utf-8")
(root / "llms.txt").write_text(llms, encoding="utf-8")
print("wrote robots.txt, sitemap.xml, llms.txt")
