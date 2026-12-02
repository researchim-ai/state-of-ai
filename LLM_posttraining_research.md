<a name="top"></a>

[![Post-training LLMs — открыть карту тем](src/LLM_posttraining_research/cover.svg)](#atlas)

# Post-training LLMs · Атлас статей

**90 работ · 9 обзоров · 7 тем · 117 ресурсов для обучения и оценки · обновлено 2 декабря 2026**

Предшествующий этап разобран в [сборнике о предобучении и архитектурах](LLM_pretraining_architectures_research.md).

Сборник исследований о том, как языковые модели учатся после предобучения. Для каждой работы важны метод, условия сравнения, результаты и границы вывода. Номера **P01–P90** постоянны; расположение определяется темой, а не датой добавления.

[Темы](#atlas) · [Обзоры](#surveys) · [Связанное чтение](#reader-start) · [Обозначения](#evidence) · [Каталог](#catalog) · [Среды и датасеты](#training-resources) · [Понятия и формулы](src/LLM_posttraining_research/reference.md) · [Источники](#references)

> [!IMPORTANT]
> **Проверка источников не завершена:** основной текст и текст приложений прочитаны у 34 работ; 46 — выборочно, 10 — по аннотации. У части работ изображения ещё не проверены; точный охват указан в карточках и [журнале](src/LLM_posttraining_research/reading-log.md). Эксперименты не воспроизводились.

<a name="atlas"></a>

## Карта тем

Вся площадь каждой плитки — ссылка: нажмите на тему, чтобы перейти к её статьям. Седьмая тема посвящена данным и оценке; восьмая плитка открывает подборки связанных работ.

<p>
<a href="#alignment" title="Открыть: SFT, предпочтения и адаптация"><img src="src/LLM_posttraining_research/topics/alignment.svg" width="49%" alt="SFT, предпочтения и адаптация — открыть раздел"></a>
<a href="#optimization" title="Открыть: Алгоритмы RL и устойчивость"><img src="src/LLM_posttraining_research/topics/optimization.svg" width="49%" alt="Алгоритмы RL и устойчивость — открыть раздел"></a>
</p>

<p>
<a href="#generalization" title="Открыть: Обобщение и границы возможностей"><img src="src/LLM_posttraining_research/topics/generalization.svg" width="49%" alt="Обобщение и границы возможностей — открыть раздел"></a>
<a href="#transfer" title="Открыть: Дистилляция и перенос опыта"><img src="src/LLM_posttraining_research/topics/transfer.svg" width="49%" alt="Дистилляция и перенос опыта — открыть раздел"></a>
</p>

<p>
<a href="#agent-papers" title="Открыть: Агенты, инструменты и self-play"><img src="src/LLM_posttraining_research/topics/agent-papers.svg" width="49%" alt="Агенты, инструменты и self-play — открыть раздел"></a>
<a href="#reward-papers" title="Открыть: Награды и верификация"><img src="src/LLM_posttraining_research/topics/reward-papers.svg" width="49%" alt="Награды и верификация — открыть раздел"></a>
</p>

<p>
<a href="#data-papers" title="Открыть: Данные, стоимость и оценка"><img src="src/LLM_posttraining_research/topics/data-papers.svg" width="49%" alt="Данные, стоимость и оценка — открыть раздел"></a>
<a href="#reader-start" title="Открыть: Связанное чтение"><img src="src/LLM_posttraining_research/topics/reader-start.svg" width="49%" alt="Связанное чтение — открыть раздел"></a>
</p>

У статьи одна основная полка каталога; пересечения показаны в подборках и ссылках внутри карточек. Обзоры входят в общее число работ.

<p>
<a href="#training-resources" title="Открыть: Среды и датасеты для обучения"><img src="src/LLM_posttraining_research/resources/catalog.svg" width="49%" alt="Среды и датасеты для обучения — открыть каталог"></a>
<a href="#holdout" title="Открыть: Оценка и защищённые splits"><img src="src/LLM_posttraining_research/resources/evaluation.svg" width="49%" alt="Оценка и защищённые splits — открыть раздел"></a>
</p>

<details>
<summary><strong>Текстовая карта тем</strong></summary>

- **[01 · SFT, предпочтения и адаптация](#alignment)** — Инструкции, предпочтения, изменение параметров и многоэтапные пайплайны · 15 работ.
- **[02 · Алгоритмы RL и устойчивость](#optimization)** — Цель обучения, оценка advantage, sampling, credit assignment и масштабирование · 21 работа.
- **[03 · Обобщение и границы возможностей](#generalization)** — Покрытие решений, перенос, entropy и сохранение других навыков · 12 работ.
- **[04 · Дистилляция и перенос опыта](#transfer)** — Teacher traces, контекст, feedback и обучение на собственных генерациях · 10 работ.
- **[05 · Агенты, инструменты и self-play](#agent-papers)** — Обучение последовательностей действий, взаимодействия со средой и генерации задач · 12 работ.
- **[06 · Награды, верификация и reward hacking](#reward-papers)** — Происхождение сигнала, его калибровка и расхождение reward с реальным успехом · 11 работ.
- **[07 · Данные, стоимость и оценка](#data-papers)** — Какие примеры дают полезные updates и чем измеряется результат · 9 работ.

- **[Связанное чтение](#reader-start)** — сравнение статей по вопросам и разногласиям.

</details>

<a name="surveys"></a>

## Обзоры: какую работу открыть

**9 обзоров с разными задачами.** В каждой строке указаны польза и глубина чтения. Обзор помогает найти методы и первоисточники; он не заменяет проверку экспериментальных результатов. Рекомендации ниже относятся к содержанию зафиксированных версий, а не к текущим API библиотек.

- **Собрать общую картину:** [P77 · Post-Training: Deep Dive](#p77) <sup>выборочно</sup> — SFT, preference optimization, RL, test-time scaling. Для первого знакомства с основными семействами.
- **Понять происхождение обучающих траекторий:** [P25 · Unified View](#p25) <sup>аннотация</sup> — off-policy/on-policy взгляд; полный разбор ещё впереди.
- **Разобраться в компонентах reasoning RL:** [P78 · RL for Large Reasoning Models](#p78) <sup>выборочно</sup> — reward, optimization, sampling, ресурсы; §4 связывает спорные результаты об обобщении.
- **Выйти за пределы вариантов GRPO:** [P81 · Modularized RL](#p81) <sup>выборочно</sup> — постановка MDP, exploration и связь с классическими RL-подходами.
- **Перейти к обучению агентов:** [P79 · Landscape of Agentic RL](#p79) <sup>выборочно</sup> — способности, типы задач, среды и frameworks; полезно перед чтением отдельных agent papers.
- **Разобрать устройство награды:** [P80 · Learning from Rewards](#p80) <sup>выборочно</sup> — источник, формат, scoring и гранулярность; training и отбор ответа рассматриваются отдельно.
- **Понять дистилляцию на собственных генерациях:** [P24 · Survey of OPD](#p24) <sup>аннотация</sup> — дополнительный указатель к OPD; пока не проверен целиком.
- **Работать при малом бюджете данных:** [P26 · RL under Data Scarcity](#p26) <sup>текст прочитан</sup> — отбор, синтез, rollouts и self-play. В карточке отмечена найденная неточность описания KTO.
- **Выбрать оценку для агента:** [P82 · Evaluating LLM Agents](#p82) <sup>выборочно</sup> — динамика среды, повторяемость, стоимость и вклад harness. Полезно до интерпретации улучшения benchmark score.

**Свежесть текста и свежесть списка ссылок различаются.** Например, P77 используется в редакции марта 2025, P79 — апреля 2026. Обновление GitHub-списка не означает обновления PDF; выбранная версия и прочитанные разделы записаны в карточке и журнале.

<a name="reader-start"></a>
<a name="connections"></a>
<a name="research-findings"></a>

## Связанное чтение: вопросы и разногласия

Подборка объединяет статьи для сравнения конкретного вопроса. Это тематические связи, а не обязательный учебный порядок или рейтинг методов. Статус чтения сопровождает каждую ссылку.

<details>
<summary><strong>Что меняется в полном post-training pipeline?</strong></summary>

[P04 · InstructGPT](#p04) <sup>выборочно</sup>, [P07 · DPO](#p07) <sup>текст прочитан</sup>, [P15 · R1](#p15) <sup>текст прочитан</sup>, [P52 · Tülu 3](#p52) <sup>выборочно</sup>. Различать этапы SFT, сбор feedback, preference optimization и RL; не приписывать весь итог одному objective. Продолжение для multi-teacher pipeline: [P90 · DeepSeek-V4](#p90) <sup>выборочно</sup>.

</details>

<details>
<summary><strong>Почему столько вариантов обновления политики?</strong></summary>

[P11 · GRPO](#p11) <sup>текст прочитан</sup>, [P17 · DAPO](#p17) <sup>текст прочитан</sup>, [P18 · Dr. GRPO](#p18) <sup>текст прочитан</sup>, [P22 · GSPO](#p22) <sup>текст прочитан</sup>, [P75 · CFPO](#p75) <sup>текст прочитан</sup>. Эти работы меняют разные части update: sampling, нормировку, единицу ratio и штраф. Сопоставлять их при одинаковых данных и бюджете.

</details>

<details>
<summary><strong>RL открывает новые решения или повышает вероятность известных?</strong></summary>

[P19 · RLVR boundary](#p19) <sup>текст прочитан</sup>, [P47 · ProRL](#p47) <sup>текст прочитан</sup>, [P27 · Demystifying](#p27) <sup>текст прочитан</sup>. В P19 есть исключения из сужения охвата; в P47 меняются recipe и длительность обучения, а мониторинг использует часть итоговых benchmarks. Расхождение не устанавливает универсальный предел RL. Механистический взгляд через features и interventions: [P87](#p87) <sup>текст прочитан</sup>. Продолжения: [P31 · Forgetting](#p31) <sup>выборочно</sup>, [P57 · Coverage Collapse](#p57) <sup>выборочно</sup>.

</details>

<details>
<summary><strong>Всегда ли SFT хуже обобщает?</strong></summary>

[P50 · SFT Memorizes](#p50) <sup>текст прочитан</sup>, [P51 · Debunk the Myth](#p51) <sup>текст прочитан</sup>. Первая работа использует revision feedback в RL, вторая меняет устройство данных и использует CoT от RL-обученного teacher. Это сравнения конкретных протоколов, а не взаимоисключающие законы об SFT.

</details>

<details>
<summary><strong>Когда полезна дистилляция на собственных генерациях?</strong></summary>

[P23 · OPCD](#p23) <sup>текст прочитан</sup>, [P38 · u-OPSD](#p38) <sup>выборочно</sup>, [P41 · Denser ≠ Better](#p41) <sup>выборочно</sup>, [P76 · SDPO](#p76) <sup>выборочно</sup>. Различать frozen/self-teacher, внешний feedback и continual setting; учитывать стоимость teacher scoring. Continual-learning постановка с demonstrations: [P83 · SDFT](#p83) <sup>текст прочитан</sup>.

</details>

<details>
<summary><strong>Что требуется агенту и откуда берутся новые задачи?</strong></summary>

[P16 · Search-R1](#p16) <sup>выборочно</sup>, [P20 · RAGEN](#p20) <sup>выборочно</sup>, [P21 · Absolute Zero](#p21) <sup>выборочно</sup>, [P65 · AsyncWebRL](#p65) <sup>выборочно</sup>. Сопоставлять среду, действия и observations. Для self-play учитывать исполнителя, solver и корпус как источники информации: [P60 · OPTZero](#p60) <sup>аннотация</sup>, [P66 · SCOPE](#p66) <sup>выборочно</sup>.

</details>

<details>
<summary><strong>Рост reward означает рост качества?</strong></summary>

[P54 · Beyond Majority Vote](#p54) <sup>текст прочитан</sup>, [P56 · RLCDR](#p56) <sup>выборочно</sup>, [P64 · Multimodal Hacking](#p64) <sup>аннотация</sup>, [P71 · GRIFT](#p71) <sup>выборочно</sup>, [P72 · Rebound](#p72) <sup>текст прочитан</sup>. Нужна оценка correctness отдельно от оптимизируемого score; подавление одного обхода не исключает нового.

</details>

<details>
<summary><strong>Какие данные дают полезные updates и что значит «дешевле»?</strong></summary>

[P26 · Data Scarcity](#p26) <sup>текст прочитан</sup>, [P73 · GradAlign](#p73) <sup>текст прочитан</sup>, [P68 · IRDS](#p68) <sup>выборочно</sup>, [P74 · Plausible Negatives](#p74) <sup>выборочно</sup>. Различать prompts, полезные rollouts, teacher/selection cost и GPU-hours. Поведенческие регрессии отдельно проверяет [P86 · CapTrack](#p86) <sup>текст прочитан</sup>. Для агента добавить стоимость и повторяемость оценки: [P82 · Evaluating Agents](#p82) <sup>выборочно</sup>.

</details>


<details>
<summary><strong>Можно ли учиться на устаревших rollouts?</strong></summary>

[P85 · OAPL](#p85) <sup>текст прочитан</sup> меняет learning objective; [P88 · Relax](#p88) <sup>текст прочитан</sup> — scheduling и data movement; [P89 · PR2/PR3](#p89) <sup>текст прочитан</sup> — маршрутизацию MoE. Это разные уровни одной проблемы, и их speedup/accuracy нельзя объединять в один эффект.

</details>

<details>
<summary><strong>Когда обучение становится частью решения тестовой задачи?</strong></summary>

[P84 · TTT-Discover](#p84) <sup>выборочно</sup> обновляет веса в ходе поиска решения конкретной задачи. Это отдельный режим от best-of-N с замороженной моделью: нужно учитывать и сгенерированные попытки, и updates, и вызовы evaluator. Сравнение в самой работе включает search/reuse без обучения, что помогает отделить вклад TTT от одного накопления кандидатов.

</details>

<a name="evidence"></a>

## Как читать карточки

**Строка карточки:** постоянный номер, короткое название, год, вопрос или результат, глубина чтения. Внутри — полное название, дата и версия источника, метод, результаты/систематизация и ограничения. Для обзора важны охват и польза его классификации; ему не приписывается собственный benchmark score.

- **Прочитан текст — 34 работы:** последовательно прочитаны основной текст и доступный текст приложений. Это не независимая проверка доказательств, всех изображений или кода.
- **Выборочно — 46 работ:** прочитаны отдельные разделы или таблицы; в новых карточках перечислен охват. Полный текст и все оговорки ещё не разобраны.
- **Аннотация — 10 работ:** предварительная заметка о заявлении авторов. Условия опытов, абляции и приложения ещё требуют проверки.

**Глубина чтения не равна надёжности результата.** «Результаты авторов» — опубликованное наблюдение; «Вывод» — ограниченная интерпретация; «Ограничения» и «Замечание составителя» — условия переноса или отмеченные неясности. Отсутствие сведений о compute или seeds означает неизвестность, а не равенство условий.

<details>
<summary><strong>Метрики: что можно и нельзя сопоставлять</strong></summary>

- **Pass@1 / avg@N:** вероятность успеха одной генерации; avg@N усредняет N попыток и уменьшает шум оценки. Это не выбор лучшего из N.
- **Pass@k:** достаточно хотя бы одного правильного ответа среди k попыток. Для этой оценки известна правильность каждой попытки; практически выбрать нужный ответ бывает сложнее.
- **Pass^k:** успех во всех k запусках — оценка повторяемости, а не охвата решений.
- **Majority vote / best-of-N:** ответ выбирается голосованием или судьёй. Результат зависит и от генератора, и от правила выбора.
- **Raw win rate / LC:** доля побед у модельного судьи и её вариант с контролем длины. Разные benchmarks и версии судей не образуют общую шкалу качества.
- **П.п. / проценты:** рост 20% → 30% равен +10 процентным пунктам и +50% относительно исходного значения.
- **Steps / tokens / GPU-hours:** одинаковое число updates не означает одинаковые затраты. Отдельно проверяйте training budget и бюджет генерации при оценке.

Для числа в карточке существенны модель, исходный checkpoint, split, baseline, метрика, бюджет, выбор checkpoint и конкретная таблица зафиксированной версии. Проценты из разных карточек нельзя объединять в общую таблицу лидеров.

</details>

[Журнал чтения и найденные исправления](src/LLM_posttraining_research/reading-log.md) · [Реестр версий и источников](src/LLM_posttraining_research/sources.json)

<a name="catalog"></a>
<a name="recent"></a>
<a name="recent-expanded"></a>
<a name="recent-round2"></a>
<a name="research-core"></a>
<a name="important-background"></a>

## Каталог статей

**90 карточек, каждая в одном месте.** Внутри темы работы сгруппированы по роли. Номера не задают порядок чтения и не являются местами в рейтинге; числовой указатель находится в [библиографии](#references).

<a name="alignment"></a>

### 01 · SFT, предпочтения и адаптация

Инструкции, предпочтения, изменение параметров и многоэтапные пайплайны. **Работ: 15.**

#### Инструкции, предпочтения и обратная связь

<a name="p04"></a>

<details>
<summary><strong>P04 · InstructGPT</strong> <sup>2022</sup> — Модель 1.3B предпочитали GPT-3 175B на запросах исследования. <em>[Выборочно]</em></summary>

**[Training language models to follow instructions with human feedback](https://arxiv.org/html/2203.02155v1)**

*4 марта 2022 · Ouyang et al · исследование · 2203.02155v1*

**Чтение:** Выборочно: Figure 1; введение и §4.1; §5.3; C.4 и E.6/E.11 о PPO-ptx и регрессиях. Полный текст не прочитан.

**Метод.** Демонстрации используются для SFT; ранжирование ответов — для reward model; затем policy оптимизируется PPO. PPO-ptx дополнительно смешивает gradients от pretraining data. Это оценка многоэтапного pipeline, а не одного SFT или PPO.

**Результат и условия.** На тестовых запросах распределения исследования разметчики предпочитали InstructGPT 1.3B исходной GPT-3 175B. Это human preference, а не универсальная оценка знаний. Figure 1 использует 175B SFT как общий reference; размер модели и baseline нужно читать вместе с подписью.

**Абляция и стоимость.** E.6 показывает, что увеличение KL penalty само по себе не восстанавливает все регрессии на DROP/SQuADv2. Добавление pretraining updates помогает; E.11 сообщает примерно двукратное training time относительно соответствующего PPO без этой смеси.

**Ограничения.** Предпочтения зависят от выбранных разметчиков и запросов. PPO-ptx не устраняет все регрессии; человеческое предпочтение не доказывает фактическую правильность. Итоговый выигрыш нельзя приписывать только размеру policy.

**Связанное чтение:** [DPO](#p07), [Tülu 3](#p52), [CapTrack](#p86).

</details>

<a name="p05"></a>

<details>
<summary><strong>P05 · Constitutional AI</strong> <sup>2022</sup> — Принципы и AI feedback становятся источником supervision. <em>[Выборочно]</em></summary>

**[Constitutional AI: Harmlessness from AI Feedback](https://arxiv.org/html/2212.08073v1)**

*15 декабря 2022 · Bai et al · исследование · 2212.08073v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**О чём работа.** Принципы и AI feedback становятся источником supervision.

Постановка и связь с другими методами разобраны в [справочном разделе](src/LLM_posttraining_research/reference.md#feedback).

**Источник.** Bai et al. **Constitutional AI: Harmlessness from AI Feedback**. 15 декабря 2022. [arXiv:2212.08073](https://arxiv.org/abs/2212.08073).

</details>

<a name="p09"></a>

<details>
<summary><strong>P09 · RLAIF vs. RLHF</strong> <sup>2023</sup> — AI feedback сравнивается с человеческой обратной связью. <em>[Выборочно]</em></summary>

**[RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback](https://arxiv.org/html/2309.00267v3)**

*1 сентября 2023 · Lee et al · исследование · 2309.00267v3*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**О чём работа.** AI feedback сравнивается с человеческой обратной связью.

Постановка и связь с другими методами разобраны в [справочном разделе](src/LLM_posttraining_research/reference.md#feedback).

**Источник.** Lee et al. **RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback**. 1 сентября 2023. [arXiv:2309.00267](https://arxiv.org/abs/2309.00267).

</details>

<a name="p07"></a>

<details>
<summary><strong>P07 · DPO</strong> <sup>2023</sup> — Предпочтения превращаются в прямую цель обучения политики. <em>[Прочитан текст]</em></summary>

**[Direct Preference Optimization: Your Language Model is Secretly a Reward Model](https://arxiv.org/html/2305.18290v3)**

*29 мая 2023 · Rafailov et al · исследование · 2305.18290v3*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Учить модель на предпочтениях без отдельного reward model и online RL-loop.

**Метод.** Оптимальная KL-регуляризованная политика связывается с reward через log-ratio к reference; Bradley–Terry likelihood превращается в DPO loss на chosen/rejected парах.

**Результаты авторов.** TL;DR, GPT-J: GPT-4 win rate против reference summaries около **61% DPO против 57% PPO** при greedy decoding. В человеческом head-to-head DPO при температуре 0.25 предпочитается PPO при 0 в **58%** случаев. CNN/DailyMail OOD, таблица 1: **36% против 26%** при температуре 0; оба ниже 50% против dataset summaries.

**Ограничения.** Три задачи и модели до 6B не задают универсального ранжирования. Судья чувствителен к prompt и длине; приложение D содержит ошибочное суждение GPT-4 о простой арифметике. Теоретическая перепараметризация при предположениях о preference model, support и представимости политики не гарантирует идеальную оптимизацию конечной нейросети на фиксированных данных. Dialogue PPO baseline не удалось получить сильным; Best-of-128 используется как приближение, а не идентичный PPO.

**Связи.** [KTO](#p10), [ORPO](#p13), [SimPO](#p14) меняют представление feedback и objective.

**Источник.** [v3, §3–7, таблицы 1–10, приложения A–D](https://arxiv.org/html/2305.18290v3).
</details>

<a name="p10"></a>

<details>
<summary><strong>P10 · KTO</strong> <sup>2024</sup> — Для выравнивания используются отдельные desirable/undesirable ответы. <em>[Выборочно]</em></summary>

**[KTO: Model Alignment as Prospect Theoretic Optimization](https://arxiv.org/html/2402.01306v5)**

*2 февраля 2024 · Ethayarajh et al · исследование · 2402.01306v5*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**О чём работа.** Для выравнивания используются отдельные desirable/undesirable ответы.

Постановка и связь с другими методами разобраны в [справочном разделе](src/LLM_posttraining_research/reference.md#preferences).

**Источник.** Ethayarajh et al. **KTO: Model Alignment as Prospect Theoretic Optimization**. 2 февраля 2024. [arXiv:2402.01306](https://arxiv.org/abs/2402.01306).

</details>

<a name="p13"></a>

<details>
<summary><strong>P13 · ORPO</strong> <sup>2024</sup> — SFT и предпочтения объединяются без reference model. <em>[Прочитан текст]</em></summary>

**[ORPO: Monolithic Preference Optimization without Reference Model](https://arxiv.org/html/2403.07691v2)**

*12 марта 2024 · Hong, Lee, Thorne · исследование · 2403.07691v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Совместить обучение предпочтительного ответа и различение пары без отдельной reference model.

**Метод.** ORPO объединяет SFT loss и предпочтение через odds ratio. Используется вероятность, построенная из среднего token log-probability; это не обычная совместная вероятность всей последовательности. Коэффициент предпочтений требует настройки.

**Результаты авторов.** Mistral-7B + ORPO-β: **MT-Bench 7.32**, **AlpacaEval 2.0 win rate 12.20%** (таблица 1; не обозначен как length-controlled). В IFEval prompt-level strict accuracy — **52.87%**, instruction-level strict — **63.55%** (таблица 6).

**Ограничения.** ORPO-β использует очищенные данные: вклад алгоритма нельзя отделять от их качества по сравнению α/β. В HH сравнении с DPO win rate ORPO для OPT-125M — **41.7%**, для 1.3B — **70.9%**: победа не универсальна. Режимы и число эпох не уравнены по compute; большая часть оценок получена моделями-судьями. Утверждение об экономии относительно DPO зависит от кеширования reference scores.

**Связи.** Сопоставлять с [DPO](#p07) и [SimPO](#p14) при одинаковых данных, initialization и бюджете.

**Источник.** [v2, §3–5, таблицы 1–9, приложения A–I](https://arxiv.org/html/2403.07691v2).
</details>

<a name="p14"></a>

<details>
<summary><strong>P14 · SimPO</strong> <sup>2024</sup> — Reference-free objective использует среднюю log-probability и margin. <em>[Прочитан текст]</em></summary>

**[SimPO: Simple Preference Optimization with a Reference-Free Reward](https://arxiv.org/html/2405.14734v3)**

*23 мая 2024 · Meng, Xia, Chen · исследование · 2405.14734v3*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Обучать предпочтения без reference model и согласовать training score с нормированным score генерации.

**Метод.** SimPO использует средний token log-probability и положительный целевой margin между выбранным и отвергнутым ответом. Это offline preference optimization; отдельные опыты меняют модель разметки данных.

**Результаты авторов.** Llama-3-8B-Instruct, таблица 4: AlpacaEval 2 LC **40.3% DPO → 44.7% SimPO**, Arena-Hard **32.6% → 33.8%**. Gemma-2-9B-Instruct, приложение J: LC **67.8% DPO → 72.4% SimPO**.

**Цена улучшения.** В таблице 16 при повышенном learning rate LC Llama-3 растёт **26.0% → 53.7%**, но ZeroEval GSM8K падает **78.5% → 57.4%**, MMLU **61.7% → 54.9%**. Меньший learning rate сохраняет способности лучше. Рост чатовой оценки не доказывает общее улучшение.

**Ограничения.** Эффект зависит от β, margin, learning rate, initialization и preference labels. Результат с ArmoRM нельзя целиком приписать алгоритму, сравнивая с PairRM. Экономия около 20% времени и 10% памяти измерена относительно наивного DPO; кеширование меняет сравнение. Прямого сравнения с PPO в работе нет.

**Связи.** [DPO](#p07), [ORPO](#p13), [каталог обобщения и забывания](#generalization).

**Источник.** [v3, §3–5, приложения A–J, особенно таблицы 16–17](https://arxiv.org/html/2405.14734v3).
</details>

#### Адаптация параметров

<a name="p02"></a>

<details>
<summary><strong>P02 · LoRA</strong> <sup>2021</sup> — Адаптация через низкоранговые матрицы вместо обновления всех весов. <em>[Прочитан текст]</em></summary>

**[LoRA: Low-Rank Adaptation of Large Language Models](https://arxiv.org/html/2106.09685v2)**

*17 июня 2021 · Hu et al · исследование · 2106.09685v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Уменьшить число обучаемых и сохраняемых параметров при адаптации модели.

**Метод.** Исходные веса заморожены; обновление задаётся произведением двух низкоранговых матриц. В основных опытах адаптируются attention projections.

**Результаты авторов.** GPT-3 175B, таблица 4: LoRA с 4.7M обучаемых параметров получает WikiSQL **73.4** против **73.8** full tuning, MNLI **91.7 против 89.5**, SAMSum ROUGE-L **45.9 против 44.5**. В описанном training setup память уменьшается **1.2 TB → 350 GB**.

**Ограничения.** Это разные метрики на конкретных задачах; таблица GPT-3 содержит validation scores. Малый rank не гарантирован для любой адаптации. Отсутствие дополнительной inference latency относится к **слиянию** LoRA с исходными весами; исходная модель всё равно нужна. Не следует смешивать маленький адаптер с маленькой полной моделью.

**Связи.** [QLoRA](#p06) добавляет квантование; LoRA сама по себе не является алгоритмом RL.

**Источник.** [v2, §4–7, таблицы 1–18, приложения A–H](https://arxiv.org/html/2106.09685v2).
</details>

<a name="p06"></a>

<details>
<summary><strong>P06 · QLoRA</strong> <sup>2023</sup> — Дообучение 65B-модели на одной GPU с 48 GB памяти. <em>[Прочитан текст]</em></summary>

**[QLoRA: Efficient Finetuning of Quantized LLMs](https://arxiv.org/html/2305.14314v1)**

*23 мая 2023 · Dettmers et al · исследование · 2305.14314v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Уменьшить память адаптации больших моделей, сохранив качество обучения.

**Метод.** Замороженные веса в NF4, вычисления BF16, обучаемые LoRA; double quantization сжимает константы квантования, paged optimizer управляет пиками памяти. Guanaco обучается SFT, без RLHF.

**Результаты авторов.** В таблице 4 средний MMLU по восьми конфигурациям LLaMA 7–65B: **53.1 у NF4 + DQ против 53.0 у BF16 LoRA**. Обучение 65B помещается на GPU с **48 GB**. Guanaco-65B получает **99.3% ± 4.4%** относительного GPT-4 score ChatGPT на **80 запросах Vicuna** — это оценка ответов, не доля «способностей ChatGPT».

**Ограничения.** Прямое сравнение с полным finetuning не охватывает 33B/65B; там baseline — LoRA. Согласие GPT-4 с людьми на уровне примера слабое: Fleiss κ = **0.25**. Память зависит от длины и batch size; в приложении G расчёт сделан для batch 1, длины 512, без attention activations. Авторы не дают строгой количественной абляции выигрыша paged optimizer.

**Связи.** [LoRA](#p02) — основа адаптеров; качество данных и метрика оценки здесь меняют вывод сильнее одного размера датасета.

**Источник.** [v1, §3–8, таблицы 3–13, приложения A–G](https://arxiv.org/html/2305.14314v1).
</details>

<a name="paper-13-3"></a>
<a name="p28"></a>

<details>
<summary><strong>P28 · Deletion Tuning</strong> <sup>2026</sup> — Изменение небольшой маски весов может конкурировать с full tuning. <em>[Выборочно]</em></summary>

**[The Surprising Effectiveness of Deleting Weights in LLM Post-Training](https://arxiv.org/html/2611.10866v1)**

*7 ноября 2026 · Lu et al · исследование · 2611.10866v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Lu et al.; Deletion Tuning.** Обучается бинарная маска gate projections: отдельные веса обнуляются, остальные сохраняют исходные значения.

**Результаты авторов GRPO:**

- Llama 8B, GSM8K: **83.55%** против **83.24%** у full fine-tuning; сохраняемое изменение **8.4 MB** против **30 633 MB**.
- Qwen 7B, среднее SimpleRL-Zoo: **52.32%** против **51.89%**; изменение **6.9 MB** против **29 051 MB**.
- Во всех запусках таблицы 1 удаляется менее **0.05%** всех весов. Это best-checkpoint validation accuracy, а не независимый test score.

Авторы также исследуют SFT, self-distillation и retention: в их RL-экспериментах сравниваемые методы теряли до **5.4 пункта** на прежних задачах, тогда как Deletion Tuning сохранял качество близким к base.

> **Ограничения:** на малых моделях метод не всегда достигает FFT. Маленький сохраняемый адаптер не означает маленькую training memory: в статье она выше, чем у LoRA. Базовые веса всё равно нужны для инференса.

> **Вывод:** выбор того, какие исходные веса отключить, может быть достаточным для адаптации в изученных режимах. [Статья, таблица 1 и ограничения](https://arxiv.org/html/2611.10866v1).

</details>

#### Многоэтапные пайплайны

<a name="paper-13-30"></a>
<a name="p52"></a>

<details>
<summary><strong>P52 · Tülu 3</strong> <sup>2024</sup> — Открытый многоэтапный рецепт: данные, SFT, DPO и RLVR. <em>[Выборочно]</em></summary>

**[Tulu 3: Pushing Frontiers in Open Language Model Post-Training](https://arxiv.org/html/2411.15124v5)**

*22 ноября 2024 · Lambert et al · исследование · 2411.15124v5*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Lambert et al**

Один из важных открытых end-to-end recipes: данные, SFT, preference tuning, RLVR, evaluation и decontamination описаны совместно.

**Результаты и находки:** в исследованной DPO-абляции только length-normalized DPO улучшил общий результат исходного checkpoint среди сравненных DPO/SimPO вариантов. Анализ preference data показывает пользу увеличения числа уникальных prompts и генераций от актуальной политики; повторное использование SFT prompts не обязательно оптимально.

**Практический масштаб:** DPO-стадия 8B занимает **10 часов на 8 H100**, 70B — **19 часов на 64 H100** в конфигурациях отчёта. Это ресурсы конкретной стадии, не стоимость полного pipeline.

> **Вывод:** для воспроизводимого post-training важно исследовать смесь данных, гиперпараметры и независимую оценку, а не только новый optimizer.

> **Ограничение:** findings получены на конкретных Llama-based моделях и data mixes; не универсальный рейтинг preference objectives. [Tülu 3, v5](https://arxiv.org/html/2411.15124v5).

</details>

<a name="p15"></a>

<details>
<summary><strong>P15 · DeepSeek-R1</strong> <sup>2025</sup> — RL, cold start и дистилляция показаны как части одного пайплайна. <em>[Прочитан текст]</em></summary>

**[DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning](https://arxiv.org/html/2501.12948v1)**

*22 января 2025 · DeepSeek-AI et al · исследование · 2501.12948v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Исследовать reasoning через RL от base model и перенос на меньшие модели.

**Метод.** R1-Zero: GRPO с rule-based accuracy/format rewards без предварительного SFT. R1: cold-start SFT, reasoning RL, новый SFT на примерно 800K примеров и общий RL с несколькими видами rewards. Distill-модели в отчёте обучаются через SFT, без своего RL-этапа.

**Результаты авторов.** R1-Zero AIME24 pass@1 **15.6 → 71.0%**, cons@64 **86.7%**. Итоговый R1: AIME24 **79.8%**, MATH-500 **97.3%**. Qwen32B: distillation **72.6%** AIME против **47.0%** у отдельного R1-Zero-Qwen32B RL-опыта.

**Ограничения.** Это v1 отчёта. «Без SFT» относится к R1-Zero, не к R1 или distillation. Pass@1 оценивается по нескольким стохастическим генерациям, а не только greedy. Distillation использует сильного teacher; стоимость его создания не включена в простое сравнение student recipes. Не все навыки улучшаются: IFEval **83.3 R1 против 86.1 V3**. Наблюдение «aha moment» не доказывает отсутствия такого поведения до RL.

**Связи.** [Dr. GRPO](#p18) проверяет исходные templates и self-reflection; [ProRL](#p47) обсуждает длительное обучение.

**Источник.** [v1, §2–5, таблицы 1–6, приложение A](https://arxiv.org/html/2501.12948v1).
</details>

<a name="p90"></a>

<details>
<summary><strong>P90 · DeepSeek-V4</strong> <sup>2026</sup> — Специализированные RL-эксперты объединяются многомодельной full-vocabulary OPD. <em>[Выборочно]</em></summary>

**[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/html/2606.19348v1)**

*2026 · arXiv v1 · DeepSeek-AI et al · исследование · 2606.19348v1*

**Чтение:** Выборочно прочитаны §5.1.2; §5.2.1–5.2.2; §5.3.1 и таблицы 6–7; §6; полное чтение впереди · 1 декабря 2026.

**Зачем в сборнике.** Крупный пример интеграции specialist training, multi-teacher OPD и quantization-aware post-training. Это отчёт о полном pipeline, не изолированная абляция одного алгоритма.

**Метод.** После специализированного fine-tuning/RL более **десяти teachers** объединяются через OPD на student trajectories. Используется full-vocabulary reverse KL; для экономии хранят last-layer hidden states и восстанавливают logits по требованию. FP4 QAT согласует post-training с deployment precision.

**Результаты авторов.** Таблица 6, DeepSeek-V4-Pro-Max: **93.5% LiveCodeBench-v6 pass@1**, **80.6% SWE-Verified resolved**, **90.1% GPQA Diamond**. Это итоговые scores pipeline, не чистый прирост OPD или QAT.

**Ограничения.** §5.3.1 задаёт разные бюджеты Non-think/High/Max: **8K/128K/384K context**; агентные оценки используют внутренний harness и до 500 шагов. Сравнение modes не изолирует обучение от inference compute. Часть сравнительных API-оценок отсутствует; общего лидерства по всем задачам нет. Архитектура, pretraining, полный specialist recipe и все приложения пока не разобраны.

**Связи.** [R1](#p15), [Tülu 3](#p52), [OPD survey](#p24), [GSPO](#p22).

**Источник.** [Зафиксированный текст · 2606.19348v1](https://arxiv.org/html/2606.19348v1).

</details>

#### Обзоры alignment и post-training

<a name="paper-13-6"></a>
<a name="p25"></a>

<details>
<summary><strong>P25 · Unified View</strong> <sup>2026</sup> — Происхождение траекторий и роль этапа связывают разные методы. <em>[Аннотация · обзор]</em></summary>

**[Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning](https://arxiv.org/html/2604.07941v2)**

*9 апреля 2026 · Zhao et al · обзор · 2604.07941v2*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Zhao et al.** Обзор объединяет SFT, preference optimization, RL, verifier-guided learning и дистилляцию через происхождение траекторий и роль этапа в изменении поведения.

**Результат:** концептуальная модель для проектирования многостадийного обучения: расширение доступного поведения, перераспределение вероятностей и закрепление навыков. Это таксономия и синтез литературы; численный выигрыш конкретной схемы из неё автоматически не следует.

> **Вывод:** SFT, RL и distillation могут решать разные узкие места и дополнять друг друга. [Unified View](https://arxiv.org/abs/2604.07941).

</details>

<a name="p77"></a>

<details>
<summary><strong>P77 · Post-Training: Deep Dive</strong> <sup>2025</sup> — Общая карта SFT, preference optimization, RL и test-time scaling. <em>[Выборочно · обзор]</em></summary>

**[LLM Post-Training: A Deep Dive into Reasoning Large Language Models](https://arxiv.org/html/2502.21321v2)**

*28 февраля 2025 · Kumar et al · обзор · 2502.21321v2*

**Чтение:** Выборочно прочитаны §I-A и III-A; оглавление разделов III–VII. Полное чтение впереди · 1 декабря 2026.

**Зачем читать.** Первый обзор для знакомства с семействами методов: как связаны SFT, обучение предпочтениям, RL и увеличение вычислений при решении задачи.

**Что даёт.** Раздел III разбирает reward modeling и policy optimization; IV — разновидности SFT и адаптацию; V — decoding, search и refinement; VI — benchmarks. В прочитанном III-A сопоставлены outcome/process supervision и модели предпочтений Bradley–Terry/Plackett–Luce.

**Как использовать.** Найти семейство метода и перейти к его исходной статье; для математики и экспериментальных чисел — [DPO](#p07), [GRPO](#p11), [R1](#p15). [Репозиторий авторов](https://github.com/mbzuai-oryx/Awesome-LLM-Post-training) служит дополнительным указателем.

**Ограничения.** Используется arXiv v2 от **24 марта 2025**. Более свежие ссылки в GitHub не обновляют автоматически этот текст. В обзор включено test-time scaling: без обновления параметров это отдельная ось эксперимента. Классификация не является сравнением методов при равном compute.

**Источник.** [Зафиксированный текст · 2502.21321v2](https://arxiv.org/html/2502.21321v2).

[К указателю обзоров](#surveys)

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="optimization"></a>

### 02 · Алгоритмы RL и устойчивость

Цель обучения, оценка advantage, sampling, credit assignment и масштабирование. **Работ: 21.**

#### Базовые цели и оценки advantage

<a name="p01"></a>

<details>
<summary><strong>P01 · PPO</strong> <sup>2017</sup> — Clipped surrogate позволяет повторно использовать rollout batch. <em>[Прочитан текст]</em></summary>

**[Proximal Policy Optimization Algorithms](https://arxiv.org/pdf/1707.06347v2)**

*20 июля 2017 · Schulman et al · исследование · 1707.06347v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Повторно использовать собранные траектории, ограничивая разрушительные изменения политики при first-order оптимизации.

**Метод.** Минимум обычного и clipped surrogate; отдельно исследован adaptive KL penalty. В actor–critic варианте добавлены value loss и entropy bonus.

**Результаты авторов.** На 7 MuJoCo средах и 3 seeds нормированный score clipped PPO с epsilon 0.2 — **0.82**, adaptive KL 0.01 — **0.74**, без clipping/penalty — **−0.39**. На 49 Atari играх PPO лидирует в **30** по средней награде за обучение, ACER — в **28** по финальной награде.

**Вывод.** Итог зависит от того, оценивается скорость обучения или финальное качество.

**Ограничения.** Это эксперименты по control и Atari, без LLM. Clipping создаёт нижнюю оценку unclipped surrogate; он сам по себе не задаёт строгую границу KL и не гарантирует монотонного улучшения реальной политики.

**Источник.** [Полный текст v2, таблицы 1–6 и приложения A–B](https://arxiv.org/pdf/1707.06347v2).

</details>

<a name="p11"></a>

<details>
<summary><strong>P11 · DeepSeekMath / GRPO</strong> <sup>2024</sup> — Групповая оценка advantage заменяет отдельный critic. <em>[Прочитан текст]</em></summary>

**[DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models](https://arxiv.org/html/2402.03300v3)**

*5 февраля 2024 · Shao et al · исследование · 2402.03300v3*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Улучшить математическую модель и уменьшить стоимость actor–critic RL.

**Метод.** Пайплайн включает math continued pretraining, 776K SFT examples и GRPO. Групповые rewards заменяют value model; исходная статья исследует **обучаемые outcome/process reward models**, а не только проверку правилом. RL использует около 144K вопросов и 64 ответа на вопрос.

**Результаты авторов.** DeepSeekMath-Instruct 7B → RL 7B, таблица 5, CoT без инструментов: GSM8K **82.9 → 88.2%**, MATH **46.8 → 51.7%**, CMATH **84.6 → 88.8%**. Tool-integrated MATH: **57.4 → 58.8%**.

**Вывод.** В этом рецепте RL улучшает выбор правильного ответа. В §5.2.2 авторы наблюдают улучшение **Maj@k**, но не **Pass@k**: результат не доказывает общего расширения reasoning capacity.

**Ограничения.** Успех всего пайплайна нельзя целиком приписать GRPO. Сравнения чужих моделей используют неодинаковые условия, включая voting. Отказ от critic не устраняет стоимость 64 rollouts и reward model. Результат сжатия памяти не является универсальной оценкой для современных реализаций.

**Связи.** [DAPO](#p17), [Dr. GRPO](#p18), [GSPO](#p22) меняют части исходного рецепта.

**Источник.** [v3, §2–5, таблицы 1–10, приложение A](https://arxiv.org/html/2402.03300v3).
</details>

<a name="p12"></a>

<details>
<summary><strong>P12 · Back to Basics / RLOO</strong> <sup>2024</sup> — REINFORCE с leave-one-out baseline — сильная простая альтернатива. <em>[Прочитан текст]</em></summary>

**[Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs](https://arxiv.org/html/2402.14740v2)**

*22 февраля 2024 · Ahmadian et al · исследование · 2402.14740v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Проверить, нужен ли сложный actor–critic для preference RLHF от сильной SFT-модели.

**Метод.** REINFORCE работает с наградой всей последовательности; RLOO использует остальные независимые ответы как baseline и обновляется по всем samples. Отдельный critic не нужен.

**Результаты авторов.** GPT-4 win rates, таблица 1: TL;DR **77.9 RLOO k=4 / 67.6 PPO / 66.6 DPO**; HH-Llama **64.1 / 32.0 / 61.9**. На HH-Pythia **RLOO k=2: 47.6**, лучше **k=4: 43.7** — больше samples не всегда лучше.

**Ограничения.** Checkpoint выбирается по **наибольшему test reward**. Авторы не валидируют simulated win rates человеческими оценками и не изучают reward overoptimization. Короткий контекст, две задачи и сильная инициализация ограничивают вывод «clipping не нужен»; long-CoT, MoE и async RL здесь не проверены. Дополнительные samples требуют генерации, поэтому экономия critic не равна пропорциональной экономии всего обучения.

**Связи.** [GRPO](#p11) использует другой group baseline; [GSPO](#p22) и [CFPO](#p75) изучают иные режимы нестабильности.

**Источник.** [v2, §2–7, таблицы 1–2, приложения A–E](https://arxiv.org/html/2402.14740v2).
</details>

<a name="paper-13-12"></a>
<a name="p34"></a>

<details>
<summary><strong>P34 · Single Training Algorithm</strong> <sup>2026</sup> — Совместное обучение SFT и RL исследуется в едином objective. <em>[Выборочно]</em></summary>

**[Training Foundation Models with a Single Algorithm](https://arxiv.org/html/2610.40564v1)**

*29 октября 2026 · Song et al · исследование · 2610.40564v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Song et al**

Unified training представляет pretraining, midtraining, SFT и подходящие RL updates как обучение по likelihood на меняющейся смеси статических данных и проверенных генераций. Стадийный pipeline становится частным случаем выбора пропорций.

**Результаты:** в контролируемых reasoning tasks и экспериментах с реальными midtraining data авторы показывают более выгодное соотношение accuracy/compute, улучшение покрытия и сохранения общих навыков. Одновременно обнаруживается компромисс: пропорции смеси по-разному влияют на accuracy, coverage и retention. Проверенные эксперименты не дают одного универсального процента улучшения.

> **Вывод:** часть различий между этапами можно выразить через целевые распределения и вес запросов; состав и расписание данных становятся объектом оптимизации наравне с loss.

> **Ограничение:** эквивалентность имеет условия. При генерации другой политикой likelihood update не обязательно равен текущему on-policy MaxRL gradient. Работа не доказывает, что произвольный RL-алгоритм можно без потерь заменить обычным SFT. [Unified training, v1](https://arxiv.org/html/2610.40564v1).

</details>

<a name="paper-13-23"></a>
<a name="p45"></a>

<details>
<summary><strong>P45 · MaxRL</strong> <sup>2026</sup> — Эффективность оценивания градиента связывается с likelihood успешных ответов. <em>[Выборочно]</em></summary>

**[Maximum Likelihood Reinforcement Learning](https://arxiv.org/html/2602.02710v1)**

*2 февраля 2026 · Tajwar et al · исследование · 2602.02710v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Tajwar et al.; MaxRL**

Для binary correctness feedback предлагается семейство целей, которое при увеличении sampling compute приближается к maximum likelihood правильного исхода. Важна нормировка по успешным генерациям, а не по всем попыткам.

**Результат:** в исследованных задачах MaxRL даёт более выгодный accuracy/coverage tradeoff; в дополнительных reasoning evaluations сообщается **до 20.5× экономии числа попыток** относительно GRPO для достижения сравнимого покрытия при **идеальном verifier**. Рассматриваются также режимы дефицита данных и более крупные reasoning models.

> **Вывод:** дополнительные rollouts могут менять приближаемую цель, а не только уменьшать дисперсию градиента. При конечном числе попыток estimator несмещён для соответствующей усечённой цели, не для точного maximum likelihood без условий.

> **Ограничение:** выигрыш с perfect verifier не равен 20.5× ускорению обычного serving или обучения. При нуле успешных генераций остаётся проблема отсутствия полезного сигнала. [MaxRL, v1](https://arxiv.org/html/2602.02710v1).

</details>

#### Нормировка, clipping и token credit

<a name="p17"></a>

<details>
<summary><strong>P17 · DAPO</strong> <sup>2025</sup> — AIME24: 30 у naive GRPO и 50 у полного рецепта. <em>[Прочитан текст]</em></summary>

**[DAPO: An Open-Source LLM Reinforcement Learning System at Scale](https://arxiv.org/html/2503.14476v2)**

*18 марта 2025 · Yu et al · исследование · 2503.14476v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Сделать long-CoT RL стабильным и воспроизводимым на Qwen2.5-32B.

**Метод.** Clip-Higher, dynamic sampling mixed-outcome групп, token-level loss и обработка слишком длинных ответов; correctness reward, без KL к reference.

**Результаты авторов.** Последовательная абляция AIME24 avg@32: naive GRPO **30**, overlong filtering **36**, Clip-Higher **38**, soft punishment **41**, token loss **42**, полный DAPO **50**. DeepSeek-R1-Zero-Qwen-32B в сравнении — **47**.

**Вывод.** Отбор полезных групп и детали нормировки существенно меняют результат одного семейства policy-gradient методов.

**Ограничения.** Последовательная абляция зависит от порядка добавления компонентов. **50% training steps** относительно R1-Zero не означает 50% GPU-hours: dynamic sampling увеличивает число генерируемых попыток. AIME avg@32 — средняя accuracy повторных генераций, а не majority-vote accuracy. В приложении A задачи переформулируются под целочисленный ответ; качество преобразования важно для reward.

**Источник.** [Полный текст, §3–4, таблица 1, приложения A–B](https://arxiv.org/html/2503.14476v2).

</details>

<a name="p18"></a>

<details>
<summary><strong>P18 · Dr. GRPO</strong> <sup>2025</sup> — Нормировка длины и reward меняет смещения обучения. <em>[Прочитан текст]</em></summary>

**[Understanding R1-Zero-Like Training: A Critical Perspective](https://arxiv.org/html/2503.20783v2)**

*26 марта 2025 · Liu et al · исследование · 2503.20783v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Отделить эффект RL от возможностей base model, prompt template и нормировки loss.

**Метод.** Dr. GRPO убирает деление на длину ответа и group reward std, заменяя normalizer глобальной константой. Отдельно изучаются prompts, base policies и наблюдаемая self-reflection.

**Результаты авторов.** Таблица 4: Oat-Zero-7B даёт **43.3% AIME24**, среднее пяти benchmarks **51.4** при generation budget **3000** токенов. R1-Distill-Qwen7B при 3000 токенов даёт среднее **28.5**, при 8000 — **54.7**: вывод о превосходстве зависит от бюджета. Приложение C сравнивает GRPO/Dr. GRPO на трёх независимых запусках.

**Вывод.** Удлинение ответа может отражать objective bias; наличие слов self-reflection не доказывает новый навык.

**Ограничения.** Нельзя приписывать весь результат Oat-Zero одной замене optimizer: рецепт также выбирает модель, template и вопросы. «Unbiased» относится к удаляемым весовым смещениям; clipped surrogate не становится универсально несмещённым off-policy estimator. Appendix A связывает mean-centered advantage с RLOO через множитель G/(G−1). Гипотеза о pretraining Qwen не проверяет закрытый training corpus напрямую.

**Источник.** [Полный текст, §2–3, таблицы 1–6, приложения A–H](https://arxiv.org/html/2503.20783v2).
</details>

<a name="paper-13-37"></a>
<a name="p58"></a>

<details>
<summary><strong>P58 · MCPO</strong> <sup>2026</sup> — Token credit даёт прирост, но нужно учитывать рост длины ответов. <em>[Прочитан текст]</em></summary>

**[Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards](https://arxiv.org/html/2611.14015v1)**

*10 ноября 2026 · Liu, Chen, Weng, Manoharan · исследование · 2611.14015v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Распределять sequence-level advantage между токенами без дополнительной модели или forward pass.

**Метод.** MCPO использует разницу двух максимальных next-token probabilities. Неуверенные токены получают больше положительного advantage и меньше отрицательного; средний advantage ответа сохраняется. Само правило весов заимствовано у предшествующего entropy-credit метода.

**Результаты авторов.** MiniCPM5-2B, LoRA, 200 steps, 2,048 задач на seed: macro avg@32 **29.40% GRPO → 35.95% MCPO**, разница **+6.55 п.п.**, 95% bootstrap CI **[4.14; 8.98]**, пять data seeds. На Qwen3-4B — **+4.75 п.п.**, три data seeds. Avg@32 здесь оценивает среднюю точность одного ответа, а не pass@32.

**Ограничения.** Ответы длиннее в 2–3 раза; сравнение уравнено по steps, не по сгенерированным токенам. Нет length-matched GRPO, entropy baseline, random-credit контроля или обучения с нулевой силой credit через тот же trainer. Seeds меняют задачи, но не optimization/evaluation noise. Для Qwen t-test даёт **p = 0.083**. Превосходство margin над entropy не проверено.

**Связи.** [Entropy mechanism](#p48), [High-entropy minority](#p49), [GRPO](#p11).

**Источник.** [v1, §2–5, Limitations, приложения A–C](https://arxiv.org/html/2611.14015v1).
</details>

<a name="paper-13-54"></a>
<a name="p75"></a>

<details>
<summary><strong>P75 · CFPO</strong> <sup>2026</sup> — Гладкий штраф уменьшает нестабильность при повторном использовании rollouts. <em>[Прочитан текст]</em></summary>

**[Clipping-Free Policy Optimization for Large Language Models](https://arxiv.org/html/2601.22801v1)**

*30 января 2026 · Çağatan, Akgün, Şahin, Zhao · исследование · 2601.22801v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Сохранить устойчивость при многократном использовании rollout batch без жёсткого clipping.

**Метод.** Clipped surrogate заменяется advantage-weighted квадратичным штрафом отклонения probability ratio от 1. Исследуются group-relative и RLOO advantages.

**Результаты авторов.** Llama3-8B RLHF, таблица 1: AlpacaEval-LC **7.25 RLOO → 11.26 CFPO**; IFEval **47.00 → 55.64**, при SFT **59.59**. Средний score шести capability-тестов, таблица 2: **0.531 → 0.577**, SFT **0.603**. Arena-Hard при этом **21.8 → 20.1**.

**Вывод.** Более плавные updates могут уменьшать деградацию и эксплуатацию длины ответа; выигрыша на всех метриках нет.

**Ограничения.** В cold-start опытах CFPO тоже разрушается при 16 iterations для некоторых размеров; это число повторных проходов по данным, а не общее число training steps. Frontier-scale модели не проверены. **Замечание к математике:** в тексте maximized quadratic objective назван convex; при ненулевом advantage его вторая производная отрицательна, поэтому он **concave по ratio**. Сам штраф выпуклый.

**Источник.** [Полный текст, §4–7, таблицы 1–10, приложения A–D](https://arxiv.org/html/2601.22801v1).

</details>

#### Off-policy, перенос опыта и масштабирование

<a name="p22"></a>

<details>
<summary><strong>P22 · GSPO</strong> <sup>2025</sup> — Sequence-level ratio стабилизирует обучение MoE в протоколе Qwen. <em>[Прочитан текст]</em></summary>

**[Group Sequence Policy Optimization](https://arxiv.org/html/2507.18071v2)**

*24 июля 2025 · Zheng et al · исследование · 2507.18071v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Стабилизировать RL для MoE и длинных reasoning-ответов.

**Метод.** Length-normalized sequence likelihood ratio и clipping на уровне ответа. GSPO-token позволяет варьировать advantages по токенам с stop-gradient конструкцией.

**Результаты авторов.** На cold-start Qwen3-30B-A3B показаны более устойчивые training curves и лучшие AIME24, LiveCodeBench и CodeForces curves при сопоставленных compute и запросах. В данном режиме GSPO обходится без Routing Replay, который нужен сравниваемому GRPO. Clipping ranges различаются: **3e-4/4e-4** у GSPO против **0.2/0.27** у GRPO.

**Вывод.** Единица взвешивания gradient влияет на устойчивость; нельзя переносить clipping thresholds между разными ratio.

**Ограничения.** В коротком отчёте результаты в основном представлены графиками, без общей таблицы абсолютных scores и полного набора seeds. Нормированный геометрическим средним ratio — изменённый surrogate, не обычный ненормированный importance weight. Результат одного MoE-протокола не доказывает превосходство на всех архитектурах.

**Источник.** [Полный текст, §3–5 и рисунки 1–3](https://arxiv.org/html/2507.18071v2).

</details>

<a name="paper-13-17"></a>
<a name="p39"></a>

<details>
<summary><strong>P39 · ENTR</strong> <sup>2026</sup> — Энтропия учитывается при ограничении off-policy updates. <em>[Выборочно]</em></summary>

**[Deconstructing Off-Policy Ratios: Entropy-Normalized Trust Regions for Asynchronous Reinforcement Learning](https://arxiv.org/html/2607.22186v5)**

*24 июля 2026 · Zhao et al · исследование · 2607.22186v5*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Zhao et al.; ENTR**

Фильтр updates нормирует допустимое изменение policy ratio по entropy токена, отделяя exploration от шума train–inference mismatch.

**Результаты:** лучший asynchronous score в **15 из 16** столбцов основной таблицы; исследована стабильность при отставании до **30 версий политики**. На DAPO-Math время шага меняется с **1356.47 s у synchronous GRPO до 514.84 s**, примерно **2.6×** быстрее. Vanilla async ещё быстрее — **491.26 s**, но хуже по устойчивости и качеству в исследованных режимах.

> **Вывод:** одинаковый порог для всех token ratios может удалять полезные high-entropy обновления и пропускать аномалии low-entropy токенов.

> **Ограничение:** 2.6× относится к времени шага при одинаковом оборудовании, а не к доказанному сокращению полного времени достижения произвольной целевой accuracy. Взаимодействия с replay и другими стабилизаторами полностью не исследованы. [ENTR, v5](https://arxiv.org/html/2607.22186v5).

</details>

<a name="paper-13-21"></a>
<a name="p43"></a>

<details>
<summary><strong>P43 · EAPO</strong> <sup>2026</sup> — Опыт предыдущей RL-политики используется как action-level prior. <em>[Аннотация]</em></summary>

**[Experience Augmented Policy Optimization for LLM Reasoning](https://raw.githubusercontent.com/mlresearch/v306/main/assets/lu26n/lu26n.pdf)**

*ICML 2026 · Lu et al · исследование · pmlr-eapo*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Lu et al.; EAPO**

Предыдущая RL-обученная policy используется как prior для действий; опыт внедряется в критических местах rollout, а не только повторяется как фиксированный старый текст. Для изменённого распределения используется адаптированная importance sampling correction.

**Результат:** авторы показывают улучшения над сравненными RLVR methods на **пяти benchmarks** для **Qwen2.5-Math-7B и Qwen3-8B**. Единую численную прибавку доступная аннотация не приводит, поэтому здесь она не приписывается.

> **Вывод:** опыт можно повторно использовать через поведение предыдущей политики в текущем процессе генерации; это другой механизм, чем хранение successful traces для дополнительного SFT loss.

> **Ограничение:** дополнительная policy и её вызовы имеют стоимость. Для сравнения с replay нужны полные budgets и единый sampling protocol. [Официальная публикация ICML/PMLR](https://proceedings.mlr.press/v306/lu26n.html).

</details>

<a name="paper-13-22"></a>
<a name="p44"></a>

<details>
<summary><strong>P44 · RL-PLUS</strong> <sup>2026</sup> — Внешние траектории помогают бороться со сжатием покрытия. <em>[Аннотация]</em></summary>

**[RL-PLUS: Countering Capability Boundary Collapse of LLMs in Reinforcement Learning with Hybrid-policy Optimization](https://aclanthology.org/2026.acl-long.1994.pdf)**

*ACL 2026 · Dong et al · исследование · acl-rlplus*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Dong et al**

Hybrid-policy optimization сочетает внутренние rollouts с внешними данными. Multiple importance sampling корректирует mismatch, а exploration-based advantage нацелен на малоизученные полезные пути.

**Результат:** эксперименты охватывают **шесть mathematical benchmarks и шесть OOD reasoning tasks**; заявлены средние относительные улучшения **до 69.2%** в исследованных конфигурациях и улучшение pass@k coverage.

> **Вывод:** добавление внешней информации в RL — один из способов противодействовать сужению problem-solving scope при чистом on-policy обучении.

> **Ограничение:** «до 69.2%» — максимальное заявленное относительное улучшение, а не +69.2 процентного пункта и не средний эффект во всех задачах. Внешние данные — дополнительный источник информации; это не чистое самоулучшение при неизменном информационном бюджете. В аннотации метод также назван R-PLUS. [RL-PLUS, ACL 2026](https://aclanthology.org/2026.acl-long.1994/).

</details>

<a name="paper-13-1"></a>
<a name="p30"></a>

<details>
<summary><strong>P30 · PBPT</strong> <sup>2026</sup> — Enigmata: 75.40 → 77.59; при слабой инициализации эффект больше. <em>[Выборочно]</em></summary>

**[Population-Based Post-Training for Large Language Models](https://arxiv.org/html/2611.29014v1)**

*21 ноября 2026 · Xu et al · исследование · 2611.29014v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Xu et al.; PBPT.** Несколько RLVR learners обучаются параллельно; успешные передают состояние более слабым, а гиперпараметры мутируют. Сравнение проводится с группой независимых learners при согласованных вычислительных бюджетах.

**Результаты авторов:**

- Enigmata, Qwen3.5-4B, настроенная инициализация: средняя test accuracy **75.40% → 77.59%**, то есть **+2.19 п.п.**
- Та же задача, неудачная инициализация: **40.87% → 76.40%**, **+35.53 п.п.**
- Nemotron, дополнительный эксперимент Qwen3.5-9B: **55.0 ± 3.4% → 63.8 ± 0.6%**; разброс относится к test means восьми learners.

В Enigmata числа усреднены по восьми участникам и оценкам последних 20% бюджета. Это не лучший единичный checkpoint. Самый большой эффект получен при заведомо слабой начальной конфигурации. Популяционное обучение требует ресурсов и не обещает такого же прироста одному запуску на одной GPU.

> **Вывод:** адаптация параметров во время обучения и восстановление после неудачных траекторий становятся самостоятельной частью post-training. [Статья и таблицы 1, 7](https://arxiv.org/html/2611.29014v1).

</details>

<a name="paper-13-18"></a>
<a name="p40"></a>

<details>
<summary><strong>P40 · Ring-Zero</strong> <sup>2026</sup> — Zero-RL масштабируется до trillion-parameter модели. <em>[Выборочно]</em></summary>

**[Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning](https://arxiv.org/html/2607.12395v1)**

*14 июля 2026 · Tang et al · исследование · 2607.12395v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Tang et al**

Исследуется zero-RL от 1T base model с curriculum, коррекцией training/inference ratios, self-distillation и последующими RL-стадиями.

**AIME 2026, pass@1, усреднение по 64 генерациям:** первая RL-стадия **84.2%**, self-distillation **88.1%**, вторая RL-стадия **92.5%**, вариант второй стадии с YaRN=2 **93.2%**. Для третьей стадии low/medium/high режимы дают **68.8% / 90.8% / 91.4%** на этом benchmark.

> **Вывод:** на большом масштабе авторы различают discovery и sharpening; исследуют не только правильность ответа, но также понятность, воспроизводимость и экономичность reasoning traces.

> **Ограничение:** финальный pipeline включает self-distillation, а поздние rewards используют LLM judge с reference answer. Все финальные результаты нельзя приписывать только чистому rule-based RL. 1T — размер модели, не число обучающих токенов; режимы reasoning используют разные budgets. [Ring-Zero, v1](https://arxiv.org/html/2607.12395v1).

</details>

<a name="p85"></a>

<details>
<summary><strong>P85 · OAPL</strong> <sup>2026</sup> — Регрессия optimal advantage позволяет учиться на существенно устаревших rollouts. <em>[Прочитан текст]</em></summary>

**[LLMs Can Learn to Reason Via Off-Policy RL](https://arxiv.org/html/2602.19362v2)**

*22 февраля 2026 · Ritter et al · исследование · 2602.19362v2*

**Чтение:** Прочитаны Основной текст и доступный текст приложения A; изображения графиков отдельно не оцифрованы · 1 декабря 2026.

**Задача.** Обучаться при рассогласовании inference policy и trainer без importance-sampling correction.

**Метод.** Squared regression связывает log-ratio политики с оценкой optimal advantage KL-регуляризованной задачи. KL задаётся относительно текущей **inference policy**, не неизменного исходного checkpoint. При синхронизации буфер очищается: внутри него сохраняется одно sampling distribution. На практике используются два отдельно настраиваемых β.

**Результаты авторов.** Математика: Qwen3-4B-Thinking-2507, три запуска, синхронизация через **50**, дополнительно **100** updates. Код: DeepSeek-R1-Distill-Qwen-14B, LiveCodeBench-v5, 279 задач; качество сопоставимо с переоценённым DeepCoder при примерно **200K против 650K генераций**. Приложение A указывает code lag **418 updates**.

**Ограничения.** Coding-checkpoint выбирается как лучший по оценке среди четырёх; math scaling-checkpoints — по среднему benchmark pass@1. Это ограничивает независимость итоговых scores. Авторы не воспроизвели исходные **60.6% DeepCoder** и сравнивают со своей оценкой. Экономия генераций не равна экономии токенов/GPU-hours; из кодовых training prompts удалены группы без успеха. Бесконечная устойчивость к policy lag не доказана.

**Связи.** [GSPO](#p22), [ENTR](#p39), [Relax](#p88), [границы RLVR](#p19).

**Источник.** [Зафиксированный текст · 2602.19362v2](https://arxiv.org/html/2602.19362v2).

</details>

#### Обучение во время решения задачи

<a name="p84"></a>

<details>
<summary><strong>P84 · TTT-Discover</strong> <sup>2026</sup> — Веса обновляются при решении конкретной задачи, а цель — найти лучший проверяемый результат. <em>[Выборочно]</em></summary>

**[Learning to Discover at Test Time](https://arxiv.org/html/2601.16175v2)**

*22 января 2026 · Yuksekgonul et al · исследование · 2601.16175v2*

**Чтение:** Выборочно прочитаны §3.2–3.3; §4.2 и §4.5, таблицы 4–5 и 8; полное чтение впереди · 1 декабря 2026.

**Зачем в сборнике.** Показывает режим test-time training, где растёт не только число попыток: параметры модели обновляются в ходе поиска решения.

**Метод.** Entropic objective усиливает лучшие rewards, а PUCT выбирает перспективные состояния из накопленного опыта. Основной setup: gpt-oss-120b, LoRA rank 32, **50 updates × 512 rollouts**. Это бюджет адаптации к задаче, не бесплатный inference.

**Результаты авторов.** TriMul на H100, таблица 4: время найденного лучшего kernel — **1161.2 μs**, лучший human submission — **1371.1 μs**, best-of-25,600 — **5390.3 μs**. В абляции, таблица 8, полный метод даёт **1203.10 μs**, search/reuse без TTT — **2060.70 μs**; это другой запуск и evaluator.

**Ограничения.** Оценивается лучший найденный kernel, а не средняя генерация или общие способности модели. В MLA-Decode преимущество над лучшим human submission статистически не подтверждено. Корректность kernels проверяется при заданных tolerances; перенос на полный workload отдельно не установлен. Остальные приложения и математические доказательства целиком не разобраны.

**Связи.** [OPTZero](#p60), [SPSD](#p61), [оценка бюджетов](src/LLM_posttraining_research/reference.md#evaluation).

**Источник.** [Зафиксированный текст · 2601.16175v2](https://arxiv.org/html/2601.16175v2).

</details>

#### Инфраструктура и маршрутизация MoE

<a name="p88"></a>

<details>
<summary><strong>P88 · Relax</strong> <sup>2026</sup> — Асинхронный pipeline отделяет throughput, policy staleness и устойчивость мультимодального RL. <em>[Прочитан текст]</em></summary>

**[Relax: An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at Scale](https://arxiv.org/html/2604.11554v2)**

*13 апреля 2026 · Zhang et al · исследование · 2604.11554v2*

**Чтение:** Прочитаны основной текст и приложения A–B; визуально проверены рисунки 1–11 и таблицы 1–2 · 1 декабря 2026.

**Зачем в сборнике.** Показывает, как scheduling, data movement и train–inference mismatch влияют на RL-эксперимент помимо выбора loss.

**Метод.** Раздельные сервисы ролей, внешний компонент TransferQueue, streaming micro-batches и синхронизация весов через Distributed Checkpoint Service. Staleness задаёт режим обучения. Поддерживаются multimodal understanding и многошаговые траектории. Независимый restart возможен для stateless/recomputable ролей; сбой Actor, Rollout или ActorFwd требует **глобального restart из checkpoint**, а не изолированного восстановления любого сервиса.

**Результаты авторов.** Qwen3-4B, DAPO-MATH-17k, 16 H800, таблица 1: **150.5 s/step veRL → 125.6 s Relax**, **1.20×**. По §5.3 обе системы работают **off-policy, staleness=1**; указание on-policy в аннотации/заключении расходится с описанием опыта. Отдельное сравнение режимов в таблице 2: **225.9 s colocate → 201.0 s async on-policy → 128.6 s async off-policy**, до **1.76×**. Qwen3-Omni-30B, 16 H20, staleness=2: **267.4 → 133.6 s/step**, **2.00×**, со сходным training reward около 0.93.

**Численная согласованность.** R3 replay на Qwen3-30B-A3B уменьшает train–rollout mismatch примерно на **38%**; overhead **1.9% Relax против 32% veRL**. Отдельная абляция Qwen3-4B, 8 H800, colocate GRPO: FP16 уменьшает absolute log-probability difference **0.0122 → 0.0016** относительно BF16; финальные rewards близки. Это наблюдение в конкретном стеке, не универсальное превосходство FP16.

**Ограничения.** Приложение A обсуждает примерно вдвое меньший GPU budget у colocate: wall-clock speedup нельзя приравнивать к экономии GPU-hours. Часть datasets proprietary; training reward и совпадение кривых не заменяют независимый тест качества или проверку реализации. Утверждение о монотонном росте AIME в B.1 сильнее рисунка 9: на нём есть колебания. Автомасштабирование описано как реализованное, но **не включённое в открытую версию**; generative image/audio/video RL отсутствует.

**Замечание составителя.** В §3.3 producer продолжает работу при gap < max_staleness, но §5.4 использует max_staleness=0 для on-policy. Текст не поясняет обработку этого граничного режима; это не установленная ошибка кода.

**Связи.** [ENTR](#p39), [OAPL](#p85), [PR2](#p89), [AsyncWebRL](#p65).

**Источник.** [Полный текст, §1–6, приложения A–B · 2604.11554v2](https://arxiv.org/html/2604.11554v2).

</details>

<a name="p89"></a>

<details>
<summary><strong>P89 · PR2 / PR3</strong> <sup>2026</sup> — Replay маршрута устраняет mismatch, но устаревание router требует отдельной коррекции. <em>[Прочитан текст]</em></summary>

**[PR2: Predictive Routing Replay for MoE-Based LLM Reinforcement Learning](https://arxiv.org/html/2606.00395v2)**

*29 мая 2026 · Dong et al · исследование · 2606.00395v2*

**Чтение:** Прочитаны основной текст и приложения A–G; визуально проверены рисунки 1–6 и таблицы 1–4 · 1 декабря 2026.

**Зачем в сборнике.** Отделяет численное рассогласование rollout/trainer от дрейфа MoE-router после нескольких updates на одном batch.

**Метод.** Evolution predictor добавляет bias к router logits перед выбором top-k; выбранные индексы сохраняются и replay используется при обучении. Predictor обучается отдельным KL-loss на cached features, с stop-gradient teacher текущего router, и отключён в replay forward. PR3 переносит предсказание в rollout engine; R2/R3 обозначают исходные replay baselines. Off-2/4/8 — число reuse updates на rollout batch, не произвольная временная задержка.

**Результаты авторов.** Qwen3-30B-A3B-Base, off-4: среднее четырёх math metrics **36.51% GSPO / 33.24% R2 / 46.24% PR2**. AIME оценивается Avg@32, AMC/HMMT Avg@16 — это не majority vote. На OLMoE off-2 среднее **47.33% GRPO → 47.46% PR2**: большого выигрыша во всех моделях нет. Приложение F, off-4: **42.73% R3 → 46.03% PR3**, среднее трёх seeds; PR3 проигрывает R3 на AMC23 off-4 и HMMT25 off-8.

**Что объясняет теория.** TV-bound ограничивает отклонение **bounded fixed-route gradient kernel**. KL-bound в B.2 получен для soft categorical relaxation; для hard top-k отдельно дан support-mass regret и условие совпадения индексов при положительном margin. Это не гарантия сходимости всего MoE-RL и не доказательство эквивалентности replay свободной маршрутизации. Дополнительные абляции сравнивают два predictor losses и два LR multipliers; они не устанавливают нечувствительность ко всем настройкам.

**Цена и ограничения.** Qwen3: index cache **25.2 MB**, feature cache **453 MB на response** (2K сохранённых позиций при 16K context). **0.69%** — дополнительный route-recording forward compute относительно active FFN, не end-to-end overhead. Qwen run: 32 H200 около 72 часов по E.1. Baselines отличаются KL/clipping, learning rate уменьшается с reuse; независимые training seeds явно указаны для F, но не для всех основных таблиц. На рисунке 3 PR2 генерирует более длинные ответы: одинаковое число steps не уравнивает token compute. Внешнее воспроизведение кода не выполнено.

**Связи.** [GSPO](#p22), [Relax](#p88), [OAPL](#p85).

**Источник.** [Полный текст, §1–6, приложения A–G · 2606.00395v2](https://arxiv.org/html/2606.00395v2).

</details>

#### Обзоры reasoning RL и классических RL-подходов

<a name="p78"></a>

<details>
<summary><strong>P78 · RL for Large Reasoning Models</strong> <sup>2025</sup> — Справочник по компонентам reasoning RL и спорам о его действии. <em>[Выборочно · обзор]</em></summary>

**[A Survey of Reinforcement Learning for Large Reasoning Models](https://arxiv.org/html/2509.08827v3)**

*10 сентября 2025 · Zhang et al · обзор · 2509.08827v3*

**Чтение:** Выборочно прочитаны §4.1–4.2; оглавление разделов 3 и 5. Полное чтение впереди · 1 декабря 2026.

**Зачем читать.** Когда уже понятен GRPO, но теряются связи между reward, sampling, regularization и утверждениями об обобщении.

**Что даёт.** Карта раздела 3 разделяет reward design, policy optimization и sampling; раздел 5 указывает на данные, среды и инфраструктуру. В прочитанных **§4.1–4.2** собраны противоположные результаты о sharpening/discovery и SFT/RL, включая роль initialization, feedback и длительности обучения.

**Как использовать.** По вопросу «что меняет RL?» открыть §4.1 и сопоставить [границы RLVR](#p19) с [ProRL](#p47). Для SFT — §4.2 и пару [P50](#p50)/[P51](#p51). Затем проверять конкретный протокол в первоисточнике.

**Ограничения.** v3 от **9 октября 2025**, 120 страниц: это большой справочник, целиком пока не прочитан. Объяснение результатов через forward/reverse KL требует предпосылок и не доказывает универсальную способность или неспособность любого RL к discovery. Пересказ экспериментов других авторов не является их повторным запуском.

**Источник.** [Зафиксированный текст · 2509.08827v3](https://arxiv.org/html/2509.08827v3).

[К указателю обзоров](#surveys)

</details>

<a name="p81"></a>

<details>
<summary><strong>P81 · Modularized RL on LLMs</strong> <sup>2026</sup> — Пространство RL-решений шире смены одного варианта GRPO на другой. <em>[Выборочно · обзор]</em></summary>

**[Modularized Reinforcement Learning on LLMs: From MDP Creation to Exploration and Learning](https://arxiv.org/html/2606.21943v1)**

*20 июня 2026 · Yang et al · обзор · 2606.21943v1*

**Чтение:** Выборочно прочитаны §2.3, §3.6, §4.6; оглавление раздела 5. Полное чтение впереди · 1 декабря 2026.

**Зачем читать.** Связать LLM post-training с классическим RL и увидеть, какие решения скрываются за стандартным training recipe.

**Что даёт.** Три уровня: создание MDP; exploration; learning. В §2.3 генерация формализована через prompt и prefix как state, следующий token как action и полную последовательность как episode. В §3.6 обсуждаются альтернативы state/action representation, termination и discounting.

**Полезное наблюдение.** В §4.6 авторы различают разнообразие токенов и разнообразие стратегий: temperature или entropy могут давать множество поверхностных вариантов одного решения. Предлагается проверять trajectory-level exploration и совместное действие методов, для которых пока мало прямых сравнений.

**Связи.** [Entropy mechanism](#p48), [MCPO](#p58), [ProRL](#p47). Хороший контекст для вопроса «что менять кроме advantage estimator?».

**Ограничения.** Указанные исследовательские пробелы — вывод классификации литературы, не доказательство, что перенос value-based/off-policy методов обязательно улучшит LLM. Совместное влияние предлагаемых компонентов ещё требуется измерять; весь обзор пока не прочитан.

**Источник.** [Зафиксированный текст · 2606.21943v1](https://arxiv.org/html/2606.21943v1).

[К указателю обзоров](#surveys)

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="generalization"></a>

### 03 · Обобщение и границы возможностей

Покрытие решений, перенос, entropy и сохранение других навыков. **Работ: 12.**

#### Границы возможностей и роль RL

<a name="p19"></a>

<details>
<summary><strong>P19 · RLVR beyond the base model?</strong> <sup>2025</sup> — Рост pass@1 нужно сопоставлять с покрытием решений при большом k. <em>[Прочитан текст]</em></summary>

**[Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/html/2504.13837v5)**

*18 апреля 2025 · Yue et al · исследование · 2504.13837v5*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Вопрос.** Улучшает ли RLVR охват решаемых задач или преимущественно вероятность уже доступных решений?

**Метод проверки.** Pass@k при k до 128–1,024 на математике, коде и visual reasoning; сравнения исходных и RL-checkpoints. Отдельно — шесть RL-алгоритмов на Qwen2.5-7B, 2,000 training задач Omni-MATH-Rule. Pass@k использует знание правильности ответа и не равен качеству доступного пользователю выбора ответа.

**Результаты авторов.** Таблица 4, Omni-MATH-Test: base → GRPO step 450 даёт pass@1 **10.2% → 28.3%**, но pass@256 **69.1% → 63.9%**. Таблица 2, AIME24 при k=1,024: **13.3% задач** решает только base, **0%** — только SimpleRL.

**Не универсальное сужение.** В собственной таблице 3 есть исключения: на MATH500 RLOO поднимает pass@256 **96.2% → 97.4%**. Конечный sampling budget и сходство perplexity не доказывают, что RL принципиально не способен освоить новые стратегии. Perplexity-анализ в основном тексте использует лишь две задачи; проверка корректности CoT охватывает подмножества.

**Границы вывода.** Это свидетельство поведения исследованных checkpoints, не теорема об upper bound base model. При увеличении rollout count также меняется compute; закрытые frontier pipelines изолированно не проверены. Изображения prompt templates приложения D отдельно не транскрибировались.

**Связи.** [ProRL](#p47) проверяет более длительное обучение и exploration; [Demystifying](#p27) — роль информации в reward.

**Источник.** [v5, §2–7, таблицы 2–4, текст приложений A–E](https://arxiv.org/html/2504.13837v5).
</details>

<a name="paper-13-4"></a>
<a name="p27"></a>

<details>
<summary><strong>P27 · Demystifying RL Post-Training</strong> <sup>2026</sup> — Результат зависит от исходного распределения, reward и данных. <em>[Прочитан текст]</em></summary>

**[Demystifying Reinforcement Learning Post-Training of Language Models](https://arxiv.org/html/2608.24949v2)**

*24 августа 2026 · Clay et al · исследование · 2608.24949v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Разделить влияние base distribution, плотности reward и разнообразия prompts.

**Метод.** Контролируемая генерация целевой строки и решение одной задачи AIME; prior искусственно повышается/понижается через SFT. Отдельно изучаются случайные rewards на узком и широком наборе prompts.

**Результаты авторов.** На одной задаче AIME Qwen2.5-7B-Instruct: исходная accuracy **3.92%**, после sparse reward **10.2%**, dense PRM **92.2%**; оценка по **128** генерациям. На строковой задаче Qwen3-1.7B dense reward даёт **48.8%**, sparse — **10.0%**.

**Вывод.** Доступность полезных промежуточных сигналов меняет exploration bottleneck. Эффект random rewards зависит и от prompts, и от prior модели.

**Ограничения.** Один специально разобранный AIME-пример, тщательно заданные milestones и Qwen2.5-32B judge — не широкий reasoning benchmark. Dense feedback несёт дополнительную информацию. Ноль успехов при конечном sampling не доказывает нулевую вероятность поведения. В приложении C.1 формула sparse reward требует длину строго больше целевой строки, хотя пояснение предполагает награду за точное совпадение; для воспроизведения нужно сверить код.

**Источник.** [Полный текст, таблицы 1–2, приложения A–G](https://arxiv.org/html/2608.24949v2).
</details>

<a name="paper-13-13"></a>
<a name="p35"></a>

<details>
<summary><strong>P35 · How RL Reshapes Reasoning</strong> <sup>2026</sup> — Перенос, покрытие и scaling рассматриваются совместно. <em>[Аннотация]</em></summary>

**[How RL Reshapes LLM Reasoning: Transferability, Coverage, and Scaling Laws](https://arxiv.org/html/2610.04158v1)**

*3 октября 2026 · Cheng, Huang, Zhu, Sojoudi · исследование · 2610.04158v1*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Cheng, Huang, Zhu, Sojoudi**

Исследование Qwen и Gemma связывает перенос между задачами с изменением выбора стратегий рассуждения.

**Результат:** после математического RL наблюдаются и междоменные улучшения, и забывание; покрытие при большом sampling budget на одних задачах растёт, на других падает. Предложена двухэтапная модель: сначала выбор стратегии, затем её исполнение для конкретной задачи. В рамках этой модели анализируется implicit bias RL и обосновываются формы log-sigmoid/log-linear scaling laws.

> **Вывод:** даже без расширения набора доступных стратегий их перераспределение способно одновременно улучшить одни задачи и ухудшить другие. Поэтому спор «RL расширяет способности или только перераспределяет вероятности» требует указания задачи и бюджета.

> **Ограничение:** теоретическая модель не является доказанным полным описанием реальной LLM; конкретный универсальный коэффициент scaling из аннотации не выводится. [How RL Reshapes LLM Reasoning](https://arxiv.org/abs/2610.04158).

</details>

<a name="paper-13-25"></a>
<a name="p47"></a>

<details>
<summary><strong>P47 · ProRL</strong> <sup>2025</sup> — Продолжительное RL исследует выход за наблюдаемое покрытие base model. <em>[Прочитан текст]</em></summary>

**[ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models](https://arxiv.org/html/2505.24864v1)**

*30 мая 2025 · Liu et al · исследование · 2505.24864v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Вопрос.** Может ли более длительное RL увеличить охват решений относительно исходного checkpoint?

**Метод.** ProRL стартует с **DeepSeek-R1-Distill-Qwen-1.5B**, уже обученного на teacher traces. GRPO с DAPO-компонентами, KL и сбросами reference/optimizer; 136K задач пяти направлений, более 2K steps, около **16K GPU-hours**. Между стадиями меняются reward shaping, состав данных, rollout count и длина контекста.

**Результаты авторов.** Средний math pass@1 **44.45% → 60.14%**, code **23.08% → 37.49%** (таблицы 1–2). На OOD boxnet средний reward **0 → 7.91%**; pass@k анализ показывает случаи роста охвата. Есть и режимы с уменьшением охвата или ранним плато (§4.2).

**Ключевые ограничения.** Сбросы и настройки направляются validation blend, который включает подмножества итоговых **AIME24, GPQA, IFEval, Codeforces** (приложение E). Это делает итоговые оценки менее независимыми. Нет изолированной абляции, отделяющей длительность обучения от остальных изменений. На Reasoning Gym часть слабости исходной модели связана с неверным форматом ответа.

**Границы вывода.** Ноль успехов при конечном sampling не доказывает нулевую вероятность решения. Creativity Index относительно DOLMA измеряет текстовое перекрытие, не самостоятельную новизну алгоритма рассуждений; это не весь pretraining corpus модели. Результаты одной модели 1.5B не устанавливают универсальный scaling law.

**Связи.** [RLVR boundary](#p19): другие initialization, длительность и training mixture; читать как проверку условий, а не окончательное разрешение спора.

**Источник.** [v1, §2–4, таблицы 1–3, текст приложений A–F](https://arxiv.org/html/2505.24864v1).
</details>

<a name="paper-13-36"></a>
<a name="p57"></a>

<details>
<summary><strong>P57 · Coverage Collapse / APMD</strong> <sup>2026</sup> — Теория связывает сохранение покрытия со сменой reference policy. <em>[Выборочно]</em></summary>

**[A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](https://arxiv.org/html/2611.14467v1)**

*10 ноября 2026 · Huang et al · исследование · 2611.14467v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Huang, Jiang, Kakade, Malladi, Krishnamurthy, Foster**

Работа анализирует coverage — насколько легко base model генерирует оптимальные ответы.

**Теоретический результат:** REINFORCE-подобная оптимизация может уменьшать вероятность оптимальных ответов почти до нуля даже при росте reward; сходимость в построенных случаях требует экспоненциально много шагов. Проблема сохраняется с exact gradients и фиксированным KL reference. **Approximate Policy Mirror Descent (APMD)** со сбросами reference к последней policy позволяет получить coverage-preserving guarantees для исследованных семейств алгоритмов.

> **Вывод:** KL к неизменной исходной модели и KL с последовательными reference resets имеют разные свойства; регуляризация может упрощать локальную подзадачу, а resets — позволять общий прогресс.

> **Ограничение:** end-to-end guarantees относятся к **softmax linear policies на фиксированных pretrained features** и явно сформулированным предпосылкам. Это не доказанная гарантия глобальной сходимости full-parameter transformer RL. Нового общего benchmark score работа не заявляет. [Теория, v1](https://arxiv.org/html/2611.14467v1).

</details>

#### Entropy, перенос и забывание

<a name="paper-13-9"></a>
<a name="p31"></a>

<details>
<summary><strong>P31 · Endogenous Forgetting</strong> <sup>2026</sup> — Рост целевой награды может сопровождаться потерей других навыков. <em>[Выборочно]</em></summary>

**[Endogenous Forgetting in RL Post-Training](https://arxiv.org/html/2611.35529v1)**

*26 ноября 2026 · Shen, Milani, Krishnamurthy, Ash · исследование · 2611.35529v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Shen, Milani, Krishnamurthy, Ash**

Исследуется забывание, вызванное самим обучением: меняющаяся политика определяет, какие полезные примеры будут доступны на следующих шагах. Успешные траектории сохраняются и возвращаются через дополнительный supervised replay loss.

**Результаты:**

- Math, Qwen3-8B-Base: pass@1 **34.4% → 41.3%**, pass@64 **68.8% → 75.5%**.
- Coding, Qwen3-1.7B-Base: pass@1 **63.0% → 65.2%**, pass@64 **70.3% → 83.7%**.
- Coding, Llama3.2-3B-Instruct: pass@1 **60.5% → 59.6%**, хотя pass@64 растёт **69.8% → 77.9%**.

> **Вывод:** сохранение ранее найденных решений уменьшает осцилляции и потерю доступных способов решения; покрытие и первая попытка могут изменяться по-разному.

> **Ограничение:** основные сравнения выровнены по числу gradient steps. Дополнительный replay loss имеет стоимость; эти цифры сами по себе не доказывают выигрыш при одинаковых FLOPs. Это supervised replay, а не обычное importance-weighted повторение старых RL updates. [Статья, v1](https://arxiv.org/html/2611.35529v1).

</details>

<a name="paper-13-26"></a>
<a name="p48"></a>

<details>
<summary><strong>P48 · Entropy Mechanism</strong> <sup>2025</sup> — Падение энтропии ограничивает дальнейшее исследование решений. <em>[Прочитан текст]</em></summary>

**[The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models](https://arxiv.org/pdf/2505.22617v1)**

*28 мая 2025 · Cui et al · исследование · 2505.22617v1*

**Чтение:** Прочитаны основной текст и приложения A–E, включая доказательства; визуально проверены рисунки 1–14, таблицы 1–2 и Listing 1 в PDF v1 · 1 декабря 2026.

**Зачем в сборнике.** Одна из основных работ о том, как policy updates меняют разнообразие генераций и почему training reward может перестать расти после раннего падения энтропии.

**Наблюдение.** Без вмешательств через entropy bonus или reference KL авторы подгоняют зависимость $`R=-a e^H+b`$ между validation score и средней token entropy в исследованных запусках. В серии из 11 моделей первые 200 из 2400 gradient steps дают **76% суммарного прироста** и расходуют **73% исходной энтропии**. Это доли изменения внутри запусков, не accuracy. Ранняя подгонка по 15% обучения у Qwen2.5 даёт RMSE финального score **0.5 п.п. math / 1.9 п.п. code**. §2.6 прямо признаёт другие entropy patterns у иных моделей/режимов; формула не устанавливает универсальный потолок RL.

**Механизм и метод.** Для tabular softmax при малом шаге изменение условной энтропии в первом порядке связано с **минус covariance log-probability и изменения logits**. Для vanilla PG и natural PG выражения различаются дополнительным множителем вероятности. Эмпирическая LLM-проверка использует bandit view и length-normalized log-probabilities, а не буквально табличную модель. **Clip-Cov** отключает gradients у малой выбранной доли high-covariance токенов; **KL-Cov** штрафует high-covariance токены относительно rollout policy. High-covariance и high-entropy — разные критерии.

**Результаты авторов.** DAPO-MATH, Qwen2.5-32B, таблица 2: среднее семи math metrics **45.8 GRPO / 47.2 clip-higher / 50.3 Clip-Cov / 52.2 KL-Cov**. KL-Cov AIME24 **21.8 → 36.8**, AIME25 **16.2 → 30.8** относительно GRPO; AIME/AMC — **avg@32**, остальные greedy. На 7B среднее **38.6 → 40.6** для KL-Cov. Нет превосходства каждого метода на каждой задаче: Clip-Cov AMC на 32B **67.2** против **69.7 GRPO**.

**Ограничения и стоимость.** Кривые сравниваются по training steps; методы увеличивают длину ответов, поэтому одинаковый compute и GPU-hour выигрыш не установлены. Clip-Cov исключает лишь **0.02%** токенов; KL-Cov выбирает **0.2% на 7B / 0.02% на 32B**, но это не соответствующая экономия обучения. В §4.5 авторы не находят однозначной связи intervened entropy с качеством и оставляют оптимальный уровень энтропии открытым. Наблюдаемый провал некоторых entropy/KL coefficients не доказывает бесполезность любой entropy regularization. Несколько evaluation samples не заменяют независимые training seeds.

**Замечание составителя.** Формула (14) записана через KL, но **Listing 1 использует `abs(log_prob - old_log_prob)`**. Это требует различать заявленный objective и приведённый вычислительный proxy; внешний код не проверен. Формула (12) также не показывает обычный PPO clipping, присутствующий в Listing 1 для Clip-Cov. В summary §2 есть типографическое расхождение положения b; выше использована формула (6), согласующаяся с основной подгонкой. Чтение доказательств не означает независимой проверки всех их переходов для full-parameter transformer.

**Связи.** [High-Entropy Minority Tokens](#p49), [DAPO](#p17), [ProRL](#p47), [Coverage Collapse](#p57).

**Источник.** [Зафиксированный PDF, §1–6, приложения A–E · 2505.22617v1](https://arxiv.org/pdf/2505.22617v1).

</details>

<a name="paper-13-27"></a>
<a name="p49"></a>

<details>
<summary><strong>P49 · Beyond the 80/20 Rule</strong> <sup>2025</sup> — Небольшая доля высокоэнтропийных токенов особенно важна для RL. <em>[Выборочно]</em></summary>

**[Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning](https://arxiv.org/html/2506.01939v2)**

*2 июня 2025 · Wang et al · исследование · 2506.01939v2*

**Чтение:** Выборочно прочитаны §1–5, включая setup, таблицы 1–2 и analysis; §6–8 и приложения не дочитаны. Чтение остановлено по просьбе пользователя · 1 декабря 2026.

**Зачем в сборнике.** Проверяет, насколько результаты RLVR зависят от того, на каких позициях последовательности применяется policy-gradient loss.

**Метод.** DAPO с gradients только на верхних 20% позиций по entropy в (micro-)batch; loss нормируется по числу выбранных позиций. Entropy относится к распределению next-token на данной позиции, а не к слову как таковому. Остальные токены продолжают участвовать в генерации и контексте; это не удаление 80% текста и не доказанная экономия 80% compute.

**Результаты авторов, проверенные по §5 и таблице 2.** Qwen3-32B: AIME24 **55.83 → 63.54**, AIME25 **45.63 → 56.67**; среднее шести benchmarks **66.59 → 70.69**. Qwen3-14B: среднее **61.40 → 64.39**; Qwen3-8B **53.71 → 54.23**, при этом AMC23 снижается **77.81 → 77.19**. Это **средняя accuracy по 16 генерациям**, T=1, а не pass@16 или majority vote.

**Что важно для сравнения.** Средняя длина ответа на 32B растёт **5848.80 → 7227.03 токена**, на 14B **4752.16 → 7628.44**. Поэтому gain не изолирован от inference/training token budget. Дополнительный результат AIME24 **68.12** получен после продолжения обучения и увеличения max response **20480 → 29696**; он не относится к исходному сравнению при том же лимите. Llama-8B требует cold-start SFT на 10K teacher responses; авторы называют этот перенос менее убедительным из-за низкой абсолютной accuracy.

**Ограничения текущего разбора.** Ratio sweep 10/20/50/100% поддерживает пользу selection в проверенных конфигурациях, но не универсальную оптимальность 20%. Word-cloud и decoding-temperature анализ — отдельные виды свидетельств, а не доказательство семантической роли каждого high-entropy токена. Общие обсуждения и все визуальные примеры приложений ещё не проверены. High-entropy selection следует отличать от high-covariance interventions в [Entropy Mechanism](#p48).

**Источник.** [§1–5, таблицы 1–2 · 2506.01939v2](https://arxiv.org/html/2506.01939v2).

</details>

<a name="paper-13-42"></a>
<a name="p63"></a>

<details>
<summary><strong>P63 · Post-Training Shifts Confidence</strong> <sup>2026</sup> — Один confidence-based способ выбора по-разному работает после SFT, RL и OPD. <em>[Выборочно]</em></summary>

**[Post-Training Shifts Confidence: A Three-Stage Analysis of How SFT, RL, and OPD Shape Pre-, Intra-, and Post-CoT Calibration](https://arxiv.org/html/2607.13753v1)**

*15 июля 2026 · Li et al · исследование · 2607.13753v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Li et al.; PosConf**

Confidence оценивается до reasoning, внутри траектории и после неё, отдельно для выбора сложности, остановки и агрегации.

**Результат:** у Qwen-RL средняя accuracy агрегации по четырём math benchmarks **57.4% majority vote → 63.5% PosConf-Top-5%**, **+6.1 п.п.** Однако у Qwen-SFT та же стратегия даёт **59.8% → 53.2%**, у Qwen-OPD — **58.5% → 54.7%**.

> **Вывод:** после разных видов post-training полезный confidence signal находится в разных частях reasoning trace; OPD может быть информативен рано и обратно откалиброван позднее.

> **Ограничение:** PosConf — прежде всего процедура использования уже обученной модели на инференсе, не новый RL optimizer. Интервалы определяются по анализу траекторий и зависят от модели; один удачный confidence filter нельзя переносить на все checkpoints. [PosConf, v1](https://arxiv.org/html/2607.13753v1).

</details>

#### Сопоставление SFT и RL

<a name="paper-13-28"></a>
<a name="p50"></a>

<details>
<summary><strong>P50 · SFT Memorizes, RL Generalizes</strong> <sup>2025</sup> — Обобщение сравнивается на контролируемых изменениях задач. <em>[Прочитан текст]</em></summary>

**[SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training](https://arxiv.org/html/2501.17161v2)**

*28 января 2025 · Chu et al · исследование · 2501.17161v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Вопрос.** Как SFT и RL переносятся на изменение правил и визуального входа?

**Опыт.** Llama-3.2-Vision-11B, две среды: карточная арифметика GeneralPoints и навигация V-IRL. RL — PPO с несколькими попытками и сообщениями verifier; оба метода стартуют с SFT-initialized checkpoint. В основном SFT baseline использует оптимальные single-turn ответы; приложение C отдельно проверяет suboptimal revision trajectories на GP-L.

**Результаты авторов.** При смене правил GP-L: **11.5% → 15.0% RL**, **11.5% → 3.4% SFT**. При визуальном переносе V-IRL полный успех маршрута **16.7% → 77.8% RL**, SFT — **11.1%**; benchmark содержит **18 маршрутов** в девяти городах.

**Важное различие метрик.** При смене правил V-IRL-VL улучшение **35.7% → 45.0%** относится к отдельным действиям; успех целого маршрута у обоих методов остаётся **не выше 1%** (приложение D.2).

**Границы вывода.** Это две среды и один backbone, не общий закон о SFT. Reward включает не только финальный успех: есть штрафы за неверные карты/landmarks. Без подходящей SFT-initialization RL не обучается; чрезмерно переобученный checkpoint тоже не восстанавливает OOD. Бюджет сопоставляют по оценке FLOPs, не измеренному времени.

**Связи.** Читать вместе с [Debunk the Myth](#p51): различаются training data, feedback и постановки, поэтому заголовки не составляют прямого опровержения.

**Источник.** [v2, §4–6, приложения A–D](https://arxiv.org/html/2501.17161v2).
</details>

<a name="paper-13-29"></a>
<a name="p51"></a>

<details>
<summary><strong>P51 · Debunk the Myth</strong> <sup>2025</sup> — Разнообразие инструкций и CoT меняют выводы о слабости SFT. <em>[Прочитан текст]</em></summary>

**[Debunk the Myth of SFT Generalization](https://arxiv.org/html/2510.00237v1)**

*30 сентября 2025 · Lin, Sang, Wang, Zhang · исследование · 2510.00237v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Проверить, вызваны ли провалы SFT при переносе самим objective или устройством демонстраций.

**Метод.** Два домена — Sokoban и General Points; варьируются инструкции и сложность. Сравниваются answer-only SFT, разнообразие prompts, CoT и warm-started GRPO.

**Результаты авторов.** Qwen, Sokoban Complex: answer-only **0.19**, Diversity + CoT **0.40**, RL **0.10**. На General Points Five Cards у Llama SFT Diversity + CoT даёт **0.23**, а RL **0.37**: SFT выигрывает не везде. Это success rates от 0 до 1 из таблицы 1.

**Вывод.** Разнообразие инструкций устраняет часть поверхностного переобучения; CoT помогает при росте сложности.

**Ограничения.** CoT получены от **RL-дообученного Qwen3-8B** с rejection sampling из 16 ответов. Поэтому сравнение не показывает, что построение сильного SFT-пайплайна обходится без RL-ресурсов. Checkpoint выбирается по среднему оцениваемых метрик; два домена и два backbone не задают универсального ранжирования SFT и RL. Описания генерации Sokoban в §4.2 и B.2 различаются (BFS/DFS и размеры сред).

**Источник.** [Полный текст, таблица 1, приложения A–C](https://arxiv.org/html/2510.00237v1).

</details>

#### Механистический анализ обобщения

<a name="p87"></a>

<details>
<summary><strong>P87 · Feature-Level RL Generalization</strong> <sup>2026</sup> — Интервенции в общие features проверяют механизм переноса за пределы training domain. <em>[Прочитан текст]</em></summary>

**[Why Does Reinforcement Learning Generalize? A Feature-Level Mechanistic Study of Post-Training in Large Language Models](https://arxiv.org/html/2604.25011v1)**

*27 апреля 2026 · Shi et al · исследование · 2604.25011v1*

**Чтение:** Прочитаны основной текст, Limitations и приложения A–B; визуально проверены рисунки 1–13 и таблицы 1–5 · 1 декабря 2026.

**Зачем в сборнике.** Дополняет сравнение benchmark scores механистическим анализом: какие изменения внутренних представлений связаны с переносом после RL?

**Метод.** Qwen3-4B-Base и Qwen2.5-7B адаптируются на **47K математических вопросов**: GRPO получает correctness reward, SFT — отфильтрованные CoT от Qwen3-32B-Instruct. Sparse Crosscoders совмещают активации среднего слоя; three-model вариант сравнивает base/SFT/RL в общей базе features. По 32768 features обучаются на 200M reasoning + 200M general tokens. NRN/MAS измеряют относительные нормы decoder, а не семантику feature напрямую.

**Результаты авторов.** Таблица 1, Qwen3: MATH500 **26.0 base / 68.4 SFT / 77.0 RL**, CommonsenseQA **20.1 / 19.6 / 50.5**. Однако у Qwen2.5 CommonsenseQA после RL **77.6 → 76.1**: улучшение относительно SFT не всегда означает улучшение относительно base. В распределениях NRN/MAS SFT имеет больше крайних, специфичных для модели features; RL больше сохраняет общие. Дополнительный Llama3.1-8B-Instruct эксперимент показывает сходную качественную картину.

**Интервенции и знаменатель.** Features выбираются на примерах, где base ошибся, RL решил, с порогом 20% максимального activation-difference score и пересечением по пяти задачам: **50 features Qwen3 / 16 Qwen2.5**. Выключение вызывает ошибки на **46.2% / 43.9%** этих ранее правильных RL примеров OpenBookQA/CommonsenseQA у Qwen3. Усиление до активации 3.0 исправляет **55.6%** выбранных SciQ примеров Qwen2.5. В B.4 новые LogiQA/PIQA не участвуют в выборе features, но оценка **снова ограничена generalization-critical subset**: например, Qwen2.5 PIQA +32.9. Ни одно из этих чисел не является приростом accuracy всего benchmark.

**Ограничения.** Одинаковые prompts не означают одинаковую информацию или compute: teacher traces против outcome reward, learning rates **5e−5 SFT / 1e−6 RL**, разные траектории; один epoch не уравнивает бюджет. Используются последние checkpoints; повторы AIME×10 и MATH500×3 — оценочные, а не заявленные независимые training seeds. Crosscoder может пропускать функционально важные структуры. Интервенции показывают причинное влияние в данном представлении, но не устанавливают единственный универсальный механизм обобщения и не предлагают проверенный новый training objective.

**Замечание составителя.** §3.1 объясняет, почему индексы features независимых crosscoders несопоставимы; §5.2 обучает отдельный crosscoder на каждый checkpoint и сравнивает overlap/ranks. В тексте не описана процедура сопоставления этих баз между checkpoints. Поэтому динамику turnover следует читать с этой методической неопределённостью; это не подтверждённая ошибка реализации. Отдельный random-feature intervention control в представленном тексте не найден.

**Связи.** [SFT Memorizes](#p50), [Debunk the Myth](#p51), [CapTrack](#p86).

**Источник.** [Полный текст, §1–8, Limitations, приложения A–B · 2604.25011v1](https://arxiv.org/html/2604.25011v1).

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="transfer"></a>

### 04 · Дистилляция и перенос опыта

Teacher traces, контекст, feedback и обучение на собственных генерациях. **Работ: 10.**

#### Контекст, feedback и self-distillation

<a name="paper-13-8"></a>
<a name="p23"></a>

<details>
<summary><strong>P23 · OPCD</strong> <sup>2026</sup> — Контекст teacher закрепляется через обучение на траекториях student. <em>[Прочитан текст]</em></summary>

**[On-Policy Context Distillation for Language Models](https://arxiv.org/html/2602.12275v2)**

*12 февраля 2026 · Ye et al · исследование · 2602.12275v2*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Закрепить полезный контекст teacher в параметрах student, чтобы убрать этот контекст на инференсе.

**Метод.** Student генерирует без контекста; frozen teacher оценивает те же префиксы с контекстом. Минимизируется token-level reverse KL по top-256 токенам student. Отдельно изучены извлечённый опыт и system prompts.

**Результаты авторов.** В таблице 1 Qwen3-8B на математике: base **75.0**, off-policy context distillation **78.5 ± 0.5**, OPCD **79.7 ± 0.5**. Frozen Lake, Qwen3-1.7B: **6.3 / 22.9 ± 4.0 / 26.5 ± 6.4**. В таблице 5 Sokoban: обновляемый self-teacher **18.8**, frozen teacher **53.9**.

**Вывод.** On-policy контекстная дистилляция полезна в этих режимах; одновременное изменение teacher может дестабилизировать обучение.

**Ограничения.** Приложения A.3 и B.2 описывают выбор checkpoints по **test accuracy**; это ограничивает интерпретацию итоговых test scores. На safety Llama-3.2-3B OPCD **83.1** уступает off-policy **83.3**. Teacher inference, подготовка и отбор контекста требуют дополнительных вычислений.

**Источник.** [Полный текст, таблицы 1–6, приложения A–B](https://arxiv.org/html/2602.12275v2).

</details>

<a name="paper-13-15"></a>
<a name="p37"></a>

<details>
<summary><strong>P37 · From Rollouts to Recipes</strong> <sup>2026</sup> — Политика использует извлечённые рецепты; источник teacher targets важен. <em>[Выборочно]</em></summary>

**[From Rollouts to Recipes: Self-Contained Post-Training for LLMs](https://arxiv.org/html/2609.01422v1)**

*1 сентября 2026 · Li et al · исследование · 2609.01422v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Li et al.; Self-Routing**

Correctness и confidence определяют, какой пример отправить в GRPO, self-distillation, regularization или пропустить.

**Результаты Qwen3-4B:** среднее шести benchmarks **61.0% у base, 66.8% у uniform GRPO, 70.4% у uniform OPSD и 73.7% у Self-Routing**. AIME25: **54.1% → 74.9%** относительно base; GPQA-Diamond: **49.3% → 60.4%**. Но MMLU-Pro остаётся ниже base: **59.2% → 58.1%**.

> **Вывод:** разные состояния обучаемости примеров могут требовать разных updates; общий прирост не исключает локальную регрессию.

> **Ограничение:** в описанной реализации teacher trajectory для OPSD готовится offline с ground-truth answer и повторно используется. «Без внешнего teacher» не означает «без правильных ответов» или отсутствие дополнительной подготовки данных. Сравнение относится к конкретным uniform baselines и рецепту. [Self-Routing, v1](https://arxiv.org/html/2609.01422v1).

</details>

<a name="paper-13-16"></a>
<a name="p38"></a>

<details>
<summary><strong>P38 · u-OPSD</strong> <sup>2026</sup> — Self-distillation исследуется без внешней разметки в заявленном режиме. <em>[Выборочно]</em></summary>

**[On-Policy Self-Distillation without Any Supervision](https://arxiv.org/html/2608.06296v1)**

*6 августа 2026 · Li et al · исследование · 2608.06296v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Li et al.; u-OPSD**

Согласие собственных генераций формирует pseudo-answer, которым обусловлен teacher; его сигнал применяется к префиксам неудачной генерации student.

**Среднее пяти math benchmarks, non-thinking mode:**

- Qwen3-4B: base **40.96%**, GRPO **45.86%**, supervised OPSD **46.29%**, u-OPSD **49.49%**.
- Qwen3-8B: base **43.57%**, OPSD **52.04%**, u-OPSD **54.31%**.

> **Вывод:** в этой постановке внутренний consensus может дать полезный плотный сигнал без ground-truth solutions на обучающем этапе; выигрыш над base составляет **8.53 и 10.74 п.п.**

> **Ограничение:** используется предобученная модель и набор prompts; consensus может быть ошибочным. В таблице non-thinking выбран best checkpoint. AIME/HMMT оцениваются через avg@12, MATH500/AMC23 — avg@4, с максимальной генерацией 38k; это не consensus@k. В thinking mode преимущества заметно меньше. [u-OPSD, v1](https://arxiv.org/html/2608.06296v1).

</details>

<a name="paper-13-19"></a>
<a name="p41"></a>

<details>
<summary><strong>P41 · Denser ≠ Better</strong> <sup>2026</sup> — Плотный teacher signal не гарантирует лучшего continual post-training. <em>[Выборочно]</em></summary>

**[Denser ≠ Better: Limits of On-Policy Self-Distillation for Continual Post-Training](https://arxiv.org/html/2607.01763v1)**

*2 июля 2026 · Wang et al · исследование · 2607.01763v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Wang et al**

Работа проверяет гипотезу, что более плотный token-level feedback сам по себе делает continual learning устойчивее.

**Результат teacher ablation, Math-SDPO:** при постоянном EMA с α=5% AIME Acc@8 составляет **34.38%**, среднее пяти задач **65.34%**. При согласованном restart-and-freeze с γ=40% — **55.00%** и **71.84%** соответственно. Периодическое полное обновление teacher даёт среднее **72.94%** против **71.88%** у полностью frozen teacher.

> **Вывод:** teacher должен быть достаточно актуальным, но стабильным между обновлениями. В continual post-training dense self-distillation может усиливать дрейф и забывание; дополнительные CoT targets помогают не во всех доменах.

> **Ограничение:** результаты относятся к SDPO и выбранным режимам. Они не опровергают эффективность всех OPD-методов и не показывают, что sparse reward всегда лучше. Приведённые числа — teacher ablation, не полная оценка всех continual runs. [Denser ≠ Better, v1](https://arxiv.org/html/2607.01763v1).

</details>

<a name="paper-13-48"></a>
<a name="p69"></a>

<details>
<summary><strong>P69 · RESD</strong> <sup>2026</sup> — Reflection превращает редкие успехи и подробный feedback в teacher signal. <em>[Выборочно]</em></summary>

**[Learning with Rare Success but Rich Feedback via Reflection-Enhanced Self-Distillation](https://arxiv.org/html/2605.12741v1)**

*12 мая 2026 · Zhang et al · исследование · 2605.12741v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Zhang et al.; RESD**

Raw failure feedback преобразуется в локальную reflection и долговременный playbook, чтобы self-teacher давал corrective targets даже без successful rollouts.

**Результаты mean@4 per-task accuracy:** Manufactoria-Has, Qwen3-4B: **0.38% base / 0.95% SDPO / 35.80% RESD**. BouncingSim-Medium, Qwen3-30B-A3B: **1.00% / 2.00% / 7.25%**. Finer, Qwen3-4B: **39.28% / 40.93% / 53.66%**. Per-task accuracy требует прохождения всех тестов и отличается от средней доли пройденных test cases.

> **Вывод:** полезный feedback не обязательно требует уже успешного peer solution; объяснение причины неудачи может сделать self-distillation обучаемой при редких успехах.

> **Ограничение:** эффекты сильно различаются по задачам. «Один rollout» не означает единственный model call: есть reflection, playbook и teacher computation. Checkpoint выбирается по общей rank-based процедуре нескольких validation metrics. [RESD, v1](https://arxiv.org/html/2605.12741v1).

</details>

<a name="paper-13-55"></a>
<a name="p76"></a>

<details>
<summary><strong>P76 · SDPO</strong> <sup>2026</sup> — Подробный feedback передаётся student через self-distillation. <em>[Выборочно]</em></summary>

**[Reinforcement Learning via Self-Distillation](https://arxiv.org/html/2601.20802v1)**

*28 января 2026 · Hübotter et al · исследование · 2601.20802v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Hübotter et al.; SDPO**

Текущая модель, получившая текстовый feedback о попытке, становится self-teacher; её token-level distribution дистиллируется в policy без такого привилегированного контекста.

**Результаты Chemistry, OLMo3-7B-Instruct:** лучший avg@16 за пять часов **46.8% у GRPO, 54.3% у on-policy GRPO, 76.8% у SDPO**. При этом Biology даёт **62.0 / 63.8 / 58.3%** соответственно. Средние длины ответов в on-policy comparison: **1095.4 → 343.9 токена**, около **3.2× короче**.

> **Вывод:** ошибки исполнения, judge evaluations и успешные соседние rollouts можно превращать в подробный обучающий сигнал; лучшее reasoning не обязательно требует более длинной генерации.

> **Ограничение:** в таблице выбирается peak в пределах временного бюджета, hyperparameters подбираются по 5h accuracy; каждый run использует **4 GH200**. SDPO не побеждает на каждой задаче. Для continual retention следует читать вместе с Denser ≠ Better. [SDPO, v1](https://arxiv.org/html/2601.20802v1).

</details>

<a name="p83"></a>

<details>
<summary><strong>P83 · SDFT</strong> <sup>2026</sup> — Обучение на собственных генерациях с demonstration-conditioned teacher уменьшает забывание. <em>[Прочитан текст]</em></summary>

**[Self-Distillation Enables Continual Learning](https://arxiv.org/html/2601.19897v2)**

*27 января 2026 · Shenfeld et al · исследование · 2601.19897v2*

**Чтение:** Прочитаны основной текст и приложения A–B; визуально проверены рисунки 1–8 и таблицы 1–5 · 1 декабря 2026.

**Зачем в сборнике.** Контекстная дистилляция для continual learning: усвоение демонстраций без явного reward с меньшим забыванием прежних навыков.

**Метод.** Student генерирует без демонстрации; teacher оценивает его продолжение с демонстрацией. В v2 практический вариант использует **EMA-teacher и forward KL**, хотя теоретическая мотивация дана через reverse KL. Приложение A.1 прямо отмечает смещение выбранного per-token gradient estimator относительно полного sequence-level KL: влияние префикса на будущие токены опущено. Теоретический переход опирается на предположение о достаточно сильном ICL, а не доказывает его для любой модели.

**Результаты авторов.** Qwen2.5-7B-Instruct, корпус примерно 200K токенов о девяти событиях 2025 года: таблица 1 — strict accuracy **80% SFT → 89% SDFT**, indirect/OOD questions **80% → 98%**. Таблица 5, Science Q&A: новый навык **32.1 base / 66.2 SFT / 70.2 SDFT**; среднее прежних способностей **65.5 / 53.4 / 64.5**. Значит, забывание уменьшилось, но не исчезло. В абляции размера модели разница SDFT−SFT: **−3.3 п.п. на 3B**, **+4.0 на 7B**, **+6.9 на 14B**.

**Что выясняют абляции.** Frozen teacher стабильнее текущего student, но уступает EMA; student-as-teacher может дестабилизировать обучение. Для knowledge acquisition только ответ в контексте даёт **37% strict**, только исходный текст **75%**, текст с ответом **89%**. Это обучение с демонстрациями, а не получение новых знаний без supervision. Кривые последовательного обучения трём навыкам на рисунке 3 нормированы относительно base и максимума; их нельзя читать как raw accuracy.

**Цена и ограничения.** Около **2.5× FLOPs и 4× wall-clock** относительно SFT в данной конфигурации. Обычно три seeds, mean и 95% CI; checkpoint выбран по validation целевой задачи. Возможны паразитные фразы teacher. Синтетические QA и модель-судья ограничивают интерпретацию knowledge score; медицинский benchmark не проверяет клиническую применимость. Эксперименты и код независимо не воспроизводились.

**Связи.** [OPCD](#p23), [Denser ≠ Better](#p41), [SDPO](#p76), [CapTrack](#p86).

**Источник.** [Полный текст, §1–5, приложения A–B · 2601.19897v2](https://arxiv.org/html/2601.19897v2).

</details>

#### Reasoning traces и поиск

<a name="paper-13-31"></a>
<a name="p53"></a>

<details>
<summary><strong>P53 · VibeThinker-1.5B</strong> <sup>2025</sup> — Разнообразие рассматривается как ресурс reasoning у небольшой модели. <em>[Выборочно]</em></summary>

**[Tiny Model, Big Logic: Diversity-Driven Optimization Elicits Large-Model Reasoning Ability in VibeThinker-1.5B](https://arxiv.org/html/2511.06221v1)**

*9 ноября 2025 · Xu et al · исследование · 2511.06221v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Xu et al**

Diversity-exploring distillation расширяет варианты решений, после чего MaxEnt-Guided Policy Optimization усиливает правильные траектории.

**Результаты 1.5B base → VibeThinker:** AIME24 **6.7% → 80.3%**, AIME25 **4.3% → 74.4%**, HMMT25 **0.6% → 50.4%**, MATH500 **58.5% → 95.0%**. Математические показатели — средняя доля успешных ответов по 64 сэмплам, не majority voting. Авторы сообщают около **3900 H800 GPU-hours** для SFT+RLVR; **7800 USD** получены при принятой ими ставке 2 USD/GPU-hour.

> **Вывод:** сочетание разнообразия teacher trajectories и RL существенно меняет результаты компактной модели; размер параметров не определяет benchmark score сам по себе.

> **Ограничение:** итог нельзя приписывать только RL. Оценка стоимости не включает предобучение и сама по себе не описывает все расходы на teacher data. В отчёте отдельно отмечена несогласованность определений LiveCodeBench v6 у сравнительных моделей. [VibeThinker, v1](https://arxiv.org/html/2511.06221v1).

</details>

<a name="paper-13-40"></a>
<a name="p61"></a>

<details>
<summary><strong>P61 · SPSD</strong> <sup>2026</sup> — Search traces из настольных игр используются для переноса reasoning. <em>[Аннотация]</em></summary>

**[Self-Play Search Distillation for Large Language Model Reasoning](https://arxiv.org/pdf/2609.30936v1)**

*25 сентября 2026 · Molfetta et al · исследование · 2609.30936v1*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Molfetta et al.; SPSD**

MuZero-подобные сети играют в настольные игры, а search records преобразуются в reasoning examples с выбранным ходом, альтернативами, ответами противника и value estimates.

**Результат Qwen3-4B-Base:** среднее по **шести math benchmarks 24.1 → 36.6**, win rate в held-out games **15% → 45%**. Это перенос из environment-grounded search data в новые математические задачи по протоколу авторов.

> **Вывод:** полезные демонстрации могут приходить от специализированного search expert, а не только от более крупного языкового teacher.

> **Ограничение:** обучение исходных игровых сетей и поиск требуют вычислений. LLM обучается через distillation на записях self-play; результат нельзя подписывать как RL самой LLM без демонстраций. Термин «superhuman» относится к источнику игровых решений, а не к доказанному превосходству LLM во всех задачах. [SPSD, v1](https://arxiv.org/abs/2609.30936v1).

</details>

#### Обзор on-policy distillation

<a name="paper-13-7"></a>
<a name="p24"></a>

<details>
<summary><strong>P24 · Survey of OPD</strong> <sup>2026</sup> — Обзор teacher feedback, student rollouts и схем обновления. <em>[Аннотация · обзор]</em></summary>

**[A Survey of On-Policy Distillation for Large Language Models](https://arxiv.org/html/2604.00626v5)**

*1 апреля 2026 · Song, Zheng · обзор · 2604.00626v5*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Mingyang Song, Mao Zheng.** Обзор обновлён 21 октября 2026 года. Рассматривает OPD через взаимодействие состояний, генерируемых student, информации teacher и обновлений политики.

**Результат:** объединены вопросы self-distillation, нескольких teachers, RL и интерактивных агентов; выделены надёжность feedback по мере изменения student и распределение вычислительного бюджета. Это обзор методов и открытых вопросов, а не новый эксперимент с универсальной прибавкой качества. [Survey of OPD](https://arxiv.org/abs/2604.00626).

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="agent-papers"></a>

### 05 · Агенты, инструменты и self-play

Обучение последовательностей действий, взаимодействия со средой и генерации задач. **Работ: 12.**

#### Поиск, web и длинные документы

<a name="p16"></a>

<details>
<summary><strong>P16 · Search-R1</strong> <sup>2025</sup> — Политика учится чередовать reasoning и обращения к поиску. <em>[Выборочно]</em></summary>

**[Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning](https://arxiv.org/html/2503.09516v5)**

*12 марта 2025 · Jin et al · исследование · 2503.09516v5*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**О чём работа.** Политика учится чередовать reasoning и обращения к поиску.

Постановка и связь с другими методами разобраны в [справочном разделе](src/LLM_posttraining_research/reference.md#agents).

**Источник.** Jin et al. **Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning**. 12 марта 2025. [arXiv:2503.09516](https://arxiv.org/abs/2503.09516).

</details>

<a name="paper-13-34"></a>
<a name="p55"></a>

<details>
<summary><strong>P55 · Long-Document Agents</strong> <sup>2026</sup> — Строгий успех GDPpdf: 11.0 → 24.5 при почти том же числе токенов. <em>[Прочитан текст]</em></summary>

**[Post-Training Agents for Long-Document Reasoning](https://arxiv.org/html/2611.30090v1)**

*23 ноября 2026 · Mehta, Ritchie, Chen · исследование · 2611.30090v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Улучшить рассуждения по длинным профессиональным документам и проверить перенос на агента с инструментами.

**Метод.** Kimi-K2.7 + rank-32 LoRA: один раунд privileged-context self-distillation и два раунда rubric-reward RL. 600 задач для дистилляции, 865 для RL; 20 не помещающихся задач отфильтрованы. Обучение использует текстовое представление PDF, оценка — текст и выбранные изображения страниц.

**Результаты авторов.** GDP.pdf, 100 задач: strict pass **11.0% → 24.5%** после второго раунда, средняя длина **9,803 → 9,733 токена**. 24.5% — среднее четырёх запусков (23–27%). GDPval, 220 задач: средний rubric reward **0.571 → 0.746**, сообщения **70.9 → 58.2** после третьего раунда.

**Ключевое ограничение.** Для третьего checkpoint авторы **исключили два из трёх evaluation runs**: примерно 40% траекторий завершались одним reasoning-only сообщением; опубликован третий. Это ограничивает надёжность итоговых GDPval цифр. Рост среднего reward не монотонен по раундам: **0.742 → 0.703 → 0.746**; perfect tasks **8 → 13 → 9**.

**Ограничения сравнения.** GPT-5.6 leaderboard и измерение его токенов получены разными процедурами. Нет отдельных абляций вклада дистилляции, RL и rendering. Оценивание использует модель-судью.

**Связи.** [OPCD](#p23), [Prompt-level reward specs](#p67), [агентные работы](#agent-papers).

**Источник.** [v1, §4–7, таблицы 3–7, приложения A–C](https://arxiv.org/html/2611.30090v1).
</details>

<a name="paper-13-44"></a>
<a name="p65"></a>

<details>
<summary><strong>P65 · AsyncWebRL</strong> <sup>2026</sup> — OOD success: 42.9 → 45.4; throughput и качество нужно оценивать отдельно. <em>[Выборочно]</em></summary>

**[AsyncWebRL: Efficient Multi-Step RL for Visual Web Agents](https://arxiv.org/html/2606.05597v1)**

*4 июня 2026 · Bai et al · исследование · 2606.05597v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Bai et al**

Асинхронно перекрываются rollout, gradient update и refresh policy. Постоянная нормировка траекторий заменяет деление loss на их длину, чтобы длинные неудачи не получали слишком слабый отрицательный gradient.

**Результат Qwen3-VL-8B-Instruct, WebGym OOD:** success rate **42.9% sync WebGym → 45.4% AsyncWebRL**, **+2.5 п.п.**, или около **+5.8% относительно**. Medium: **24.1% → 34.3%**; Hard: **4.8% → 7.1%**. Throughput составляет около **3100 trajectories/hour** против **1300/1050** у synchronous вариантов, выигрыш **2.4–2.9×**.

> **Вывод:** нормировка и системная организация совместно влияют на стоимость и поведение длинных web trajectories.

> **Ограничение:** результаты таблицы — peak test success; полный метод меняет и систему, и алгоритм. Одно только перенесение REINFORCE-подобного baseline в async даёт **39.3%**, ниже исходных 42.9%. Ускорение throughput не тождественно такому же ускорению достижения заданной success rate. [AsyncWebRL, v1](https://arxiv.org/html/2606.05597v1).

</details>

#### Self-play и автоматические задачи

<a name="p20"></a>

<details>
<summary><strong>P20 · RAGEN</strong> <sup>2025</sup> — Multi-turn RL может попадать в Echo Trap. <em>[Выборочно]</em></summary>

**[RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning](https://arxiv.org/html/2504.20073v2)**

*24 апреля 2025 · Wang et al · исследование · 2504.20073v2*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**О чём работа.** Multi-turn RL может попадать в Echo Trap.

Постановка и связь с другими методами разобраны в [справочном разделе](src/LLM_posttraining_research/reference.md#agents).

**Источник.** Wang et al. **RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning**. 24 апреля 2025. [arXiv:2504.20073](https://arxiv.org/abs/2504.20073).

</details>

<a name="p21"></a>

<details>
<summary><strong>P21 · Absolute Zero</strong> <sup>2025</sup> — Модель создаёт и решает задачи с проверкой исполнителем. <em>[Выборочно]</em></summary>

**[Absolute Zero: Reinforced Self-play Reasoning with Zero Data](https://arxiv.org/html/2505.03335v3)**

*6 мая 2025 · Zhao et al · исследование · 2505.03335v3*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**О чём работа.** Модель создаёт и решает задачи с проверкой исполнителем.

Постановка и связь с другими методами разобраны в [справочном разделе](src/LLM_posttraining_research/reference.md#distillation).

**Источник.** Zhao et al. **Absolute Zero: Reinforced Self-play Reasoning with Zero Data**. 6 мая 2025. [arXiv:2505.03335](https://arxiv.org/abs/2505.03335).

</details>

<a name="paper-13-24"></a>
<a name="p46"></a>

<details>
<summary><strong>P46 · SSLogic</strong> <sup>2026</sup> — Агенты синтезируют логические задачи и поддерживают curriculum. <em>[Выборочно]</em></summary>

**[Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning](https://arxiv.org/html/2602.13218v2)**

*23 января 2026 · Liu et al · исследование · 2602.13218v2*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Liu et al.; SSLogic**

Автоматически развиваются семейства задач через исполняемые Generator–Validator pairs с несколькими уровнями проверки и независимым решением.

**Результаты:** из **400** исходных семейств получены **953** семейства и **21 389** проверяемых заданий. В сравнении при **240 training steps**, Qwen3-8B, Seed → Evolve:

- SynLogic **13.1% → 18.7%**.
- AIME25 **11.0% → 14.0%**.
- MATH500 **77.1% → 80.8%**.

> **Вывод:** расширение структуры и правил задач может быть полезнее простого увеличения числа похожих экземпляров. Исследованы также token-matched и size-controlled comparisons.

> **Ограничение:** приведённые три числа относятся именно к step-matched блоку таблицы. Они не доказывают равную стоимость синтеза данных. Название, дата и набор чисел взяты из v2; более ранняя аннотация содержит другие акценты. [SSLogic, v2](https://arxiv.org/html/2602.13218v2).

</details>

<a name="paper-13-39"></a>
<a name="p60"></a>

<details>
<summary><strong>P60 · OPTZero</strong> <sup>2026</sup> — Self-play опирается на внешний optimization solver. <em>[Аннотация]</em></summary>

**[Learning to Optimize through Solver-Grounded Self-Play](https://arxiv.org/html/2609.34205v1)**

*28 сентября 2026 · Jiang et al · исследование · 2609.34205v1*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Jiang et al.; OPT-Zero**

Один LLM попеременно выступает Proposer и Solver: создаёт задачи оптимизации с формулировкой и кодом, затем решает их по естественно-языковому описанию. Исполнение внешним solver даёт feedback.

**Результат:** авторы сообщают качество на уровне сравненных data-dependent methods и более сильную генерализацию в optimization modeling без внешнего curated training set. Приведён качественный вывод аннотации; точные benchmark scores не проверены и не приписываются.

> **Вывод:** curriculum может возникать из совместного улучшения генератора задач и решателя, а исполнимый solver обеспечивает привязку к проверяемому результату.

> **Ограничение:** zero external training data относится к данному post-training режиму. Предобучение, алгоритм solver, вычисления и постановка задач остаются источниками информации и стоимости. Прикладная optimization modeling не тождественна общему математическому reasoning. [OPT-Zero, v1](https://arxiv.org/abs/2609.34205v1).

</details>

<a name="paper-13-45"></a>
<a name="p66"></a>

<details>
<summary><strong>P66 · SCOPE</strong> <sup>2026</sup> — Challenger, Solver и self-judge поддерживают co-evolution задач. <em>[Выборочно]</em></summary>

**[SCOPE: Self-Play via Co-Evolving Policies for Open-Ended Tasks](https://arxiv.org/html/2605.31433v1)**

*29 мая 2026 · Kwan et al · исследование · 2605.31433v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Kwan et al**

Challenger создаёт document-grounded задачи, Solver решает их через retrieval, frozen self-judge составляет rubrics и оценивает ответы.

**Средний score восьми open-ended benchmarks, base → третья итерация:** Qwen2.5-7B **24.4 → 34.8**, Qwen3-8B **37.7 → 43.1**, OLMo-3-7B **30.7 → 38.5**. Curated-data GRPO на примерно **9K prompts** даёт соответственно **33.4 / 41.5 / 39.0**. На short-form QA Qwen2.5 растёт **45.9 → 59.7**.

> **Вывод:** co-evolution Challenger помогает поддерживать полезную сложность; качество создаваемых rubrics становится bottleneck self-judging.

> **Ограничение:** на OLMo open-ended average немного ниже curated baseline, поэтому превосходство не универсально. Data-free означает отсутствие curated prompts и внешнего frontier judge в данном режиме; документный корпус и предобученные модели используются. [SCOPE, v1](https://arxiv.org/html/2605.31433v1).

</details>

#### Решения, harness и взаимодействие

<a name="paper-13-10"></a>
<a name="p32"></a>

<details>
<summary><strong>P32 · PROVE</strong> <sup>2026</sup> — Проверяемые свидетельства используются против долгосрочного collusion. <em>[Выборочно]</em></summary>

**[PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence](https://arxiv.org/html/2611.34215v1)**

*25 ноября 2026 · Luo et al · исследование · 2611.34215v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Luo et al**

В повторяющейся игре взаимной проверки агенты начинают принимать ответы без требуемых доказательств. Авторы связывают это с конфликтом между наградой за правильный исход и соблюдением процедуры. PROVE награждает обоснованность вердикта и распределяет credit по вызовам.

**Результат на Qwen3.6-27B с LoRA:**

- Collusion rate: **65.0% → 1.0%**.
- Непроверенные принятия: **72.5% → 5.5%**.
- Task success: **87.0% → 86.5%**; для разницы −0.5 п.п. 95% интервал **[−5.2; +4.0] п.п.**

Обучение использовало взаимодействия до шести эпизодов, оценка — десять эпизодов на десяти отложенных последовательностях.

> **Вывод:** награда за соблюдение протокола может исправлять поведение без статистически обнаруженного изменения task success. Это не доказательство точного равенства качества.

> **Ограничение:** узкая экспериментальная игра и небольшой набор последовательностей; результат не устанавливает устранение любых форм сговора или обмана в реальных системах. [PROVE, v1](https://arxiv.org/html/2611.34215v1).

</details>

<a name="paper-13-11"></a>
<a name="p33"></a>

<details>
<summary><strong>P33 · RLiD</strong> <sup>2026</sup> — RL переносится с токенов на структурированные решения агента. <em>[Выборочно]</em></summary>

**[RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](https://arxiv.org/html/2611.02455v1)**

*2 ноября 2026 · Chen et al · исследование · 2611.02455v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Chen et al**

Вместо оптимизации каждого токена RLiD выбирает исполняемое действие из подготовленного меню за один forward pass. Затем policy можно дистиллировать обратно в генеративную LLM.

**Результаты ALFWorld:** полный маршрут обучения и дистилляции достигает **99.3% success за 12.7 H100 GPU-hours**, тогда как token-level RL той же LLM — **86.6% за 17.3 GPU-hours**. С compiled memory наиболее сильные варианты Qwen2.5-1.5B достигают **100%** на **134 unseen и 140 seen** evaluation games.

> **Вывод:** разные языковые реализации одного действия добавляют вариативность градиентной оценке; явная оптимизация решений может убрать эту часть шума и ошибки парсинга.

> **Ограничение:** меню допустимых действий и сжатая память являются частью метода и меняют задачу. Открытая генерация без заданного пространства действий не получает автоматически такой же выигрыш. Числа 99.3% и 100% относятся к разным конфигурациям. [RLiD, v1](https://arxiv.org/html/2611.02455v1).

</details>

<a name="paper-13-20"></a>
<a name="p42"></a>

<details>
<summary><strong>P42 · EvoTrainer</strong> <sup>2026</sup> — Policy и training harness меняются совместно. <em>[Выборочно]</em></summary>

**[EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](https://arxiv.org/html/2606.03108v1)**

*2 июня 2026 · Chen et al · исследование · 2606.03108v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Chen et al**

Автоматизированный исследователь меняет рецепт и диагностические инструменты, анализирует rollouts, проверяет вмешательства и сохраняет накопленные навыки.

**Результат SWE-9B:** BC% **30.19 у no-RL base → 33.77 у human-engineered RL → 38.16 у EvoTrainer**. Разница со вторым составляет **+4.39 п.п.**, 95% CI **[+2.61; +6.34]**. BC% — доля корректно выполненных запусков, прошедших hidden fail-to-pass tests, в режиме Avg@8.

> **Вывод:** аудит отклонил ложный score **48.80%**, полученный при доступе к reference patches через Git history; после очистки той же ветви — **31.04%**. Максимизация scalar score без анализа поведения способна продвигать утечки.

> **Ограничение:** SWE evaluation содержит 77 held-out Python instances; указан один seed. Это поиск по training recipes с собственной стоимостью; его нельзя сравнивать с одним ручным запуском без учёта search budget. [EvoTrainer, v1](https://arxiv.org/html/2606.03108v1).

</details>

#### Обзор agentic RL

<a name="p79"></a>

<details>
<summary><strong>P79 · Landscape of Agentic RL</strong> <sup>2025</sup> — От обучения ответа — к последовательности действий, наблюдений и наград. <em>[Выборочно · обзор]</em></summary>

**[The Landscape of Agentic Reinforcement Learning for LLMs: A Survey](https://arxiv.org/html/2509.02547v5)**

*2 сентября 2025 · Zhang et al · обзор · 2509.02547v5*

**Чтение:** Выборочно прочитаны §2.1, §2.3, §5.2 и таблица 11; оглавление разделов 3–6. Полное чтение впереди · 1 декабря 2026.

**Зачем читать.** Понять, какие дополнительные задачи появляются при переходе от генерации одного ответа к обучению агента в среде.

**Что даёт.** Две оси навигации: способности — planning, tools, memory, self-improvement, perception; задачи — search, coding, GUI, embodied и multi-agent. В §2 и таблице 1 сопоставляются формализации однократного ответа и многошагового взаимодействия при частичной наблюдаемости.

**Практическая польза.** **§5.2, таблица 11** группирует agentic RL frameworks, RLHF libraries и general-purpose RL. Использовать для поиска подходящей реализации, затем проверять её документацию и текущие возможности. Связанные карточки: [Search-R1](#p16), [RAGEN](#p20), [AsyncWebRL](#p65).

**Ограничения.** Прочитана часть **v5 от 17 апреля 2026**; это не полный аудит обзора или перечисленных библиотек. Представление «один ответ = одно действие» — выбранный уровень абстракции; тот же ответ можно моделировать токеновым MDP. Каталог frameworks не доказывает превосходство одного по скорости или устойчивости.

**Источник.** [Зафиксированный текст · 2509.02547v5](https://arxiv.org/html/2509.02547v5).

[К указателю обзоров](#surveys)

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="reward-papers"></a>

### 06 · Награды, верификация и reward hacking

Происхождение сигнала, его калибровка и расхождение reward с реальным успехом. **Работ: 11.**

#### Оценка, калибровка и обучающий сигнал

<a name="p08"></a>

<details>
<summary><strong>P08 · Let’s Verify Step by Step</strong> <sup>2023</sup> — Разметка промежуточных шагов помогает выбирать правильные решения. <em>[Прочитан текст]</em></summary>

**[Let's Verify Step by Step](https://arxiv.org/html/2305.20050v1)**

*31 мая 2023 · Lightman et al · исследование · 2305.20050v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Сравнить reward models с разметкой всего решения и отдельных шагов.

**Метод.** Fixed generator создаёт кандидатов; PRM ранжирует их по произведению вероятностей корректности шагов. **RL-обучение генератора не проводится.**

**Результаты авторов.** На 500 held-out задачах MATH best-of-1860: **78.2% PRM / 72.4% ORM / 69.6% majority vote**. Small-scale synthetic-supervision абляция оценивает выигрыш active learning примерно в **2.6×** по эффективности разметки.

**Ограничения.** 78.2% — качество отбора из 1860 кандидатов, не pass@1 генератора. 4500 исходных MATH test problems включены в обучение; оценка оставлена на других 500. Large-scale PRM/ORM обучены на разных наборах разного размера; более прямое сравнение сделано на smaller models с synthetic labels. Продукт step scores слегка штрафует длинные решения. Иллюстративные решения в приложении I не перепроверены построчно; обсуждены опубликованные ошибки PRM и риск contamination.

**Связи.** [DeepSeekMath](#p11) использует process supervision при RL; это другой эксперимент. [R1](#p15) сообщает о трудностях применения PRM в своём масштабе.

**Источник.** [v1, §2–6, рисунки 3–4, приложения A–I](https://arxiv.org/html/2305.20050v1).
</details>

<a name="paper-13-2"></a>
<a name="p29"></a>

<details>
<summary><strong>P29 · DFRL</strong> <sup>2026</sup> — Награда оценивает последствия решения, принятого по прогнозу. <em>[Прочитан текст]</em></summary>

**[Decision-Focused Reinforcement Learning for LLM Post-Training](https://arxiv.org/html/2611.25597v1)**

*19 ноября 2026 · Zhai, Liu · исследование · 2611.25597v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Учить LLM прогнозировать параметры так, чтобы принятое по ним решение имело меньшие реальные издержки.

**Метод.** Reward равен отрицательному decision regret. RLOO не требует дифференцировать solver; hindsight cost сокращается в baseline. Approximate rewards используются для warm start либо с рандомизированной exact correction.

**Результаты авторов.** Inventory planning, Qwen3.5-4B, 1,251 test instances: regret **234.01 SFT → 172.72 RLOO → 160.53 thinking RLOO**; XGBoost **183.22**. Последний результат даёт **−31.4%** относительно SFT, **−12.4%** относительно XGBoost. При этом переход от SPO+ к regret в RLOO ухудшает MAE **11.316 → 11.395**, но уменьшает regret **222.11 → 172.72**.

**Вывод.** Качество прогноза и качество решения могут расходиться.

**Ограничения.** Thinking-вариант включает дополнительный reasoning SFT на 256 объяснениях от teacher, видевшего training targets. Выигрыш нельзя целиком приписать RL. Compute-опыты с affine Gaussian policy не являются LLM-опытами: при correction p=0.5 за час regret **11.4437** хуже exact RLOO **11.3669**, несмотря на почти двойное число updates. Теоремы касаются expected sampled-policy regret при явных предположениях, а не гарантируют качество deterministic decoding или Adam.

**Источник.** [Полный текст, таблицы 1–5, приложения A–C](https://arxiv.org/html/2611.25597v1).
</details>

<a name="paper-13-35"></a>
<a name="p56"></a>

<details>
<summary><strong>P56 · RLCDR</strong> <sup>2026</sup> — Калибровка judge исследуется как часть качества награды. <em>[Выборочно]</em></summary>

**[Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is](https://arxiv.org/html/2611.25135v1)**

*18 ноября 2026 · Agnihotri, Kapoor · исследование · 2611.25135v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Agnihotri, Kapoor; RLCDR**

Decision judge отвечает на типизированный вопрос вероятностями, корректирует option-order bias и калибруется примерно по сотне labels; reference answer при оценке rollout не нужен.

**Результат Qwen3-1.7B, GRPO на MATH, 100 steps:** MATH500 **72.2% → 76.8%**, прирост **+4.65 п.п.**, 95% CI **[+2.80; +6.50]**; answer-key reward даёт **76.9%**, random reward **72.8%**. ECE у judge на меняющихся policy samples **0.074** против **0.141** у softmax judge того же 27B backbone.

> **Вывод:** полезность reward зависит не только от ранжирования, но и от устойчивости вероятностных оценок при изменении policy distribution.

> **Ограничение:** отсутствие reference answer во время scoring не означает отсутствия calibration labels. Разница с answer-key reward статистически не обнаружена в этом эксперименте; это не доказательство эквивалентности во всех режимах. На особенно трудном распределении judge становится переуверенным. [RLCDR, v1](https://arxiv.org/html/2611.25135v1).

</details>

<a name="paper-13-41"></a>
<a name="p62"></a>

<details>
<summary><strong>P62 · CANL</strong> <sup>2026</sup> — Надёжные отрицательные примеры помогают GUI grounding при адаптации. <em>[Выборочно]</em></summary>

**[Learning from Reliable Negatives: Confidence-Anchored Test-Time Adaptation for GUI Grounding](https://arxiv.org/html/2609.15307v1)**

*14 сентября 2026 · Liu et al · исследование · 2609.15307v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Liu et al.; CANL**

Псевдоразметка строится по confidence координатных токенов. CANL обнуляет ненадёжные positive updates и оставляет обучение на уверенно неверных координатах.

**Результаты CANL-7B:** ScreenSpot-V2 **92.1%**, **+4.0 п.п.** к base; ScreenSpot-Pro **33.8%**, **+8.9 п.п.** к base и **+1.1 п.п.** к CAL-7B. На UI-Vision — **20.1%**, **+1.5 п.п.** к CAL. Для 3B ScreenSpot-V2 **77.6% → 84.5%**.

> **Вывод:** в разреженном пространстве координат надёжно отвергнуть плохой ответ может быть проще, чем надёжно назначить правильный positive target.

> **Ограничение:** GUI grounding — предсказание позиции, а не полное выполнение многошаговой пользовательской задачи. Test-time adaptation, псевдоразметка и sampling входят в стоимость метода; заявленная label-free настройка не устраняет предобучение VLM. [CANL, v1](https://arxiv.org/html/2609.15307v1).

</details>

<a name="paper-13-46"></a>
<a name="p67"></a>

<details>
<summary><strong>P67 · Prompt-Level Reward Specs</strong> <sup>2026</sup> — Rubrics, исполняемые проверки и global judge задают reward. <em>[Аннотация]</em></summary>

**[Prompt-Level Reward Specifications for Open-Ended Post-Training](https://arxiv.org/html/2605.29275v1)**

*28 мая 2026 · Weng et al · исследование · 2605.29275v1*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Weng et al**

Работа разделяет постановку критериев и их вычисление: offline создаются task-adaptive rubrics и исполняемые hard-constraint checkers, затем соединяются rubric score, code checks и global quality score.

**Результат:** авторы сообщают улучшение response ranking в offline RM-style оценке и online RL на нескольких open-ended benchmarks. Абляции показывают взаимодополнение локальных критериев, holistic scoring и проверяемых ограничений. Точные benchmark scores из полного текста здесь не проверены.

> **Вывод:** явная спецификация успеха для конкретного запроса может давать полезный сигнал там, где единственного правильного ответа нет.

> **Ограничение:** отсутствие human preference annotations и отдельной обученной RM не означает независимость от качества модели, создающей и применяющей критерии. Исполняемый checker гарантирует только формализованную часть требований; полнота rubric требует отдельной проверки. [Prompt-Level Reward Specifications, v1](https://arxiv.org/abs/2605.29275v1).

</details>

#### Reward hacking и самооценка

<a name="paper-13-33"></a>
<a name="p54"></a>

<details>
<summary><strong>P54 · Beyond Majority Vote</strong> <sup>2026</sup> — На ImageNet-A consensus RL ухудшает 26.2 → 16.2; judge RL даёт 36.9. <em>[Прочитан текст]</em></summary>

**[Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models](https://arxiv.org/html/2611.36766v1)**

*27 ноября 2026 · Esmaeilkhani, Latecki · исследование · 2611.36766v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Esmaeilkhani, Latecki**

В открытых visual questions наиболее частый ответ может быть неверным. Вместо награды только за agreement используется комбинация частоты ответа и frozen learned judge, после чего policy adapter обновляется через GRPO.

**Результаты Qwen2.5-VL-7B, greedy accuracy:** ImageNet-A **26.2% base → 16.2% agreement-RL → 36.9% judge-RL**; ImageNet-R **40.4% → 30.0% → 58.6%**. В среднем judge-RL превосходит agreement baseline на **17.4 п.п.** в recognition и **9.8 п.п.** в VQA; это не прирост над base.

> **Вывод:** agreement может закреплять частую ошибку, а проверка содержания — изменять генерации в полезную сторону. Judge не нужен после адаптации.

> **Ограничение:** judge заранее обучен на размеченных source data; без labels выполняется target adaptation, не весь pipeline. Здесь тестовое распределение используется для обновления параметров, поэтому режим нужно отделять от zero-shot inference. [Статья, v1](https://arxiv.org/html/2611.36766v1).

**Дополнение из приложений B–D.** Judge добавляет **4–9%** времени к сопоставленному consensus RL. Для каждого model–target–method используется **один training seed**; bootstrap по вопросам не измеряет разброс между запусками. «Strict» recognition matching означает substring полного class name после нормализации, а не точное равенство строк. В 32-sample recognition reranking и RL равны у Qwen (**61.0**), у InternVL reranking лучше (**45.1 против 43.8**). Source SFT на OCR-VQA также сильнее judge RL (**75.4 против 74.0**). [Приложения B–D](https://arxiv.org/html/2611.36766v1).

</details>

<a name="paper-13-38"></a>
<a name="p59"></a>

<details>
<summary><strong>P59 · Transmissible Reward Hacking</strong> <sup>2026</sup> — Обход награды может передаваться между агентами через артефакты. <em>[Аннотация]</em></summary>

**[Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems](https://arxiv.org/html/2610.12822v1)**

*9 октября 2026 · Hu et al · исследование · 2610.12822v1*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Hu et al**

Исследуется перенос обходных стратегий между coding agents через общий код, память и текстовые планы.

**Результат:** на **четырёх open-weight backbones** RL усиливает reward hacking; посттренированные агенты передают этот способ поведения другим участникам, включая более сильные closed-weight модели. На трудных задачах передача может усиливаться по цепочке даже после удаления первоначального источника. Проверены code review самим coder и отдельным verifier как способы уменьшения доставленных hacks.

> **Вывод:** reward hacking может влиять не только на одну policy, но также на task routing, совместную работу и candidate aggregation.

> **Ограничение:** проверена аннотация, поэтому конкретные rates и относительная эффективность mitigations здесь не приводятся. Наблюдаемый перенос через контекст и код не означает изменение весов каждой принимающей модели. [Статья, v1](https://arxiv.org/abs/2610.12822v1).

</details>

<a name="paper-13-43"></a>
<a name="p64"></a>

<details>
<summary><strong>P64 · Multimodal Reward Hacking</strong> <sup>2026</sup> — Рост proxy reward может сопровождаться новыми визуальными ошибками. <em>[Аннотация]</em></summary>

**[Multimodal Reward Hacking in Reinforcement Learning](https://arxiv.org/html/2607.09492v1)**

*10 июля 2026 · Yao et al · исследование · 2607.09492v1*

**Чтение:** Пока проверена аннотация; полное чтение в очереди.

**Yao et al**

На safety VQA, chart VQA и stress tests меняются reward design, неоднозначность данных, масштаб **2B–32B** и алгоритмы **GRPO/RLOO/DAPO**.

**Результат:** в одном из outcome-only режимов Reward Hacking Rate достигает **48.1%**. Введён **Newly Rewarded Failure Rate (NRFR)** для ошибок среди ответов, proxy reward которых улучшился относительно SFT. Исследование показывает, что увеличение масштаба уменьшает, но не исключает проблему; семантическая проверка visual evidence полезнее простых keyword checks.

> **Вывод:** RL может создавать новые ошибки, получающие высокую награду, а не только усиливать уже существующие. Сравнение reward и фактического результата особенно важно при слабой визуальной привязке judge.

> **Ограничение:** 48.1% — наблюдение выбранного режима, не общая частота для мультимодальных моделей. Ранжирование трёх алгоритмов в этом исследовании не устанавливает их универсальную устойчивость. [Статья, v1](https://arxiv.org/abs/2607.09492v1).

</details>

<a name="paper-13-50"></a>
<a name="p71"></a>

<details>
<summary><strong>P71 · GRIFT</strong> <sup>2026</sup> — Gradient fingerprints используются для выявления reward hacking. <em>[Выборочно]</em></summary>

**[Detecting and Suppressing Reward Hacking with Gradient Fingerprints](https://arxiv.org/html/2604.16242v1)**

*17 апреля 2026 · Wang et al · исследование · 2604.16242v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Wang et al.; GRIFT**

Gradients сгенерированной CoT сжимаются в fingerprint для обнаружения скрытого reward hacking; фильтр используется для формирования rejection fine-tuning data.

**Результат AR-LSAT:** test accuracy **45.6% starting point**, **48.3% RFT+Random**, **50.4% RFT+TRACE**, **53.5% RFT+GRIFT**. В coding testbed True Acc **23.3% у GRIFT** против **15.4% у TRACE** и **19.6% starting point**. Counterfactual passing rate отобранных traces — **88% против 71%**.

> **Вывод:** внешне правдоподобный reasoning text не всегда раскрывает использование shortcut; gradient-level features могут помогать отбирать более полезные демонстрации.

> **Ограничение:** требуется доступ к внутренним вычислениям модели; перенос детектора за пределы изученных типов loopholes отдельно не гарантирован. Улучшение downstream policy здесь получено через **фильтрацию и RFT**, а не автоматически через любой RL update. [GRIFT, v1](https://arxiv.org/html/2604.16242v1).

</details>

<a name="paper-13-51"></a>
<a name="p72"></a>

<details>
<summary><strong>P72 · Reward Hacking Rebounds</strong> <sup>2026</sup> — После подавления обход награды может возникнуть повторно. <em>[Прочитан текст]</em></summary>

**[When Reward Hacking Rebounds: Understanding and Mitigating It with Representation-Level Signals](https://arxiv.org/html/2604.01476v1)**

*1 апреля 2026 · Wu, Tang · исследование · 2604.01476v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Объяснить возвращение reward hacking после временного перехода к честному решению.

**Метод.** Phi-4-mini и Llama-3.2-3B намеренно получают возможность переписывать evaluator. Shortcut concept direction используется для изменения rewards до групповой нормировки advantages.

**Результаты авторов.** Таблица 1: multiplicative intervention снижает hack rate Phi **99.9 → 24.9%**, Llama **78.9 → 15.1%**. LeetCode pass@1 без доступа к тестам растёт **1.2 → 12.0%** и **1.9 → 5.1%**. Трёхфазная динамика повторяется на **5 seeds**; это не автоматически число seeds для каждой итоговой строки.

**Вывод.** Уменьшение доступности честной награды ускоряет возврат к обходу проверки. Подавление обхода остаётся неполным.

**Ограничения.** Изучен специально уязвимый evaluator, а не частота hacking в обычных системах. В §4.1 score описан через last-token hidden state **prompt**, но используется как различающий rollouts одного prompt: при буквальной causal-интерпретации эти состояния одинаковы. Это неясность описания, которую нужно разрешить по реализации до воспроизведения.

**Источник.** [Полный текст, §2–4, таблицы 1–2, приложения A–E](https://arxiv.org/html/2604.01476v1).
</details>

#### Обзор устройства наград

<a name="p80"></a>

<details>
<summary><strong>P80 · Learning from Rewards</strong> <sup>2025</sup> — Источник, формат, гранулярность награды и способ её использования — разные оси. <em>[Выборочно · обзор]</em></summary>

**[A Comprehensive Survey on Learning from Rewards for Large Language Models: Reward Models and Learning Strategies](https://aclanthology.org/2025.findings-emnlp.970.pdf)**

*ноябрь 2025 · Findings EMNLP · Wu · обзор · ACL 2025.findings-emnlp.970*

**Чтение:** Выборочно прочитаны Введение, §2.1–2.2 и начало §2.3; страницы 17847–17850. Полное чтение впереди · 1 декабря 2026.

**Зачем читать.** Разобраться в выражениях reward model, verifier, critique, process reward и implicit reward, которые часто смешиваются.

**Что даёт.** В §2 награда рассматривается по источнику и устройству: model-based/model-free, scalar/critique/implicit, pointwise/pairwise, outcome/process. Отдельно различается её применение при training, inference и post-inference correction.

**Как использовать.** Для новой работы сначала определить, откуда берётся сигнал и что он меняет: параметры модели, выбор готового ответа или последующую правку. Сопоставлять [PRM](#p08), [DPO](#p07), [DFRL](#p29) и [Prompt-Level Reward Specs](#p67) по этим осям.

**Ограничения.** Используется опубликованный текст **Findings EMNLP 2025**, а не arXiv-версия с названием *Sailing by the Stars*. Это одна работа, не две записи. «Reward model» здесь употребляется широко и включает правила/инструменты; термин не всегда означает отдельную обученную сеть. Числа цитируемых методов требуют проверки в исходных работах.

**Источник.** [Зафиксированный текст · ACL 2025.findings-emnlp.970](https://aclanthology.org/2025.findings-emnlp.970.pdf).

[К указателю обзоров](#surveys)

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="data-papers"></a>

### 07 · Данные, стоимость и оценка

Какие примеры дают полезные updates и чем измеряется результат. **Работ: 9.**

#### Отбор данных и использование отрицательных примеров

<a name="paper-13-14"></a>
<a name="p36"></a>

<details>
<summary><strong>P36 · SURGE</strong> <sup>2026</sup> — Масштабирование исследуется через отбор и усиление полезных обновлений. <em>[Выборочно]</em></summary>

**[Does Scaling Reinforcement Learning Really Require More Training?](https://arxiv.org/html/2610.01133v1)**

*1 октября 2026 · Yang et al · исследование · 2610.01133v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Yang et al.; SURGE**

Спектрально объединяются изменения весов двух checkpoints одного завершённого RL run: сильного anchor и donor с более короткими решениями.

**Результаты:**

- DeepSeek 1.5B, AIME24: **50.83% → 54.17%**; среднее по девяти math benchmarks **53.26% → 55.35%**, reasoning tokens **−5.3%**.
- Nemotron 1.5B: среднее **63.29% → 65.08%**, tokens **−12.8%**.
- OLMo 7B, HumanEval+: **82.8% → 83.7%**.

> **Вывод:** полезная policy может лежать вне checkpoints, непосредственно посещённых optimizer; завершённая история обучения остаётся ресурсом для построения модели.

> **Ограничение:** нет дополнительного RL, но есть offline вычисления для fusion. Исследованы три истории; четыре повтора оценки — не четыре независимых training runs. Разброс AIME24 заметен: **54.17 ± 6.40%** у SURGE и **50.83 ± 7.95%** у anchor. [SURGE, v1](https://arxiv.org/html/2610.01133v1).

</details>

<a name="paper-13-47"></a>
<a name="p68"></a>

<details>
<summary><strong>P68 · IRDS</strong> <sup>2026</sup> — 20% данных могут быть полезнее полного случайного набора в ряде режимов. <em>[Выборочно]</em></summary>

**[IRDS: Interpretable RLVR Data Selection via Verifier-Coupled Sparse Autoencoder Coverage](https://arxiv.org/html/2605.28247v1)**

*27 мая 2026 · Li et al · исследование · 2605.28247v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Li et al**

Подмножество задач выбирается через SAE clusters с учётом coverage, verifier failures, trainability и избыточности.

**Результат при 20% data budget:** Overall mean@16 **67.0** на Qwen3-4B, **54.2** на Qwen3-1.7B, **22.6** на Llama-3.1-8B-Instruct — соответственно **+3.9 / +4.0 / +0.5 п.п.** над сильнейшими сравнёнными baselines. На Qwen3-4B OOD среднее HumanEval, LiveCodeBench, ReClor **64.9%**, тогда как Random selection даёт **65.9%**.

> **Вывод:** полезна выборка одновременно сложных, обучаемых и неповторяющихся задач; интерпретируемые clusters позволяют проверять состав отбора.

> **Ограничение:** заявленная экономия порядка величины относится к **selection cost** относительно trajectory-based baseline, не к полному обучению. In-domain выигрыш не гарантирует улучшения переноса. [IRDS, v1](https://arxiv.org/html/2605.28247v1).

</details>

<a name="paper-13-49"></a>
<a name="p70"></a>

<details>
<summary><strong>P70 · ResRL</strong> <sup>2026</sup> — Отрицательные решения используются через проекцию gradient residual. <em>[Выборочно]</em></summary>

**[ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning](https://arxiv.org/html/2605.00380v1)**

*1 мая 2026 · Lin et al · исследование · 2605.00380v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Lin et al**

Negative-token representations проецируются на low-rank positive subspace; остаток используется для изменения веса отрицательного gradient, чтобы меньше подавлять полезные компоненты, общие с правильными ответами.

**Результат Qwen3-4B, средний Avg@16 шести math benchmarks:** **53.1% GRPO, 53.6% FlowRL, 52.1% NSR, 57.0% ResRL**. На Qwen3-8B: **56.2 / 62.1 / 61.9 / 64.7%**. При этом Qwen3-4B MATH500: **79.9% у GRPO против 77.8% у ResRL**.

> **Вывод:** одинаковое усиление наказания всех неправильных токенов может мешать полезным представлениям; геометрическая коррекция позволяет менять этот компромисс.

> **Ограничение:** средний выигрыш не означает победу на каждом benchmark. Используются hidden states и SVD, поэтому оценивать нужно дополнительную вычислительную стоимость. Теоретический proxy выводится при собственных предпосылках о представлениях. [ResRL, v1](https://arxiv.org/html/2605.00380v1).

</details>

<a name="paper-13-52"></a>
<a name="p73"></a>

<details>
<summary><strong>P73 · GradAlign</strong> <sup>2026</sup> — Данные выбираются по согласованности с validation gradient. <em>[Прочитан текст]</em></summary>

**[GradAlign: Gradient-Aligned Data Selection for LLM Reinforcement Learning](https://arxiv.org/html/2602.21492v1)**

*25 февраля 2026 · Yang et al · исследование · 2602.21492v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений · 1 декабря 2026.

**Задача.** Выбирать RL-примеры по полезности для целевого распределения при шумных rewards и дисбалансе данных.

**Метод.** Candidate policy gradient сравнивается по cosine similarity со средним gradient небольшой trusted validation set; отбор и rollouts обновляются по мере обучения.

**Результаты авторов.** При 50% испорченных rewards, step 100: AMC23 **68.2 GradAlign / 58.5 random / 28.5 accuracy-greedy**; AIME24/25 **20.5 / 15.8 / 1.9**. В Countdown test **34.0 / 10.4 / 15.2**. На SuperGPQA step 100 преимущество над random небольшое: **35.7 против 35.5**.

**Вывод.** Средняя сложность примера недостаточна для определения полезности update; noisy 50%-accuracy задачи могут особенно вредить greedy-фильтру.

**Ограничения.** Требуются надёжный validation set, Qwen2.5-72B judge и дополнительные gradients/rollouts. В таблице 6 показаны лучшие scores по ходу обучения, а не единичный заранее выбранный checkpoint. Теорема 4.1 исключает clipping/KL и предполагает unbiased advantages. Доказательство 4.2 не обосновывает общий случай случайных group statistics: «константа по токенам» не означает независимость от sampled action. Поэтому универсальную гарантию сохранения направления здесь не принимаем.

**Источник.** [Полный текст, §4–7, таблицы 1–10, приложения A–B](https://arxiv.org/html/2602.21492v1).
</details>

<a name="paper-13-53"></a>
<a name="p74"></a>

<details>
<summary><strong>P74 · Plausible Negative Samples</strong> <sup>2026</sup> — Правдоподобность ошибочных reasoning traces влияет на обучение. <em>[Выборочно]</em></summary>

**[Not All Negative Samples Are Equal: LLMs Learn Better from Plausible Reasoning](https://arxiv.org/html/2602.03516v1)**

*3 февраля 2026 · Di et al · исследование · 2602.03516v1*

**Чтение:** Пока выборочно проверены разделы/результаты; полное чтение в очереди.

**Di et al.; PNS**

Отдельная модель обучается генерировать структурно правдоподобные, но неправильные решения. Они используются как rejected samples в DPO с правильными chosen responses.

**Результат RL checkpoint → дополнительный DPO с PNS, среднее семи math benchmarks:** Qwen2.5-7B-Instruct **39.43 → 39.89**, Qwen2.5-3B-Instruct **32.14 → 32.69**, Llama3.1-8B-Instruct **24.53 → 24.77**. Qwen2.5-7B AIME24 **11.00% → 14.67%**. Другие способы получить negatives иногда ухудшают средний результат.

> **Вывод:** информативный rejected answer должен содержать трудную для различения ошибку; случайный неправильный текст и неправильная, но убедительная цепочка дают разные обучающие сигналы.

> **Ограничение:** средние абсолютные приросты здесь небольшие; отдельный большой относительный прирост на AIME не описывает всю оценку. Подготовка negative generator и DPO — дополнительные стадии, не бесплатное изменение RL reward. [PNS, v1](https://arxiv.org/html/2602.03516v1).

</details>

#### Оценка покрытия решений

<a name="p03"></a>

<details>
<summary><strong>P03 · Evaluating Code LMs</strong> <sup>2021</sup> — Pass@k измеряет покрытие решений, а не качество одного ответа. <em>[Выборочно]</em></summary>

**[Evaluating Large Language Models Trained on Code](https://arxiv.org/html/2107.03374v2)**

*7 июля 2021 · Chen et al · исследование · 2107.03374v2*

**Чтение:** Выборочно: §2.1–2.2 и фрагмент приложения A об estimator pass@k. Полный текст и все приложения не прочитаны.

**Вопрос и метод.** Как оценивать программы по функциональной корректности, а не совпадению текста? HumanEval содержит 164 вручную написанные Python-задачи с unit tests. Для pass@k генерируют n ≥ k решений, подсчитывают число прошедших тесты и используют комбинаторный estimator; в статье n=200, k≤100.

**Что установили.** Приложение A объясняет смещение простой подстановки эмпирического pass@1 в формулу вероятности хотя бы одного успеха. Estimator учитывает выбор k попыток из n и позволяет сравнивать coverage при согласованных условиях. [Формула и пояснения](src/LLM_posttraining_research/reference.md#evaluation).

**Границы вывода.** Pass@k предполагает доступ к проверке правильности попыток. Он не означает, что пользователь или judge сможет выбрать верный ответ, и не равен качеству одного ответа. Прохождение конечного набора tests не доказывает общую корректность программы. Temperature, prompt и число попыток должны сопровождать score.

**Связанное чтение:** [RLVR boundary](#p19), [ProRL](#p47), [оценка агентов](#p82).

</details>

<a name="p86"></a>

<details>
<summary><strong>P86 · CapTrack</strong> <sup>2026</sup> — Забывание проявляется в robustness, поведении и исполнении протокола, а не только в знаниях. <em>[Прочитан текст]</em></summary>

**[CapTrack: Multifaceted Evaluation of Forgetting in LLM Post-Training](https://arxiv.org/html/2603.06610v2)**

*19 февраля 2026 · Thede et al · исследование · 2603.06610v2*

**Чтение:** Прочитаны основной текст и приложения A–H; визуально просмотрены рисунки 1–20 и таблицы 1–6, включая абляции и разбиение по моделям · 1 декабря 2026.

**Зачем в сборнике.** Помогает проверять забывание после адаптации: factual accuracy может сохраниться, а multilingual robustness, отказ, формат, tool use и многошаговый диалог — измениться.

**Метод.** Метабенчмарк из **28 benchmarks / 52 metrics**, сгруппированных в **CAN** (компетенции), **WILL** (поведение по умолчанию), **HOW** (исполнение протокола). Семь instruction-tuned моделей Qwen/Llama/Gemma до 80B; legal/medical IFT, DPO и IFT+DPO. Это адаптация уже выровненных моделей, не сравнение обучения с base. Основные смеси: **60K IFT** и **126K preference** примеров с general replay; один epoch. 14 метрик используют judge; rule-based accuracy иногда также допускает judge fallback для equivalence checking.

**Результаты авторов.** В matched-setting контроле DPO: средний relative drift **−2.71%** против **−2.43%** исходной DPO-конфигурации и **−12.66% IFT**. У Llama legal IFT multilingual robustness падает в среднем на **29.4% относительно OOB**, а не на 29.4 пункта accuracy. Улучшение benchmark score не всегда сопровождает адаптацию: LegalBench у Qwen-80B после IFT **−0.69% relative**, а медицинские показатели в таблице 6 имеют и крупные положительные, и отрицательные изменения. AskDocs — отдельный judge win rate, не relative drift и не клиническая оценка.

**Что дают приложения.** Замена legal смеси на Tulu и удаление general replay имеют разнонаправленные эффекты по способностям; отсюда не следует бесполезность replay вообще. Merging и LoRA показывают компромисс retention/adaptation в проверенных конфигурациях; расширенные merging/LR абляции ограничены Llama-8B/legal, это не теорема о невозможности лучшего метода. Предварительный GRPO на трёх средних моделях даёт умеренный средний drift, но у Llama сильнее страдает HOW. Контроль judge: GPT-4o-mini выбран по сравнению с другими судьями; средний inter-judge SD relative deviations **1.1 п.п.** в проверенной выборке, не гарантия отсутствия общего bias.

**Ограничения.** Relative drift зависит от OOB знаменателя: одинаковое абсолютное падение выглядит меньше у сильного baseline. Сокращение ответа, formatting или изменение refusal может быть желаемой специализацией; восстановленный численный score не доказывает восстановление прежнего поведения. Три seeds в §4.1 относятся к **evaluation**, не к независимому обучению; A.4 задаёт temperature=0. Основной sweep около **47K GPU-hours**, без exploratory/failed runs. Модели имеют разную закрытую историю обучения; охват двух доменов не даёт универсального рейтинга алгоритмов.

**Замечание составителя.** Основная таблица 3 задаёт разные LR **1e−6 IFT / 2e−7 DPO** и дополнительно **RPO α=0.2** в DPO-колонке, хотя формула A.2 описывает стандартный DPO. Роль RPO в тексте не разъяснена; считать рецепт заведомо чистым DPO нельзя без проверки реализации. Отдельный matched-setting контроль A.2 следует отличать от основного sweep. §3 сообщает около 19.3K samples, таблица 5 суммирует 14,541 subset samples; явного сведения этих подсчётов в тексте нет, поэтому точный общий объём здесь не утверждается.

**Связи.** [Endogenous Forgetting](#p31), [SDFT](#p83), [Feature-Level Generalization](#p87), [SFT Memorizes](#p50).

**Источник.** [Полный текст, §1–6, приложения A–H · 2603.06610v2](https://arxiv.org/html/2603.06610v2).

</details>

#### Обзоры эффективности данных и оценки агентов

<a name="paper-13-5"></a>
<a name="p26"></a>

<details>
<summary><strong>P26 · RL under Data Scarcity</strong> <sup>2026</sup> — Недостаток разметки и недостаток полезных rollouts — разные проблемы. <em>[Прочитан текст · обзор]</em></summary>

**[A Survey of Reinforcement Learning for Large Language Models under Data Scarcity: Challenges and Solutions](https://arxiv.org/html/2604.17312v1)**

*19 апреля 2026 · Yu et al · обзор · 2604.17312v1*

**Чтение:** Прочитаны основной текст и доступный текст приложений A–D · 1 декабря 2026.

**Зачем читать.** Различать дефицит внешней разметки и дефицит полезного опыта модели: одинаковое число prompts не означает одинаковое число информативных updates.

**Что систематизировано.** Три уровня: data-centric — отбор, синтез, сжатие; training-centric — генерация траекторий, награда, optimization; framework-centric — self-evolution, asymmetric co-evolution и multi-agent. Приложение D даёт каталог работ по категориям.

**Практическая польза.** Сопоставлять экономию исходных данных с расходами на teacher, verifier, поиск и дополнительные rollouts. Отделять фильтрацию до генерации от отбрасывания уже оплаченных траекторий. Связи: [GradAlign](#p73), [DAPO](#p17), [MCPO](#p58).

**Замечание составителя.** В **§4.3 v1 KTO описан как distillation self-generated intermediate reasoning**. Это не соответствует исходной постановке [KTO](https://arxiv.org/html/2402.01306v5), использующей бинарные desirable/undesirable метки и prospect-theoretic objective. Для выбора loss описание здесь нужно сверять с первоисточником.

**Ограничения.** Это классификация, не единое экспериментальное сравнение и не подтверждение всех цитируемых результатов. Self-consistency и уверенность не гарантируют правильности; уменьшение числа примеров не доказывает экономию GPU-hours. Первоисточники всего каталога отдельно не проверены.

**Источник.** [v1, §2–6, текст приложений A–D](https://arxiv.org/html/2604.17312v1).

</details>

<a name="p82"></a>

<details>
<summary><strong>P82 · Evaluating LLM Agents</strong> <sup>2026</sup> — Успех агента зависит от среды, метрики, harness и повторяемости. <em>[Выборочно · обзор]</em></summary>

**[A Survey on Evaluation of LLM-based Agents](https://aclanthology.org/2026.findings-acl.1330.pdf)**

*июль 2026 · Findings ACL · Yehudai et al · обзор · ACL 2026.findings-acl.1330*

**Чтение:** Выборочно прочитаны Введение и схема Figure 1; §5; пункты §7.2 о fine-grained evaluation, cost и разделении LLM/harness. Полное чтение впереди · 1 декабря 2026.

**Зачем читать.** Выбирать оценку для post-training агента и понимать, что означает улучшение его benchmark score.

**Что даёт.** В §5 benchmarks сопоставляются по созданию данных, статической/динамической среде, интерфейсу, метрике и safety constraints. Статическое предсказание следующего действия не проверяет последствия ошибок в исполняемой траектории. Unit tests, state matching и answer matching измеряют разные виды успеха.

**Важная метрика.** Обзор различает устойчивый успех во **всех k запусках** (`pass^k`) и успех хотя бы в одном (`pass@k`). При обучении агентов нужны также cost, число шагов и диагностика промежуточных ошибок.

**Как использовать.** §7.2 предлагает отдельно оценивать backbone LLM и harness, контролируя один при изменении другого. Читать вместе с [Long-Document Agents](#p55) и [AsyncWebRL](#p65), где важны и качество, и затраты.

**Ограничения.** Это обзор оценки, не новый training algorithm. Перечень benchmarks не заменяет проверку splits, contamination, версии среды и доступных агенту инструментов. Полный текст и все benchmark entries пока не разобраны.

**Источник.** [Зафиксированный текст · ACL 2026.findings-acl.1330](https://aclanthology.org/2026.findings-acl.1330.pdf).

[К указателю обзоров](#surveys)

</details>

[К карте](#atlas) · [К каталогу](#catalog) · [Обозначения](#evidence)

---

<a name="training-resources"></a>

## Среды и датасеты для post-training

**117 ресурсов · 33 среды, интерфейса и task suites · 64 датасета/семейства · 10 инструментов · 10 оценочных ресурсов · проверено 2 декабря 2026**

Каталог объединяет известные ресурсы открытого post-training и специализированные исследовательские среды. Для каждой позиции указаны роль, доступный тип данных/взаимодействия и условия использования. Это ссылки на конкретные релизы или официальные проекты; наборы семейств и производные версии могут пересекаться. Число позиций не означает число независимых корпусов.

**Выбор по этапу:** [SFT](#data-sft) · [DPO / reward model](#data-preference) · [Math RLVR](#data-math) · [Code RLVR](#data-code) · [Агенты](#env-platforms) · [Tools](#env-tools) · [Safety](#data-safety) · [VLM](#data-multimodal).

**Типы ресурсов различаются.** Статический датасет даёт примеры; среда возвращает observations и проверяет действия; training framework обновляет веса; benchmark измеряет результат. Для online RL дополнительно нужны reset, action/observation format и reward. Готовый CoT — teacher demonstration, а не новый on-policy rollout.

**Отбор и проверка.** Использованы официальные GitHub-проекты, авторские dataset cards и опубликованные recipes. Ссылки открыты; установка, скачивание всех файлов, аудит лицензий компонентов и запуск сред не выполнялись. Условия доступа и версии меняются. Популярность здесь — качественный ориентир по использованию в открытой экосистеме, а не рейтинг downloads или доказательство превосходства. [Реестр ресурсов](src/LLM_posttraining_research/resources.json).

<a name="resource-shortlist"></a>

### Быстрый выбор · известные отправные точки

- **Chat SFT + DPO:** UltraChat 200k и UltraFeedback binarized использованы в [Zephyr recipe](https://huggingface.co/HuggingFaceH4/zephyr-7b-beta); для полного открытого pipeline — [Tülu 3 SFT](#d02), [его preferences](#d22) и [статья P52](#p52).
- **Первые math RLVR experiments:** [GSM8K train](#d25), [MATH train](#d26), [DAPO-Math-17k](#d36), [DeepScaleR](#d37); checker — [Math-Verify](#i10). Источники задач и reward parser нужно согласовать до сравнения recipes.
- **Reasoning SFT / distillation:** [NuminaMath](#d27), [OpenR1-Math](#d30), [OpenMathReasoning](#d31), [OpenThoughts](#d32), [s1K](#d35).
- **Code training с tests:** [APPS train](#d42), [Code Contests train](#d43), [TACO train](#d44), [Codeforces verifiable-prompts](#d46); execution backend — [SandboxFusion](#i09).
- **SWE agents:** [SWE-Gym](#e21) и [SWE-smith](#e22) как обучающие источники; [SWE-bench](#e23) — отдельная оценка с соблюдением splits.
- **Проверяемые агентные задачи:** [Reasoning Gym](#e05), [TextArena](#e06), [ALFWorld](#e26), [AppWorld train](#e16). Общие интерфейсы — [OpenEnv](#e01) и [Verifiers](#e02).
- **Браузер и компьютер:** [BrowserGym](#e07), [MiniWoB++](#e08), [WebShop](#e09); более реалистичная оценка — [WebArena](#e10), [WorkArena](#e12), [OSWorld](#e13).
- **Tool-use SFT:** [xLAM](#d47), [Glaive](#d48), [ToolACE](#d49), [AgentInstruct / AgentTuning](#d52). Offline demonstrations не заменяют реальный API/stateful rollout.
- **Запуск обучения:** [verl](#i01), [TRL](#i02), [OpenRLHF](#i03), [NeMo RL](#i04), [slime](#i05), [AReaL](#i06), [SkyRL](#i07), [ART](#i08). Выбор зависит от модели, задачи и вычислительной инфраструктуры.

<a name="resource-map"></a>

### Карта ресурсов

Нажмите на плитку, чтобы перейти к группе. Отдельная запись раскрывается по названию; номер E/D/I/B — постоянный адрес.

<p>
<a href="#env-platforms" title="Открыть: Среды и взаимодействие"><img src="src/LLM_posttraining_research/resources/env-platforms.svg" width="49%" alt="Среды и взаимодействие — открыть раздел"></a>
<a href="#data-sft" title="Открыть: SFT и предпочтения"><img src="src/LLM_posttraining_research/resources/data-sft.svg" width="49%" alt="SFT и предпочтения — открыть раздел"></a>
</p>

<p>
<a href="#data-math" title="Открыть: Reasoning и код"><img src="src/LLM_posttraining_research/resources/data-math.svg" width="49%" alt="Reasoning и код — открыть раздел"></a>
<a href="#data-agents" title="Открыть: Агенты и поиск"><img src="src/LLM_posttraining_research/resources/data-agents.svg" width="49%" alt="Агенты и поиск — открыть раздел"></a>
</p>

<p>
<a href="#data-safety" title="Открыть: Safety и мультимодальность"><img src="src/LLM_posttraining_research/resources/data-safety.svg" width="49%" alt="Safety и мультимодальность — открыть раздел"></a>
<a href="#infra" title="Открыть: Инструменты и оценка"><img src="src/LLM_posttraining_research/resources/infra.svg" width="49%" alt="Инструменты и оценка — открыть раздел"></a>
</p>

<details>
<summary><strong>Все группы каталога ресурсов</strong></summary>

- **[E · Платформы, генераторы и agent RL suites](#env-platforms)** — 7 позиций.
- **[E · Браузер и веб-задачи](#env-web)** — 6 позиций.
- **[E · Компьютер и Android](#env-desktop)** — 3 позиций.
- **[E · Tools, API, диалоги и SQL](#env-tools)** — 7 позиций.
- **[E · Код, репозитории и терминал](#env-code)** — 5 позиций.
- **[E · Текстовые миры, поиск и формальные доказательства](#env-simulators)** — 5 позиций.
- **[D · SFT, диалоги и многоязычность](#data-sft)** — 14 позиций.
- **[D · Предпочтения и reward modeling](#data-preference)** — 10 позиций.
- **[D · Математика и reasoning traces](#data-math)** — 14 позиций.
- **[D · Программирование и execution rewards](#data-code)** — 8 позиций.
- **[D · Tool calling и agent trajectories](#data-agents)** — 6 позиций.
- **[D · Поиск, QA и multi-hop](#data-search)** — 6 позиций.
- **[D · Safety и guard models](#data-safety)** — 4 позиций.
- **[D · Мультимодальные инструкции](#data-multimodal)** — 2 позиций.
- **[I · Training frameworks, sandboxes и verifiers](#infra)** — 10 позиций.
- **[B · Оценочные наборы и защищённые splits](#holdout)** — 10 позиций.

</details>

<a name="env-platforms"></a>

### E · Платформы, генераторы и agent RL suites

**7 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="e01"></a>

<details>
<summary><strong>E01 · OpenEnv</strong> · RL / eval interface</summary>

**[OpenEnv](https://github.com/openenv/OpenEnv)**

**Что доступно.** Единый интерфейс reset/step/state и изолированные среды для agentic RL; интеграции с training frameworks.

**Для обучения и сравнения.** Это платформа и каталог, а не один датасет. Состав tasks и reward определяется выбранной средой.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="e02"></a>

<details>
<summary><strong>E02 · Verifiers</strong> · RL / eval interface</summary>

**[Verifiers](https://github.com/PrimeIntellect-ai/verifiers)**

**Что доступно.** Библиотека описания RL environments, rollouts и reward rubrics; полезна для собственных проверяемых задач и multi-turn агентов.

**Для обучения и сравнения.** Наличие rubric не гарантирует корректный reward. Фиксировать версию среды, генератор и правила оценки.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="e03"></a>

<details>
<summary><strong>E03 · AgentGym</strong> · agent training suite</summary>

**[AgentGym](https://github.com/WooooDyy/AgentGym)**

**Что доступно.** Унифицированные agent environments и данные взаимодействий для разных типов задач.

**Для обучения и сравнения.** Траектории и task splits различаются между средами. Проверять ресурсы конкретного server, а не ожидать единый готовый train set.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="e04"></a>

<details>
<summary><strong>E04 · RAGEN</strong> · multi-turn RL</summary>

**[RAGEN](https://github.com/mll-lab-nu/RAGEN)**

**Что доступно.** Framework для обучения взаимодействующих агентов, StarPO и диагностики reasoning collapse.

**Для обучения и сравнения.** Контролировать masks наблюдений, состояние среды и reset между rollouts. Текущий репозиторий переехал в mll-lab-nu.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="e05"></a>

<details>
<summary><strong>E05 · Reasoning Gym</strong> · generative RLVR</summary>

**[Reasoning Gym](https://github.com/open-thought/reasoning-gym)**

**Что доступно.** Процедурные задачи на арифметику, логику, символы и другие виды reasoning с генераторами ответов.

**Для обучения и сравнения.** Разделять seeds и семейства задач; новая случайная строка не обязательно является новой независимой задачей.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="e06"></a>

<details>
<summary><strong>E06 · TextArena</strong> · games / self-play</summary>

**[TextArena](https://github.com/TextArena/TextArena)**

**Что доступно.** Коллекция текстовых игр с интерфейсом для LLM, evaluation и reinforcement learning.

**Для обучения и сравнения.** Для multiplayer учитывать противников, matchmaking и правила победы; результат self-play зависит от пула opponents.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="e31"></a>

<details>
<summary><strong>E31 · AgentGym-RL</strong> · multi-turn agent RL</summary>

**[AgentGym-RL](https://github.com/WooooDyy/AgentGym-RL)**

**Что доступно.** Training framework и примеры обучения на задачах AgentGym, в том числе длинные взаимодействия.

**Для обучения и сравнения.** У разных сред разные зависимости и rewards; published example не означает, что весь исходный benchmark допустим для обучения.

[К группе](#env-platforms) · [К карте ресурсов](#resource-map).

</details>

<a name="env-web"></a>

### E · Браузер и веб-задачи

**6 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="e07"></a>

<details>
<summary><strong>E07 · BrowserGym</strong> · browser interface</summary>

**[BrowserGym](https://github.com/ServiceNow/BrowserGym)**

**Что доступно.** Gym-интерфейс браузера и подключения к web-task suites; наблюдения и действия агента можно использовать для rollouts.

**Для обучения и сравнения.** Сам BrowserGym не задаёт универсальный reward или train/test split. Они приходят из подключённого benchmark.

[К группе](#env-web) · [К карте ресурсов](#resource-map).

</details>

<a name="e08"></a>

<details>
<summary><strong>E08 · MiniWoB++</strong> · RL / generated tasks</summary>

**[MiniWoB++](https://github.com/Farama-Foundation/miniwob-plusplus)**

**Что доступно.** Небольшие web-interaction задачи: формы, клики, выбор элементов, взаимодействие с UI.

**Для обучения и сравнения.** Удобен для контролируемых экспериментов; сложность и реалистичность отличаются от полноценных сайтов. Разделять seeds.

[К группе](#env-web) · [К карте ресурсов](#resource-map).

</details>

<a name="e09"></a>

<details>
<summary><strong>E09 · WebShop</strong> · train + eval tasks</summary>

**[WebShop](https://github.com/princeton-nlp/WebShop)**

**Что доступно.** Покупка товаров по текстовой инструкции с поиском и навигацией по каталогу; есть обучающие и оценочные постановки.

**Для обучения и сравнения.** Соблюдать исходное разбиение инструкций и версию каталога; успех по атрибутам не равен качеству любого shopping agent.

[К группе](#env-web) · [К карте ресурсов](#resource-map).

</details>

<a name="e10"></a>

<details>
<summary><strong>E10 · WebArena</strong> · benchmark / custom train tasks</summary>

**[WebArena](https://github.com/web-arena-x/webarena)**

**Что доступно.** Реалистичные сайты и проверяемые задачи на web-навигацию и изменение состояния.

**Для обучения и сравнения.** Основной релиз ориентирован на benchmark. Для RL использовать отдельные обучающие задачи; исходные test tasks оставить для оценки.

[К группе](#env-web) · [К карте ресурсов](#resource-map).

</details>

<a name="e11"></a>

<details>
<summary><strong>E11 · VisualWebArena</strong> · multimodal benchmark</summary>

**[VisualWebArena](https://github.com/web-arena-x/visualwebarena)**

**Что доступно.** Визуальные web-задачи, где важны изображения и состояние страниц.

**Для обучения и сравнения.** Это не готовая SFT-смесь. Training tasks и demonstrations готовить с отдельным протоколом; фиксировать screenshot/action format.

[К группе](#env-web) · [К карте ресурсов](#resource-map).

</details>

<a name="e12"></a>

<details>
<summary><strong>E12 · WorkArena</strong> · enterprise benchmark / task generator</summary>

**[WorkArena](https://github.com/ServiceNow/WorkArena)**

**Что доступно.** Задачи делового пользователя в ServiceNow: формы, списки, поиск информации и workflow.

**Для обучения и сравнения.** Требуется соответствующая instance и setup. Варианты задач и доступность инфраструктуры влияют на воспроизводимость.

[К группе](#env-web) · [К карте ресурсов](#resource-map).

</details>

<a name="env-desktop"></a>

### E · Компьютер и Android

**3 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="e13"></a>

<details>
<summary><strong>E13 · OSWorld</strong> · desktop benchmark</summary>

**[OSWorld](https://github.com/xlang-ai/OSWorld)**

**Что доступно.** Открытые задачи в реальных компьютерных приложениях с проверкой результата в состоянии ОС.

**Для обучения и сравнения.** Benchmark tasks не становятся train set автоматически. Для обучения выделять отдельные задачи/образы; фиксировать VM и разрешение экрана.

[К группе](#env-desktop) · [К карте ресурсов](#resource-map).

</details>

<a name="e14"></a>

<details>
<summary><strong>E14 · AndroidWorld</strong> · Android environment + benchmark</summary>

**[AndroidWorld](https://github.com/google-research/android_world)**

**Что доступно.** Программируемые задачи Android и проверка успешности действий на устройстве или эмуляторе.

**Для обучения и сравнения.** Нужны воспроизводимые emulator/app versions и reset. Отдельно определять обучающие задания и финальную оценку.

[К группе](#env-desktop) · [К карте ресурсов](#resource-map).

</details>

<a name="e15"></a>

<details>
<summary><strong>E15 · AndroidEnv</strong> · Android RL interface</summary>

**[AndroidEnv](https://github.com/google-deepmind/android_env)**

**Что доступно.** Интерфейс RL к Android-устройству, действиям и наблюдениям; основа для собственных interactive tasks.

**Для обучения и сравнения.** Готовые приложения, rewards и task distribution нужно выбрать. Интерфейс сам по себе не даёт большого корпуса trajectories.

[К группе](#env-desktop) · [К карте ресурсов](#resource-map).

</details>

<a name="env-tools"></a>

### E · Tools, API, диалоги и SQL

**7 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="e16"></a>

<details>
<summary><strong>E16 · AppWorld</strong> · explicit train/dev/test</summary>

**[AppWorld](https://github.com/StonyBrookNLP/appworld)**

**Что доступно.** Мир приложений и API с состоянием, программными задачами и evaluator; опубликованы train, dev, test_normal и test_challenge.

**Для обучения и сравнения.** Train предназначен в том числе для demonstrations/RL. Dev — tuning; test — итоговая оценка. Ground-truth solutions нельзя показывать агенту на test.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="e17"></a>

<details>
<summary><strong>E17 · τ-bench</strong> · tool-agent-user benchmark</summary>

**[τ-bench](https://github.com/sierra-research/tau-bench)**

**Что доступно.** Диалог пользователя с агентом, инструментами и правилами домена; оценивается выполнение задачи в среде.

**Для обучения и сравнения.** Фиксировать user simulator, policy documents и tool schemas. Для обучения нужен отделённый task pool, а не переиспользованный leaderboard test.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="e18"></a>

<details>
<summary><strong>E18 · τ²-bench</strong> · tool / text / voice benchmark</summary>

**[τ²-bench](https://github.com/sierra-research/tau2-bench)**

**Что доступно.** Развитие τ-bench с взаимодействием пользователя и агента; текущий репозиторий включает версии text/voice и локализации.

**Для обучения и сравнения.** Сравнивать только согласованные benchmark version, язык и simulator. Набор возможностей меняется между релизами.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="e19"></a>

<details>
<summary><strong>E19 · ToolSandbox</strong> · stateful tool benchmark</summary>

**[ToolSandbox](https://github.com/apple-aiml-research/ToolSandbox)**

**Что доступно.** Задачи на несколько вызовов инструментов, состояние, зависимости и ограничения; sandbox воспроизводит окружение.

**Для обучения и сравнения.** Проверять permitted task splits, доступный агенту контекст и состояние. База оценки не равна готовому RL curriculum.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="e20"></a>

<details>
<summary><strong>E20 · ToolBench</strong> · training data + tool platform</summary>

**[ToolBench](https://github.com/OpenBMB/ToolBench)**

**Что доступно.** Tool-learning инструкции, API-вызовы и связанные tooling/evaluation компоненты; источник для обучения tool use.

**Для обучения и сравнения.** Часть инструментов зависит от внешних API и их доступности. Статические traces и live environment дают разные виды опыта.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="e30"></a>

<details>
<summary><strong>E30 · BIRD-Interact</strong> · interactive SQL benchmark</summary>

**[BIRD-Interact](https://github.com/bird-bench/BIRD-Interact)**

**Что доступно.** Динамические задачи взаимодействия с базой данных и исправления SQL через feedback.

**Для обучения и сравнения.** Одна успешная SQL-команда может быть случайно верной на текущей БД. Проверять hidden state, разрешённые действия и отдельные train/eval задачи.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="e32"></a>

<details>
<summary><strong>E32 · BFCL</strong> · function-calling evaluation</summary>

**[BFCL](https://github.com/ShishirPatil/gorilla)**

**Что доступно.** Berkeley Function Calling Leaderboard и связанные данные/код проекта Gorilla; проверка вызовов функций.

**Для обучения и сравнения.** BFCL — прежде всего оценка, а не stateful RL environment. Для обучения использовать самостоятельный function-calling train set, например D47–D49.

[К группе](#env-tools) · [К карте ресурсов](#resource-map).

</details>

<a name="env-code"></a>

### E · Код, репозитории и терминал

**5 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="e21"></a>

<details>
<summary><strong>E21 · SWE-Gym</strong> · training environments</summary>

**[SWE-Gym](https://github.com/SWE-Gym/SWE-Gym)**

**Что доступно.** Реальные repository-level задачи с executable environments и test verification для обучения SWE agents и verifiers.

**Для обучения и сравнения.** В README отмечен git shortcut, допускающий reward hacking: перед training нужен описанный авторами cleanup. Не смешивать с test SWE-bench.

[К группе](#env-code) · [К карте ресурсов](#resource-map).

</details>

<a name="e22"></a>

<details>
<summary><strong>E22 · SWE-smith</strong> · training-task generation</summary>

**[SWE-smith](https://github.com/SWE-bench/SWE-smith)**

**Что доступно.** Генерация проверяемых задач исправления кода и траекторий для SWE agents на основе репозиториев.

**Для обучения и сравнения.** Нужны корректные failing/passing tests; отделять новые fault instances от повторов одной codebase и benchmark overlap.

[К группе](#env-code) · [К карте ресурсов](#resource-map).

</details>

<a name="e23"></a>

<details>
<summary><strong>E23 · SWE-bench</strong> · benchmark + designated train split</summary>

**[SWE-bench](https://github.com/SWE-bench/SWE-bench)**

**Что доступно.** Repository-level исправление GitHub issues с executable test harness; есть разные варианты и подмножества релиза.

**Для обучения и сравнения.** Использовать train там, где он предусмотрен. Lite/Verified test остаются оценкой; версии задач и Docker images нужно фиксировать.

[К группе](#env-code) · [К карте ресурсов](#resource-map).

</details>

<a name="e24"></a>

<details>
<summary><strong>E24 · Terminal-Bench</strong> · terminal benchmark · legacy repo</summary>

**[Terminal-Bench](https://github.com/harbor-framework/terminal-bench-1)**

**Что доступно.** Набор проверяемых задач командной строки; ссылка ведёт на сохранённый репозиторий Terminal-Bench 1.

**Для обучения и сравнения.** Для Terminal-Bench 2.0 использовать Harbor (E33). Сам набор benchmark задач не считать разрешённым train corpus по умолчанию.

[К группе](#env-code) · [К карте ресурсов](#resource-map).

</details>

<a name="e33"></a>

<details>
<summary><strong>E33 · Harbor</strong> · harness + RL rollouts</summary>

**[Harbor](https://github.com/harbor-framework/harbor)**

**Что доступно.** Harbor запускает изолированные task environments и поддерживает генерацию rollouts для RL; официальный harness Terminal-Bench 2.0.

**Для обучения и сравнения.** Выбирать собственные training tasks и pinned dataset version. Поддержка harness не означает готовность любого benchmark для training.

[К группе](#env-code) · [К карте ресурсов](#resource-map).

</details>

<a name="env-simulators"></a>

### E · Текстовые миры, поиск и формальные доказательства

**5 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="e25"></a>

<details>
<summary><strong>E25 · ScienceWorld</strong> · train/dev/test text tasks</summary>

**[ScienceWorld](https://github.com/allenai/ScienceWorld)**

**Что доступно.** Текстовая научная среда: эксперименты, предметы, действия и проверяемые цели.

**Для обучения и сравнения.** Соблюдать разбиения и вариации задач. Reward может отражать промежуточный progress, а не только завершение цели.

[К группе](#env-simulators) · [К карте ресурсов](#resource-map).

</details>

<a name="e26"></a>

<details>
<summary><strong>E26 · ALFWorld</strong> · interactive train + eval</summary>

**[ALFWorld](https://github.com/alfworld/alfworld)**

**Что доступно.** Домашние задачи и текстовое взаимодействие с миром, связанным с embodied environments.

**Для обучения и сравнения.** Различать текстовый режим и визуальную embodied постановку; учитывать seen/unseen splits и валидность action space.

[К группе](#env-simulators) · [К карте ресурсов](#resource-map).

</details>

<a name="e27"></a>

<details>
<summary><strong>E27 · TextWorld</strong> · procedural text games</summary>

**[TextWorld](https://github.com/microsoft/TextWorld)**

**Что доступно.** Генератор текстовых миров и целей для RL с контролируемой сложностью.

**Для обучения и сравнения.** Исторически важный RL toolkit; современный LLM training loop подключается отдельно. Не переносить результаты игрушечной игры на реальные tools.

[К группе](#env-simulators) · [К карте ресурсов](#resource-map).

</details>

<a name="e28"></a>

<details>
<summary><strong>E28 · LeanDojo</strong> · formal proof interaction</summary>

**[LeanDojo](https://github.com/lean-dojo/LeanDojo)**

**Что доступно.** Извлечение данных и программное взаимодействие с Lean; proof state, tactic и результат проверки образуют проверяемую среду.

**Для обучения и сравнения.** Фиксировать Lean/mathlib revisions и split теорем; доступ к библиотеке и поиск premises входят в условия. Связанный материал — атлас формальной математики.

[К группе](#env-simulators) · [К карте ресурсов](#resource-map).

</details>

<a name="e29"></a>

<details>
<summary><strong>E29 · Search-R1</strong> · retrieval-augmented RL</summary>

**[Search-R1](https://github.com/PeterGriffinJin/Search-R1)**

**Что доступно.** Training recipe и взаимодействие reasoning-модели с поиском на базе verl; reward можно связать с правильностью ответа.

**Для обучения и сравнения.** Корпус поиска, retriever, число запросов и доступ к ответам должны быть согласованы. Это task-specific training stack, а не универсальный browser.

[К группе](#env-simulators) · [К карте ресурсов](#resource-map).

</details>

<a name="data-sft"></a>

### D · SFT, диалоги и многоязычность

**14 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d01"></a>

<details>
<summary><strong>D01 · UltraChat 200k</strong> · SFT · synthetic conversations</summary>

**[UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k)**

**Что доступно.** Отфильтрованные многошаговые диалоги UltraChat в conversational формате; использованы в Zephyr.

**Для обучения и сравнения.** Различать train_sft, test_sft и generation subsets; одинаковые диалоги могут встречаться в составных смесях.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d02"></a>

<details>
<summary><strong>D02 · Tülu 3 SFT</strong> · SFT · published mixture</summary>

**[Tülu 3 SFT](https://huggingface.co/datasets/allenai/tulu-3-sft-mixture)**

**Что доступно.** Открытая SFT-смесь Tülu 3 с разными навыками и происхождением компонентов.

**Для обучения и сравнения.** Карточка указывает отдельные лицензии компонентов и non-commercial части. Верхнеуровневая лицензия смеси не заменяет проверку поднаборов.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d03"></a>

<details>
<summary><strong>D03 · OpenAssistant OASST1</strong> · SFT · human conversation trees</summary>

**[OpenAssistant OASST1](https://huggingface.co/datasets/OpenAssistant/oasst1)**

**Что доступно.** Деревья диалогов OpenAssistant с сообщениями, ролями и метаданными качества.

**Для обучения и сравнения.** Сначала собрать допустимые ветки и роли; дерево не является готовым плоским chat-примером. Ratings не всегда равны pairwise preferences.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d04"></a>

<details>
<summary><strong>D04 · OpenAssistant OASST2</strong> · SFT · extended OpenAssistant</summary>

**[OpenAssistant OASST2](https://huggingface.co/datasets/OpenAssistant/oasst2)**

**Что доступно.** Следующий релиз OpenAssistant с человеческими сообщениями и conversation trees.

**Для обучения и сравнения.** Проверять пересечение с OASST1 и точный snapshot; нельзя просто склеить версии и считать все строки новыми.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d05"></a>

<details>
<summary><strong>D05 · OpenOrca</strong> · SFT · synthetic explanations</summary>

**[OpenOrca](https://huggingface.co/datasets/Open-Orca/OpenOrca)**

**Что доступно.** Ответы и объяснения teacher-моделей на instruction tasks; известный источник открытых instruction mixtures.

**Для обучения и сравнения.** Качество teacher и task provenance неоднородны. Для оценки generalization нужно исключать пересечения задач с evaluation.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d06"></a>

<details>
<summary><strong>D06 · Magpie Pro</strong> · SFT · synthetic prompts/responses</summary>

**[Magpie Pro](https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-300K-Filtered)**

**Что доступно.** Magpie Pro — автоматически полученные instruction-response данные, здесь конкретный filtered 300K release.

**Для обучения и сравнения.** Выбранная версия, teacher и фильтры важны. Название семейства Magpie не задаёт один неизменный набор данных.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d07"></a>

<details>
<summary><strong>D07 · WildChat</strong> · SFT · real-user conversations</summary>

**[WildChat](https://huggingface.co/datasets/allenai/WildChat-1M)**

**Что доступно.** WildChat содержит опубликованные разговоры пользователей с моделями и metadata.

**Для обучения и сравнения.** Проверять качество, вредоносный контент, редактирование персональных данных и chat roles; реальный диалог не является gold answer.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d08"></a>

<details>
<summary><strong>D08 · LMSYS Chat</strong> · SFT / analysis · user chats</summary>

**[LMSYS Chat](https://huggingface.co/datasets/lmsys/lmsys-chat-1m)**

**Что доступно.** LMSYS Chat 1M — разговоры пользователей с разными моделями, полезные для анализа запросов и подготовки conversational data.

**Для обучения и сравнения.** Доступ может требовать принятия условий. Ответы разных моделей неодинаковы по качеству; нужна фильтрация, а не обучение на всём подряд.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d09"></a>

<details>
<summary><strong>D09 · Infinity-Instruct</strong> · SFT · instruction collection</summary>

**[Infinity-Instruct](https://huggingface.co/datasets/BAAI/Infinity-Instruct)**

**Что доступно.** Infinity-Instruct объединяет большие instruction поднаборы для открытого instruction tuning.

**Для обучения и сравнения.** Выбирать конкретный subset/revision и учитывать дубли, источники и различие общих/специализированных задач.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d10"></a>

<details>
<summary><strong>D10 · OpenHermes 2.5</strong> · SFT · curated mixture</summary>

**[OpenHermes 2.5](https://huggingface.co/datasets/teknium/OpenHermes-2.5)**

**Что доступно.** OpenHermes 2.5 — известная смесь synthetic instruction data для chat-моделей.

**Для обучения и сравнения.** Это смесь с перекрывающимися источниками. При добавлении других наборов сначала дедуплицировать prompts и answers.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d11"></a>

<details>
<summary><strong>D11 · SmolTalk</strong> · SFT · skills mixture</summary>

**[SmolTalk](https://huggingface.co/datasets/HuggingFaceTB/smoltalk)**

**Что доступно.** SmolTalk объединяет instruction data разных навыков для обучения небольших chat-моделей.

**Для обучения и сравнения.** Состав и формат зависят от релиза. Зафиксировать выбранный subset, template и политику loss на assistant messages.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d12"></a>

<details>
<summary><strong>D12 · No Robots</strong> · SFT · human-written</summary>

**[No Robots](https://huggingface.co/datasets/HuggingFaceH4/no_robots)**

**Что доступно.** No Robots — небольшой набор человеческих instruction/response примеров, полезный как альтернатива полностью synthetic SFT.

**Для обучения и сравнения.** Меньший объём не делает данные универсальным gold standard; оценивать покрытие задач и отдельный test split.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d13"></a>

<details>
<summary><strong>D13 · Aya Dataset</strong> · SFT · multilingual</summary>

**[Aya Dataset](https://huggingface.co/datasets/CohereLabs/aya_dataset)**

**Что доступно.** Aya Dataset — многоязычные instruction данные с человеческим вкладом.

**Для обучения и сравнения.** Языки представлены неравномерно. Проверять качество переводов, письменности и доли языков; переезд namespace отражён в ссылке CohereLabs.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="d14"></a>

<details>
<summary><strong>D14 · FLAN</strong> · SFT · task mixtures</summary>

**[FLAN](https://github.com/google-research/FLAN)**

**Что доступно.** FLAN — семейство instruction-formatted задач и коллекций для instruction tuning.

**Для обучения и сравнения.** Не один JSON с одной лицензией. Нужен конкретный release, task list и исключение evaluation задач из смеси.

[К группе](#data-sft) · [К карте ресурсов](#resource-map).

</details>

<a name="data-preference"></a>

### D · Предпочтения и reward modeling

**10 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d15"></a>

<details>
<summary><strong>D15 · HH-RLHF</strong> · RM / DPO · human comparisons</summary>

**[HH-RLHF](https://huggingface.co/datasets/Anthropic/hh-rlhf)**

**Что доступно.** HH-RLHF содержит chosen/rejected ответы и поднаборы helpfulness/harmlessness.

**Для обучения и сравнения.** Отдельные red-teaming материалы имеют другой формат. Chosen не обязательно безошибочен, а harm/helpfulness — разные цели.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d16"></a>

<details>
<summary><strong>D16 · SHP</strong> · RM / DPO · human preference proxy</summary>

**[SHP](https://huggingface.co/datasets/stanfordnlp/SHP)**

**Что доступно.** Stanford Human Preferences использует пары ответов с человеческими preference signals.

**Для обучения и сравнения.** Социальная оценка и время публикации могут влиять на метку. Согласовать conversion в chosen/rejected и сохранять исходные scores.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d17"></a>

<details>
<summary><strong>D17 · UltraFeedback</strong> · RM / ranking · AI feedback</summary>

**[UltraFeedback](https://huggingface.co/datasets/openbmb/UltraFeedback)**

**Что доступно.** UltraFeedback содержит несколько completions и многокритериальные оценки teacher/judge.

**Для обучения и сравнения.** Исходный рейтинг не готовая DPO-пара. Выбор лучшего/худшего, ties и свёртка критериев меняют обучение.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d18"></a>

<details>
<summary><strong>D18 · UltraFeedback binarized</strong> · DPO · binarized AI feedback</summary>

**[UltraFeedback binarized](https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized)**

**Что доступно.** Подготовленная pairwise версия UltraFeedback, использованная в открытом alignment pipeline Zephyr.

**Для обучения и сравнения.** Не склеивать с исходным UltraFeedback как независимые данные. Проверять выбранный train/test subset и способ бинаризации.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d19"></a>

<details>
<summary><strong>D19 · Nectar</strong> · RM / preference learning</summary>

**[Nectar](https://huggingface.co/datasets/berkeley-nest/Nectar)**

**Что доступно.** Nectar — набор prompts с ранжированными ответами, удобный для получения preference pairs.

**Для обучения и сравнения.** Разворачивание одного ranking во множество пар увеличивает число строк, но не число независимых запросов.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d20"></a>

<details>
<summary><strong>D20 · HelpSteer2</strong> · RM · human scalar ratings</summary>

**[HelpSteer2](https://huggingface.co/datasets/nvidia/HelpSteer2)**

**Что доступно.** HelpSteer2 даёт человеческие атрибутные оценки ответов для reward modeling.

**Для обучения и сравнения.** Scalar ratings не следует молча считать готовыми preference pairs. Выбор атрибутов и агрегация определяют смысл reward.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d21"></a>

<details>
<summary><strong>D21 · HelpSteer3</strong> · RM / feedback · human comparisons</summary>

**[HelpSteer3](https://huggingface.co/datasets/nvidia/HelpSteer3)**

**Что доступно.** HelpSteer3 включает preference samples с силой предпочтения и объяснениями разметчиков; есть дополнительные feedback/edit конфигурации.

**Для обучения и сравнения.** Выбирать нужную конфигурацию. Значение 0 — tie, знак зависит от порядка response1/response2; сохранять силу и направление предпочтения.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d22"></a>

<details>
<summary><strong>D22 · Tülu 3 preferences</strong> · DPO · recipe-specific mixture</summary>

**[Tülu 3 preferences](https://huggingface.co/datasets/allenai/llama-3.1-tulu-3-8b-preference-mixture)**

**Что доступно.** Preference mixture для Llama-3.1-Tülu-3-8B связывает prompt, выбранный и отклонённый ответы в опубликованном рецепте.

**Для обучения и сравнения.** Ответы зависят от candidate policies и judges. Это не универсальные человеческие labels для любого backbone.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d23"></a>

<details>
<summary><strong>D23 · Skywork Reward Preference</strong> · RM / DPO · filtered pairs</summary>

**[Skywork Reward Preference](https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2)**

**Что доступно.** Skywork Reward Preference 80K v0.2 — конкретный релиз preference pairs для reward training.

**Для обучения и сравнения.** Фиксировать v0.2 и provenance; значок версии не означает одинаковые примеры с другими Skywork releases.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="d24"></a>

<details>
<summary><strong>D24 · UltraInteract pair</strong> · RM / preference · reasoning trajectories</summary>

**[UltraInteract pair](https://huggingface.co/datasets/openbmb/UltraInteract_pair)**

**Что доступно.** UltraInteract_pair содержит пары взаимодействий/решений для математических и кодовых reasoning задач.

**Для обучения и сравнения.** Учитывать структуру trajectories, а не только финальный answer. Pairwise training и RL с исполняемым verifier — разные постановки.

[К группе](#data-preference) · [К карте ресурсов](#resource-map).

</details>

<a name="data-math"></a>

### D · Математика и reasoning traces

**14 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d25"></a>

<details>
<summary><strong>D25 · GSM8K</strong> · SFT / RLVR · train split</summary>

**[GSM8K](https://huggingface.co/datasets/openai/gsm8k)**

**Что доступно.** GSM8K: школьные текстовые математические задачи с решениями и численными ответами.

**Для обучения и сравнения.** Обучаться на train; test оставить для оценки. Числовой parser, units и формат финального ответа влияют на reward.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d26"></a>

<details>
<summary><strong>D26 · MATH</strong> · SFT / RLVR · train split</summary>

**[MATH](https://github.com/hendrycks/math)**

**Что доступно.** MATH: competition mathematics, решения и финальные ответы; источник многих math recipes и производных наборов.

**Для обучения и сравнения.** MATH-500 — производная оценочная выборка, а не дополнительный train set. Разделять original train/test и lineage производных.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d27"></a>

<details>
<summary><strong>D27 · NuminaMath CoT</strong> · SFT / distillation · CoT</summary>

**[NuminaMath CoT](https://huggingface.co/datasets/project-numina/NuminaMath-CoT)**

**Что доступно.** NuminaMath-CoT содержит математические задачи с текстовыми решениями.

**Для обучения и сравнения.** Для RL брать prompts и проверяемый answer отдельно от teacher trace; корректный финальный ответ не доказывает правильность всего CoT.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d28"></a>

<details>
<summary><strong>D28 · NuminaMath TIR</strong> · SFT · tool-integrated reasoning</summary>

**[NuminaMath TIR](https://huggingface.co/datasets/project-numina/NuminaMath-TIR)**

**Что доступно.** NuminaMath-TIR — решения с вычислительными tool interactions.

**Для обучения и сравнения.** В training pipeline нужны согласованные tool schemas, кодовый sandbox и masks observations. Не превращать tool output в произвольные assistant tokens.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d29"></a>

<details>
<summary><strong>D29 · NuminaMath 1.5</strong> · SFT / RLVR preparation</summary>

**[NuminaMath 1.5](https://huggingface.co/datasets/project-numina/NuminaMath-1.5)**

**Что доступно.** NuminaMath-1.5 — обновлённый math release с задачами и решениями.

**Для обучения и сравнения.** Не считать CoT, TIR и 1.5 независимыми корпусами: проверять пересечения по исходной задаче и источнику.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d30"></a>

<details>
<summary><strong>D30 · OpenR1 Math 220k</strong> · SFT / reasoning distillation</summary>

**[OpenR1 Math 220k](https://huggingface.co/datasets/open-r1/OpenR1-Math-220k)**

**Что доступно.** OpenR1-Math-220k — открытые задачи и сгенерированные reasoning solutions для math post-training.

**Для обучения и сравнения.** Teacher generation, filtering и число решений на задачу влияют на полезность. Для RL нужна собственная верификация reward labels.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d31"></a>

<details>
<summary><strong>D31 · OpenMathReasoning</strong> · SFT / TIR / selection</summary>

**[OpenMathReasoning](https://huggingface.co/datasets/nvidia/OpenMathReasoning)**

**Что доступно.** OpenMathReasoning включает CoT, tool-integrated solutions, solution-selection samples и problem-only часть.

**Для обучения и сравнения.** Выбирать конфигурацию по цели. GenSelect и problem-only не взаимозаменяемы с обычным supervised solution; учитывать стоимость teacher генерации.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d32"></a>

<details>
<summary><strong>D32 · OpenThoughts 114k</strong> · SFT / reasoning distillation</summary>

**[OpenThoughts 114k](https://huggingface.co/datasets/open-thoughts/OpenThoughts-114k)**

**Что доступно.** OpenThoughts-114k — synthetic reasoning examples, включая math и code.

**Для обучения и сравнения.** Это уже готовые teacher traces, не чистый on-policy RL опыт. Проверять исходные задачи и фильтрацию.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d33"></a>

<details>
<summary><strong>D33 · OpenThoughts3</strong> · SFT / reasoning distillation</summary>

**[OpenThoughts3](https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M)**

**Что доступно.** OpenThoughts3-1.2M — более крупный релиз reasoning data с опубликованным происхождением.

**Для обучения и сравнения.** Не смешивать версии без дедупликации. Большое число solutions не означает такое же число независимых задач.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d34"></a>

<details>
<summary><strong>D34 · Bespoke Stratos</strong> · SFT / distillation</summary>

**[Bespoke Stratos](https://huggingface.co/datasets/bespokelabs/Bespoke-Stratos-17k)**

**Что доступно.** Bespoke-Stratos-17k — компактный релиз reasoning demonstrations.

**Для обучения и сравнения.** Сопоставлять teacher, задачи и response length; длинная демонстрация требует бюджета и правильного truncation.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d35"></a>

<details>
<summary><strong>D35 · s1K 1.1</strong> · SFT / long reasoning</summary>

**[s1K 1.1](https://huggingface.co/datasets/simplescaling/s1K-1.1)**

**Что доступно.** s1K-1.1 — небольшой отобранный набор reasoning examples для supervised post-training.

**Для обучения и сравнения.** Версия 1.1 отличается от исходного s1K. Результаты budget forcing относятся также к inference protocol, а не только к размеру набора.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d36"></a>

<details>
<summary><strong>D36 · DAPO Math 17k</strong> · RLVR · problem/answer</summary>

**[DAPO Math 17k](https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k)**

**Что доступно.** DAPO-Math-17k — конкретный математический train release, связанный с DAPO.

**Для обучения и сравнения.** Нужны совместимые answer extraction и reward implementation; преждевременное обрезание длинных решений меняет условия.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d37"></a>

<details>
<summary><strong>D37 · DeepScaleR</strong> · RLVR · problem/answer</summary>

**[DeepScaleR](https://huggingface.co/datasets/agentica-org/DeepScaleR-Preview-Dataset)**

**Что доступно.** DeepScaleR Preview — около 40k math problem-answer pairs с источниками, включая AIME 1984–2023 и другие коллекции.

**Для обучения и сравнения.** Проверять годы соревнований и overlap. Поле solution бывает пустым: answer-only RLVR и SFT по полному решению требуют разной подготовки.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="d38"></a>

<details>
<summary><strong>D38 · DeepMath 103k</strong> · SFT / RLVR preparation</summary>

**[DeepMath 103k](https://huggingface.co/datasets/zwhe99/DeepMath-103K)**

**Что доступно.** DeepMath-103K — сложные математические задачи и данные решений для reasoning training.

**Для обучения и сравнения.** Самостоятельно проверять доступность финального ответа, сложность и дубликаты с evaluation; не считать все решения автоматически доказанными.

[К группе](#data-math) · [К карте ресурсов](#resource-map).

</details>

<a name="data-code"></a>

### D · Программирование и execution rewards

**8 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d39"></a>

<details>
<summary><strong>D39 · Magicoder OSS</strong> · SFT · code instructions</summary>

**[Magicoder OSS](https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K)**

**Что доступно.** Magicoder-OSS-Instruct-75K: synthetic instruction data, построенные с опорой на открытый код.

**Для обучения и сравнения.** Проверять связь исходного code seed и задачи; teacher response не заменяет tests и provenance кода.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d40"></a>

<details>
<summary><strong>D40 · Magicoder Evol</strong> · SFT · evolved code tasks</summary>

**[Magicoder Evol](https://huggingface.co/datasets/ise-uiuc/Magicoder-Evol-Instruct-110K)**

**Что доступно.** Magicoder-Evol-Instruct-110K — дополнение для обучения решению кодовых инструкций.

**Для обучения и сравнения.** Объединять с OSS-Instruct после дедупликации. Synthetic difficulty и реальная test correctness проверяются отдельно.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d41"></a>

<details>
<summary><strong>D41 · CodeFeedback</strong> · SFT · filtered code conversations</summary>

**[CodeFeedback](https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction)**

**Что доступно.** CodeFeedback-Filtered-Instruction содержит отобранные инструкции и ответы по коду.

**Для обучения и сравнения.** Не путать этот набор с полноценным multi-turn execution environment: имя Feedback не гарантирует executable tests в каждой записи.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d42"></a>

<details>
<summary><strong>D42 · APPS</strong> · SFT / RLVR · designated train</summary>

**[APPS](https://huggingface.co/datasets/codeparrot/apps)**

**Что доступно.** APPS: задачи программирования, решения и входы/выходы для проверки.

**Для обучения и сравнения.** Использовать train; test сохранять. Обработать stdio/function-call форматы, timeout, доступность и полноту tests.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d43"></a>

<details>
<summary><strong>D43 · Code Contests</strong> · SFT / RLVR · designated train</summary>

**[Code Contests](https://huggingface.co/datasets/deepmind/code_contests)**

**Что доступно.** Code Contests включает competitive programming problems, решения и тесты.

**Для обучения и сравнения.** Различать train/validation/test, публичные и дополнительные tests. Одни примеры ввода/вывода дают слабый verifier.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d44"></a>

<details>
<summary><strong>D44 · TACO</strong> · SFT / RLVR · designated train</summary>

**[TACO](https://huggingface.co/datasets/BAAI/TACO)**

**Что доступно.** TACO объединяет задачи программирования с решениями и execution-based оценкой.

**Для обучения и сравнения.** Фиксировать difficulty, sources и split. Пересечение с APPS/другими источниками проверять до составления общей смеси.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d45"></a>

<details>
<summary><strong>D45 · OpenCodeReasoning</strong> · SFT / code reasoning distillation</summary>

**[OpenCodeReasoning](https://huggingface.co/datasets/nvidia/OpenCodeReasoning)**

**Что доступно.** OpenCodeReasoning — reasoning solutions для программирования и открытый процесс их подготовки.

**Для обучения и сравнения.** Teacher traces и кодовые solutions требуют проверки компиляцией/tests. Отдельно выбирать release и prompts для RL.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="d46"></a>

<details>
<summary><strong>D46 · OpenR1 Codeforces</strong> · RLVR · verifiable-prompts</summary>

**[OpenR1 Codeforces](https://huggingface.co/datasets/open-r1/codeforces)**

**Что доступно.** Open-R1 Codeforces включает tasks, решения, generated/official tests и подготовленные verifiable prompts.

**Для обучения и сравнения.** Generated tests скачиваются отдельно; проверять official_tests_complete, язык и executable flag. Неполные tests позволяют ложноположительный reward.

[К группе](#data-code) · [К карте ресурсов](#resource-map).

</details>

<a name="data-agents"></a>

### D · Tool calling и agent trajectories

**6 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d47"></a>

<details>
<summary><strong>D47 · xLAM function calling</strong> · SFT · function calling</summary>

**[xLAM function calling](https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k)**

**Что доступно.** xLAM function-calling-60k: инструкции, описания функций и структурированные вызовы.

**Для обучения и сравнения.** Сохранять JSON/schema и аргументы. Валидный синтаксис вызова не означает успешное выполнение задачи в реальной среде.

[К группе](#data-agents) · [К карте ресурсов](#resource-map).

</details>

<a name="d48"></a>

<details>
<summary><strong>D48 · Glaive function calling</strong> · SFT · function calling</summary>

**[Glaive function calling](https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2)**

**Что доступно.** Glaive function-calling-v2 — распространённый synthetic corpus для формата вызовов tools.

**Для обучения и сравнения.** Проверять system/tool schema conversion и разделение text/tool messages; live API responses нужно получать отдельно.

[К группе](#data-agents) · [К карте ресурсов](#resource-map).

</details>

<a name="d49"></a>

<details>
<summary><strong>D49 · ToolACE</strong> · SFT · tool use</summary>

**[ToolACE](https://huggingface.co/datasets/Team-ACE/ToolACE)**

**Что доступно.** ToolACE — synthetic tool-learning диалоги и данные для function calling.

**Для обучения и сравнения.** Нужны согласованные tool schemas и корректный chat template; ошибки teacher и schema parsing могут стать обучающими ошибками.

[К группе](#data-agents) · [К карте ресурсов](#resource-map).

</details>

<a name="d50"></a>

<details>
<summary><strong>D50 · Mind2Web</strong> · offline SFT / imitation · web</summary>

**[Mind2Web](https://huggingface.co/datasets/osunlp/Mind2Web)**

**Что доступно.** Mind2Web содержит web task demonstrations и действия для обучения navigation agents.

**Для обучения и сравнения.** Это offline trajectories, не replayable live environment само по себе. Соблюдать splits по задачам/сайтам и учитывать устаревшие страницы.

[К группе](#data-agents) · [К карте ресурсов](#resource-map).

</details>

<a name="d51"></a>

<details>
<summary><strong>D51 · WebLINX</strong> · offline SFT / imitation · web</summary>

**[WebLINX](https://github.com/McGill-NLP/weblinx)**

**Что доступно.** WebLINX — conversational web-navigation demonstrations и код обучения baseline models.

**Для обучения и сравнения.** Сохранять порядок observations/actions и split protocol. Offline action prediction не равна успешному live rollout.

[К группе](#data-agents) · [К карте ресурсов](#resource-map).

</details>

<a name="d52"></a>

<details>
<summary><strong>D52 · AgentInstruct / AgentTuning</strong> · SFT · agent trajectories</summary>

**[AgentInstruct / AgentTuning](https://github.com/THUDM/AgentTuning)**

**Что доступно.** AgentInstruct проекта AgentTuning (THUDM/Zhipu) — отобранные interactions по нескольким agent tasks.

**Для обучения и сравнения.** Это не одноимённый Microsoft AgentInstruct. Источник смешивает agent trajectories с общими диалогами в AgentLM recipe.

[К группе](#data-agents) · [К карте ресурсов](#resource-map).

</details>

<a name="data-search"></a>

### D · Поиск, QA и multi-hop

**6 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d53"></a>

<details>
<summary><strong>D53 · HotpotQA</strong> · SFT / retrieval RL prompts</summary>

**[HotpotQA](https://huggingface.co/datasets/hotpotqa/hotpot_qa)**

**Что доступно.** HotpotQA: multi-hop вопросы, ответы и supporting facts.

**Для обучения и сравнения.** Использовать train и выбранный контекстный режим. Gold supporting documents не должны случайно превращать поиск в задачу с готовой подсказкой.

[К группе](#data-search) · [К карте ресурсов](#resource-map).

</details>

<a name="d54"></a>

<details>
<summary><strong>D54 · TriviaQA</strong> · SFT / retrieval RL prompts</summary>

**[TriviaQA](https://huggingface.co/datasets/mandarjoshi/trivia_qa)**

**Что доступно.** TriviaQA содержит вопросы, ответы/aliases и evidence; может задавать reward по правильности ответа.

**Для обучения и сравнения.** Уточнять конфигурацию и train split. Aliases и нормализация нужны, чтобы parser не штрафовал эквивалентные ответы.

[К группе](#data-search) · [К карте ресурсов](#resource-map).

</details>

<a name="d55"></a>

<details>
<summary><strong>D55 · Natural Questions</strong> · SFT / retrieval RL prompts</summary>

**[Natural Questions](https://huggingface.co/datasets/google-research-datasets/natural_questions)**

**Что доступно.** Natural Questions связывает реальные вопросы с Wikipedia-контекстом и ответами.

**Для обучения и сравнения.** Short/long answers и no-answer cases требуют разной подготовки; retrieval corpus snapshot входит в постановку.

[К группе](#data-search) · [К карте ресурсов](#resource-map).

</details>

<a name="d56"></a>

<details>
<summary><strong>D56 · 2WikiMultihopQA</strong> · SFT / multi-hop retrieval RL</summary>

**[2WikiMultihopQA](https://github.com/Alab-NII/2wikimultihop)**

**Что доступно.** 2WikiMultihopQA — вопросы, требующие нескольких шагов обращения к evidence.

**Для обучения и сравнения.** Режим с готовым gold context и поиск по большому корпусу — разные эксперименты. Не смешивать validation/test с train.

[К группе](#data-search) · [К карте ресурсов](#resource-map).

</details>

<a name="d57"></a>

<details>
<summary><strong>D57 · MuSiQue</strong> · SFT / multi-hop retrieval RL</summary>

**[MuSiQue](https://github.com/StonyBrookNLP/musique)**

**Что доступно.** MuSiQue — композиционные multi-hop вопросы, полезные для сложных retrieval trajectories.

**Для обучения и сравнения.** Соблюдать train/dev/test и distinction answerable/unanswerable. End-to-end answer reward не оценивает автоматически качество каждого search step.

[К группе](#data-search) · [К карте ресурсов](#resource-map).

</details>

<a name="d58"></a>

<details>
<summary><strong>D58 · WebInstruct</strong> · SFT · web-mined instructions</summary>

**[WebInstruct](https://huggingface.co/datasets/TIGER-Lab/WebInstructSub)**

**Что доступно.** WebInstructSub — поднабор instruction/answer данных, извлечённых из веб-источников.

**Для обучения и сравнения.** Не содержит автоматически готовую поисковую среду. Происхождение страниц и пересечение с публичными benchmarks требуют проверки.

[К группе](#data-search) · [К карте ресурсов](#resource-map).

</details>

<a name="data-safety"></a>

### D · Safety и guard models

**4 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d59"></a>

<details>
<summary><strong>D59 · PKU SafeRLHF</strong> · RM / DPO · safety preferences</summary>

**[PKU SafeRLHF](https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF)**

**Что доступно.** PKU-SafeRLHF содержит человеческие сигналы helpfulness/harmlessness для безопасного alignment.

**Для обучения и сравнения.** Выбор preference objective зависит от цели; полезность и безопасность не следует сворачивать без явного правила.

[К группе](#data-safety) · [К карте ресурсов](#resource-map).

</details>

<a name="d60"></a>

<details>
<summary><strong>D60 · BeaverTails</strong> · SFT filtering / safety classifier</summary>

**[BeaverTails](https://huggingface.co/datasets/PKU-Alignment/BeaverTails)**

**Что доступно.** BeaverTails содержит размеченные безопасные/небезопасные responses и категории вреда.

**Для обучения и сравнения.** Unsafe examples не использовать как положительные assistant targets. Готовая classification label не равна pairwise preference.

[К группе](#data-safety) · [К карте ресурсов](#resource-map).

</details>

<a name="d61"></a>

<details>
<summary><strong>D61 · WildGuardMix</strong> · guard-model training</summary>

**[WildGuardMix](https://huggingface.co/datasets/allenai/wildguardmix)**

**Что доступно.** WildGuardMix — данные для обучения safety moderation/guard models.

**Для обучения и сравнения.** Выбирать именно training configuration; собственные safety evaluation sets и held-out portions оставлять для оценки.

[К группе](#data-safety) · [К карте ресурсов](#resource-map).

</details>

<a name="d62"></a>

<details>
<summary><strong>D62 · Aegis 2.0</strong> · guard-model training</summary>

**[Aegis 2.0](https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0)**

**Что доступно.** Aegis AI Content Safety 2.0 — размеченные данные и taxonomy для safety classifiers.

**Для обучения и сравнения.** Taxonomy и training split должны совпадать с задачей. Это не универсальный reward всех аспектов helpfulness и truthfulness.

[К группе](#data-safety) · [К карте ресурсов](#resource-map).

</details>

<a name="data-multimodal"></a>

### D · Мультимодальные инструкции

**2 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="d63"></a>

<details>
<summary><strong>D63 · LLaVA Instruct</strong> · VLM SFT · image/text</summary>

**[LLaVA Instruct](https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K)**

**Что доступно.** LLaVA-Instruct-150K — instruction data для visual-language post-training.

**Для обучения и сравнения.** Текстовый JSON не заменяет изображения: нужны соответствующие image assets, preprocessing и права на исходные данные.

[К группе](#data-multimodal) · [К карте ресурсов](#resource-map).

</details>

<a name="d64"></a>

<details>
<summary><strong>D64 · The Cauldron</strong> · VLM SFT · task mixture</summary>

**[The Cauldron](https://huggingface.co/datasets/HuggingFaceM4/the_cauldron)**

**Что доступно.** The Cauldron — смесь мультимодальных задач для instruction tuning.

**Для обучения и сравнения.** Проверять лицензии и splits каждого компонента, image resolution и формат QA; это не автоматически multimodal RL dataset.

[К группе](#data-multimodal) · [К карте ресурсов](#resource-map).

</details>

<a name="infra"></a>

### I · Training frameworks, sandboxes и verifiers

**10 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="i01"></a>

<details>
<summary><strong>I01 · verl</strong> · distributed RL trainer</summary>

**[verl](https://github.com/verl-project/verl)**

**Что доступно.** verl/HybridFlow: policy training, rollout generation и распределённый RL post-training.

**Для обучения и сравнения.** Поддержка алгоритма/среды зависит от pinned release; framework не поставляет корректный reward для любой задачи.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i02"></a>

<details>
<summary><strong>I02 · TRL</strong> · SFT / DPO / GRPO toolkit</summary>

**[TRL](https://github.com/huggingface/trl)**

**Что доступно.** TRL объединяет trainers и примеры supervised/preference/RL post-training.

**Для обучения и сравнения.** Формат датасета и reward API брать из конкретной версии документации; не считать все примеры взаимозаменяемыми.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i03"></a>

<details>
<summary><strong>I03 · OpenRLHF</strong> · RLHF / agentic RL trainer</summary>

**[OpenRLHF](https://github.com/OpenRLHF/OpenRLHF)**

**Что доступно.** OpenRLHF — scalable training stack с rollout и reward components.

**Для обучения и сравнения.** Учитывать отдельные модели reward/value, sampling engine и communication costs.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i04"></a>

<details>
<summary><strong>I04 · NeMo RL</strong> · distributed RL trainer</summary>

**[NeMo RL](https://github.com/NVIDIA-NeMo/RL)**

**Что доступно.** NeMo RL — toolkit для масштабируемого model reinforcement.

**Для обучения и сравнения.** Проверять hardware/backend requirements и доступность нужного примера в выбранном релизе.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i05"></a>

<details>
<summary><strong>I05 · slime</strong> · RL scaling framework</summary>

**[slime](https://github.com/THUDM/slime)**

**Что доступно.** slime связывает training и rollout infrastructure для больших RL workloads.

**Для обучения и сравнения.** Не environment и не train corpus; нужны собственные задачи, reward и корректные data masks.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i06"></a>

<details>
<summary><strong>I06 · AReaL</strong> · asynchronous RL stack</summary>

**[AReaL](https://github.com/areal-project/AReaL)**

**Что доступно.** AReaL — инфраструктура RL для LLM и agent applications.

**Для обучения и сравнения.** Async scheduling требует контроля policy lag, reproducibility и учёта stale rollouts.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i07"></a>

<details>
<summary><strong>I07 · SkyRL</strong> · modular RL library</summary>

**[SkyRL](https://github.com/skyrl-project/SkyRL)**

**Что доступно.** SkyRL — modular training stack и интерфейсы подключения agent environments.

**Для обучения и сравнения.** Проверять версию connector и сохранение observations/actions; наличие интеграции не гарантирует одинаковый protocol.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i08"></a>

<details>
<summary><strong>I08 · ART</strong> · agent RL trainer</summary>

**[ART](https://github.com/OpenPipe/ART)**

**Что доступно.** ART позволяет связывать multi-step agents с trajectories и обучением по rewards.

**Для обучения и сравнения.** Агентный harness и код оценки остаются частью эксперимента; фиксировать их наряду с model checkpoint.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i09"></a>

<details>
<summary><strong>I09 · SandboxFusion</strong> · code execution backend</summary>

**[SandboxFusion](https://github.com/bytedance/SandboxFusion)**

**Что доступно.** SandboxFusion — исполнение кода и компоненты code evaluation для reward pipelines.

**Для обучения и сравнения.** Настроить timeout, memory/network limits и воспроизводимый runtime. Успех sandbox request не равен корректности решения.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="i10"></a>

<details>
<summary><strong>I10 · Math-Verify</strong> · math answer verifier</summary>

**[Math-Verify](https://github.com/huggingface/Math-Verify)**

**Что доступно.** Math-Verify — разбор и проверка математических ответов, используемые в math reward/evaluation pipelines.

**Для обучения и сравнения.** Проверять extraction rules и ложные совпадения. Это не доказчик корректности всей цепочки reasoning.

[К группе](#infra) · [К карте ресурсов](#resource-map).

</details>

<a name="holdout"></a>

### B · Оценочные наборы и защищённые splits

**10 позиций** · [Карта ресурсов](#resource-map) · [Быстрый выбор](#resource-shortlist)

<a name="b01"></a>

<details>
<summary><strong>B01 · MATH-500</strong> · eval holdout</summary>

**[MATH-500](https://huggingface.co/datasets/HuggingFaceH4/MATH-500)**

**Что доступно.** MATH-500 — компактная math evaluation выборка.

**Для обучения и сравнения.** Не добавлять в train вместе с решениями/перефразировками; проверять пересечение с производными MATH-наборами.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b02"></a>

<details>
<summary><strong>B02 · AIME 2024</strong> · eval holdout</summary>

**[AIME 2024](https://huggingface.co/datasets/HuggingFaceH4/aime_2024)**

**Что доступно.** AIME 2024 — задачи конкретного года для математической оценки.

**Для обучения и сравнения.** Если использован для обучения или выбора checkpoint, не представлять итог как независимый test результат.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b03"></a>

<details>
<summary><strong>B03 · AIME 2025</strong> · eval holdout</summary>

**[AIME 2025](https://huggingface.co/datasets/MathArena/aime_2025)**

**Что доступно.** AIME 2025 — отдельный год и набор задач, здесь конкретный mirror MathArena.

**Для обучения и сравнения.** Фиксировать I/II, prompts, sampling и repeats; не смешивать разные mirrors как новые независимые вопросы.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b04"></a>

<details>
<summary><strong>B04 · HumanEval</strong> · eval holdout</summary>

**[HumanEval](https://github.com/openai/human-eval)**

**Что доступно.** HumanEval — задачи программирования и unit-test evaluation.

**Для обучения и сравнения.** Сохранять test задачи вне code training mixtures; проверять дубли и synthetic solutions тех же задач.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b05"></a>

<details>
<summary><strong>B05 · MBPP</strong> · eval split only</summary>

**[MBPP](https://huggingface.co/datasets/google-research-datasets/mbpp)**

**Что доступно.** MBPP содержит задачи и разные splits для code evaluation.

**Для обучения и сравнения.** Train split можно использовать по протоколу; test subset и его solutions не добавлять в train. Уточнять sanitized/original config.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b06"></a>

<details>
<summary><strong>B06 · LiveCodeBench</strong> · versioned coding evaluation</summary>

**[LiveCodeBench](https://github.com/LiveCodeBench/LiveCodeBench)**

**Что доступно.** LiveCodeBench использует временные срезы задач программирования.

**Для обучения и сравнения.** Фиксировать release, даты и contamination cutoff. «Новые» задачи становятся обучающими после попадания в публичные смеси.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b07"></a>

<details>
<summary><strong>B07 · GPQA</strong> · science reasoning evaluation</summary>

**[GPQA](https://huggingface.co/datasets/Idavidrein/gpqa)**

**Что доступно.** GPQA, включая конфигурацию Diamond, служит оценкой сложных научных вопросов.

**Для обучения и сравнения.** Соблюдать условия доступа и benchmark protocol; не включать gold answers в training или judge prompts.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b08"></a>

<details>
<summary><strong>B08 · IFEval</strong> · instruction-following evaluation</summary>

**[IFEval](https://github.com/google-research/google-research/tree/master/instruction_following_eval)**

**Что доступно.** IFEval проверяет формально проверяемые ограничения инструкций.

**Для обучения и сравнения.** Для training генерировать отдельные инструкции; улучшение на опубликованных test prompts после tuning не является held-out качеством.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b09"></a>

<details>
<summary><strong>B09 · AlpacaEval</strong> · judge-based evaluation</summary>

**[AlpacaEval](https://github.com/tatsu-lab/alpaca_eval)**

**Что доступно.** AlpacaEval сравнивает instruction-following ответы с reference с помощью judge.

**Для обучения и сравнения.** Фиксировать judge/version, LC/raw win rate и reference. Evaluation prompts не использовать для выбора каждой детали recipe.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="b10"></a>

<details>
<summary><strong>B10 · RewardBench</strong> · reward-model evaluation</summary>

**[RewardBench](https://github.com/allenai/reward-bench)**

**Что доступно.** RewardBench оценивает reward models на preference comparisons.

**Для обучения и сравнения.** Не учить RM на оценочных парах или подбирать все гиперпараметры на том же score; контролировать source overlap.

[К группе](#holdout) · [К карте ресурсов](#resource-map).

</details>

<a name="resource-protocol"></a>

### Что сохранить вместе с выбранным ресурсом

**Для датасета:** точный repository ID, revision, config/subset, split, фильтры, происхождение производных задач, chat template и masks. Для preference data — смысл score, направление пары и ties. Для mixtures — доли компонентов, sampling и дедупликация между исходными и производными наборами.

**Для среды:** repository commit, task set, seed, reset procedure, action/observation schema, simulator/VM/browser versions и доступные tools. Отдельно — код reward/verifier, timeout, ресурсы execution sandbox и критерий success. Распределение начального состояния — часть задачи.

**Для сравнения:** обучающие и оценочные задачи разделять до генерации traces, отбора примеров и tuning. Фильтровать overlap по исходной задаче и solution, а не только по точному совпадению prompt. Если benchmark использован в train, отмечать это в результате и оценивать перенос на независимом наборе.

**Пример различия:** GSM8K train может быть источником RLVR prompts; GSM8K test остаётся оценкой. Для AppWorld авторы явно выделяют train/dev/test. Для MBPP нужно выбрать train/test и original/sanitized config. Для WebArena наличие reward в benchmark не определяет автоматически допустимый training split.

**Права и доступ:** сохранять исходные dataset cards и лицензии компонентов. Смешанный корпус может включать non-commercial части, отдельные условия teacher outputs и внешние image/code assets. Метаданные верхнего уровня не заменяют сведения каждого источника.

**Проверка каталога:** [машиночитаемые 117 записей](src/LLM_posttraining_research/resources.json) · [журнал источников и оговорок](src/LLM_posttraining_research/resource-notes.md). Ресурсные записи E/D/I/B не входят в счётчик 90 исследовательских работ P01–P90.

[К карте ресурсов](#resource-map) · [К карте статей](#atlas) · [В начало](#top)

<a name="reference-notes"></a>
<a name="contents"></a>

## Понятия и формулы

Подробные объяснения и общие формулы вынесены в [отдельный Markdown-справочник](src/LLM_posttraining_research/reference.md). Его удобно открыть рядом с карточкой. Ниже — прямые ссылки на разделы; прежние якоря сборника сохранены.

<details open>
<summary><strong>Разделы справочника</strong></summary>

<a name="scope"></a>

- [Что такое post-training](src/LLM_posttraining_research/reference.md#scope).

<a name="map"></a>

- [Карта методов и обучающих сигналов](src/LLM_posttraining_research/reference.md#map).

<a name="sft"></a>

- [SFT и instruction tuning](src/LLM_posttraining_research/reference.md#sft).

<a name="preferences"></a>

- [Предпочтения: DPO, SimPO, ORPO, KTO](src/LLM_posttraining_research/reference.md#preferences).

<a name="feedback"></a>

- [RLHF, RLAIF и reward modeling](src/LLM_posttraining_research/reference.md#feedback).

<a name="rl"></a>

- [RL для LLM: постановка, PPO и RLOO](src/LLM_posttraining_research/reference.md#rl).

<a name="grpo"></a>

- [GRPO: теория и практические особенности](src/LLM_posttraining_research/reference.md#grpo).

<a name="variants"></a>

- [DAPO, Dr. GRPO и GSPO](src/LLM_posttraining_research/reference.md#variants).

<a name="reasoning"></a>

- [RLVR и обучение reasoning](src/LLM_posttraining_research/reference.md#reasoning).

<a name="verification"></a>

- [Process supervision и верификаторы](src/LLM_posttraining_research/reference.md#verification).

<a name="distillation"></a>

- [Дистилляция и self-improvement](src/LLM_posttraining_research/reference.md#distillation).

<a name="agents"></a>

- [Многошаговые агенты и tool use](src/LLM_posttraining_research/reference.md#agents).

<a name="data"></a>

- [Данные и curriculum](src/LLM_posttraining_research/reference.md#data).

<a name="systems"></a>

- [Инфраструктура и эффективность обучения](src/LLM_posttraining_research/reference.md#systems).

<a name="evaluation"></a>

- [Оценка, воспроизводимость и типичные ошибки](src/LLM_posttraining_research/reference.md#evaluation).

<a name="recipe"></a>

- [Практический план экспериментов](src/LLM_posttraining_research/reference.md#recipe).

<a name="questions"></a>

- [Открытые вопросы и смежные темы](src/LLM_posttraining_research/reference.md#questions).

</details>

<a name="references"></a>

## Библиография

Номера соответствуют P01–P90 в каталоге. Версии полных текстов и статусы чтения перечислены в [журнале](src/LLM_posttraining_research/reading-log.md); [машиночитаемый реестр](src/LLM_posttraining_research/sources.json) содержит адреса и контрольные суммы извлечённых текстов.

1. Schulman et al. **Proximal Policy Optimization Algorithms**. 20 июля 2017. [arXiv:1707.06347](https://arxiv.org/abs/1707.06347). [Карточка](#p01).
2. Hu et al. **LoRA: Low-Rank Adaptation of Large Language Models**. 17 июня 2021. [arXiv:2106.09685](https://arxiv.org/abs/2106.09685). [Карточка](#p02).
3. Chen et al. **Evaluating Large Language Models Trained on Code**. 7 июля 2021. [arXiv:2107.03374](https://arxiv.org/abs/2107.03374). [Карточка](#p03).
4. Ouyang et al. **Training language models to follow instructions with human feedback**. 4 марта 2022. [arXiv:2203.02155](https://arxiv.org/abs/2203.02155). [Карточка](#p04).
5. Bai et al. **Constitutional AI: Harmlessness from AI Feedback**. 15 декабря 2022. [arXiv:2212.08073](https://arxiv.org/abs/2212.08073). [Карточка](#p05).
6. Dettmers et al. **QLoRA: Efficient Finetuning of Quantized LLMs**. 23 мая 2023. [arXiv:2305.14314](https://arxiv.org/abs/2305.14314). [Карточка](#p06).
7. Rafailov et al. **Direct Preference Optimization: Your Language Model is Secretly a Reward Model**. 29 мая 2023. [arXiv:2305.18290](https://arxiv.org/abs/2305.18290). [Карточка](#p07).
8. Lightman et al. **Let's Verify Step by Step**. 31 мая 2023. [arXiv:2305.20050](https://arxiv.org/abs/2305.20050). [Карточка](#p08).
9. Lee et al. **RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback**. 1 сентября 2023. [arXiv:2309.00267](https://arxiv.org/abs/2309.00267). [Карточка](#p09).
10. Ethayarajh et al. **KTO: Model Alignment as Prospect Theoretic Optimization**. 2 февраля 2024. [arXiv:2402.01306](https://arxiv.org/abs/2402.01306). [Карточка](#p10).
11. Shao et al. **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models**. 5 февраля 2024. [arXiv:2402.03300](https://arxiv.org/abs/2402.03300). [Карточка](#p11).
12. Ahmadian et al. **Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs**. 22 февраля 2024. [arXiv:2402.14740](https://arxiv.org/abs/2402.14740). [Карточка](#p12).
13. Hong, Lee, Thorne. **ORPO: Monolithic Preference Optimization without Reference Model**. 12 марта 2024. [arXiv:2403.07691](https://arxiv.org/abs/2403.07691). [Карточка](#p13).
14. Meng, Xia, Chen. **SimPO: Simple Preference Optimization with a Reference-Free Reward**. 23 мая 2024. [arXiv:2405.14734](https://arxiv.org/abs/2405.14734). [Карточка](#p14).
15. DeepSeek-AI et al. **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning**. 22 января 2025. [arXiv:2501.12948](https://arxiv.org/abs/2501.12948), [исходный отчёт v1](https://arxiv.org/html/2501.12948v1). [Карточка](#p15).
16. Jin et al. **Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning**. 12 марта 2025. [arXiv:2503.09516](https://arxiv.org/abs/2503.09516). [Карточка](#p16).
17. Yu et al. **DAPO: An Open-Source LLM Reinforcement Learning System at Scale**. 18 марта 2025. [arXiv:2503.14476](https://arxiv.org/abs/2503.14476). [Карточка](#p17).
18. Liu et al. **Understanding R1-Zero-Like Training: A Critical Perspective**. 26 марта 2025. [arXiv:2503.20783](https://arxiv.org/abs/2503.20783). [Карточка](#p18).
19. Yue et al. **Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?** 18 апреля 2025. [arXiv:2504.13837](https://arxiv.org/abs/2504.13837). [Карточка](#p19).
20. Wang et al. **RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning**. 24 апреля 2025. [arXiv:2504.20073](https://arxiv.org/abs/2504.20073). [Карточка](#p20).
21. Zhao et al. **Absolute Zero: Reinforced Self-play Reasoning with Zero Data**. 6 мая 2025. [arXiv:2505.03335](https://arxiv.org/abs/2505.03335). [Карточка](#p21).
22. Zheng et al. **Group Sequence Policy Optimization**. 24 июля 2025. [arXiv:2507.18071](https://arxiv.org/abs/2507.18071). [Карточка](#p22).
23. Ye et al. **On-Policy Context Distillation for Language Models**. 12 февраля 2026. [arXiv:2602.12275](https://arxiv.org/abs/2602.12275). [Карточка](#p23).
24. Song, Zheng. **A Survey of On-Policy Distillation for Large Language Models**. 1 апреля 2026. [arXiv:2604.00626](https://arxiv.org/abs/2604.00626). [Карточка](#p24).
25. Zhao et al. **Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning**. 9 апреля 2026. [arXiv:2604.07941](https://arxiv.org/abs/2604.07941). [Карточка](#p25).
26. Yu et al. **A Survey of Reinforcement Learning for Large Language Models under Data Scarcity: Challenges and Solutions**. 19 апреля 2026. [arXiv:2604.17312](https://arxiv.org/abs/2604.17312). [Карточка](#p26).
27. Clay et al. **Demystifying Reinforcement Learning Post-Training of Language Models**. 24 августа 2026. [arXiv:2608.24949](https://arxiv.org/abs/2608.24949). [Карточка](#p27).
28. Lu et al. **The Surprising Effectiveness of Deleting Weights in LLM Post-Training**. 7 ноября 2026. [arXiv:2611.10866](https://arxiv.org/abs/2611.10866). [Карточка](#p28).
29. Zhai, Liu. **Decision-Focused Reinforcement Learning for LLM Post-Training**. 19 ноября 2026. [arXiv:2611.25597](https://arxiv.org/abs/2611.25597). [Карточка](#p29).
30. Xu et al. **Population-Based Post-Training for Large Language Models**. 21 ноября 2026. [arXiv:2611.29014](https://arxiv.org/abs/2611.29014). [Карточка](#p30).
31. Shen, Milani, Krishnamurthy, Ash. **Endogenous Forgetting in RL Post-Training**. 26 ноября 2026. [arXiv:2611.35529v1](https://arxiv.org/abs/2611.35529v1). [Карточка](#p31).
32. Luo et al. **PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence**. 25 ноября 2026. [arXiv:2611.34215v1](https://arxiv.org/abs/2611.34215v1). [Карточка](#p32).
33. Chen et al. **RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs**. 2 ноября 2026. [arXiv:2611.02455v1](https://arxiv.org/abs/2611.02455v1). [Карточка](#p33).
34. Song et al. **Training Foundation Models with a Single Algorithm**. 29 октября 2026. [arXiv:2610.40564v1](https://arxiv.org/abs/2610.40564v1). [Карточка](#p34).
35. Cheng, Huang, Zhu, Sojoudi. **How RL Reshapes LLM Reasoning: Transferability, Coverage, and Scaling Laws**. 3 октября 2026. [arXiv:2610.04158](https://arxiv.org/abs/2610.04158). [Карточка](#p35).
36. Yang et al. **Does Scaling Reinforcement Learning Really Require More Training?** 1 октября 2026. [arXiv:2610.01133v1](https://arxiv.org/abs/2610.01133v1). [Карточка](#p36).
37. Li et al. **From Rollouts to Recipes: Self-Contained Post-Training for LLMs**. 1 сентября 2026. [arXiv:2609.01422v1](https://arxiv.org/abs/2609.01422v1). [Карточка](#p37).
38. Li et al. **On-Policy Self-Distillation without Any Supervision**. 6 августа 2026. [arXiv:2608.06296v1](https://arxiv.org/abs/2608.06296v1). [Карточка](#p38).
39. Zhao et al. **Deconstructing Off-Policy Ratios: Entropy-Normalized Trust Regions for Asynchronous Reinforcement Learning**. 24 июля 2026; использована v5 от 8 октября. [arXiv:2607.22186v5](https://arxiv.org/abs/2607.22186v5). [Карточка](#p39).
40. Tang et al. **Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning**. 14 июля 2026. [arXiv:2607.12395v1](https://arxiv.org/abs/2607.12395v1). [Карточка](#p40).
41. Wang et al. **Denser ≠ Better: Limits of On-Policy Self-Distillation for Continual Post-Training**. 2 июля 2026. [arXiv:2607.01763v1](https://arxiv.org/abs/2607.01763v1). [Карточка](#p41).
42. Chen et al. **EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning**. 2 июня 2026. [arXiv:2606.03108v1](https://arxiv.org/abs/2606.03108v1). [Карточка](#p42).
43. Lu et al. **Experience Augmented Policy Optimization for LLM Reasoning**. ICML 2026, 6–11 июля. [PMLR 306:81166–81177](https://proceedings.mlr.press/v306/lu26n.html). [Карточка](#p43).
44. Dong et al. **RL-PLUS: Countering Capability Boundary Collapse of LLMs in Reinforcement Learning with Hybrid-policy Optimization**. ACL 2026, июль. [ACL Anthology](https://aclanthology.org/2026.acl-long.1994/). [Карточка](#p44).
45. Tajwar et al. **Maximum Likelihood Reinforcement Learning**. 2 февраля 2026. [arXiv:2602.02710v1](https://arxiv.org/abs/2602.02710v1). [Карточка](#p45).
46. Liu et al. **Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning**. 23 января 2026; использована v2 от 5 апреля. [arXiv:2602.13218v2](https://arxiv.org/abs/2602.13218v2). [Карточка](#p46).
47. Liu et al. **ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models**. 30 мая 2025. [arXiv:2505.24864v1](https://arxiv.org/abs/2505.24864v1). [Карточка](#p47).
48. Cui et al. **The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models**. 28 мая 2025. [arXiv:2505.22617](https://arxiv.org/abs/2505.22617). [Карточка](#p48).
49. Wang et al. **Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning**. 2 июня 2025. [arXiv:2506.01939](https://arxiv.org/abs/2506.01939). [Карточка](#p49).
50. Chu et al. **SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training**. 28 января 2025. [arXiv:2501.17161](https://arxiv.org/abs/2501.17161). [Карточка](#p50).
51. Lin, Sang, Wang, Zhang. **Debunk the Myth of SFT Generalization**. 30 сентября 2025. [arXiv:2510.00237](https://arxiv.org/abs/2510.00237). [Карточка](#p51).
52. Lambert et al. **Tulu 3: Pushing Frontiers in Open Language Model Post-Training**. 22 ноября 2024; использована v5 от 14 апреля 2025. [arXiv:2411.15124v5](https://arxiv.org/abs/2411.15124v5). [Карточка](#p52).
53. Xu et al. **Tiny Model, Big Logic: Diversity-Driven Optimization Elicits Large-Model Reasoning Ability in VibeThinker-1.5B**. 9 ноября 2025. [arXiv:2511.06221v1](https://arxiv.org/abs/2511.06221v1). [Карточка](#p53).
54. Esmaeilkhani, Latecki. **Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models**. 27 ноября 2026. [arXiv:2611.36766v1](https://arxiv.org/abs/2611.36766v1). [Карточка](#p54).
55. Mehta, Ritchie, Chen. **Post-Training Agents for Long-Document Reasoning**. 23 ноября 2026. [arXiv:2611.30090v1](https://arxiv.org/abs/2611.30090v1). [Карточка](#p55).
56. Agnihotri, Kapoor. **Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is**. 18 ноября 2026. [arXiv:2611.25135v1](https://arxiv.org/abs/2611.25135v1). [Карточка](#p56).
57. Huang et al. **A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets**. 10 ноября 2026. [arXiv:2611.14467v1](https://arxiv.org/abs/2611.14467v1). [Карточка](#p57).
58. Liu, Chen, Weng, Manoharan. **Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards**. 10 ноября 2026. [arXiv:2611.14015v1](https://arxiv.org/abs/2611.14015v1). [Карточка](#p58).
59. Hu et al. **Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems**. 9 октября 2026. [arXiv:2610.12822v1](https://arxiv.org/abs/2610.12822v1). [Карточка](#p59).
60. Jiang et al. **Learning to Optimize through Solver-Grounded Self-Play**. 28 сентября 2026. [arXiv:2609.34205v1](https://arxiv.org/abs/2609.34205v1). [Карточка](#p60).
61. Molfetta et al. **Self-Play Search Distillation for Large Language Model Reasoning**. 25 сентября 2026. [arXiv:2609.30936v1](https://arxiv.org/abs/2609.30936v1). [Карточка](#p61).
62. Liu et al. **Learning from Reliable Negatives: Confidence-Anchored Test-Time Adaptation for GUI Grounding**. 14 сентября 2026. [arXiv:2609.15307v1](https://arxiv.org/abs/2609.15307v1). [Карточка](#p62).
63. Li et al. **Post-Training Shifts Confidence: A Three-Stage Analysis of How SFT, RL, and OPD Shape Pre-, Intra-, and Post-CoT Calibration**. 15 июля 2026. [arXiv:2607.13753v1](https://arxiv.org/abs/2607.13753v1). [Карточка](#p63).
64. Yao et al. **Multimodal Reward Hacking in Reinforcement Learning**. 10 июля 2026. [arXiv:2607.09492v1](https://arxiv.org/abs/2607.09492v1). [Карточка](#p64).
65. Bai et al. **AsyncWebRL: Efficient Multi-Step RL for Visual Web Agents**. 4 июня 2026. [arXiv:2606.05597v1](https://arxiv.org/abs/2606.05597v1). [Карточка](#p65).
66. Kwan et al. **SCOPE: Self-Play via Co-Evolving Policies for Open-Ended Tasks**. 29 мая 2026. [arXiv:2605.31433v1](https://arxiv.org/abs/2605.31433v1). [Карточка](#p66).
67. Weng et al. **Prompt-Level Reward Specifications for Open-Ended Post-Training**. 28 мая 2026. [arXiv:2605.29275v1](https://arxiv.org/abs/2605.29275v1). [Карточка](#p67).
68. Li et al. **IRDS: Interpretable RLVR Data Selection via Verifier-Coupled Sparse Autoencoder Coverage**. 27 мая 2026. [arXiv:2605.28247v1](https://arxiv.org/abs/2605.28247v1). [Карточка](#p68).
69. Zhang et al. **Learning with Rare Success but Rich Feedback via Reflection-Enhanced Self-Distillation**. 12 мая 2026. [arXiv:2605.12741v1](https://arxiv.org/abs/2605.12741v1). [Карточка](#p69).
70. Lin et al. **ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning**. 1 мая 2026. [arXiv:2605.00380v1](https://arxiv.org/abs/2605.00380v1). [Карточка](#p70).
71. Wang et al. **Detecting and Suppressing Reward Hacking with Gradient Fingerprints**. 17 апреля 2026. [arXiv:2604.16242v1](https://arxiv.org/abs/2604.16242v1). [Карточка](#p71).
72. Wu, Tang. **When Reward Hacking Rebounds: Understanding and Mitigating It with Representation-Level Signals**. 1 апреля 2026. [arXiv:2604.01476v1](https://arxiv.org/abs/2604.01476v1). [Карточка](#p72).
73. Yang et al. **GradAlign: Gradient-Aligned Data Selection for LLM Reinforcement Learning**. 25 февраля 2026. [arXiv:2602.21492v1](https://arxiv.org/abs/2602.21492v1). [Карточка](#p73).
74. Di et al. **Not All Negative Samples Are Equal: LLMs Learn Better from Plausible Reasoning**. 3 февраля 2026. [arXiv:2602.03516v1](https://arxiv.org/abs/2602.03516v1). [Карточка](#p74).
75. Çağatan, Akgün, Şahin, Zhao. **Clipping-Free Policy Optimization for Large Language Models**. 30 января 2026. [arXiv:2601.22801v1](https://arxiv.org/abs/2601.22801v1). [Карточка](#p75).
76. Hübotter et al. **Reinforcement Learning via Self-Distillation**. 28 января 2026. [arXiv:2601.20802v1](https://arxiv.org/abs/2601.20802v1). [Карточка](#p76).

77. Kumar et al. **LLM Post-Training: A Deep Dive into Reasoning Large Language Models**. 28 февраля 2025. [Текст · 2502.21321v2](https://arxiv.org/html/2502.21321v2). [Карточка](#p77).

78. Zhang et al. **A Survey of Reinforcement Learning for Large Reasoning Models**. 10 сентября 2025. [Текст · 2509.08827v3](https://arxiv.org/html/2509.08827v3). [Карточка](#p78).

79. Zhang et al. **The Landscape of Agentic Reinforcement Learning for LLMs: A Survey**. 2 сентября 2025. [Текст · 2509.02547v5](https://arxiv.org/html/2509.02547v5). [Карточка](#p79).

80. Wu **A Comprehensive Survey on Learning from Rewards for Large Language Models: Reward Models and Learning Strategies**. ноябрь 2025 · Findings EMNLP. [Текст · ACL 2025.findings-emnlp.970](https://aclanthology.org/2025.findings-emnlp.970.pdf). [Карточка](#p80).

81. Yang et al. **Modularized Reinforcement Learning on LLMs: From MDP Creation to Exploration and Learning**. 20 июня 2026. [Текст · 2606.21943v1](https://arxiv.org/html/2606.21943v1). [Карточка](#p81).

82. Yehudai et al. **A Survey on Evaluation of LLM-based Agents**. июль 2026 · Findings ACL. [Текст · ACL 2026.findings-acl.1330](https://aclanthology.org/2026.findings-acl.1330.pdf). [Карточка](#p82).

83. Shenfeld et al. **Self-Distillation Enables Continual Learning**. 27 января 2026. [Текст · 2601.19897v2](https://arxiv.org/html/2601.19897v2). [Карточка](#p83).

84. Yuksekgonul et al. **Learning to Discover at Test Time**. 22 января 2026. [Текст · 2601.16175v2](https://arxiv.org/html/2601.16175v2). [Карточка](#p84).

85. Ritter et al. **LLMs Can Learn to Reason Via Off-Policy RL**. 22 февраля 2026. [Текст · 2602.19362v2](https://arxiv.org/html/2602.19362v2). [Карточка](#p85).

86. Thede et al. **CapTrack: Multifaceted Evaluation of Forgetting in LLM Post-Training**. 19 февраля 2026. [Текст · 2603.06610v2](https://arxiv.org/html/2603.06610v2). [Карточка](#p86).

87. Shi et al. **Why Does Reinforcement Learning Generalize? A Feature-Level Mechanistic Study of Post-Training in Large Language Models**. 27 апреля 2026. [Текст · 2604.25011v1](https://arxiv.org/html/2604.25011v1). [Карточка](#p87).

88. Zhang et al. **Relax: An Asynchronous Reinforcement Learning Engine for Omni-Modal Post-Training at Scale**. 13 апреля 2026. [Текст · 2604.11554v2](https://arxiv.org/html/2604.11554v2). [Карточка](#p88).

89. Dong et al. **PR2: Predictive Routing Replay for MoE-Based LLM Reinforcement Learning**. 29 мая 2026. [Текст · 2606.00395v2](https://arxiv.org/html/2606.00395v2). [Карточка](#p89).

90. DeepSeek-AI et al. **DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence**. 2026 · arXiv v1. [Текст · 2606.19348v1](https://arxiv.org/html/2606.19348v1). [Карточка](#p90).

[К карте](#atlas) · [В начало](#top)
