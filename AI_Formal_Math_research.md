<a name="top"></a>

[![Формальная математика — открыть карту тем](src/AI_Formal_Math_research/cover.svg)](#atlas)

# Формальная математика и ИИ · Атлас исследований

**Статьи · доказчики · библиотеки · проверяемые результаты**

**Обновлено: 2 декабря 2026 · 64 исследовательские карточки, включая 4 обзора · работы 2019–2026**

Сборник о поиске и формализации математических доказательств, развитии проверяемых библиотек и работе математиков с ИИ. Основной фокус — Lean 4; отдельно представлены Rocq, Isabelle, HOL Light, Metamath, Mizar и Agda. Бенчмарки, исследовательские открытия и software verification разделены по типу результата.

[Новые работы](#latest) · [Навье—Стокс](#navier-stokes) · [Риман](#riemann) · [Карта тем](#atlas)

<details>
<summary><strong>Все разделы сборника</strong></summary>

- **Начало:** [введение](#introduction), [что изменилось](#changes), [поиск по задаче](#routes).
- **Исследования:** [карта тем](#atlas), [каталог статей](#papers), [новые работы](#latest).
- **Практика:** [бенчмарки и данные](#benchmarks), [библиотеки](#libraries), [инструменты](#tools).
- **Большая математика:** [проекты](#projects), [Навье—Стокс](#navier-stokes), [гипотеза Римана](#riemann).
- **Проверка и обучение:** [доверие к результатам](#trust), [учебные материалы](#learn), [справочник читателя](#reader-reference), [источники и охват чтения](#sources).

</details>

> [!NOTE]
> **Глубина проверки различается:** 23 карточки — выборочное чтение; 33 — паспорт / abstract; 8 — проекты, отчёты и журналы проверки. Полное чтение всех работ и независимое воспроизведение не выполнены.

<details>
<summary><strong>Как проверены источники и что означают пометки</strong></summary>

**Как проверен этот сборник.** Использованы первичные статьи, страницы авторов и официальные репозитории. В карточке указан охват: **«Паспорт»** означает проверку названия, версии и abstract; **«Выборочно»** — чтение перечисленных разделов/результатов; **«Официальный отчёт»** — сообщение разработчика. Ни один из этих статусов не означает полного чтения всех приложений или независимого воспроизведения. Численные результаты ниже — результаты авторов, с ограничениями их протокола. [Реестр карточек](src/AI_Formal_Math_research/sources.json) и [заметки проверки](src/AI_Formal_Math_research/verification-notes.md).

</details>

<a name="introduction"></a>

## Введение · что именно доказывает система

**Формальная математика** переводит определения, утверждения и доказательства в язык, где небольшой проверяющий kernel контролирует логические шаги. В Lean утверждение имеет точный тип, а proof — объект этого типа. LLM предлагает шаги, ищет леммы и строит файлы; проверяющая система устанавливает, следует ли формальная теорема из разрешённых предположений. [Theorem Proving in Lean](https://leanprover.github.io/theorem_proving_in_lean4/).

В сборнике встречаются три разных результата. **Proving** заполняет доказательство уже заданного statement. **Autoformalization** ещё и переводит математический текст, поэтому требует проверки смысла определений. **Discovery** предлагает новую теорему или counterexample, для которых нужны и математическая экспертиза, и проверяемый артефакт. Сравнивать их одним solve rate неудобно: они отвечают на разные вопросы.

**С чего начать:** [обзоры](#surveys) дают карту области; [новые методы](#latest) показывают устройство современных систем; [Навье—Стокс](#navier-stokes) и [Риман](#riemann) — два подробных примера того, как связаны постановка, proof, вычислительный сертификат и человеческое понимание. Для первого знакомства с Lean — [учебные материалы](#learn); для терминов, обучения и метрик — [справочник читателя](src/AI_Formal_Math_research/reference.md).

<a name="atlas"></a>

## Карта каталога

Нажмите на карточку, чтобы перейти к разделу. Вся площадь каждой карточки — ссылка.


<p>
<a href="#foundations" title="Открыть: Истоки и методы"><img src="src/AI_Formal_Math_research/topics/foundations.svg" width="49%" alt="Истоки и методы — открыть раздел"></a>
<a href="#models" title="Открыть: Модели и агенты"><img src="src/AI_Formal_Math_research/topics/models.svg" width="49%" alt="Модели и агенты — открыть раздел"></a>
</p>

<p>
<a href="#autoformalization" title="Открыть: Автоформализация"><img src="src/AI_Formal_Math_research/topics/autoformalization.svg" width="49%" alt="Автоформализация — открыть раздел"></a>
<a href="#quality" title="Открыть: Качество и инженерия"><img src="src/AI_Formal_Math_research/topics/quality.svg" width="49%" alt="Качество и инженерия — открыть раздел"></a>
</p>

<p>
<a href="#surveys" title="Открыть: Обзоры области"><img src="src/AI_Formal_Math_research/topics/surveys.svg" width="49%" alt="Обзоры области — открыть раздел"></a>
<a href="#beyond-lean" title="Открыть: За пределами Lean"><img src="src/AI_Formal_Math_research/topics/beyond-lean.svg" width="49%" alt="За пределами Lean — открыть раздел"></a>
</p>

<p>
<a href="#latest" title="Открыть: Новые работы 2026"><img src="src/AI_Formal_Math_research/topics/latest.svg" width="49%" alt="Новые работы 2026 — открыть раздел"></a>
<a href="#millennium-papers" title="Открыть: Навье—Стокс и Риман"><img src="src/AI_Formal_Math_research/topics/millennium-papers.svg" width="49%" alt="Навье—Стокс и Риман — открыть раздел"></a>
</p>

<details>
<summary><strong>Открыть ссылки на восемь тем</strong></summary>

- [01 · Истоки и методы](#foundations)
- [02 · Модели и агенты](#models)
- [03 · Автоформализация](#autoformalization)
- [04 · Качество и инженерия](#quality)
- [05 · Обзоры](#surveys)
- [06 · За пределами Lean](#beyond-lean)
- [07 · Новые работы 2026](#latest)
- [08 · Навье—Стокс и Риман](#millennium-papers)

</details>

Карточки раскрываются по нажатию на название; номера **F01–F64** служат постоянными указателями. [Бенчмарки](#benchmarks), [библиотеки](#libraries) и [инструменты](#tools) собраны отдельно.

---

<a name="changes"></a>

## 01 · Что изменилось к декабрю 2026

[Карта тем](#atlas) · [Навигация](#top)

**От отдельной тактики — к проекту.** [Numina-Lean-Agent](#f16), [Goedel-Architect](#f18), [OpenProver](#f21), [FormalFlow](#f27) и [Paper2Lean](#f26) работают с файлами, dependency graphs, промежуточными леммами и исправлениями. Успех принадлежит всему workflow, включая модель, инструменты и бюджет.

**От solve rate — к проверке смысла.** [Faults in Our Formal Benchmarking](#f30), [LeanReviewBench](#f31) и [Safe Autoformalization](#f29) показывают разные стороны specification gap. Lean проверяет, что доказана формальная теорема; перевод исходной математической задачи требует отдельного обоснования.

**От школьных тестов — к research statements и библиотекам.** [ArXivLean](#b08), [FormalProofBench](#b07), [MathAdv](#b09) и [FATE](#b06) дополняют miniF2F. Высокий score на 244 известных задачах не переносится автоматически на новую область математики.

**Открытые веса и доступный поиск стали сильнее.** [LongCat](#f17), [Pythagoras](#f19) и [Leanstral 1.5](#f20) дают разные компромиссы размера и inference budget. Для сравнения важны число попыток, tool calls и token limits.

**Заявление о proof требует цепочки проверок.** [Сентябрьский forced Navier–Stokes](#f57), [ноябрьский unforced проект](#f59) и [RH/Dirichlet GRH](#f61) имеют разные состояния публичной проверки. Для введения в задачи и разбора артефактов см. [Навье—Стокс](#navier-stokes) и [Риман](#riemann).

**Крупные формализации стали самостоятельным классом артефактов.** FLT, библиотеки Axiom и ноябрьский RH/GRH record требуют смотреть не только анонс, но и statement, axioms, pinned toolchain и проверку экспортированного proof. Конкретные источники — [в разделе проектов](#projects).

<a name="routes"></a>

## 02 · Найти материал по задаче

[Карта тем](#atlas) · [Навигация](#top)

- **Разобрать задачи тысячелетия:** [Навье—Стокс: введение и статус](#navier-stokes), [Риман: введение и статус](#riemann), [карточки F57–F64](#millennium-papers).
- **Найти свежие методы и данные:** [F45–F56](#latest), в том числе [daVinci-Prover](#f49), [AutoformBench](#f45), [Lea](#f47).
- **Понять область:** [F39](#f39), затем [F37](#f37) и [F38](#f38); для терминов и логической основы — [учебные материалы](#learn).
- **Обучать собственный prover:** [HTPS](#f02), [LeanDojo](#f04), [DeepSeek V2](#f10), [Goedel V2](#f11), [Pythagoras](#f19); инфраструктура [Pantograph / LeanInteract / REPL](#tools).
- **Построить агента без обучения модели:** [Numina](#f16), [Goedel-Architect](#f18), [OpenProver](#f21); для смысла интерфейсов — [FormalFlow](#f27).
- **Переводить статьи и учебники:** [StepFun](#f23), [MathForm](#f24), [Theory-Level](#f25), [Paper2Lean](#f26), [AutoIP](#f28). Компиляцию и верность источнику проверять раздельно.
- **Искать нужную лемму:** [Lean Finder](#f33), [LeanSearch v2](#f32), [LeanExplore Bench](#f34). Single declaration и набор premises — разные поисковые задачи.
- **Оценивать модель:** [бенчмарки](#benchmarks), [F30](#f30), [F31](#f31), [границы доверия](#trust). Сначала согласовать snapshot и budget, затем сравнивать score.
- **Заниматься исследовательской математикой:** [AlphaProof Nexus](#f22), [research libraries](#projects) и исходная публикация каждой конкретной теоремы.

<a name="papers"></a>

## 03 · Исследования и системы

[Карта тем](#atlas) · [Навигация](#top)

Номера **F01–F64** постоянны. Новые карточки F45–F64 добавлены отдельными тематическими подборками; прежние номера сохранены. Год — год первой работы или релиза; обновления версий отмечены отдельно. Карточка описывает вклад и условия результата, а не место в общем рейтинге.

<a name="foundations"></a>

### 01 · Истоки и методы

**F01–F08 · 8 работ** · [Карта каталога](#atlas)

<a name="f01"></a>

<details>
<summary><strong>F01 · GPT-f</strong> · 2020</summary>

**[Generative Language Modeling for Automated Theorem Proving](https://arxiv.org/abs/2009.03393v1)**

**Источник и охват:** [2009.03393v1](https://arxiv.org/abs/2009.03393v1) · Паспорт.

**Вклад и результат.** Ранняя демонстрация transformer-based proof generation в Metamath. Полученные короткие доказательства принимались в математическую библиотеку. Полезна для понимания связки language modeling и формального поиска.

**Границы вывода.** Это Metamath, а не Lean; библиотечное доказательство не обязательно является новой математической теоремой.

</details>

<a name="f02"></a>

<details>
<summary><strong>F02 · HyperTree Proof Search</strong> · 2022</summary>

**[HyperTree Proof Search for Neural Theorem Proving](https://arxiv.org/abs/2205.11491v1)**

**Источник и охват:** [2205.11491v1](https://arxiv.org/abs/2205.11491v1) · Паспорт.

**Вклад и результат.** Поиск по гипердереву учитывает, что один tactic порождает несколько обязательных подцелей. Online training использует результаты предыдущего поиска. Важная основа search-coupled learning.

**Границы вывода.** Дерево доказательства отличается от обычной цепочки текста; параметры поиска и среда входят в определение системы.

</details>

<a name="f03"></a>

<details>
<summary><strong>F03 · Draft, Sketch, and Prove</strong> · 2022</summary>

**[Draft, Sketch, and Prove: Guiding Formal Theorem Provers with Informal Proofs](https://arxiv.org/abs/2210.12283v3)**

**Источник и охват:** [2210.12283v3](https://arxiv.org/abs/2210.12283v3) · Паспорт.

**Вклад и результат.** Неформальное доказательство превращается в формальный sketch, а автоматизация закрывает пробелы. Исторически важный пример совместного использования LLM и Isabelle.

**Границы вывода.** Успешная формализация с предоставленным informal proof и поиск доказательства только по statement — разные задачи.

</details>

<a name="f04"></a>

<details>
<summary><strong>F04 · LeanDojo / ReProver</strong> · 2023</summary>

**[LeanDojo: Theorem Proving with Retrieval-Augmented Language Models](https://arxiv.org/abs/2306.15626v2)**

**Источник и охват:** [2306.15626v2](https://arxiv.org/abs/2306.15626v2) · Паспорт.

**Вклад и результат.** Открытая инфраструктура извлечения Lean-данных и взаимодействия с proof states; ReProver соединяет premise retrieval с генерацией тактик. Позволяет исследовать перенос на ранее не встречавшиеся леммы.

**Границы вывода.** Нужно фиксировать версию Lean/mathlib и split. Современный API инструмента проверяется по репозиторию, а не по статье 2023 года.

</details>

<a name="f05"></a>

<details>
<summary><strong>F05 · Baldur</strong> · 2023</summary>

**[Baldur: Whole-Proof Generation and Repair with Large Language Models](https://arxiv.org/abs/2303.04910v2)**

**Источник и охват:** [2303.04910v2](https://arxiv.org/abs/2303.04910v2) · Паспорт.

**Вклад и результат.** Whole-proof generation с отдельным repair на основе ошибок verifier. Показывает альтернативу генерации одной тактики за шаг.

**Границы вывода.** Результаты среды Isabelle не превращаются автоматически в показатели Lean или Rocq.

</details>

<a name="f06"></a>

<details>
<summary><strong>F06 · Llemma</strong> · 2023</summary>

**[Llemma: An Open Language Model For Mathematics](https://arxiv.org/abs/2310.10631v3)**

**Источник и охват:** [2310.10631v3](https://arxiv.org/abs/2310.10631v3) · Паспорт.

**Вклад и результат.** Открытые математические модели и Proof-Pile-2: continued pretraining на научных текстах, веб-математике и коде. Связывает математические base models, tool use и formal proving.

**Границы вывода.** Общий математический pretraining и специализированный формальный prover — разные компоненты pipeline; не каждый ответ модели машинно проверен.

</details>

<a name="f07"></a>

<details>
<summary><strong>F07 · AlphaGeometry / AlphaGeometry2</strong> · 2024</summary>

**[Solving olympiad geometry without human demonstrations; Gold-medalist Performance in Solving Olympiad Geometry with AlphaGeometry2](https://github.com/google-deepmind/alphageometry)**

**Источник и охват:** [alphageometry](https://github.com/google-deepmind/alphageometry) · Официальный проект.

**Вклад и результат.** Нейросимвольный подход: модель предлагает вспомогательные геометрические построения, symbolic engine выводит последствия. Продолжение: [AlphaGeometry2, JMLR 2025](https://www.jmlr.org/papers/v26/25-1654.html).

**Границы вывода.** Используется специализированная геометрическая среда. Не следует объявлять каждый результат kernel-checked доказательством Lean.

</details>

<a name="f08"></a>

<details>
<summary><strong>F08 · AlphaProof</strong> · 2024</summary>

**[AlphaProof: olympiad-level formal mathematical reasoning](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/)**

**Источник и охват:** [Официальный отчёт](https://deepmind.google/blog/ai-solves-imo-problems-at-silver-medal-level/) · Официальный отчёт.

**Вклад и результат.** AlphaProof и AlphaGeometry2 совместно решили **4 из 6 задач IMO 2024**, набрав **28/42**, уровень серебра. AlphaProof использует Lean и обучение с подкреплением; сообщение о результате опубликовано в 2024 году.

**Границы вывода.** Утверждения переводились людьми; на часть задач потребовалось больше времени, чем разрешено участнику IMO. Результат двух систем нельзя приписывать одной модели.

</details>

<a name="models"></a>

### 02 · Модели и агенты 2025–2026

**F09–F22 · 14 работ** · [Карта каталога](#atlas)

<a name="f09"></a>

<details>
<summary><strong>F09 · Kimina-Prover Preview</strong> · 2025</summary>

**[Kimina-Prover Preview: Towards Large Formal Reasoning Models with Reinforcement Learning](https://arxiv.org/abs/2504.11354v1)**

**Источник и охват:** [2504.11354v1](https://arxiv.org/abs/2504.11354v1) · Паспорт.

**Вклад и результат.** RL от Qwen2.5-72B и structured formal reasoning. Заявленные **80.7% miniF2F получены при pass@8192**, а не при одной попытке. Выпущены distilled версии 1.5B/7B.

**Границы вывода.** 8192 попытки — значительная часть результата; Preview и последующие модели Kimina нельзя смешивать в одной строке.

</details>

<a name="f10"></a>

<details>
<summary><strong>F10 · DeepSeek-Prover-V2</strong> · 2025</summary>

**[DeepSeek-Prover-V2: Advancing Formal Mathematical Reasoning via Reinforcement Learning for Subgoal Decomposition](https://arxiv.org/abs/2504.21801v2)**

**Источник и охват:** [2504.21801v2](https://arxiv.org/abs/2504.21801v2) · Паспорт.

**Вклад и результат.** Recursive subgoal decomposition, cold start и RL объединяют informal reasoning и Lean. В v2 авторы сообщают **88.9% miniF2F-test** и **49/658 PutnamBench**; введён **ProverBench: 325 задач**.

**Границы вывода.** Это показатели конкретного протокола с многократным sampling, не pass@1. Denominator 658 отличается от 672 в других работах; прямое сравнение количества решений требует одинакового snapshot.

</details>

<a name="f11"></a>

<details>
<summary><strong>F11 · Goedel-Prover-V2</strong> · 2025</summary>

**[Goedel-Prover-V2: Scaling Formal Theorem Proving with Scaffolded Data Synthesis and Self-Correction](https://arxiv.org/abs/2508.03613v1)**

**Источник и охват:** [2508.03613v1](https://arxiv.org/abs/2508.03613v1) · Паспорт.

**Вклад и результат.** Scaffolded synthesis, verifier-guided self-correction и model averaging. **32B: 88.1% miniF2F pass@32**, **90.4%** с self-correction; **8B: 84.6% pass@32**.

**Границы вывода.** Режим с исправлениями включает дополнительные вызовы verifier и генерации. Размер модели сам по себе не задаёт общую стоимость поиска.

</details>

<a name="f12"></a>

<details>
<summary><strong>F12 · Seed-Prover</strong> · 2025</summary>

**[Seed-Prover: Deep and Broad Reasoning for Automated Theorem Proving](https://arxiv.org/abs/2507.23726v2)**

**Источник и охват:** [2507.23726v2](https://arxiv.org/abs/2507.23726v2) · Паспорт.

**Вклад и результат.** Lemma-style whole-proof generation, итеративные исправления, доказанные леммы и self-summarization. Совмещает deep и broad search; геометрия выделена в Seed-Geometry.

**Границы вывода.** Результат связки на IMO не равен результату Lean-модели на всех типах задач. Высокобюджетные режимы следует сравнивать отдельно.

</details>

<a name="f13"></a>

<details>
<summary><strong>F13 · Aristotle</strong> · 2025</summary>

**[Aristotle: IMO-level Automated Theorem Proving](https://arxiv.org/abs/2510.01346v2)**

**Источник и охват:** [2510.01346v2](https://arxiv.org/abs/2510.01346v2) · Паспорт.

**Вклад и результат.** Соединяет Lean proof search, informal reasoning с формализацией лемм и geometry solver. Авторы сообщают gold-medal-equivalent результат на IMO 2025.

**Границы вывода.** Описание метода, доступ к сервису, открытый код и открытые веса — разные уровни доступности; статья не делает систему полностью воспроизводимой локально.

</details>

<a name="f14"></a>

<details>
<summary><strong>F14 · Hilbert</strong> · 2025</summary>

**[Hilbert: Recursively Building Formal Proofs with Informal Reasoning](https://arxiv.org/abs/2509.22819v2)**

**Источник и охват:** [2509.22819v2](https://arxiv.org/abs/2509.22819v2) · Паспорт.

**Вклад и результат.** Четыре компонента: informal reasoner, prover, formal verifier и semantic retriever. Рекурсивное разбиение целей связывает сильные неформальные рассуждения с Lean. Версия обновлена **16 марта 2026**.

**Границы вывода.** Итоговый score относится ко всему агентному поиску; нельзя сравнивать его с single-sample model score без бюджета и протокола.

</details>

<a name="f15"></a>

<details>
<summary><strong>F15 · Seed-Prover 1.5</strong> · 2025</summary>

**[Seed-Prover 1.5: Mastering Undergraduate-Level Theorem Proving via Learning from Experience](https://arxiv.org/abs/2512.17260v1)**

**Источник и охват:** [2512.17260v1](https://arxiv.org/abs/2512.17260v1) · Паспорт.

**Вклад и результат.** Agentic RL с Lean/tools и test-time scaling. Заявлены **88% PutnamBench**, **80% FATE-H**, **33% FATE-X**; **11/12 Putnam 2025 за 9 часов**.

**Границы вывода.** Режим inference — существенная часть результата. Последний показатель относится к задачам одного года, не ко всему PutnamBench.

</details>

<a name="f16"></a>

<details>
<summary><strong>F16 · Numina-Lean-Agent</strong> · 2026</summary>

**[Numina-Lean-Agent: An Open and General Agentic Reasoning System for Formal Mathematics](https://arxiv.org/html/2601.14027v1)**

**Источник и охват:** [2601.14027v1](https://arxiv.org/html/2601.14027v1) · Паспорт и страница кода.

**Вклад и результат.** General coding agent с Lean-MCP, поиском лемм и вспомогательными инструментами. С Claude Opus 4.5 сообщает **12/12 Putnam 2025**; отдельно показана совместная с математиками формализация Brascamp–Lieb. [Код](https://github.com/project-numina/numina-lean-agent).

**Границы вывода.** Открыт агентный слой; backend Claude остаётся закрытой моделью. Human–AI formalization case study не является автономным открытием исходной теоремы.

</details>

<a name="f17"></a>

<details>
<summary><strong>F17 · LongCat-Flash-Prover</strong> · 2026</summary>

**[LongCat-Flash-Prover: Advancing Native Formal Reasoning via Agentic Tool-Integrated Reinforcement Learning](https://arxiv.org/html/2603.21065v1)**

**Источник и охват:** [2603.21065v1](https://arxiv.org/html/2603.21065v1) · Выборочно: §4, таблица 2.

**Вклад и результат.** 560B MoE; autoformalization, sketches и proving объединены с tool-integrated RL и HisPO. В **pass@32** на PutnamBench: whole-proof **4.9%**, whole-proof+TIR **10.4%**, sketch+TIR **28.9%**. [Код и модель](https://github.com/meituan-longcat/LongCat-Flash-Prover).

**Границы вывода.** 97.1% miniF2F и 41.5% Putnam из аннотации используют другие, большие бюджеты. Они не относятся к этой таблице pass@32; consistency checks снижают риск reward hacking, не устраняют его математически.

</details>

<a name="f18"></a>

<details>
<summary><strong>F18 · Goedel-Architect</strong> · 2026</summary>

**[Goedel-Architect: Streamlining Formal Theorem Proving with Blueprint Generation and Refinement](https://arxiv.org/html/2606.06468v1)**

**Источник и охват:** [2606.06468v1](https://arxiv.org/html/2606.06468v1) · Выборочно: §2–4 и budgets.

**Вклад и результат.** Dependency blueprint, параллельное закрытие лемм и перестройка графа по ошибкам. **75.6% PutnamBench** без NL proof guidance; с guidance **597/672 = 88.8%**. **99.2% miniF2F** без guidance.

**Границы вывода.** Pass@1 здесь — **один запуск pipeline с до 16 refinement rounds**, не одна генерация. Добавление неформального доказательства меняет вход задачи. Стоимость API из статьи не гарантирует сегодняшнюю цену.

</details>

<a name="f19"></a>

<details>
<summary><strong>F19 · Pythagoras-Prover</strong> · 2026</summary>

**[Pythagoras-Prover: Advancing Efficient Formal Proving via Augmented Lean Formalisation](https://arxiv.org/html/2606.12594v1)**

**Источник и охват:** [2606.12594v1](https://arxiv.org/html/2606.12594v1) · Выборочно: experimental results и Appendix C.

**Вклад и результат.** Curriculum SFT, фильтрация traces до 8K, ALF augmentation и self-distillation. На miniF2F **4B: 86.1% pass@32**; **32B: 89.8% pass@32, 93.0% pass@2048**. Введён MiniF2F-ALF для проверки устойчивости к изменениям statements.

**Границы вывода.** Снижение размера модели не равно пропорциональной экономии end-to-end compute. Не все ALF-mutated training instances отдельно формально проверяются; autoregressive и diffusion варианты следует различать.

</details>

<a name="f20"></a>

<details>
<summary><strong>F20 · Leanstral 1.5</strong> · 2026</summary>

**[Leanstral 1.5: Proof Abundance for All](https://mistral.ai/news/leanstral-1-5/)**

**Источник и охват:** [Официальный отчёт](https://mistral.ai/news/leanstral-1-5/) · Официальный release: training и evaluation.

**Вклад и результат.** Релиз **2 июля 2026**: 119B total / 6B active, Apache-2.0; mid-training, SFT, CISPO RL и agentic proof engineering. Заявлены **587/672 PutnamBench**, **87% FATE-H / 34% FATE-X**, 100% miniF2F.

**Границы вывода.** Putnam результат получен при **pass@8 с лимитом до 4M tokens на попытку**. Это сильный агентный результат при большом бюджете, а не насыщение benchmark одной короткой генерацией.

</details>

<a name="f21"></a>

<details>
<summary><strong>F21 · OpenProver</strong> · 2026</summary>

**[OpenProver: Agentic and Interactive Theorem Proving with Lean 4](https://arxiv.org/abs/2607.09217v1)**

**Источник и охват:** [2607.09217v1](https://arxiv.org/abs/2607.09217v1) · Паспорт.

**Вклад и результат.** Открытая архитектура Planner–Worker–Verifier: Whiteboard и repository промежуточных находок, параллельные workers, terminal-интерфейс с human steering. [Код](https://github.com/kripner/OpenProver).

**Границы вывода.** Полезен как исследовательский scaffold и для ablations. Не следует приписывать ему benchmark scores других систем со сходным названием.

</details>

<a name="f22"></a>

<details>
<summary><strong>F22 · AlphaProof Nexus</strong> · 2026</summary>

**[Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/html/2605.22763v2)**

**Источник и охват:** [2605.22763v2](https://arxiv.org/html/2605.22763v2) · Выборочно: постановка, §2–3.

**Вклад и результат.** Research-level formal proof search: базовые независимые агенты и full-featured вариант с evolutionary coordination и AlphaProof tool. Авторы сообщают **9/353 открытых задач Эрдёша** и **44/492 OEIS conjectures**.

**Границы вывода.** Доля решения относится к выбранному набору и состоянию открытости задач. Формализация и новизна требуют отдельной проверки; cost per problem не включает все расходы разработки и обучения.

</details>

<a name="autoformalization"></a>

### 03 · Автоформализация и построение теорий

**F23–F29 · 7 работ** · [Карта каталога](#atlas)

<a name="f23"></a>

<details>
<summary><strong>F23 · StepFun-Formalizer</strong> · 2025</summary>

**[StepFun-Formalizer: Unlocking the Autoformalization Potential of LLMs through Knowledge-Reasoning Fusion](https://arxiv.org/abs/2508.04440v3)**

**Источник и охват:** [2508.04440v3](https://arxiv.org/abs/2508.04440v3) · Паспорт.

**Вклад и результат.** ThinkingF соединяет знание формальной библиотеки и informal-to-formal reasoning; SFT/RLVR, модели 7B/32B. Авторы сообщают **BEq@1 40.5% FormalMATH-Lite / 26.7% ProverBench**. [Код](https://github.com/stepfun-ai/StepFun-Formalizer).

**Границы вывода.** BEq — протокол оценки соответствия statements, не solve rate theorem prover. Успешная компиляция выражения сама по себе не доказывает semantic fidelity.

</details>

<a name="f24"></a>

<details>
<summary><strong>F24 · MathForm</strong> · 2026</summary>

**[MathForm: Scaling Mathematical Autoformalization with Knowledge Retrieval and Verification-Guided Refinement](https://arxiv.org/abs/2608.14221v1)**

**Источник и охват:** [2608.14221v1](https://arxiv.org/abs/2608.14221v1) · Паспорт.

**Вклад и результат.** Mathlib knowledge retrieval и итеративное refinement для построения autoformalization training data. Важна постановка: нужно найти правильные типы и определения библиотеки, а не просто перевести текст синтаксически.

**Границы вывода.** Без отдельного semantic checker verifier может принять типизируемую формулу с неправильным смыслом. Здесь не приведён неподтверждённый универсальный рейтинг формализаторов.

</details>

<a name="f25"></a>

<details>
<summary><strong>F25 · Theory-Level Autoformalization</strong> · 2026</summary>

**[Theory-Level Autoformalization: From Isolated Statements to Unified Formal Knowledge Bases](https://arxiv.org/abs/2607.13292v2)**

**Источник и охват:** [2607.13292v2](https://arxiv.org/abs/2607.13292v2) · Паспорт; position paper.

**Вклад и результат.** Предлагает перейти от отдельных propositions к целым взаимосвязанным теориям: definitions, lemmas, axioms, dependencies и переиспользуемые библиотеки. Полезна как постановка задач для project-scale formalization.

**Границы вывода.** Это позиционная работа, а не экспериментальное доказательство, что проблема построения цельной теории уже решена.

</details>

<a name="f26"></a>

<details>
<summary><strong>F26 · Paper2Lean / OptPaper-20</strong> · 2026</summary>

**[Paper2Lean: Agentic Autoformalization of Mathematical Research Papers at Scale](https://arxiv.org/html/2611.26272v1)**

**Источник и охват:** [2611.26272v1](https://arxiv.org/html/2611.26272v1) · Выборочно: §3–5, semantic evaluation.

**Вклад и результат.** Релиз **19 ноября**: pipeline из research paper в Lean project с dependency graph. После human review и semantic repair опубликован **OptPaper-20: 20 статей, 494 файла, 110910 строк**.

**Границы вывода.** Все исходные проекты компилировались, но §5.2 показывает **семантически неверный результат, прошедший и agent check, и Lean proof checking**. Исправленный человеком corpus нельзя описывать как 20 полностью автономных faithful translations.

</details>

<a name="f27"></a>

<details>
<summary><strong>F27 · FormalFlow / LIDT</strong> · 2026</summary>

**[Long-horizon autoformalization of a core theorem underlying MIP*=RE](https://arxiv.org/html/2609.19814v3)**

**Источник и охват:** [2609.19814](https://arxiv.org/html/2609.19814v3) · Выборочно: результаты, scope и аудит.

**Вклад и результат.** Human-supervised агенты формализуют quantum soundness low individual-degree test: **63 дня, 126367 строк Lean**. Работа разбирает statement drift, межмодульную композицию и проверки proof debt.

**Границы вывода.** Это ключевая теорема, лежащая в основе MIP*=RE, **не формализация всего MIP*=RE**. Описанные исправления и вмешательства людей — часть результата, а не несущественная деталь.

</details>

<a name="f28"></a>

<details>
<summary><strong>F28 · AutoIP</strong> · 2026</summary>

**[Formalizing inverse problems in the age of AI: possibilities, pitfalls, and an invitation](https://arxiv.org/abs/2611.06962v1)**

**Источник и охват:** [2611.06962v1](https://arxiv.org/abs/2611.06962v1) · Паспорт; work in progress.

**Вклад и результат.** Ноябрьская Lean-библиотека линейной regularization theory и необходимого functional analysis. Организация review вокруг сравнения формальных statements с математическим источником.

**Границы вывода.** Work in progress; заявления о textbook errors требуют чтения конкретной постановки. Наличие формальной библиотеки не означает полную проверку любой численной реализации inverse solver.

</details>

<a name="f29"></a>

<details>
<summary><strong>F29 · Safe Autoformalization</strong> · 2026</summary>

**[Safe Autoformalization: Sufficiency and Necessity with Entailment Graphs](https://arxiv.org/html/2611.31571v1)**

**Источник и охват:** [2611.31571v1](https://arxiv.org/html/2611.31571v1) · Выборочно: постановка и фрагменты §7.

**Вклад и результат.** **23 ноября**: entailment graph строит sufficient/necessary frontiers вместо выбора одной «похожей» формулы. Теоретические результаты проверены в Lean; в expert-adjudicated AWS study safe outcomes получены в **20/20** случаях.

**Границы вывода.** Гарантия зависит от **soundness entailment oracle**. Двадцать случаев не доказывают, что обычный LLM oracle всегда sound; это смежная задача формализации спецификаций, не новый Lean math prover.

</details>

<a name="quality"></a>

### 04 · Качество, retrieval и инженерия доказательств

**F30–F36 · 7 работ** · [Карта каталога](#atlas)

<a name="f30"></a>

<details>
<summary><strong>F30 · Faults in Our Formal Benchmarking</strong> · 2026</summary>

**[Faults in Our Formal Benchmarking: Dataset Defects and Evaluation Failures in Lean Theorem Proving](https://arxiv.org/html/2606.29493v1)**

**Источник и охват:** [2606.29493](https://arxiv.org/html/2606.29493v1) · Паспорт и оглавление классификации ошибок.

**Вклад и результат.** Систематизирует missing hypotheses, неверные domains/types, vacuity, version drift и evaluation loopholes. Дефекты могут **как завышать, так и занижать** reported prover score.

**Границы вывода.** Наличие kernel-checked proof не удостоверяет корректность исходного benchmark item. Native evaluation и добавленные axioms меняют границу доверия; режим проверки нужно описывать явно.

</details>

<a name="f31"></a>

<details>
<summary><strong>F31 · LeanReviewBench</strong> · 2026</summary>

**[LeanReviewBench: Semantic Alignment Review in Mathematical Lean Projects](https://arxiv.org/abs/2611.30361v1)**

**Источник и охват:** [2611.30361v1](https://arxiv.org/abs/2611.30361v1) · Паспорт.

**Вклад и результат.** **23 ноября**: **197 versioned inputs из 18 проектов**, 87 aligned / 110 misaligned. Оценивается соответствие informal target формальным declarations с dependency context. Лучший reported result: accuracy **0.827**, F1 **0.844**.

**Границы вывода.** Это качество semantic review против reference judgments, не вероятность корректности proof kernel. Часть construction использует модельные annotations и human review; нельзя считать метку безошибочной аксиомой.

</details>

<a name="f32"></a>

<details>
<summary><strong>F32 · LeanSearch v2</strong> · 2026</summary>

**[LeanSearch v2: Global Premise Retrieval for Lean 4 Theorem Proving](https://arxiv.org/abs/2605.13137v2)**

**Источник и охват:** [2605.13137v2](https://arxiv.org/abs/2605.13137v2) · Паспорт.

**Вклад и результат.** Поиск набора лемм для целого theorem через sketch–retrieve–reflect. На **69 queries** research-level Mathlib: **46.1%** premise groups в top-10; controlled downstream loop: proof success **20%** против **16%** next-best и **4%** без retrieval. [Сервис](https://leansearch.net/).

**Границы вывода.** Retrieval metrics и proof success измеряют разные этапы. Малый controlled test не задаёт общий solve rate mathlib.

</details>

<a name="f33"></a>

<details>
<summary><strong>F33 · Lean Finder</strong> · 2025</summary>

**[Lean Finder: Semantic Search for Mathlib That Understands User Intents](https://arxiv.org/abs/2510.15940v2)**

**Источник и охват:** [2510.15940v2](https://arxiv.org/abs/2510.15940v2) · Паспорт; обновлено 20 февраля 2026.

**Вклад и результат.** User-intent retrieval: embeddings обучаются на синтетических запросах, построенных с учётом реальных Lean discussions, и feedback. Поддерживаются informal statements и proof states. [Поиск](https://leanfinder.github.io/).

**Границы вывода.** Рост retrieval quality нельзя напрямую называть таким же приростом theorem proving. Год первого preprint — 2025, хотя используемая версия — 2026.

</details>

<a name="f34"></a>

<details>
<summary><strong>F34 · LeanExplore Bench</strong> · 2026</summary>

**[LeanExplore Bench: A Benchmark for Lean 4 Declaration Search](https://arxiv.org/abs/2612.00494v1)**

**Источник и охват:** [2612.00494v1](https://arxiv.org/abs/2612.00494v1) · Паспорт; submitted 30 ноября 2026.

**Вклад и результат.** Свежий benchmark: **3200 queries**, поровну names/keywords, natural language, formal statements/proof states, Zulip-derived questions. Сравнивает hosted engines, BM25 и development LeanExplore/Lumen.

**Границы вывода.** Declaration search не равен global premise-set retrieval. Идентификатор начинается с 2612, но submission date — 30 ноября; это не ошибка даты.

</details>

<a name="f35"></a>

<details>
<summary><strong>F35 · Lean proof refactoring agent</strong> · 2026</summary>

**[A Self-Hosted, Time-Budgeted Agent for Lean Proof Refactoring with an Open-Weight Model](https://arxiv.org/html/2611.41820v1)**

**Источник и охват:** [2611.41820v1](https://arxiv.org/html/2611.41820v1) · Выборочно: budget accounting и submitted run.

**Вклад и результат.** **30 ноября**: self-hosted агент на **4×A100 80GB**, open-weight backend без fine-tuning. Lean Refactor Arena, 60 final tasks, лимит 48 часов: reported **62.48% length reduction / 76.96% heartbeat reduction**, Combined **79.25**.

**Границы вывода.** Это сокращение и перенос существующих proofs, не открытие 60 новых теорем. 58/60 submitted proofs компилируются на всех перечисленных версиях; heartbeat не эквивалентен wall-clock времени.

</details>

<a name="f36"></a>

<details>
<summary><strong>F36 · TorchLean</strong> · 2026</summary>

**[TorchLean: Formalizing Neural Networks in Lean](https://arxiv.org/abs/2602.22631v2)**

**Источник и охват:** [2602.22631v2](https://arxiv.org/abs/2602.22631v2) · Паспорт.

**Вклад и результат.** Формализует neural networks как математические объекты и исполняемые программы: typed tensors, differentiation, bounds и certificate checking. В версии мая 2026 подробно описаны finite-precision semantics и runtime boundaries.

**Границы вывода.** Смежное направление verified ML. Формальные гарантии относятся к явно заданной семантике и интерфейсам; они не означают автоматической корректности произвольного PyTorch/CUDA стека.

</details>

<a name="surveys"></a>

### 05 · Обзоры и общая постановка

**F37–F40 · 4 работы** · [Карта каталога](#atlas)

<a name="f37"></a>

<details>
<summary><strong>F37 · Survey: Deep Learning for Theorem Proving</strong> · 2024</summary>

**[A Survey on Deep Learning for Theorem Proving](https://arxiv.org/abs/2404.09939v3)**

**Источник и охват:** [2404.09939v3](https://arxiv.org/abs/2404.09939v3) · Паспорт обзора.

**Вклад и результат.** Широкая таксономия: autoformalization, premise selection, proof steps, proof search, training data и evaluation. Подходит для восстановления истории методов до волны агентных систем.

**Границы вывода.** Не источник текущего SOTA: срез 2024 года.

</details>

<a name="f38"></a>

<details>
<summary><strong>F38 · Survey: Autoformalization</strong> · 2025</summary>

**[Autoformalization in the Era of Large Language Models: A Survey](https://arxiv.org/abs/2505.23486v2)**

**Источник и охват:** [2505.23486v2](https://arxiv.org/abs/2505.23486v2) · Паспорт обзора.

**Вклад и результат.** Autoformalization workflow от preprocessing и моделей до оценки; математические области, уровни сложности, доступные модели и datasets.

**Границы вывода.** Покрытие 2025 года не заменяет проверку новых project-level systems 2026.

</details>

<a name="f39"></a>

<details>
<summary><strong>F39 · Survey: From Solvers to Research</strong> · 2026</summary>

**[From Solvers to Research: LLM-Driven Formal Mathematics at the Research Frontier](https://arxiv.org/html/2607.07779v4)**

**Источник и охват:** [2607.07779v4](https://arxiv.org/html/2607.07779v4) · Выборочно: abstract и оглавление.

**Вклад и результат.** Версия **4 ноября 2026** связывает formal tasks, обучение, поиск, агентные workflows и research-scale проекты. Разделяет benchmark solving, formalization, novelty и expert review.

**Границы вывода.** Это обзор и навигатор. Числа конкретных систем в этом сборнике привязаны к их первичным публикациям, а не перенесены из сводной таблицы обзора.

</details>

<a name="f40"></a>

<details>
<summary><strong>F40 · Common Framework for Autoformalization</strong> · 2025</summary>

**[Towards a Common Framework for Autoformalization](https://arxiv.org/abs/2509.09810v3)**

**Источник и охват:** [2509.09810v3](https://arxiv.org/abs/2509.09810v3) · Паспорт обзора.

**Вклад и результат.** Объединяет взгляд на перевод informal input в formal representations в математике, reasoning, planning и knowledge representation; короткая версия — AAAI 2026.

**Границы вывода.** Широкое определение autoformalization не означает, что FOL translation, Lean math и program specification оцениваются одним metric.

</details>

<a name="beyond-lean"></a>

### 06 · За пределами Lean

**F41–F44 · 4 работы** · [Карта каталога](#atlas)

<a name="f41"></a>

<details>
<summary><strong>F41 · CoqGym / ASTactic</strong> · 2019</summary>

**[Learning to Prove Theorems via Interacting with Proof Assistants](https://arxiv.org/abs/1905.09381v1)**

**Источник и охват:** [Первичная публикация](https://arxiv.org/abs/1905.09381v1) · Паспорт.

**Вклад.** Среда взаимодействия с Coq: **71K human-written proofs из 123 проектов**, proof-state data и генерация tactics через ASTactic. Важный reference для обучения на настоящих projects за пределами Lean.

**Границы вывода.** Проверять splits по проектам и доступность library context; результаты CoqGym не сравниваются напрямую с Lean miniF2F.

</details>

<a name="f42"></a>

<details>
<summary><strong>F42 · Tactician</strong> · 2020</summary>

**[The Tactician (extended version): A Seamless, Interactive Tactic Learner and Prover for Coq](https://arxiv.org/abs/2008.00120v1)**

**Источник и охват:** [Первичная публикация](https://arxiv.org/abs/2008.00120v1) · Паспорт.

**Вклад.** Интерактивное обучение выбору tactics и proof search внутри Coq/Rocq. Позволяет использовать сведения о недавно написанных proofs.

**Границы вывода.** Online доступ к текущей библиотеке меняет условия оценки по сравнению с frozen offline моделью. [Официальная платформа](https://coq-tactician.github.io/publications/).

</details>

<a name="f43"></a>

<details>
<summary><strong>F43 · Graph2Tac</strong> · 2024</summary>

**[Graph2Tac: Online Representation Learning of Formal Math Concepts](https://proceedings.mlr.press/v235/blaauwbroek24a.html)**

**Источник и охват:** [Первичная публикация](https://proceedings.mlr.press/v235/blaauwbroek24a.html) · Паспорт.

**Вклад.** Graph-based representations definitions и online embeddings для новых mathematical concepts в Tactician. Работа важна для generalization на definitions, которых не было при training.

**Границы вывода.** Не следует объяснять эффект только размером LLM: здесь иной способ представления доказательной среды и адаптации. [Код](https://github.com/IBM/graph2tac).

</details>

<a name="f44"></a>

<details>
<summary><strong>F44 · HOList</strong> · 2019</summary>

**[HOList: An Environment for Machine Learning of Higher-Order Theorem Proving](https://arxiv.org/abs/1904.03241v3)**

**Источник и охват:** [Первичная публикация](https://arxiv.org/abs/1904.03241v3) · Паспорт.

**Вклад.** Среда для machine learning higher-order theorem proving на HOL Light. Дополняет Lean/Rocq environments и помогает изучать learned tactic guidance.

**Границы вывода.** Логика, библиотека и action space отличаются; «доказана доля целей» без названия среды малоинформативно.

</details>

<a name="latest"></a>

### 07 · Новые системы, данные и оценки 2026

**F45–F56 · 12 работ** · [Карта каталога](#atlas)

Здесь собраны недавние методы и важные дополнения к основной подборке. Для каждой численной оценки указаны ограничения; июньские работы включены как основа свежих систем, а не выданы за ноябрьские публикации.

<a name="f45"></a>

<details>
<summary><strong>F45 · AutoformBench</strong> · 2026</summary>

**[AutoformBench: A Lean Formalization Benchmark for Advanced Mathematics](https://arxiv.org/html/2611.33165v1)**

**Авторы:** Charles Arnal, Ahmad Rammal и соавторы. **Версия / релиз:** arXiv v1.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2611.33165v1) · Выборочно: §3–4 и фрагменты §5–7.

**Вклад и результат.** 341 рабочее окружение из 24 математических источников, вместе 1 155 проверяемых proof obligations. Нужно построить недостающую инфраструктуру, имея неформальное доказательство. При потолке 200 долларов на задачу GPT-6 Astra закрывает 281/341; Opus 5 — 211/341 в общем harness и 218/341 через Claude Code. Сдача проходит clean-room Comparator и Nanoda.

**Границы вывода.** Это длительные интерактивные запуски с фиксированными формулировками, а не pass@1 короткого ответа. Профиль инструментов и правила остановки влияют на результат. Число задач отличается от числа пропусков в доказательствах.

**Зачем читать.** Оценивать способность достраивать математическую библиотеку и сравнивать качество при заданном бюджете. [Данные и код](https://github.com/facebookresearch/autoformbench).

</details>

<a name="f46"></a>

<details>
<summary><strong>F46 · AnnalsChallenge</strong> · 2026</summary>

**[A dataset of formalised theorem statements from the Annals of Mathematics](https://arxiv.org/html/2610.18301v1)**

**Авторы:** Thomas Browning, Katerina Hristova и соавторы. **Версия / релиз:** v1 · 13 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.18301v1) · Выборочно: §1–2.1, §2.4–4.

**Вклад и результат.** 50 вручную формализованных statements главных теорем Annals за 2020 — середину 2026 из 207 рассмотренных статей. После ручной проверки выполнен AI audit: исправлены ошибки формализации и пропущенные предположения источников. По срезу 2 октября приняты community proofs для 40/50 задач.

**Границы вывода.** Датасет выпущен как набор утверждений без готовых proofs. Community standings не являются контролируемым сравнением моделей: бюджеты, помощь людей и доступ к исходным статьям различались. Простое statement может иметь очень глубокое доказательство.

**Зачем читать.** Увидеть, что Mathlib уже позволяет выразить, и где начинается недостаток определений. [Репозиторий](https://github.com/ImperialCollegeLondon/AnnalsChallenge).

</details>

<a name="f47"></a>

<details>
<summary><strong>F47 · Lea · математик управляет процессом</strong> · 2026</summary>

**[Lea: An Agent Backbone for Mathematician-Controlled Formalization in Lean](https://arxiv.org/html/2611.08849v1)**

**Авторы:** Shaswat Patel, Daniel Aarao Reis Arturi, Kevin Gomez и соавторы. **Версия / релиз:** v1 · 6 ноября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2611.08849v1) · Выборочно: введение, фрагменты §3, §4–5.

**Вклад и результат.** Общая инфраструктура для LeaChat и LeaOverleaf: сессии, blueprint, Lean tools и вмешательство математика во время работы. Формализация тождества Durfee square потребовала трёх сессий, 38 sub-agent invocations и 28 сообщений человека; одно вмешательство существенно исправило ошибочное направление.

**Границы вывода.** Один case study, без контролируемого сравнения с другими harness. Статус человеческого аудита отделён от машинной проверки и привязан к версии артефакта. Полученный код ещё требует редакторской работы для Mathlib.

**Зачем читать.** Проектировать инструменты совместной работы, в которых математик выбирает определения и структуру аргумента. [Открытый код](https://github.com/VIDA-NYU/Lea).

</details>

<a name="f48"></a>

<details>
<summary><strong>F48 · LeanMarathon</strong> · 2026</summary>

**[LeanMarathon: Toward Reliable AI Co-Mathematicians through Long-Horizon Lean Autoformalization](https://arxiv.org/html/2606.05400v1)**

**Авторы:** Yuanhe Zhang, Yuekai Sun, Taiji Suzuki, Jason D. Lee, Fanghui Liu. **Версия / релиз:** v1 · 3 июня.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2606.05400v1) · Выборочно: введение и начало §4.9; результаты по abstract.

**Вклад и результат.** Blueprint служит одновременно Lean skeleton, графом доказательства и общей памятью. Четыре роли строят, проверяют, доказывают и исправляют граф под CI. Авторы сообщают о семи target theorems из двух статей и 258 доказанных леммах/теоремах в трёх автономных запусках.

**Границы вывода.** Это формализация известных аргументов, не семь новых математических открытий. Отдельная неудачная попытка с unit-distance disproof выявляет зависимость от отсутствующей в Mathlib алгебраической теории. Небольшой набор проектов не даёт общей гарантии устойчивости.

**Зачем читать.** Разобрать организацию длинной работы и границы структурных проверок. [Код](https://github.com/YuanheZ/LeanMarathon).

</details>

<a name="f49"></a>

<details>
<summary><strong>F49 · daVinci-Prover</strong> · 2026</summary>

**[daVinci-Prover: Agent-Native Mid-Training for Formal Theorem Proving](https://arxiv.org/html/2611.16433v1)**

**Авторы:** Wenhong Zhu, Xuefeng Li и соавторы. **Версия / релиз:** v1 · 12 ноября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2611.16433v1) · Выборочно: введение и фрагменты §5.1–5.2.

**Вклад и результат.** 33,7 млрд токенов mid-training соединяют mathematical skill priors и интерактивные траектории; затем используется около 36 тыс. trajectories для SFT. На matched Qwen3-8B сравнении заявлен средний прирост 13,7 процентного пункта по miniF2F, FATE-M и ProofNet относительно SFT-only.

**Границы вывода.** Нельзя приписывать весь эффект RL: работа про mid-training, данные и SFT. Interactive pass@8 и whole-proof pass@32 расходуют ресурсы по-разному; близкое к насыщению miniF2F не доказывает перенос на исследовательские статьи.

**Зачем читать.** Строить training recipe, который учит пользоваться feedback и исправлять доказательство. [Код и материалы](https://github.com/GAIR-NLP/daVinci-prover).

</details>

<a name="f50"></a>

<details>
<summary><strong>F50 · mini-Lean-agent</strong> · 2026</summary>

**[Do Theorem Provers Need Theorem-Proving Agents? mini-Lean-agent: A Coding-Agent Baseline for Lean](https://arxiv.org/html/2610.17331v1)**

**Авторы:** Tomas Ortega, Simon Park, Ayush Khaitan и соавторы. **Версия / релиз:** v1 · 12 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.17331v1) · Выборочно: abstract и фрагменты §3–4.

**Вклад и результат.** Единственный видимый модели инструмент — bash; поиск, редактирование и вызов Lean выполняются через него, а финальный evaluator отделён. С Gemini 3.8 Flash при лимите 2 доллара на задачу получены 7/12 Putnam 2025 против 4/12 у AxProverBase. С Astra — 12/12 при средней стоимости вызовов модели 1,28 доллара.

**Границы вывода.** Средние фактические расходы не равны потолку: для сильных моделей задан лимит до 50 долларов и 24 активных часов на задачу. Всего 12 задач; результат не означает бесполезность специализированных инструментов во всех областях.

**Зачем читать.** Сравнивать новую агентную архитектуру с сильным минимальным baseline при одной модели.

</details>

<a name="f51"></a>

<details>
<summary><strong>F51 · EasyProver / Aegis</strong> · 2026</summary>

**[Scaling Lean Theorem Proving for Real-World Code Verification](https://arxiv.org/html/2610.38174v1)**

**Авторы:** Debargha Ganguly, Divya Raghunathan и соавторы. **Версия / релиз:** v1 · 28 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.38174v1) · Выборочно: abstract и фрагмент §4 о протоколе приёмки.

**Вклад и результат.** EasyProver соединяет рекурсивных агентов, отдельные контексты и parallel tactic probing. Заявлены 669/672 PutnamBench и 6/6 IMO 2026. Aegis переводит Rust через Aeneas: 2 045 пар программ, 11 533 candidate specifications. На выборке 2 000 statements доказаны 1 054 (52,7%) при 30 минутах на statement.

**Границы вывода.** Proof и refutation учитываются раздельно; отсутствие найденного counterexample не создаёт положительную метку. Непубличный training cutoff не исключает знакомства модели с неформальными олимпиадными решениями. Проверена конкретная спецификация программы, а не её полезность вообще.

**Зачем читать.** Связать formal mathematics с программами, машинной арифметикой и verification tasks.

</details>

<a name="f52"></a>

<details>
<summary><strong>F52 · FLMF · проверять смысл перевода</strong> · 2026</summary>

**[Beyond LLM Judge: Mechanical Verification for Agentic Autoformalization](https://arxiv.org/html/2610.20573v2)**

**Авторы:** Anna Mei, Michael R. Douglas. **Версия / релиз:** v2 · 21 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.20573v2) · Выборочно: введение, описание pipeline и проверок.

**Вклад и результат.** Extract–Verify–Prove pipeline строит частичную Lean-версию NIST DLMF. Semantic review дополняется численными тестами и vacuity checks: можно обнаружить неверную область определения или теорему, ставшую пустой из-за условий. На трёх размеченных наборах авторы получают наименьшую долю ошибочно принятых statements среди сравниваемых методов.

**Границы вывода.** Numerical checks помогают опровергать перевод на примерах, но не доказывают его эквивалентность исходному тексту. «Частичная формализация DLMF» не означает готовность всей библиотеки; proof status и fidelity status различаются.

**Зачем читать.** Проверять специальные функции, знаки, ветви и предположения до запуска дорогого prover. [Код и release](https://github.com/annamei1/FLMF-Ch7ErrFunc-Release).

</details>

<a name="f53"></a>

<details>
<summary><strong>F53 · Maestro</strong> · 2026</summary>

**[Maestro: Agentic Formal Proof Development by Coordination](https://arxiv.org/html/2610.25920v2)**

**Авторы:** Haoyu Li, Zeren Shui, Yuhao Zhang и соавторы. **Версия / релиз:** v2 · 27 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.25920v2) · Выборочно: abstract и фрагменты §4.1–4.2.

**Вклад и результат.** Coordinator получает объяснения неудач, меняет глобальный план и может отзывать целое ошибочное поддерево. На 48 задачах июньского arXivLean с Opus 5 получены 34 доказательства против 19 у native coding agent. Работа охватывает семь математических и три software benchmarks.

**Границы вывода.** Сравнение с опубликованными системами использует разные модели, версии и бюджеты; сами авторы называют его контекстом, а не controlled comparison. Успех определяется фиксированным target, а обнаруженная ложная формулировка должна отражаться отдельно от доказанной.

**Зачем читать.** Изучить recovery от неверной декомпозиции и глобальную координацию поиска.

</details>

<a name="f54"></a>

<details>
<summary><strong>F54 · IneqAgent</strong> · 2026</summary>

**[IneqAgent: Agentic Inequality Proving in Lean with Symbolic Computation](https://arxiv.org/html/2610.20681v1)**

**Авторы:** Gaolei He, Jinhui Li, Ruobing Zuo, Xia Zeng, Zhengfeng Yang. **Версия / релиз:** v1 · 14 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.20681v1) · Выборочно: abstract и фрагменты протокола оценки / приложения D.

**Вклад и результат.** LLM и lemma-level MCTS выбирают переформулировки и symbolic backends: SOS, Bernstein, successive difference substitution. Точные certificates превращаются в Lean proofs. С DeepSeek-V4-Flash решены 175/186 задач четырёх наборов (94,09%). Заявлены также результаты для конкретных размерностей матричных conjectures.

**Границы вывода.** Лимит — два часа на задачу, Lean/Mathlib 4.30.0; исходный target сохраняется, sorry/admit не разрешены. Это доменная система для неравенств; результат для размерностей четыре и пять нельзя переносить на все размерности.

**Зачем читать.** Понять продуктивное разделение задач между языковой моделью и точным символическим вычислением.

</details>

<a name="f55"></a>

<details>
<summary><strong>F55 · LeanPRM</strong> · 2026</summary>

**[LeanPRM: Lean-Grounded Process Supervision for Natural Language Proof Verification](https://arxiv.org/html/2610.17697v1)**

**Авторы:** Rodney Lafuente-Mercado, Salman Rahman и соавторы. **Версия / релиз:** v1 · 13 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.17697v1) · Выборочно: введение, §2.1–2.2 и приложение B.

**Вклад и результат.** 10 634 пары proofs и 152 005 меток шагов без human annotation. Lean проверяет формальные шаги, модель отделяет mathematical errors от ошибок перевода. Qwen3-4B достигает 74,7% exact step-label accuracy на 200 proofs против 48,2% до обучения и 60,3% после PRM800K.

**Границы вывода.** Проверяющая модель после обучения читает prose: это не kernel certificate её вердикта. В приложении B раскрыта одна positive training proof с явным sorry; transitive dependencies не проверялись. Метки опираются и на model-based alignment, поэтому слово Lean-grounded не означает безошибочную разметку.

**Зачем читать.** Использовать formal feedback для обучения reward/verifier models, сохраняя аудит качества меток. [Проект](https://rlafuente.com/lean-prm).

</details>

<a name="f56"></a>

<details>
<summary><strong>F56 · Cost–quality routing</strong> · 2026</summary>

**[Optimizing the Cost-Quality Tradeoff of Agentic Theorem Provers in Lean](https://arxiv.org/html/2606.04883v4)**

**Авторы:** Kári Rögnvaldsson, Chenhao Sun, Jasper Dekoninck, Martin Vechev. **Версия / релиз:** v4 · 26 ноября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2606.04883v4) · Выборочно: abstract, §4.1 и фрагменты приложения A.

**Вклад и результат.** Control plane решает, продолжать ли попытки для текущей леммы или сменить decomposition. В редакции 26 ноября заявлено снижение стоимости на 28,2% при сохранении качества относительно fixed-step baseline.

**Границы вывода.** Основной эксперимент симулирует routing по заранее сгенерированным попыткам: 85 отобранных Putnam-задач разделены на 42 train и 43 test. Это не экономия на всём PutnamBench и не прямое измерение универсального live agent. В transfer experiment стоимость закрытой decomposition-модели исключена из SFLOPs.

**Зачем читать.** Различать улучшение решающей модели и более разумное распределение вычислений. [Код](https://github.com/eth-sri/optimizing-lean-agents).

</details>

<a name="millennium-papers"></a>

### 08 · Навье—Стокс и Риман: статьи, артефакты и проверка

**F57–F64 · 8 материалов** · [Введение: Навье—Стокс](#navier-stokes) · [Введение: Риман](#riemann) · [Карта каталога](#atlas)

Это смешанная полка: статьи, авторские releases, proof repositories и независимые журналы проверки. Их типы явно указаны; количество карточек не равно количеству рецензируемых статей.

<a name="f57"></a>

<details>
<summary><strong>F57 · Навье—Стокс · forced blow-up</strong> · 2026</summary>

**[On the Navier–Stokes Millennium Prize Problem](https://openai.com/index/navier-stokes-solution/)**

**Авторы:** OpenAI. **Версия / релиз:** 8 сентября.

**Источник и охват:** [Первоисточник](https://openai.com/index/navier-stokes-solution/) · Официальный отчёт: постановка, результат и описание поиска; README артефакта.

**Вклад и результат.** OpenAI объявила о finite-time blow-up трёхмерного течения со специально построенной гладкой внешней силой и конечной энергией. Выпущены математический текст и Lean-код; авторы связывают результат с альтернативами C/D Clay. Отдельно заявлен unforced Euler result.

**Границы вывода.** Forced Navier–Stokes и unforced Euler — разные уравнения. Публичный анонс не равен присуждению Millennium Prize; о соответствии математического текста формализации см. F58. Локальной проверки артефакта здесь нет.

**Зачем читать.** Разобрать связку открытия, формализации и внешней экспертизы. [Введение и статус](#navier-stokes). [Lean certificates](https://github.com/openai/NavierStokesAndEuler).

</details>

<a name="f58"></a>

<details>
<summary><strong>F58 · Навье—Стокс · lost in translation</strong> · 2026</summary>

**[Navier-Stokes lost in translation: Why Lean verification of AI autoformalisation does not guarantee correct natural language proofs](https://arxiv.org/html/2610.08144v1)**

**Авторы:** Alexander Bastounis, Fabian Circelli, Anders C. Hansen. **Версия / релиз:** v1 · 6 октября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2610.08144v1) · Выборочно: §1 и фрагменты §3.1–3.2.

**Вклад и результат.** Авторы сопоставляют текст и Lean на commit f9e8bc5: в оценке Lemma 8.6 формализация требует m+5 входных производных вместо m+4 в статье; pressure-flux estimate тоже имеет другую форму и аргумент. Это конкретные примеры расхождения prose и formal proof.

**Границы вывода.** Найденное расхождение само по себе не опровергает headline theorem и не доказывает ошибочность всего Lean-развития. Логические ограничения произвольного faithful translation нельзя превращать в запрет проверять конкретный перевод.

**Зачем читать.** Видеть разницу между доказанной теоремой и формализацией именно опубликованного аргумента.

</details>

<a name="f59"></a>

<details>
<summary><strong>F59 · Навье—Стокс · unforced claim</strong> · 2026</summary>

**[Finite-time blow-up for the Navier–Stokes equations](https://github.com/tristanbuckmaster/navier-stokes)**

**Авторы:** Levent Alpöge, Tristan Buckmaster. **Версия / релиз:** manuscript от 20 ноября; README проверен 2 декабря.

**Источник и охват:** [Первоисточник](https://github.com/tristanbuckmaster/navier-stokes) · Авторский проект: README и lean/README; математический текст целиком не прочитан.

**Вклад и результат.** Alpöge и Buckmaster выпустили manuscript и Lean development о blow-up без внешней силы. Доказательство организовано через similarity profile и certificate conditions. README описывает около 2 270 файлов / 600 тыс. строк.

**Границы вывода.** В проверенном release отсутствуют численные данные сертификата и interval-arithmetic computation, подтверждающее его условия; вычисление находится вне Lean. README также сообщает, что пакет после патча 20 ноября при сборке release не пересобирали. Это незавершённая публичная цепочка проверки.

**Зачем читать.** Изучать устройство computer-assisted proof и точно отделять «условия сертификата в Lean» от «найден и проверен сам сертификат». [Подробности](#ns-unforced).

</details>

<a name="f60"></a>

<details>
<summary><strong>F60 · Навье—Стокс · граница по forcing</strong> · 2026</summary>

**[Regularity of asymptotically axisymmetric solutions to the 3D Navier-Stokes equations with analytic forcing](https://arxiv.org/html/2609.20803v2)**

**Авторы:** Peter Constantin, Mihaela Ignatova, Vlad Vicol. **Версия / релиз:** v2 · 29 сентября.

**Источник и охват:** [Первоисточник](https://arxiv.org/html/2609.20803v2) · Выборочно: введение, abstract и Remark 1.2.

**Вклад и результат.** При определённых anisotropic Type II bounds, точной axisymmetry в сжимающемся ядре и пространственно-аналитической силе с нужным C²-контролем доказывается регулярность в предполагаемой сингулярной точке. Получается ограничение на класс сил для конкретного blow-up механизма.

**Границы вывода.** Это условный PDE-результат, не общая теорема регулярности для 3D Navier–Stokes и не опровержение smooth forced construction: её cutoff-сила не удовлетворяет условию аналитичности. Эти предположения нельзя автоматически приписать ноябрьскому unforced проекту.

**Зачем читать.** Понять, почему smooth, analytic и zero forcing математически различаются. [Отдельная формализация CIVAxisymmetric](https://github.com/scottnarmstrong/CIVAxisymmetric).

</details>

<a name="f61"></a>

<details>
<summary><strong>F61 · Риман · оригинальная формализация и аудит</strong> · 2026</summary>

**[Verification files for the Lean proof of the Riemann Hypothesis](https://math.mit.edu/~drew/grh/)**

**Авторы:** Andrew V. Sutherland; исходный proof — Levent Alpöge с Claude. **Версия / релиз:** proof 20 ноября; журнал обновлён 27 ноября.

**Источник и охват:** [Первоисточник](https://math.mit.edu/~drew/grh/) · Первичный журнал проверки: summary, criteria и результаты checker runs.

**Вклад и результат.** Журнал Andrew Sutherland документирует сборку оригинального Alpöge–Claude development, проверку аксиом пяти headline theorems, сопоставление с независимым Mathlib challenge и replay/export checks несколькими kernels. Указаны команды, commits, логи и исключения совместимости.

**Границы вывода.** Это журнал проверки артефакта, а не conventional mathematical paper. Проверка составителем сборника не воспроизводилась. GRH в этом проекте относится к Dirichlet L-functions, а не ко всем возможным L-functions.

**Зачем читать.** Увидеть, как проверяется громкое математическое утверждение за пределами одного успешного lake build.

</details>

<a name="f62"></a>

<details>
<summary><strong>F62 · Риман · короткая версия</strong> · 2026</summary>

**[GRH for Dirichlet L-functions, in Lean 4](https://github.com/lsernau/grh-lean)**

**Авторы:** Luke Sernau, коллеги Anthropic и Claude. **Версия / релиз:** 25 ноября · commit 72fead10.

**Источник и охват:** [Первоисточник](https://github.com/lsernau/grh-lean) · Авторский README и summary независимого MIT verification record.

**Вклад и результат.** Luke Sernau с коллегами и Claude переписал доказательство в двух изданиях: около 300 тыс. строк кода readable и 76 тыс. compact. Оба доказывают те же пять headline statements. В MIT record описаны successful builds, axiom checks и sandboxed Comparator с external checkers.

**Границы вывода.** 76 тыс. — число строк кода без blank/comment, а не полный физический line count. Две редакции имеют разные resource requirements; меньший размер не означает автоматически простое математическое изложение. Сам README называет код research artifact.

**Зачем читать.** Сравнить проверяемость, читаемость и стоимость инженерного сокращения доказательства. [Независимые журналы](https://math.mit.edu/~drew/shortgrh/).

</details>

<a name="f63"></a>

<details>
<summary><strong>F63 · Риман / Dirichlet GRH · письменное доказательство</strong> · 2026</summary>

**[On a complete written proof of the Generalized Riemann Hypothesis for Dirichlet L-Functions](https://arxiv.org/abs/2611.38136v2)**

**Авторы:** Baiying Liu. **Версия / релиз:** v2 · 1 декабря; v1 · 27 ноября.

**Источник и охват:** [Первоисточник](https://arxiv.org/abs/2611.38136v2) · Паспорт; HTML полной статьи недоступен.

**Вклад и результат.** Baiying Liu публикует conventional written account по сокращённой конструкции Sernau. Редакция 1 декабря расширяет первоначальную RH-версию на Dirichlet GRH; автор заявляет изложение через существующую математическую литературу, без обращения к Lean formalization.

**Границы вывода.** Заявленная полнота — утверждение автора препринта. В этом сборнике проверен abstract и история версий; доказательство статьи целиком не разобрано, независимое рецензирование здесь не установлено. Новая письменная версия не заменяет проверку соответствия формальному артефакту.

**Зачем читать.** Найти самый свежий письменный источник и отличить его статус от статуса Lean proof.

</details>

<a name="f64"></a>

<details>
<summary><strong>F64 · Риман · учебные реконструкции</strong> · 2026</summary>

**[Alpöge/Claude proof of the Generalized Riemann Hypothesis](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/)**

**Авторы:** Michael Rubinstein, с помощью Claude, Codex и Gemini. **Версия / релиз:** outline v1.5 · 27 ноября; guide v2 · 22 ноября.

**Источник и охват:** [Первоисточник](https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/) · Авторская страница: описания двух guides и разделы verification; тексты guides целиком не прочитаны.

**Вклад и результат.** Michael Rubinstein предлагает 45-страничный outline сокращённой версии и 265-страничный guide оригинальной RH-конструкции. Страница явно называет недописанные места: три основные теоремы outline только сформулированы/намечены; длинный текст сводит ключевую оценку к 13 hypotheses.

**Границы вывода.** Это work in progress, не два законченных независимых доказательства. Проверка Lean и дописывание readable argument имеют разные журналы и даты. Guides полезны именно с пониманием их оставшихся зависимостей.

**Зачем читать.** Выбрать материал для входа в математику доказательства и не принять roadmap за полный proof.

</details>

---

<a name="benchmarks"></a>

## 04 · Бенчмарки и данные

[Карта тем](#atlas) · [Навигация](#top)

### Задачи для доказчиков

<a name="b01"></a>

**B01 · miniF2F.** Кросс-системные олимпиадные statements; типичный Lean test split — **244 задачи**, отдельно validation. Это общий стартовый тест, но известные задачи, разные порты и очень большие sampling budgets ограничивают его диагностическую силу. Указывать Lean 3/4, fork/commit и исправления формулировок. [Оригинальный репозиторий](https://github.com/openai/miniF2F).

<a name="b02"></a>

**B02 · PutnamBench.** Более сложная университетская олимпиадная математика. В проверенном README: **672 Lean 4 / 640 Isabelle / 412 Coq**. Старые статьи используют иные наборы, включая 658 Lean задач. Число решённых задач нужно делить на denominator именно своего snapshot. Putnam 2025 из 12 задач — отдельная оценка. [Репозиторий и статистика](https://github.com/trishullab/PutnamBench).

<a name="b03"></a>

**B03 · ProofNet.** **371** тройка: informal statement, informal proof и формальное утверждение; исходная версия — **Lean 3**. Анализ, алгебра, линейная алгебра и топология. Полезен для autoformalization и proving; современные Lean 4 ports надо называть явно. [Статья](https://arxiv.org/abs/2302.12433v1).

<a name="b04"></a>

**B04 · FormalMATH.** **5560 Lean 4 problems**, от олимпиад до undergraduate mathematics; human-in-the-loop формализация и semantic/disproof filtering. Число **16.46%** из публикации 2025 года — исторический baseline при её sampling budget, а не текущий максимум 2026 года. [Статья](https://arxiv.org/abs/2505.02735v1).

<a name="b05"></a>

**B05 · CombiBench.** **100 комбинаторных задач с Lean 4 formalizations** и informal statements. Исправление старого описания: это не исключительно неформальный reasoning benchmark. Нужно различать proof-based и fill-in-the-blank задачи. [Статья](https://arxiv.org/abs/2505.03171).

<a name="b06"></a>

**B06 · FATE.** Алгебраические задачи: FATE-H и FATE-X на graduate/PhD уровне, с собственными определениями и контекстом. Позволяет проверять теории, слабее представленные школьными олимпиадами. Учитывать варианты M/H/X и доступность исходного контекста. [Официальный репозиторий](https://github.com/frenzymath/FATE).

<a name="b07"></a>

**B07 · FormalProofBench, 2026.** **200** задач advanced undergraduate/graduate уровня, восемь направлений, включая probability, functional analysis, algebraic geometry и logic. Даёт natural-language problem и Lean statement; проверяет agentic proof construction, retrieval, latency и cost. Включает вторичную human review formalizations. [Статья, §3–5](https://arxiv.org/html/2603.26996v1).

<a name="b08"></a>

**B08 · ArXivLean, апрель 2026.** Первый выпуск — **41 research statement из мартовских arXiv-статей**, с авторской проверкой формализации. Сообщённый лучший результат первого выпуска — **17.1%**; это маленький и конкретный срез, а не текущая граница способностей всех систем. [Benchmark и условия](https://matharena.ai/arxivlean/).

<a name="b09"></a>

**B09 · MathAdv, август–октябрь 2026.** **13 математических областей**; совместно проверяет formal proof, знание, informal reasoning и устойчивость к expert-crafted reformulations. Диагностирует причины провала, которые скрывает aggregate solve rate. [Статья, v3](https://arxiv.org/abs/2608.25449v3).

<a name="b10"></a>

**B10 · LeanReviewBench, ноябрь 2026.** Review соответствия исходной математике на уровне проекта: **197 inputs / 18 проектов**. Это complement к proof benchmarks: система может отлично закрывать goals и плохо обнаруживать неверные definitions. [Карточка F31](#f31), [первичная статья](https://arxiv.org/abs/2611.30361v1).

<a name="b11"></a>

**B11 · LeanExplore Bench, конец ноября 2026.** **3200 queries** четырёх типов; оценивает declaration search. Это retrieval dataset, а не корпус 3200 новых математических proofs. [Карточка F34](#f34).

<a name="b12"></a>

**B12 · MiniF2F-ALF, 2026.** Варианты formal statements из [Pythagoras-Prover](#f19) проверяют чувствительность к изменениям поверхностной формы. Полезен вместе с исходным miniF2F; сам по себе mutation test не устанавливает отсутствие contamination в training data. [Статья и Appendix B–D](https://arxiv.org/html/2606.12594v1).

<a name="b13"></a>

**B13 · FVAPPS.** Совмещает генерацию программ и доказательство спецификаций в Lean: **4715 samples**, включая **1083 curated**. Отличается от проверки программы unit tests: требуется доказать явно заданные свойства. При этом качество спецификации остаётся отдельным вопросом. [Proving the Coding Interview](https://arxiv.org/abs/2502.05714v1).

<a name="b14"></a>

**B14 · AutoformBench.** 341 workspaces / 1 155 obligations из 24 источников, с informal proofs и недостающей формальной инфраструктурой. Budget-conditioned evaluation, изоляция grading и проверка исходных definitions. [Статья и условия](#f45), [данные](https://github.com/facebookresearch/autoformbench).

<a name="b15"></a>

**B15 · AnnalsChallenge.** 50 human-written statements из современной research mathematics. Community submissions и контролируемый запуск одной системы — разные виды evidence; фиксировать дату standings и участие человека. [Статья](#f46), [репозиторий](https://github.com/ImperialCollegeLondon/AnnalsChallenge).

<a name="b16"></a>

**B16 · Aegis.** 2 045 Rust–Lean pairs и 11 533 candidate specifications; на sampled 2 000 statements измеряется proof completion с 30-минутным лимитом. Обязательства включают overflow, loops и explicit failure, поэтому результаты не сопоставимы напрямую с олимпиадами. [Метод и ограничения](#f51).

### Корпуса для обучения и формализованные утверждения

- **LeanDojo data / mathlib extraction.** Proof states, tactics, dependency/premise information; обязательно избегать утечки test theorem и его близких зависимостей. [Статья](https://arxiv.org/abs/2306.15626v2), [инструмент](https://github.com/lean-dojo/LeanDojo).
- **Lean Workbook.** Синтетически полученные Lean statements из natural-language problems. Удобен как training source; синтаксическая валидность и достоверность informal/formal alignment — отдельные признаки качества. [Статья, v3](https://arxiv.org/abs/2406.03847v3).
- **Proof-Pile-2.** Mathematical pretraining corpus из [Llemma](#f06); не следует считать все его тексты формально проверенными доказательствами.
- **OptPaper-20.** Исправленные paper-level projects из [Paper2Lean](#f26), с shared foundation library; число строк не измеряет количество независимых новых теорем.
- **Formal Conjectures.** Формальные statements открытых задач и гипотез; источник целей для theorem discovery. Наличие statement не означает, что conjecture истинна или уже доказана. [Официальный репозиторий](https://github.com/google-deepmind/formal_conjectures).

---

<a name="libraries"></a>

## 05 · Системы и математические библиотеки

[Карта тем](#atlas) · [Навигация](#top)

### Lean 4

**[Lean](https://lean-lang.org/)** — proof assistant и язык программирования на dependent type theory. Elaboration, tactics и внешние модели строят proof terms; kernel проверяет их тип. Mathlib — отдельная библиотека, а не сам kernel.

- **[mathlib4](https://github.com/leanprover-community/mathlib4)** — общая библиотека алгебры, анализа, топологии, теории чисел, комбинаторики и других областей. Основная опора большинства современных Lean provers. [Документация](https://leanprover-community.github.io/mathlib4_docs/).
- **[Lean Std](https://github.com/leanprover/lean4/tree/master/src/Std)** — стандартные структуры данных и инфраструктура Lean. Важно отличать от mathlib и внешних пакетов.
- **[Batteries](https://github.com/leanprover-community/batteries)** — расширенная библиотека для программирования и proof engineering; не замена математической библиотеке.
- **[CSLib](https://github.com/leanprover/cslib)** — Lean Computer Science Library: формальные основы информатики. Отдельное направление от чистой математики и от benchmark solutions.
- **[Physlib](https://github.com/leanprover-community/Physlib)** — формализация математических структур и результатов физики. Теорема относится к формализованной модели; соответствие физической реальности определяется её предпосылками.
- **[Formal Conjectures](https://github.com/google-deepmind/formal_conjectures)** — библиотека постановок задач; пригодна для поиска целей и проверки definitions.
- **[MATH-AI 2026 · accepted papers](https://mathai-2026.github.io/papers/)** — свежая подборка по mathematical reasoning; workshop запланирован на 12 декабря, поэтому принятие работы здесь не названо уже состоявшимся докладом.
- **[Reservoir](https://reservoir.lean-lang.org/)** — реестр Lean packages с build status и поддерживаемыми версиями. Особенно полезен для проверки совместимости, а не только популярности проекта.

**Версии имеют значение.** Статья, опубликованная библиотека и текущий mathlib могут требовать разных Lean releases. Сохранять `lean-toolchain`, `lake-manifest.json`, commit проекта и script проверки. Неудача сборки старого artifact на новом Lean не опровергает проверку на его исходном toolchain; успешная сборка чужого fork не удостоверяет исходный release.

**[FLMF](https://github.com/annamei1/FLMF-Ch7ErrFunc-Release)** — частичная autoformalization DLMF с отдельным учётом fidelity и proof status; не замена всей NIST DLMF. См. [F52](#f52).

### Rocq, ранее Coq

**[Rocq Prover](https://rocq-prover.org/)** — актуальное имя Coq Proof Assistant. В старых статьях и названиях пакетов Coq остаётся корректным историческим обозначением. Экосистема основана на dependent types и inductive constructions; включает математику и verification программ.

- **[Mathematical Components / MathComp](https://github.com/math-comp/math-comp)** — reusable formal mathematics с SSReflect; особенно важна для конечных структур и алгебры.
- **[MathComp Analysis](https://github.com/math-comp/analysis)** — analysis library в экосистеме MathComp: topology, measure/integration и смежные построения.
- **[UniMath](https://github.com/UniMath/UniMath)** — математика с univalent point of view, в том числе category theory. Логические основания и допущения отличаются от классического Lean workflow.
- **[CoqHammer](https://github.com/lukaszcz/coqhammer)** — premise selection, автоматический поиск и reconstruction proofs для Rocq. Это средство автоматизации, не отдельная математическая библиотека.

### Isabelle, HOL, Metamath, Mizar, Agda

- **[Isabelle / AFP](https://isa-afp.org/)** — Isabelle/HOL и Archive of Formal Proofs. AFP организован как рецензируемый архив: mathematics, algorithms, languages и verification. Sledgehammer соединяет premise selection с внешними ATP и proof reconstruction. [Официальные руководства Isabelle](https://isabelle.in.tum.de/documentation.html).
- **[HOL Light](https://hol-light.github.io/)** — небольшой HOL kernel и развитые библиотеки real/complex analysis, geometry и других направлений. Исторически важен для Flyspeck; не основан на dependent type theory Lean.
- **[Metamath](https://us.metamath.org/)** — простой язык аксиом и доказательств, с несколькими независимо реализованными checkers. `set.mm` — крупная база на основе set theory; использовалась в GPT-f.
- **[Mizar / MML](https://mizar.uwb.edu.pl/)** — set-theoretic formal mathematics и библиотека Mizar Mathematical Library; другой стиль формальных текстов и корпус для premise selection.
- **[Agda](https://agda.readthedocs.io/en/latest/) / [Cubical library](https://github.com/agda/cubical)** — dependent type theory, constructive mathematics и cubical/univalent developments. Нельзя механически переносить classical-axiom assumptions из Lean.

---

<a name="tools"></a>

## 06 · Инструменты и проверка артефактов

[Карта тем](#atlas) · [Навигация](#top)

### Взаимодействие модели с Lean

- **[LeanDojo](https://github.com/lean-dojo/LeanDojo)** — extraction datasets, proof states и programmatic tactic interaction. Полезен для training/retrieval experiments.
- **[Pantograph / PyPantograph](https://github.com/stanford-centaur/PyPantograph)** — machine-to-machine interface для Lean 4 и управления proof goals. Подходит для собственного search loop.
- **[LeanInteract](https://github.com/augustepoiroux/LeanInteract)** — Python interface для команд, диагностики и proof-state interaction.
- **[Lean REPL](https://github.com/leanprover-community/repl)** — структурированный обмен с Lean, включая errors и sorries. REPL response — наблюдение инструмента; итоговое доказательство нужно проверять отдельно.
- **[lean-lsp-mcp](https://github.com/oOo0oOo/lean-lsp-mcp)** — доступ coding agents к Lean language server, diagnostics, goals и поиску. MCP — интерфейс, а не новый proof kernel.
- **[Numina-Lean-Agent](https://github.com/project-numina/numina-lean-agent)** и **[OpenProver](https://github.com/kripner/OpenProver)** — готовые scaffolds для agentic/human-guided экспериментов.
- **[Lean Copilot](https://github.com/lean-dojo/LeanCopilot)** — LLM suggestions, поиск и proof assistance внутри Lean. В отличие от автономного batch prover, рассчитан и на интерактивную работу.

- **[Lea](https://github.com/VIDA-NYU/Lea)** — общий backend для интерактивного доказательства в чате и Overleaf, с человеком внутри процесса; [F47](#f47).
- **[LeanMarathon](https://github.com/YuanheZ/LeanMarathon)** — длительная работа с evolving blueprint и CI; [F48](#f48).
- **[Cost–quality routing](https://github.com/eth-sri/optimizing-lean-agents)** — реализация распределения попыток и смены decomposition; [F56](#f56).

### Retrieval и детерминированная автоматизация

- **[LeanSearch](https://leansearch.net/)** и **[Lean Finder](https://leanfinder.github.io/)** — natural-language / semantic theorem retrieval. Для оценки смотреть [F32–F34](#f32), не только демонстрации интерфейса.
- **[Aesop](https://github.com/leanprover-community/aesop)** — rule-based proof search в Lean 4; не LLM, полезный baseline и компонент агентного prover.
- **[Duper](https://github.com/leanprover-community/duper)** — proof-producing superposition prover в Lean. Сочетает сильную автоматизацию с реконструкцией проверяемого доказательства.
- **`simp`, `aesop`, `omega`, `ring`, `linarith`, `nlinarith`, `norm_num`, `grind`** — разные способы закрывать стандартные классы целей. Успех LLM с такими tactics оценивает и её выбор библиотечного инструмента, а не только построение нового математического аргумента. [Справочник mathlib](https://leanprover-community.github.io/mathlib4_docs/), [Lean Reference](https://lean-lang.org/doc/reference/latest/).

### Классические ATP и SMT: полезные компоненты и baselines

- **[Vampire](https://vprover.github.io/)** и **[E](https://www.eprover.org/)** — saturation/superposition theorem provers. Их вклад в автоматизацию существует независимо от LLM; learned premise/strategy selection может дополнять основной solver.
- **[Z3](https://github.com/Z3Prover/z3)** и **[cvc5](https://cvc5.github.io/)** — SMT solvers для фоновых теорий и verification obligations. Solver verdict и reconstructed proof в целевом assistant — разные уровни доверия.
- **[HOL4](https://hol-theorem-prover.org/)** — отдельная HOL-система с развитой историей verification; не путать с HOL Light.
- **[PISA](https://albertqjiang.github.io/Portal-to-ISAbelle/)** — extraction и programmatic interaction с Isabelle для ML/proof-search workflows.
- **[Tactician](https://coq-tactician.github.io/publications/) / [Graph2Tac](https://github.com/IBM/graph2tac)** — интерактивная learned automation в Rocq/Coq; см. [F42](#f42) и [F43](#f43).

### Проекты, интерфейсы и review

- **[Lean Blueprint](https://github.com/PatrickMassot/leanblueprint)** — LaTeX/web blueprint с графом зависимостей и связью с Lean declarations. Помогает согласовать informal plan и actual code. Не означает, что каждый нарисованный узел уже доказан.
- **[ProofWidgets4](https://github.com/leanprover-community/ProofWidgets4)** — интерактивные visual widgets в Lean. Для просмотра и взаимодействия, а не замены kernel checking.
- **[Comparator](https://github.com/leanprover/comparator)** — сравнение solution с независимым challenge statement, контроль permitted axioms и replay proof environment; поддерживает external kernels. Проверки зависят от заявленных assumptions инструмента.
- **[lean4checker](https://github.com/leanprover/lean4checker)** — replay declarations через Lean kernel. Не заменяет сравнение statement с исходной математикой и не является независимой реализацией kernel.
- **Независимые checkers.** Для больших artifacts полезно проверять inert proof export несколькими реализациями. Пример документированного применения Lean, `con-leche`, `con-ron` и сторонних checkers — [отчёт Lean/Mathlib по RH](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/). Их версии и assumptions важнее самого количества названий.

---

<a name="projects"></a>

## 07 · Крупные формализации и research artifacts

[Карта тем](#atlas) · [Навигация](#top)

Здесь различаются **формализация известного результата**, **новая исследовательская теорема** и **коллекция outputs разного статуса**. Число строк — масштаб инженерного артефакта, а не мера математической глубины.

### Fermat’s Last Theorem · сентябрь 2026

Anthropic сообщает о **11-дневной** работе Claude и примерно **13 млн строк Lean** для end-to-end FLT formalization. Новизна — в формализации, а не в повторном открытии уже известной теоремы. Проект использует mathlib, Imperial FLT project и flt-regular; вклад сообщества является частью основания результата. [Первичный отчёт](https://www.anthropic.com/research/formalizing-fermats-last-theorem), [код, statement и verification scripts](https://github.com/anthropics/fermats-last-theorem).

README закрепляет Lean 4.33.1 и описывает axiom audit, Comparator и отдельную проверку nanoda. Это сведения разработчиков артефакта, не результаты локального воспроизведения данного сборника. Статус на более новых toolchains отслеживается отдельно. [Package/build record](https://reservoir.lean-lang.org/@anthropics/flt_e2e).

### Axiom: библиотеки research mathematics · октябрь–ноябрь 2026

Официальный каталог Axiom сообщает о formalizations **classification of finite simple groups, Stacks Project, Weil conjectures, Faltings’ theorem** и других крупных developments. Это отдельные проекты, не один benchmark score. [Каталог анонсов](https://axiommath.ai/research/blog/), [CFSG](https://cfsg.axiommath.ai/), [Stacks](https://stacks.axiommath.ai/).

Для Faltings опубликованы [отчёт 12 ноября](https://axiommath.ai/research/faltings-theorem-formalized/) и [Mordell repository](https://github.com/AxiomMath/Mordell). Утверждение разработчиков о completeness нужно проверять по theorem interfaces, dependency graph и axioms конкретного release. Эти библиотеки не следует молча считать частью human-curated mathlib или автоматически переносимыми на её текущую версию.

<a name="navier-stokes"></a>

### Навье—Стокс · введение, результаты и незакрытые проверки

**Вопрос в одной фразе:** может ли из гладкого начального движения трёхмерной несжимаемой вязкой жидкости возникнуть сингулярность за конечное время? Здесь речь о математической модели непрерывной среды; «жидкость взрывается» — неточное бытовое сокращение.

В стандартной записи уравнения имеют вид:

```math
\partial_t u+(u\cdot\nabla)u=-\nabla p+\nu\Delta u+f,
\qquad \nabla\cdot u=0,
\qquad u(x,0)=u_0(x).
```

Здесь $u$ — скорость, $p$ — давление, $\nu>0$ — вязкость, $f$ — внешняя сила. Уравнение несжимаемости ограничивает поле скорости. Вязкость сглаживает движение; нелинейный перенос способен концентрировать его. Важны **область**, **гладкость и убывание данных**, **энергия**, **класс решения** и **допустимая сила**. В официальной постановке Clay есть варианты существования/гладкости A/B и breakdown C/D для всего пространства и периодического случая. [Постановка Fefferman](https://www.claymath.org/wp-content/uploads/2022/06/navierstokes.pdf).

**Три различия, без которых новости легко прочитать неверно.** При $f=0$ говорят об unforced Navier–Stokes. При $f\ne0$ — о forced equation; гладкая сила не обязательно аналитична. При $\nu=0$ получаются уравнения Эйлера: результат для них не переносится автоматически на положительную вязкость. Нельзя также подменять отсутствие глобального гладкого решения несуществованием любых weak solutions.

#### 8 сентября · smooth forced construction

[OpenAI](#f57) заявляет blow-up из состояния покоя под действием гладкой внешней силы при ограниченной энергии до сингулярности. Авторы относят результат к C/D и публикуют write-up и Lean formalization. В [README кода](https://github.com/openai/NavierStokesAndEuler) отдельно перечислены whole-space и periodic statements; есть Comparator challenges. **Это авторский результат с публичным артефактом; анонс не служит сам по себе внешним вердиктом по всему тексту доказательства.**

#### Сентябрь—октябрь · что уточнили последующие работы

[Constantin—Ignatova—Vicol](#f60) доказывают регулярность для определённого геометрического механизма при более сильных условиях на силу. Это показывает пределы конструкции, а не опровергает её гладкую неаналитическую силу.

[Bastounis—Circelli—Hansen](#f58) находят конкретные расхождения промежуточных оценок между prose и Lean. **Из их анализа не следует автоматическое опровержение конечной теоремы.** Следует более узкий вывод: проверка formal proof не подтверждает, что текстовый аргумент переведён шаг за шагом. [Пояснение авторов исследования через King's College London](https://www.kcl.ac.uk/news/openais-navier-stokes-proof-called-into-question).

<a name="ns-unforced"></a>

#### 20 ноября · unforced проект Alpöge—Buckmaster

[Работа и Lean package](#f59) заявляют breakdown без внешней силы. Для понимания конструкции полезно разделить три звена:

1. Подходящий ненулевой similarity profile даёт breakdown для гладких начальных данных.
2. Существование сертификата с определёнными аналитическими условиями даёт такой профиль; формальная библиотека использует также weak-profile formulation.
3. Конкретные данные должны удовлетворять условиям сертификата. Это уже отдельная проверка численного артефакта.

Это чтение структуры, описанной авторами в [lean/README](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/README.md) и [NOTICE](https://github.com/tristanbuckmaster/navier-stokes/blob/main/lean/NOTICE), а не независимый разбор всех PDE-оценок. В README прямо разграничены statement формальной теоремы и более подробные выводы статьи, включая скорость blow-up и сходимость к профилю.

> [!IMPORTANT]
> **Состояние доступного release на 2 декабря.** Основной README сообщает, что численный сертификат и проверяющее interval-arithmetic computation не включены в репозиторий; patched Lean package при подготовке release не пересобирали. Поэтому этот сборник фиксирует **заявление с частично опубликованной цепочкой доказательства**, а не независимо воспроизведённый unforced result. `sorry` в challenge-файле само по себе не означает пробел в solution: проверять нужно соответствующий `Solution.lean` и Comparator configuration. [Перечень содержимого и ограничений](https://github.com/tristanbuckmaster/navier-stokes#what-is-and-is-not-here).

**Как читать подборку:** сначала постановка Fefferman, затем [F57](#f57), [F60](#f60), [F58](#f58), после этого [F59](#f59) и его описание сертификата. Такая последовательность позволяет различать математический результат, ограничения механизма и вопрос полноты публичной проверки.

<a name="riemann"></a>

### Гипотеза Римана · введение, проверка и письменные объяснения

**Вопрос в одной фразе:** лежат ли все нетривиальные нули дзета-функции на прямой с действительной частью $1/2$? Расположение нулей связано с точностью описания распределения простых чисел. Утверждение относится к бесконечному множеству нулей, поэтому проверка даже огромного конечного диапазона не заменяет доказательство. [Введение Clay](https://www.claymath.org/millennium/riemann-hypothesis/).

Сначала функция задаётся сходящимся рядом в правой полуплоскости, затем мероморфно продолжается:

```math
\zeta(s)=\sum_{n=1}^{\infty}\frac{1}{n^s},
\qquad \Re s>1.
```

В привычной формулировке RH утверждает:

```math
\zeta(s)=0,\qquad 0<\Re s<1
\quad\Longrightarrow\quad \Re s=\frac{1}{2}.
```

**Dirichlet GRH** рассматривает соответствующий вопрос для $L(s,\chi)$ — функций, в которых ряд взвешен характером Дирихле. В ноябрьском проекте речь именно об этом семействе. Называть его доказательством GRH сразу для всех automorphic или всех иных $L$-функций было бы расширением заявленного результата. В Lean есть и техническая оговорка о значении в полюсе; независимый challenge фиксирует точный statement. [Формулировки пяти проверенных теорем](https://math.mit.edu/~drew/grh/).

#### 20–27 ноября · что проверили в Lean

20 ноября Alpöge выпустил развитие, созданное с Claude. 21 ноября Lean FRO и Mathlib Initiative заявили о корректности statement и proof. Их критерии: проверенная формулировка Mathlib, успешная сборка, совпадение доказанной теоремы с независимым challenge и проверка proof export несколькими kernels. [Совместное заявление](https://leanprover-community.github.io/blog/posts/riemann-hypothesis/).

[Sutherland / MIT](#f61) публикует воспроизводимые записи проверок: сборки, аксиомы, matching statements, replay, внешние kernels и их версии. Существенна работа с **инертным экспортом доказательства**, а не только запуск исходных Lean-файлов. Это внешний первичный verification record; составитель сборника его локально не воспроизводил.

25 ноября вышла [сокращённая версия Sernau](#f62). Для неё опубликован [отдельный MIT verification record](https://math.mit.edu/~drew/shortgrh/), а не автоматически перенесён вердикт по оригиналу. При сравнении размеров нужно отличать physical lines, строки кода и число файлов.

#### Как устроен аргумент · карта для первого чтения

[GUIDE сокращённого проекта](https://github.com/lsernau/grh-lean/blob/main/grh/GUIDE.md) предлагает такую последовательность: параметры и данные конструкции; решётки, высоты, индексы и covolumes; три результата о short forms, enough forms и integral forms being long; их объединение в основную inequality; односторонняя оценка и переход к отсутствию нулей справа от критической прямой. В доказательстве участвуют theta lifts, second-moment estimates, детерминанты и arithmetic congruences.

Это **указатель зависимостей**, не короткое доказательство RH. Большая часть математического содержания находится в обосновании трёх результатов и их исходной инфраструктуры. GUIDE также предупреждает, что часть стандартных теорий в `Lib` построена в специальных, достаточных для аргумента формах; название знакомой теории ещё не означает полный формальный аналог всего учебника.

#### 22 ноября — 1 декабря · что читать человеку

- **Быстрый вход:** [Rubinstein, outline v1.5 от 27 ноября](#f64). Авторская страница явно отмечает, какие главные теоремы лишь сформулированы и какие шаги остаются outlines.
- **Длинный учебный маршрут:** [Rubinstein, guide v2 от 22 ноября](#f64). Это working draft, у которого остаются недоказанные в тексте hypotheses.
- **Самое свежее заявленное полное изложение:** [Baiying Liu, v2 от 1 декабря](#f63). Автор расширил RH account на Dirichlet GRH. Здесь проверены паспорт и abstract; полнота математического доказательства этим сборником не подтверждена.

> [!NOTE]
> **Статусы нужно читать отдельно.** Для Lean-артефакта есть положительное заявление профильного сообщества и опубликованные независимые машинные проверки. У письменных реконструкций своя версия, степень завершённости и экспертиза. Этот сборник не подменяет одно другим и не утверждает, что Clay уже присудил премию.

**Для изучения связки ИИ и математики** особенно полезны [F61](#f61) и [F62](#f62): они показывают, как превратить большой output в проверяемый record. [F63](#f63) и [F64](#f64) относятся к следующей задаче — восстановлению понятного и переиспользуемого математического аргумента.


### OpenAI mathematics collection · 2026

[Официальный репозиторий `openai/math`](https://github.com/openai/math) объединяет manuscripts, reasoning traces и supporting proof artifacts. README прямо сообщает, что результаты находятся на **разных стадиях проверки и не все имеют Lean formalization**. Поэтому каталог нельзя называть набором полностью формально доказанных открытий. Для конкретного результата нужны его manuscript, formal statement, Lean artifact и verification instructions.

### Автоформализация прикладных и квантовых теорий

[FormalFlow / LIDT](#f27), [AutoIP](#f28), [Paper2Lean / OptPaper-20](#f26), [TorchLean](#f36) и [Physlib](https://github.com/leanprover-community/Physlib) показывают разные уровни работы: от physics library до paper-sized formalization и semantics ML. Их объединяет потребность в согласованных definitions и interfaces; одна успешно доказанная лемма не проверяет теорию целиком.

### Смежные открытия: не смешивать с formal proving

**[FunSearch](https://github.com/google-deepmind/funsearch)** и **[AlphaTensor](https://github.com/google-deepmind/alphatensor)** важны для algorithm/construction discovery. Проверяемый evaluator, численный эксперимент или корректная программа сами по себе не являются Lean proof. **Gemini Deep Think на IMO 2025** показал gold-standard результат с natural-language solutions; это другой verification protocol, чем AlphaProof/Lean. [Официальный отчёт IMO 2025](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/).

---

<a name="trust"></a>

## 08 · Как читать результаты без ложных сравнений

[Карта тем](#atlas) · [Навигация](#top)

**Statement fidelity.** Какие mathematical objects, domains, quantifiers и side conditions формализованы? Не была ли нужная лемма подменена гипотезой? Проверка `P → P` не закрывает задачу доказать P. Для autoformalization это самостоятельная задача, хорошо видимая в [Paper2Lean](#f26) и [LeanReviewBench](#f31).

**Kernel validity и axioms.** `sorry`/`admit` и добавленные axioms могут сделать файл успешно собираемым, не давая требуемого доказательства. `#print axioms` — полезный сигнал, но для недоверенного agent-generated проекта важны также trusted challenge, определения и проверка proof export. `native_decide` может менять trusted computing base; его допустимость задаётся протоколом. [Comparator](https://github.com/leanprover/comparator), [F30](#f30).

**Бюджет.** Указывать attempts, tool calls, max tokens, timeout, model/backend, parallelism и учитываемые расходы. Agentic pass@1 может включать десятки исправлений; [Goedel-Architect](#f18) прямо показывает такой случай. Высокий pass@k означает, что хотя бы одна из k попыток дала проверяемый результат, а не что модель обычно решает задачу с первого раза.

**Источники supervision.** Formal statement only, предоставленный informal proof, human-written blueprint и human steering — разные режимы. Более высокий score с подсказкой нельзя без оговорки приписывать лучшему prover.

**Dataset quality.** Важны snapshot, port Lean 3/4, исправления errors и contamination. Дублированная тренировочная задача, неверный statement и missing context способны менять ранжирование систем. [F30](#f30), [MiniF2F-ALF](#b12), [MathAdv](#b09).

**Открытость.** Различать open weights, open inference code, доступный API, released proof artifacts и полный training recipe. Открытый агент поверх закрытой модели полезен, но это не локально воспроизводимая открытая модель.

**Математическая ценность.** Kernel certificate не решает вопрос новизны, приоритета, значимости, удобства переиспользования и читаемости. Независимая проверка proof и human understanding дополняют друг друга. Для обзора этой границы — [F39](#f39).

---

<a name="learn"></a>

## 09 · Учебные материалы и экосистема

[Карта тем](#atlas) · [Навигация](#top)

- **[Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/)** — вход для математиков: от базовых доказательств до topology, calculus и measure theory.
- **[Theorem Proving in Lean 4](https://leanprover.github.io/theorem_proving_in_lean4/)** — dependent types, tactics, inductive constructions, axioms и computation.
- **[Lean Language Reference](https://lean-lang.org/doc/reference/latest/)** — точные определения поведения языка; для reproducibility использовать документацию своей версии.
- **[Mathlib documentation](https://leanprover-community.github.io/mathlib4_docs/)** — declarations и их определения; поиск по одному имени часто недостаточен без чтения type signature.
- **[Lean community](https://leanprover-community.github.io/)** — installation, библиотека, общение и ссылки на проекты; **[список Lean papers](https://leanprover-community.github.io/papers.html)** помогает искать научные developments.
- **[Software Foundations](https://softwarefoundations.cis.upenn.edu/)** — machine-checked учебники Rocq по логике, языкам и verification программ.
- **[Archive of Formal Proofs](https://isa-afp.org/)** — источник рецензируемых Isabelle developments и примеров структуры больших формализаций.
- **[MATH-AI 2026 · accepted papers](https://mathai-2026.github.io/papers/)** — свежая подборка по mathematical reasoning; workshop запланирован на 12 декабря, поэтому принятие работы здесь не названо уже состоявшимся докладом.
- **[Reservoir](https://reservoir.lean-lang.org/)** — искать packages вместе с build compatibility. «Есть в GitHub» и «собирается с нужной версией Lean» — разные свойства.

<a name="reader-reference"></a>

### Справочник читателя · полезный контекст к статьям

<details>
<summary><strong>Термины, обучение, метрики, данные и инструменты</strong> · 12 разделов</summary>

- **[Устройство доказательства и словарь](src/AI_Formal_Math_research/reference.md#glossary)** — proof state, tactic, proof term, premise, blueprint, trajectory, challenge, snapshot и другие понятия.
- **[SFT, RL и поиск](src/AI_Formal_Math_research/reference.md#training)** — где меняются веса, откуда берутся trajectories и что проверяет награда.
- **[Как читать численные результаты](src/AI_Formal_Math_research/reference.md#metrics)** — pass@k, agentic pass@1, denominators, стоимость и параллельные запуски.
- **[Данные и типичные ошибки](src/AI_Formal_Math_research/reference.md#data)** — корпуса под разные задачи; потерянные условия, пустые hypotheses и ограничения solve rate.
- **[Сертификаты и проверка](src/AI_Formal_Math_research/reference.md#certificates)** — численная кандидатура, проверяющее вычисление и формальная редукция.
- **[Инструменты и файлы проекта](src/AI_Formal_Math_research/reference.md#workspace)** — Loogle, LeanSearch, браузерный редактор и что искать в репозитории статьи.
- **[Связки работ по вопросам](src/AI_Formal_Math_research/reference.md#questions)** — вклад harness, исследовательская математика, fidelity, стоимость и понимание proof.

[Открыть справочник целиком](src/AI_Formal_Math_research/reference.md).

</details>

---

<a name="sources"></a>

## 10 · Источники и границы проверки

[Карта тем](#atlas) · [Навигация](#top)

Каждая карточка F01–F64 содержит ссылку на первичный источник. У benchmark, библиотеки и инструмента ссылка ведёт на статью, авторскую страницу или официальный repository. Реестр исследовательских карточек хранит название, год, URL, scope чтения и дату проверки. Название «официальный» указывает на происхождение сообщения, а не на независимое воспроизведение его выводов.

- [Реестр исследовательских карточек](src/AI_Formal_Math_research/sources.json).
- [Исправления прежнего текста и охват проверки](src/AI_Formal_Math_research/verification-notes.md).
- Проверка актуальности: **2 декабря 2026**. Не все перечисленные статьи прочитаны полностью; уровни чтения указаны открыто. Код моделей и большие proof libraries не запускались.
- Каталог расширен тематически: **proving, autoformalization, semantic review, retrieval, proof engineering, research libraries, verified ML, computer-assisted PDE и RH/Dirichlet GRH**. Он не претендует на перечисление всех публикаций и пакетов области.

[К началу](#top) · [К статьям](#papers) · [К библиотекам](#libraries)


---

**FORMAL MATHEMATICS · 2026** · [К началу](#top) · [Карта каталога](#atlas) · [Реестр источников](src/AI_Formal_Math_research/sources.json)
