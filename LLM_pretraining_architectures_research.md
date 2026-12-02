<a name="top"></a>

[![LLM Pretraining & Architectures — открыть карту тем](src/LLM_pretraining_architectures_research/cover.svg)](#atlas)

# Предобучение LLM и архитектуры · Атлас исследований

**Данные · масштаб · токенизация · вычисления · открытая наука**

**Обновлено: 2 декабря 2026 · 96 карточек · работы 2015–2026 · 8 тем**

Сборник статей, технических отчётов и открытых рецептов о том, как строят базовые языковые модели: от выбора корпуса и единицы текста до архитектуры и обучения на кластере. У каждой работы — вклад, результаты авторов, условия сравнения и ограничения. Это тематическая коллекция; она не претендует на исчерпывающий список всех моделей и публикаций.

[Карта тем](#atlas) · [Работы 2026](#latest) · [По вопросу](#routes) · [Библиотеки](#libraries) · [Понятия и формулы](src/LLM_pretraining_architectures_research/reference.md)

<details>
<summary><strong>Навигация по всему сборнику</strong></summary>

- **Начало:** [введение](#introduction), [карта тем](#atlas), [маршруты чтения](#routes), [свежее в 2026](#latest).
- **Первые четыре темы:** [масштаб](#scaling), [данные](#data), [токенизация](#tokenization), [attention](#attention).
- **Следующие четыре:** [MoE](#moe), [альтернативные архитектуры](#alternatives), [распределённое обучение](#training), [отчёты и обзоры](#reports).
- **Ресурсы:** [библиотеки](#libraries), [оценка и воспроизводимость](#evaluation), [связь с post-training](#bridge).
- **Приложения:** [справочник](#reference), [проверка источников](#sources), [машиночитаемый реестр](src/LLM_pretraining_architectures_research/sources.json).

</details>

> [!NOTE]
> **Охват чтения:** 28 карточек — выборочное чтение указанных разделов; 67 — метаданные и abstract; 1 — официальный анонс. Полное чтение всех статей и приложений и независимое воспроизведение не выполнены. Числа ниже — результаты авторов, не результаты собственных запусков.

<a name="introduction"></a>

## Введение · из чего складывается базовая модель

В типичном autoregressive pretraining модель учится предсказывать следующий токен в больших массивах текста. Корпус задаёт распределение опыта, tokenizer — единицу предсказания, архитектура — способ хранить и преобразовывать контекст, а система обучения — достижимые масштаб и цену. Улучшение одного компонента часто меняет условия сравнения остальных: более плотная токенизация, например, увеличивает объём исходного текста при том же количестве токенов. Исходные точки — [GPT-3](#t02) и [Chinchilla](#t04); конкретная современная абляция — [CoBPE · 2026](#t26).

В каталоге разделены **архитектурные идеи**, **контролируемые эксперименты**, **корпуса**, **systems papers** и **отчёты моделей**. Маленькая абляция лучше изолирует причину, а большой technical report показывает работающую комбинацию. Ни размер модели, ни дата выпуска сами по себе не делают один тип свидетельства сильнее другого.

**Граница темы:** continued pretraining, mid-training и расширение контекста включены там, где они объясняют устройство базовой модели. SFT, preference optimization и RL подробно собраны в [Post-training LLMs](LLM_posttraining_research.md). Формальные доказательства и математические агенты — в [отдельном атласе](AI_Formal_Math_research.md).

<a name="atlas"></a>

## Карта тем

Вся площадь каждой плитки — ссылка на соответствующий раздел. Новые T73–T96 добавлены в подходящие темы; старые номера сохранены. Внутри раздела можно раскрыть отдельную работу или открыть её первоисточник по полному названию.

<p>
<a href="#scaling" title="Открыть: Масштаб и законы обучения"><img src="src/LLM_pretraining_architectures_research/topics/scaling.svg" width="49%" alt="Масштаб и законы обучения — открыть раздел"></a>
<a href="#data" title="Открыть: Данные и смеси"><img src="src/LLM_pretraining_architectures_research/topics/data.svg" width="49%" alt="Данные и смеси — открыть раздел"></a>
</p>

<p>
<a href="#tokenization" title="Открыть: Токенизация и байты"><img src="src/LLM_pretraining_architectures_research/topics/tokenization.svg" width="49%" alt="Токенизация и байты — открыть раздел"></a>
<a href="#attention" title="Открыть: Attention и длинный контекст"><img src="src/LLM_pretraining_architectures_research/topics/attention.svg" width="49%" alt="Attention и длинный контекст — открыть раздел"></a>
</p>

<p>
<a href="#moe" title="Открыть: Mixture-of-Experts"><img src="src/LLM_pretraining_architectures_research/topics/moe.svg" width="49%" alt="Mixture-of-Experts — открыть раздел"></a>
<a href="#alternatives" title="Открыть: Блоки и альтернативные архитектуры"><img src="src/LLM_pretraining_architectures_research/topics/alternatives.svg" width="49%" alt="Блоки и альтернативные архитектуры — открыть раздел"></a>
</p>

<p>
<a href="#training" title="Открыть: Распределённое обучение"><img src="src/LLM_pretraining_architectures_research/topics/training.svg" width="49%" alt="Распределённое обучение — открыть раздел"></a>
<a href="#reports" title="Открыть: Открытые отчёты и обзоры"><img src="src/LLM_pretraining_architectures_research/topics/reports.svg" width="49%" alt="Открытые отчёты и обзоры — открыть раздел"></a>
</p>

<details>
<summary><strong>Текстовая карта и список всех работ</strong></summary>

**[Масштаб и законы обучения](#scaling)**

[T01 · Transformer](#t01) · [T02 · GPT-3](#t02) · [T03 · Scaling laws · Kaplan](#t03) · [T04 · Chinchilla](#t04) · [T05 · Когда данные заканчиваются](#t05) · [T06 · Beyond Chinchilla](#t06) · [T07 · Data Mixing Laws](#t07) · [T08 · Повторение данных в смеси · 2026](#t08) · [T09 · MIR и SoftQ · 2026](#t09) · [T10 · μP и μTransfer](#t10) · [T86 · Почему Kaplan и Chinchilla расходятся](#t86) · [T90 · Multi-token Prediction](#t90) · [T91 · MiniCPM и Warmup–Stable–Decay](#t91)

**[Данные и смеси](#data)**

[T11 · The Pile](#t11) · [T12 · Dolma](#t12) · [T13 · RefinedWeb](#t13) · [T14 · FineWeb и FineWeb-Edu](#t14) · [T15 · FineWeb2](#t15) · [T16 · DataComp-LM · DCLM](#t16) · [T17 · DoReMi](#t17) · [T18 · RegMix](#t18) · [T19 · Deduplicating Training Data](#t19) · [T20 · Mixtera](#t20) · [T88 · Textbooks Are All You Need · phi-1](#t88) · [T89 · TinyStories](#t89) · [T92 · The Stack](#t92) · [T96 · D4: deduplication и diversity](#t96)

**[Токенизация и байты](#tokenization)**

[T21 · BPE для нейросетевого NLP](#t21) · [T22 · SentencePiece](#t22) · [T23 · ByT5](#t23) · [T24 · Byte Latent Transformer · BLT](#t24) · [T25 · SuperBPE](#t25) · [T26 · CoBPE · 2026](#t26) · [T27 · Как оценивать tokenizer · 2026](#t27) · [T28 · Alignment without Transfer · 2026](#t28)

**[Attention и длинный контекст](#attention)**

[T29 · RoPE / RoFormer](#t29) · [T30 · ALiBi](#t30) · [T31 · Grouped-Query Attention · GQA](#t31) · [T32 · FlashAttention](#t32) · [T33 · FlashAttention-2](#t33) · [T34 · FlashAttention-3](#t34) · [T35 · Native Sparse Attention · NSA](#t35) · [T36 · FlashAttention-4 · 2026](#t36) · [T37 · LongRoPE](#t37) · [T94 · YaRN · редакция 2026](#t94) · [T95 · Lost in the Middle](#t95)

**[Mixture-of-Experts](#moe)**

[T38 · Sparsely-Gated MoE](#t38) · [T39 · GShard](#t39) · [T40 · Switch Transformers](#t40) · [T41 · ST-MoE](#t41) · [T42 · Mixtral 8×7B](#t42) · [T43 · DeepSeekMoE](#t43) · [T44 · DeepSeek-V3](#t44) · [T45 · DeepSeek-V4 · 2026](#t45) · [T46 · OLMoE](#t46) · [T80 · DeepSeek-V2 и MLA](#t80) · [T81 · GLaM](#t81) · [T82 · MegaBlocks: dropless MoE](#t82)

**[Блоки и альтернативные архитектуры](#alternatives)**

[T47 · RetNet](#t47) · [T48 · Hyena](#t48) · [T49 · Mamba](#t49) · [T50 · Mamba-2 / SSD](#t50) · [T51 · Gated DeltaNet](#t51) · [T52 · mHC · версия 2026](#t52) · [T53 · LLaDA](#t53) · [T54 · Compute gap diffusion / AR · 2026](#t54) · [T55 · RWKV](#t55) · [T73 · RMSNorm](#t73) · [T74 · SwiGLU и GEGLU](#t74) · [T87 · RETRO: retrieval при предобучении](#t87)

**[Распределённое обучение](#training)**

[T56 · Megatron-LM](#t56) · [T57 · ZeRO](#t57) · [T58 · Megatron · 3D parallelism](#t58) · [T59 · Меньше activation recomputation](#t59) · [T60 · Zero Bubble Pipeline](#t60) · [T61 · Muon в большом обучении](#t61) · [T62 · TorchTitan](#t62) · [T63 · Olmo-core 3 · 2026](#t63) · [T75 · AdamW: decoupled weight decay](#t75) · [T83 · GPipe](#t83) · [T84 · Ring Attention](#t84) · [T85 · DeepSpeed Ulysses](#t85)

**[Открытые отчёты и обзоры](#reports)**

[T64 · Llama 3](#t64) · [T65 · OLMo](#t65) · [T66 · OLMo 2](#t66) · [T67 · Olmo 3](#t67) · [T68 · Qwen3](#t68) · [T69 · SmolLM3 · открытый рецепт](#t69) · [T70 · Olmicro · 2026](#t70) · [T71 · Pythia](#t71) · [T72 · Обзор архитектур MoE · 2026](#t72) · [T76 · T5 и C4](#t76) · [T77 · PaLM и Pathways](#t77) · [T78 · Исходная LLaMA](#t78) · [T79 · Mistral 7B](#t79) · [T93 · StarCoder2 и The Stack v2](#t93)

</details>

<details>
<summary><strong>Добавлено: 24 важных работы · T73–T96</strong></summary>

- **Из чего устроен блок:** [RMSNorm](#t73), [SwiGLU / GEGLU](#t74), [AdamW](#t75).
- **Как меняется цель и бюджет:** [T5](#t76), [проверка scaling laws](#t86), [multi-token prediction](#t90), [WSD / MiniCPM](#t91).
- **Сильные данные при меньшем масштабе:** [phi-1](#t88), [TinyStories](#t89), [The Stack](#t92), [StarCoder2](#t93), [D4](#t96).
- **Ключевые поколения моделей:** [PaLM](#t77), [LLaMA](#t78), [Mistral](#t79), [DeepSeek-V2 / MLA](#t80), [GLaM](#t81).
- **Память и распределение:** [MegaBlocks](#t82), [GPipe](#t83), [Ring Attention](#t84), [Ulysses](#t85).
- **Внешняя память и контекст:** [RETRO](#t87), [YaRN v3 2026](#t94), [Lost in the Middle](#t95).

</details>

<a name="routes"></a>

## Найти статью по вопросу

- **Разобрать основные компоненты Transformer:** [RMSNorm](#t73), [SwiGLU](#t74), [AdamW](#t75); как их сочетают — [LLaMA](#t78) и [Mistral](#t79).
- **Расширить данные кодом и синтетикой:** [The Stack](#t92), [StarCoder2](#t93), [phi-1](#t88), [TinyStories](#t89); отбор и повторение — [D4](#t96).
- **Обучать на длинных последовательностях:** [Ring Attention](#t84), [Ulysses](#t85), [YaRN](#t94). Проверять использование контекста — [Lost in the Middle](#t95); внешняя память в самой модели — [RETRO](#t87).

- **Как распределить бюджет?** [Scaling laws · Kaplan](#t03), [Chinchilla](#t04), затем [Beyond Chinchilla](#t06). Когда уникальный корпус ограничен — [Когда данные заканчиваются](#t05), [Повторение данных в смеси · 2026](#t08) и [MIR и SoftQ · 2026](#t09).
- **Что действительно даёт качество данных?** [RefinedWeb](#t13), [FineWeb и FineWeb-Edu](#t14) и [DataComp-LM · DCLM](#t16). Подбор смеси — [DoReMi](#t17), [RegMix](#t18); обслуживание смеси — [Mixtera](#t20).
- **Как выбирать tokenizer и языковые пропорции?** [SentencePiece](#t22), [SuperBPE](#t25), [CoBPE · 2026](#t26); для границ proxy-метрик — [Как оценивать tokenizer · 2026](#t27) и [Alignment without Transfer · 2026](#t28).
- **Почему attention занимает столько памяти?** [FlashAttention](#t32); для современных GPU — [FlashAttention-3](#t34) и [FlashAttention-4 · 2026](#t36). KV sharing — [Grouped-Query Attention · GQA](#t31); изменение самого attention — [Native Sparse Attention · NSA](#t35).
- **Почему MoE с большим total размером дешевле dense?** [Switch Transformers](#t40) и [Mixtral 8×7B](#t42); затем [OLMoE](#t46), [DeepSeek-V3](#t44) и [DeepSeek-V4 · 2026](#t45). Для общей классификации — [Обзор архитектур MoE · 2026](#t72).
- **Можно ли обойтись без полного attention?** [Mamba](#t49), [Mamba-2 / SSD](#t50), [Gated DeltaNet](#t51). Другой objective — [LLaDA](#t53) и [Compute gap diffusion / AR · 2026](#t54). Изменение residual stream — [mHC · версия 2026](#t52).
- **Как обучать модель, не помещающуюся на GPU?** [ZeRO](#t57), [Megatron · 3D parallelism](#t58), [Меньше activation recomputation](#t59); современные стеки — [TorchTitan](#t62) и [Olmo-core 3 · 2026](#t63).
- **На чём изучать сам процесс обучения?** [Pythia](#t71), [OLMo](#t65), [OLMo 2](#t66) и [Olmicro · 2026](#t70): смотреть checkpoints, dataloader и логи, а не только финальные веса.

<a name="latest"></a>

## Работы и обновления 2026 · что полезно проверить

**Данные и токенизация.** [Повторение данных в смеси · 2026](#t08) исследует повторение редкого корпуса в смеси, [MIR и SoftQ · 2026](#t09) — регуляризацию при ограниченных данных. Октябрьские [CoBPE · 2026](#t26) и [Как оценивать tokenizer · 2026](#t27) дополняют друг друга: новый tokenizer может помогать, но одной простой метрики его качества недостаточно. Ноябрьская [Alignment without Transfer · 2026](#t28) разделяет alignment представлений и реальный межъязыковой transfer.

**Архитектура и система.** [FlashAttention-4 · 2026](#t36) показывает новые bottlenecks Blackwell; [DeepSeek-V4 · 2026](#t45) соединяет sparse/compressed attention, mHC и Muon в большом MoE. [Olmo-core 3 · 2026](#t63) — открытый systems release с условиями замера throughput. [Compute gap diffusion / AR · 2026](#t54) пересматривает стоимость diffusion pretraining, сохраняя явные ограничения scaling fits.

**Обновления прежних работ.** [mHC · версия 2026](#t52) впервые появилась в конце 2025, но здесь используется январская v2. [Mixtera](#t20) — работа 2025 с редакцией 2026; [Olmo 3](#t67) — отчёт 2025 с апрельской v2. [Обзор архитектур MoE · 2026](#t72) помогает связать поколения MoE; [Olmicro · 2026](#t70) даёт свежий небольшой стенд и разбор ошибок evaluation.

**Свежая редакция прежней работы:** [YaRN v3](#t94) опубликована 6 февраля 2026. Карточка сохраняет год первой публикации 2023 и не приписывает всей статье новизну этой версии.

<a name="papers"></a>

## Каталог исследований

Номера **T01–T96** — постоянные адреса карточек. Год относится к первой публикации или релизу, а проверенная редакция указана отдельно. **Паспорт / abstract** не означает чтения основного текста; для **выборочного чтения** перечислены просмотренные разделы. Все величины B/T в описаниях означают миллиарды/триллионы; единицу — параметры, токены или байты — нужно читать рядом с числом.

<a name="scaling"></a>

### 01 · Масштаб и законы обучения

**13 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t01"></a>

<details>
<summary><strong>T01 · Transformer</strong> · 2017</summary>

**[Attention Is All You Need](https://arxiv.org/abs/1706.03762v7)**

**Авторы:** Ashish Vaswani и соавторы. **Первая публикация:** 2017-06-12. **Редакция:** v7.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Архитектура encoder–decoder на attention без рекуррентных и свёрточных слоёв. На WMT14 English–German получены 28,4 BLEU; English–French — 41,8 BLEU после 3,5 дня на восьми GPU. Параллельное обучение последовательностей стало основой последующих LLM.

**Условия и границы.** Исходный эксперимент — машинный перевод, а не современное decoder-only предобучение. BLEU и затраты 2017 года не служат сравнением с сегодняшними моделями. Читать ради устройства блоков, multi-head attention и positional encoding.

**Читать рядом:** [RMSNorm](#t73) · [SwiGLU и GEGLU](#t74) · [GPT-3](#t02) · [Раздел](#scaling).

</details>

<a name="t02"></a>

<details>
<summary><strong>T02 · GPT-3</strong> · 2020</summary>

**[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165v4)**

**Авторы:** Tom B. Brown и соавторы. **Первая публикация:** 2020-05-28. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Авторы обучили авторегрессионную модель на 175B параметров и показали широкий набор задач в zero-, one- и few-shot режимах. Примеры задачи передаются в контексте; при оценке не требуется обновлять веса под каждую задачу. Работа связывает масштаб предобучения с in-context learning.

**Условия и границы.** Few-shot в этой статье не означает supervised fine-tuning. Результат сильно зависит от задачи, prompt и присутствия похожих текстов в данных; большой размер сам по себе не обеспечивает надёжного рассуждения.

**Читать рядом:** [Transformer](#t01) · [Scaling laws · Kaplan](#t03) · [Раздел](#scaling).

</details>

<a name="t03"></a>

<details>
<summary><strong>T03 · Scaling laws · Kaplan</strong> · 2020</summary>

**[Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361v1)**

**Авторы:** Jared Kaplan и соавторы. **Первая публикация:** 2020-01-23. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Систематические эмпирические зависимости языкового loss от параметров, данных и вычислений: степенные тренды наблюдаются на диапазоне в несколько порядков. Работа сделала возможным планирование больших запусков по серии меньших моделей.

**Условия и границы.** Предложенное распределение compute позже пересмотрено Chinchilla. Коэффициенты зависят от данных, архитектуры, расписания и режима обучения; зависимость cross-entropy не является законом роста любого downstream score.

**Читать рядом:** [GPT-3](#t02) · [Chinchilla](#t04) · [Раздел](#scaling).

</details>

<a name="t04"></a>

<details>
<summary><strong>T04 · Chinchilla</strong> · 2022</summary>

**[Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556v1)**

**Авторы:** Jordan Hoffmann и соавторы. **Первая публикация:** 2022-03-29. **Редакция:** v1.

**Охват проверки:** Выборочно: §3: методы fit, allocation, таблицы 2–3.

**Вклад и результат.** Более 400 моделей использованы для оценки оптимального распределения бюджета между параметрами и токенами. Три метода дают близкие темпы роста обоих ресурсов. Chinchilla 70B с четырьмя объёмами данных Gopher превосходит Gopher 280B при сопоставимом train compute; MMLU — 67,5%.

**Условия и границы.** Около 20 токенов на параметр — ориентир конкретного режима, а не обязательный рецепт. Методы fit дают разные точные оптимумы. Расходы массового inference и ограниченный запас уникальных данных требуют другой постановки.

**Читать рядом:** [Почему Kaplan и Chinchilla расходятся](#t86) · [MiniCPM и Warmup–Stable–Decay](#t91) · [Scaling laws · Kaplan](#t03) · [Когда данные заканчиваются](#t05) · [Раздел](#scaling).

</details>

<a name="t05"></a>

<details>
<summary><strong>T05 · Когда данные заканчиваются</strong> · 2023</summary>

**[Scaling Data-Constrained Language Models](https://arxiv.org/abs/2305.16264v5)**

**Авторы:** Niklas Muennighoff и соавторы. **Первая публикация:** 2023-05-25. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Более 400 запусков до 9B параметров и 900B обучающих токенов исследуют повторение ограниченного корпуса. В проверенных условиях до четырёх эпох дают близкую пользу к дополнительным уникальным данным; далее предельная отдача падает. Предложены scaling laws с эффективными ресурсами.

**Условия и границы.** Это не запрет на обучение более четырёх эпох. Оптимум зависит от бюджета, регуляризации и состава корпуса; смесь редких целевых данных с общими данными ведёт себя иначе, чем многократное повторение единственного источника.

**Читать рядом:** [Chinchilla](#t04) · [Beyond Chinchilla](#t06) · [Раздел](#scaling).

</details>

<a name="t06"></a>

<details>
<summary><strong>T06 · Beyond Chinchilla</strong> · 2023</summary>

**[Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws](https://arxiv.org/abs/2401.00448v3)**

**Авторы:** Nikhil Sardana и соавторы. **Первая публикация:** 2023-12-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В оптимизацию добавлена стоимость inference. При большом числе будущих запросов выгоднее обучить меньшую модель дольше, чем выбирать размер только по стоимости предобучения. Авторы проверяют расширенные scaling laws на 47 моделях, включая режимы до 10 000 токенов на параметр.

**Условия и границы.** Оптимальный размер зависит от принятой модели стоимости serving и ожидаемого спроса. Это расчёт жизненного цикла модели, а не утверждение, что меньшее число параметров всегда лучше.

**Читать рядом:** [Когда данные заканчиваются](#t05) · [Data Mixing Laws](#t07) · [Раздел](#scaling).

</details>

<a name="t07"></a>

<details>
<summary><strong>T07 · Data Mixing Laws</strong> · 2024</summary>

**[Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance](https://arxiv.org/abs/2403.16952v2)**

**Авторы:** Jiasheng Ye и соавторы. **Первая публикация:** 2024-03-25. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Предсказание loss смеси строится из небольших экспериментов с разными долями источников. В опыте с 1B моделью и 100B токенов подобранная смесь достигает качества стандартной смеси RedPajama, для которого той требовалось на 48% больше шагов.

**Условия и границы.** Выигрыш относится к определённым источникам и validation distribution. Fit нужно проверять при переносе на другой масштаб, языки и задачи. Оптимизация среднего loss может скрывать ухудшение отдельного домена.

**Читать рядом:** [Beyond Chinchilla](#t06) · [Повторение данных в смеси · 2026](#t08) · [Раздел](#scaling).

</details>

<a name="t08"></a>

<details>
<summary><strong>T08 · Повторение данных в смеси · 2026</strong> · 2026</summary>

**[Scaling Laws for Mixture Pretraining Under Data Constraints](https://arxiv.org/abs/2605.12715v2)**

**Авторы:** Anastasiia Sedova и соавторы. **Первая публикация:** 2026-05-12. **Редакция:** v2.

**Охват проверки:** Выборочно: §4: repetition; §22: ограничения и масштаб.

**Вклад и результат.** Более 2 000 запусков показывают: добавление общих данных позволяет многократно использовать редкий целевой корпус. В изученных смесях полезное повторение достигает 15–20 раз. Repetition-aware закон учитывает и насыщение целевых токенов, и регуляризацию общими данными.

**Условия и границы.** Крупнейшая модель — 939M; используется одна GPT-2-подобная архитектура. Гиперпараметры не оптимизировались совместно со смесью. Поэтому 15–20 эпох нельзя переносить как готовое правило на 70B модель или произвольный корпус.

**Читать рядом:** [Data Mixing Laws](#t07) · [MIR и SoftQ · 2026](#t09) · [Раздел](#scaling).

</details>

<a name="t09"></a>

<details>
<summary><strong>T09 · MIR и SoftQ · 2026</strong> · 2026</summary>

**[Data-Constrained Language Model Pretraining: Improved Regularization and Scaling Laws](https://arxiv.org/abs/2606.06888v2)**

**Авторы:** Zhiwei Xu и соавторы. **Первая публикация:** 2026-06-05. **Редакция:** v2.

**Охват проверки:** Выборочно: §3.4: setup, validation loss, baseline; abstract SoftQ.

**Вклад и результат.** Masked-input regularization добавляет вспомогательный next-token loss на маскированном входе. На моделях 72M–1.4B при ограниченном корпусе MIR улучшает validation loss сверх сильного weight decay. Для 1.4B на 100M уникальных DCLM-токенов средний loss меняется с 3,347 на 3,317. SoftQ описывает взаимодействие размера модели и данных.

**Условия и границы.** Эквивалент примерно 1,3× уникальных данных получен из fitted scaling law, а не добавлением реального корпуса. Проверка не доказывает такой же эффект в single-pass многотриллионном обучении; стоимость вспомогательного loss нужно учитывать.

**Читать рядом:** [Повторение данных в смеси · 2026](#t08) · [μP и μTransfer](#t10) · [Раздел](#scaling).

</details>

<a name="t10"></a>

<details>
<summary><strong>T10 · μP и μTransfer</strong> · 2022</summary>

**[Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer](https://arxiv.org/abs/2203.03466v2)**

**Авторы:** Greg Yang и соавторы. **Первая публикация:** 2022-03-07. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Maximal Update Parametrization позволяет переносить многие гиперпараметры с маленькой модели на большую. Приведены опыты с Transformer и ResNet; настройка через 40M модель улучшает опубликованный результат GPT-3 6.7B при затратах на tuning около 7% его pretraining cost.

**Условия и границы.** Перенос работает в согласованной параметризации и семействе архитектур. Это не разрешение без проверки переносить learning rate между любыми глубинами, MoE, optimizer или batch size. Отдельно различать стоимость поиска и основного запуска.

**Читать рядом:** [MIR и SoftQ · 2026](#t09) · [Раздел](#scaling).

</details>

<a name="t86"></a>

<details>
<summary><strong>T86 · Почему Kaplan и Chinchilla расходятся</strong> · 2024</summary>

**[Resolving Discrepancies in Compute-Optimal Scaling of Language Models](https://arxiv.org/abs/2406.19146v4)**

**Авторы:** Tomer Porian и соавторы. **Первая публикация:** 2024-06-27. **Редакция:** v4.

**Охват проверки:** Выборочно: введение и Figure 1: output-layer cost, warmup, optimizer tuning · [HTML-текст](https://arxiv.org/html/2406.19146v4).

**Вклад и результат.** Воспроизведение scaling experiments на OpenWebText2 и RefinedWeb объясняет расхождение тремя факторами: стоимость output layer, длительность warmup и настройка optimizer в зависимости от масштаба. После поправок найденное распределение compute согласуется с Chinchilla; исследование опирается на 900+ запусков.

**Условия и границы.** По выводу авторов, аккуратный learning-rate decay не является необходимым объяснением расхождения. Работа не делает один набор коэффициентов универсальным: меняются предположения о вычислениях и настройке малых моделей. Полезна как проверка методологии scaling fits, а не очередная формула без контекста.

**Читать рядом:** [Scaling laws · Kaplan](#t03) · [Chinchilla](#t04) · [μP и μTransfer](#t10) · [Раздел](#scaling).

</details>

<a name="t90"></a>

<details>
<summary><strong>T90 · Multi-token Prediction</strong> · 2024</summary>

**[Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737v1)**

**Авторы:** Fabian Gloeckle и соавторы. **Первая публикация:** 2024-04-30. **Редакция:** v1.

**Охват проверки:** Выборочно: §2, таблица 1 и таблицы S3/S5: heads, decoding, температуры и overhead · [HTML-текст](https://arxiv.org/html/2404.19737v1).

**Вклад и результат.** Общий trunk и несколько heads предсказывают несколько следующих токенов. Для 13B авторы сообщают на 12% больше решённых HumanEval и на 17% MBPP задач относительно next-token baseline; heads также поддерживают self-speculative decoding. Таблица S5 отдельно показывает training overhead при разных размерах моделей: например, 1,09× времени для 13B и четырёх heads относительно next-token baseline.

**Условия и границы.** 12%/17% — относительный прирост числа решений, а не столько же процентных пунктов accuracy. До 3× относится к inference с конкретной процедурой decoding. В таблице 1 sampling temperatures выбраны по test scores; это oracle-подбор, важный для интерпретации pass@k.

**Читать рядом:** [GPT-3](#t02) · [DeepSeek-V3](#t44) · [LLaDA](#t53) · [Раздел](#scaling).

</details>

<a name="t91"></a>

<details>
<summary><strong>T91 · MiniCPM и Warmup–Stable–Decay</strong> · 2024</summary>

**[MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies](https://arxiv.org/abs/2404.06395v3)**

**Авторы:** Shengding Hu и соавторы. **Первая публикация:** 2024-04-09. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** MiniCPM исследует малые модели с 1.2B и 2.4B non-embedding параметров и перенос масштабных решений через небольшие эксперименты. WSD schedule отделяет длинную stable phase от decay, облегчая продолжение обучения, domain adaptation и исследование разных token budgets.

**Условия и границы.** Заявления о более высоком оптимальном data/model ratio относятся к исследованному рецепту. WSD не гарантирует превосходства над хорошо настроенным cosine на любом бюджете; сравнивать полный token/compute budget и длительность финального decay. Non-embedding и total параметры различаются.

**Читать рядом:** [Chinchilla](#t04) · [Beyond Chinchilla](#t06) · [SmolLM3 · открытый рецепт](#t69) · [Раздел](#scaling).

</details>

<a name="data"></a>

### 02 · Данные и смеси

**14 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t11"></a>

<details>
<summary><strong>T11 · The Pile</strong> · 2020</summary>

**[The Pile: An 800GB Dataset of Diverse Text for Language Modeling](https://arxiv.org/abs/2101.00027v1)**

**Авторы:** Leo Gao и соавторы. **Первая публикация:** 2020-12-31. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Корпус 825 GiB из 22 компонентов объединил веб, научные, технические и другие тексты. Статья показывает ценность разнообразия источников для языкового моделирования и стала важной общей базой открытых экспериментов.

**Условия и границы.** Первичная публикация — 31 декабря 2020, хотя arXiv ID начинается с 2101. Объём в байтах нельзя напрямую сравнивать с триллионами токенов. У компонентов разные происхождение, лицензии и распределения.

**Читать рядом:** [Dolma](#t12) · [Раздел](#data).

</details>

<a name="t12"></a>

<details>
<summary><strong>T12 · Dolma</strong> · 2024</summary>

**[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://arxiv.org/abs/2402.00159v2)**

**Авторы:** Luca Soldaini и соавторы. **Первая публикация:** 2024-01-31. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Открытый англоязычный корпус примерно на 3T токенов и инструменты его подготовки: фильтрация, дедупликация и инспекция данных. Связка корпуса с обучением OLMo делает исследуемой значительную часть цепочки от сырого текста до модели.

**Условия и границы.** Карточка относится к исходной Dolma, а не всем последующим версиям. Доступный pipeline не отменяет необходимости проверять конкретный snapshot, настройки очистки, лицензии исходных компонентов и состав validation.

**Читать рядом:** [The Stack](#t92) · [The Pile](#t11) · [RefinedWeb](#t13) · [Раздел](#data).

</details>

<a name="t13"></a>

<details>
<summary><strong>T13 · RefinedWeb</strong> · 2023</summary>

**[The RefinedWeb Dataset for Falcon LLM: Outperforming Curated Corpora with Web Data, and Web Data Only](https://arxiv.org/abs/2306.01116v1)**

**Авторы:** Guilherme Penedo и соавторы. **Первая публикация:** 2023-06-01. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Фильтрованный и дедуплицированный Common Crawl позволяет обучать сильные модели без обязательного добавления вручную собранных корпусов. Авторы получили около 5T токенов и объявили публичный extract 600B; опубликованы модели 1.3B и 7.5B.

**Условия и границы.** Основной исследовательский корпус и публичная выборка различаются. Вывод касается проверенного набора задач и обработки веба; он не означает бесполезность кода, математики, книг или многоязычных источников в другом режиме.

**Читать рядом:** [Dolma](#t12) · [FineWeb и FineWeb-Edu](#t14) · [Раздел](#data).

</details>

<a name="t14"></a>

<details>
<summary><strong>T14 · FineWeb и FineWeb-Edu</strong> · 2024</summary>

**[The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://arxiv.org/abs/2406.17557v2)**

**Авторы:** Guilherme Penedo и соавторы. **Первая публикация:** 2024-06-25. **Редакция:** v2.

**Охват проверки:** Выборочно: §4: educational classifier, абляция 1.71B/350B.

**Вклад и результат.** FineWeb содержит 15T токенов из 96 snapshots Common Crawl. Educational classifier выделяет FineWeb-Edu на 1,3T. В абляции с 1.71B моделью на 350B токенов educational filtering поднимает MMLU примерно с 33% до 37%, ARC — с 46% до 57%.

**Условия и границы.** Критерий качества обучен на оценках Llama-3-70B-Instruct и ориентирован на образовательный текст. Прирост на knowledge benchmarks не означает равный выигрыш для всех доменов. Стоимость разметки и фильтрации — отдельная часть бюджета.

**Читать рядом:** [RefinedWeb](#t13) · [FineWeb2](#t15) · [Раздел](#data).

</details>

<a name="t15"></a>

<details>
<summary><strong>T15 · FineWeb2</strong> · 2025</summary>

**[FineWeb2: One Pipeline to Scale Them All -- Adapting Pre-Training Data Processing to Every Language](https://arxiv.org/abs/2506.20920v1)**

**Авторы:** Guilherme Penedo и соавторы. **Первая публикация:** 2025-06-26. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Показано, как адаптировать очистку веб-данных к множеству языков. Абляции проведены на девяти языках; результатом стал корпус более чем для 1 000 языков: около 20TB текста и 5B документов. Значимый вклад — воспроизводимая многоязычная обработка, а не только размер.

**Условия и границы.** Тысяча языков в релизе не означает тысячу одинаково подробно оценённых языков. Проверять language identification, письменности, доступные тесты и потерю редких разновидностей при фильтрации. Байты и число документов не равны token budget.

**Читать рядом:** [FineWeb и FineWeb-Edu](#t14) · [DataComp-LM · DCLM](#t16) · [Раздел](#data).

</details>

<a name="t16"></a>

<details>
<summary><strong>T16 · DataComp-LM · DCLM</strong> · 2024</summary>

**[DataComp-LM: In search of the next generation of training sets for language models](https://arxiv.org/abs/2406.11794v4)**

**Авторы:** Jeffrey Li и соавторы. **Первая публикация:** 2024-06-17. **Редакция:** v4.

**Охват проверки:** Выборочно: §4.5–4.6; §5 и таблица 8; приложение Q.2 / таблица 30; сопоставление с таблицей 33.

**Вклад и результат.** Бенчмарк фиксирует условия сравнения подготовки данных: pool 240T токенов, модели 412M–7B, 53 задачи. Финальный 7B checkpoint в таблице 8 получает 63,7% MMLU (около 64%): обучение использует смесь DCLM-baseline, StarCoder и ProofPile2, cooldown, model souping и расширение контекста; в этой таблице указан бюджет 2.6T токенов.

**Условия и границы.** Результат финального checkpoint нельзя приписать одной фильтрации веба: меняются состав данных и стадии обучения. 240T — исходный pool, а не train budget. Отдельная mixing-абляция показывает, что добавление источников не всегда помогает уже хорошо фильтрованному вебу. Сравнение с другими семействами не является matched-data абляцией.

**Читать рядом:** [FineWeb2](#t15) · [DoReMi](#t17) · [Раздел](#data).

</details>

<a name="t17"></a>

<details>
<summary><strong>T17 · DoReMi</strong> · 2023</summary>

**[DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](https://arxiv.org/abs/2305.10429v4)**

**Авторы:** Sang Michael Xie и соавторы. **Первая публикация:** 2023-05-17. **Редакция:** v4.

**Охват проверки:** Выборочно: §3.1–3.2, Figure 3; proxy/reference budget и one-shot evaluation.

**Вклад и результат.** Веса доменов подбираются с помощью небольших reference и proxy моделей на 280M параметров, затем используются для обучения 8B. На The Pile средний exact match по пяти generative one-shot задачам растёт на 6,5 процентного пункта; baseline quality достигается примерно за 75k вместо 200k шагов (около 2,6× по числу шагов). [§3 и Figure 3](https://arxiv.org/html/2305.10429v4).

**Условия и границы.** Подбор требует двух малых моделей: reference и proxy, суммарно около 8% FLOPs полного 8B запуска в указанной конфигурации. Это дополнение к стоимости основного обучения, поэтому 2,6× по шагам не равно гарантированному end-to-end speedup. Веса зависят от корпуса и tokenizer; сравнение с oracle weights в GLaM использует другой протокол, чем The Pile.

**Читать рядом:** [DataComp-LM · DCLM](#t16) · [RegMix](#t18) · [Раздел](#data).

</details>

<a name="t18"></a>

<details>
<summary><strong>T18 · RegMix</strong> · 2024</summary>

**[RegMix: Data Mixture as Regression for Language Model Pre-training](https://arxiv.org/abs/2407.01492v2)**

**Авторы:** Qian Liu и соавторы. **Первая публикация:** 2024-07-01. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Вместо большого отдельного оптимизатора смеси авторы обучают много маленьких моделей и регрессию «пропорции → качество». Исходная сетка: 512 моделей на 1M параметров и 1B токенов; проверка включает более крупные модели и смеси.

**Условия и границы.** Маленькая proxy должна сохранять полезный порядок смесей при масштабировании. Экономия относительно DoReMi относится к опубликованной процедуре поиска. Валидация на одном распределении не гарантирует универсально лучшей смеси.

**Читать рядом:** [DoReMi](#t17) · [Deduplicating Training Data](#t19) · [Раздел](#data).

</details>

<a name="t19"></a>

<details>
<summary><strong>T19 · Deduplicating Training Data</strong> · 2021</summary>

**[Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499v2)**

**Авторы:** Katherine Lee и соавторы. **Первая публикация:** 2021-07-14. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Дедупликация уменьшает запоминание и утечку между train и test, одновременно улучшая обучение. В опубликованных экспериментах модели воспроизводят запомненный текст примерно в десять раз реже; авторы анализируют и повторяющиеся фрагменты, и почти одинаковые документы.

**Условия и границы.** Дедупликация не является полной защитой приватности. Exact, substring и near-duplicate методы удаляют разные виды повторов. Очистка train–test overlap и удаление дублей внутри train решают связанные, но разные задачи.

**Читать рядом:** [D4: deduplication и diversity](#t96) · [RegMix](#t18) · [Mixtera](#t20) · [Раздел](#data).

</details>

<a name="t20"></a>

<details>
<summary><strong>T20 · Mixtera</strong> · 2025</summary>

**[Mixtera: A Data Plane for Foundation Model Training](https://arxiv.org/abs/2502.19790v3)**

**Авторы:** Maximilian Böther и соавторы. **Первая публикация:** 2025-02-27. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Отдельная data plane позволяет задавать смесь декларативно и менять её во время обучения, не переписывая dataloader. Система поддерживает запросы к метаданным и эксперименты с динамическими смесями; в тестах масштабируется до 256 GH200 без превращения подачи данных в bottleneck.

**Условия и границы.** Это исследование инфраструктуры данных, а не новая LLM или доказательство оптимальности какой-либо смеси. Результат throughput зависит от хранения, запросов и окружения. Версия v3 опубликована в феврале 2026; первая работа — 2025.

**Читать рядом:** [Deduplicating Training Data](#t19) · [Раздел](#data).

</details>

<a name="t88"></a>

<details>
<summary><strong>T88 · Textbooks Are All You Need · phi-1</strong> · 2023</summary>

**[Textbooks Are All You Need](https://arxiv.org/abs/2306.11644v2)**

**Авторы:** Suriya Gunasekar и соавторы. **Первая публикация:** 2023-06-20. **Редакция:** v2.

**Охват проверки:** Выборочно: §2.3–3: phi-1-base, epochs, CodeExercises и fine-tuning · [HTML-текст](https://arxiv.org/html/2306.11644v2).

**Вклад и результат.** Для 1.3B кодовой модели отбираются около 6B токенов веб-кода/текста и создаётся около 1B синтетических учебных материалов и упражнений. Phi-1-base достигает примерно 29% HumanEval; после fine-tuning на CodeExercises итоговый phi-1 получает 50,6% HumanEval и 55,5% MBPP pass@1.

**Условия и границы.** Смешивать final phi-1 и base нельзя: большой прирост связан с отдельной стадией упражнений. 7B размера корпуса не означает 7B seen tokens — pretraining повторяет данные. Нужно учитывать генератор GPT-3.5, стоимость подготовки и пределы проверки benchmark overlap.

**Читать рядом:** [FineWeb и FineWeb-Edu](#t14) · [TinyStories](#t89) · [StarCoder2 и The Stack v2](#t93) · [Раздел](#data).

</details>

<a name="t89"></a>

<details>
<summary><strong>T89 · TinyStories</strong> · 2023</summary>

**[TinyStories: How Small Can Language Models Be and Still Speak Coherent English?](https://arxiv.org/abs/2305.07759v2)**

**Авторы:** Ronen Eldan и соавторы. **Первая публикация:** 2023-05-12. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Синтетические короткие рассказы с ограниченным словарём, созданные GPT-3.5/GPT-4, позволяют обучать модели меньше 10M параметров, генерирующие связные многоабзацные истории. Авторы предлагают GPT-4 grading по нескольким качествам текста, включая грамматику и согласованность.

**Условия и границы.** Узкое контролируемое распределение не доказывает общую компетентность маленькой LLM на произвольном тексте. Оценка другой LLM может иметь смещения; нужна проверка человеком и независимыми задачами. Бюджет и знания генератора синтетических данных не исчезают из происхождения корпуса.

**Читать рядом:** [Textbooks Are All You Need · phi-1](#t88) · [Pythia](#t71) · [Olmicro · 2026](#t70) · [Раздел](#data).

</details>

<a name="t92"></a>

<details>
<summary><strong>T92 · The Stack</strong> · 2022</summary>

**[The Stack: 3 TB of permissively licensed source code](https://arxiv.org/abs/2211.15533v1)**

**Авторы:** Denis Kocetkov и соавторы. **Первая публикация:** 2022-11-20. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Корпус 3.1TB permissively licensed кода на 30 языках сопровождается описанием сбора, governance и процедурой удаления. В опытах с Python decoders на 350M near-deduplication улучшает результаты; на выбранных text-to-code benchmarks удаётся воспроизвести сильное качество только на permissive subset.

**Условия и границы.** Лицензионный фильтр не является универсальной гарантией происхождения и совместимости любого файла. Карточка описывает первоначальный Stack, а не v2. Размер raw corpus в TB не равен числу training tokens, а Python-абляции не покрывают одинаково все языки.

**Читать рядом:** [Deduplicating Training Data](#t19) · [StarCoder2 и The Stack v2](#t93) · [Dolma](#t12) · [Раздел](#data).

</details>

<a name="t96"></a>

<details>
<summary><strong>T96 · D4: deduplication и diversity</strong> · 2023</summary>

**[D4: Improving LLM Pretraining via Document De-Duplication and Diversification](https://arxiv.org/abs/2308.12284v1)**

**Авторы:** Kushal Tirumala и соавторы. **Первая публикация:** 2023-08-23. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.1–4.4: fixed compute/data, цена отбора и validation distributions · [HTML-текст](https://arxiv.org/html/2308.12284v1).

**Вклад и результат.** Дедупликация и отбор по embeddings помогают выбрать разнообразный корпус. В опыте OPT 6.7B на 100B токенов отобранные данные достигают baseline perplexity примерно на 20% меньшим числом update steps. В отдельном ограниченном-data опыте удачно выбранные повторы полезнее случайных новых токенов.

**Условия и границы.** 20% меньше steps не равно 20% чистой экономии с учётом отбора: для 6.7B авторы вычитают около 888 GPU-hours подготовки из 4300 сэкономленных. Предсказания для 65B/175B — экстраполяции. Web-snapshot validation может ухудшаться, даже когда другие показатели растут.

**Читать рядом:** [Deduplicating Training Data](#t19) · [Когда данные заканчиваются](#t05) · [Повторение данных в смеси · 2026](#t08) · [Раздел](#data).

</details>

<a name="tokenization"></a>

### 03 · Токенизация и байты

**8 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t21"></a>

<details>
<summary><strong>T21 · BPE для нейросетевого NLP</strong> · 2015</summary>

**[Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909v5)**

**Авторы:** Rico Sennrich и соавторы. **Первая публикация:** 2015-08-31. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Subword units позволяют переводить редкие и ранее не встречавшиеся слова без фиксированного словаря целых слов. На WMT15 авторы сообщают улучшения до +1,1 BLEU для English–German и +1,3 для English–Russian относительно baseline с обратным словарным переводом.

**Условия и границы.** Это адаптация BPE к NMT, опубликованная сначала в 2015 и на ACL 2016. Современный byte-level BPE имеет дополнительные детали; исторические результаты нельзя объявлять прямой абляцией tokenizer для decoder-only LLM.

**Читать рядом:** [SentencePiece](#t22) · [Раздел](#tokenization).

</details>

<a name="t22"></a>

<details>
<summary><strong>T22 · SentencePiece</strong> · 2018</summary>

**[SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing](https://arxiv.org/abs/1808.06226v1)**

**Авторы:** Taku Kudo и соавторы. **Первая публикация:** 2018-08-19. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Токенизация и обучение словаря прямо на сырых строках, без обязательной отдельной сегментации по словам. Реализация с C++ и Python помогла сделать preprocessing воспроизводимым и пригодным для языков с разными правилами пробелов.

**Условия и границы.** SentencePiece — библиотека и формат обработки, а не название одного алгоритма: важно различать BPE, unigram, нормализацию и special tokens. Сравнение в исходной работе — NMT, а не современный benchmark всех LLM tokenizers.

**Читать рядом:** [BPE для нейросетевого NLP](#t21) · [ByT5](#t23) · [Раздел](#tokenization).

</details>

<a name="t23"></a>

<details>
<summary><strong>T23 · ByT5</strong> · 2021</summary>

**[ByT5: Towards a token-free future with pre-trained byte-to-byte models](https://arxiv.org/abs/2105.13626v3)**

**Авторы:** Linting Xue и соавторы. **Первая публикация:** 2021-05-28. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Byte-to-byte encoder–decoder обходится без обучаемого subword словаря. Авторы демонстрируют конкурентное качество, улучшенную устойчивость к шуму и полезные свойства на задачах, чувствительных к написанию.

**Условия и границы.** Token-free здесь означает отсутствие subword segmentation; байты всё равно дискретные входные единицы. Последовательности становятся длиннее. Результаты encoder–decoder нельзя автоматически переносить на causal LLM той же заявленной размерности.

**Читать рядом:** [SentencePiece](#t22) · [Byte Latent Transformer · BLT](#t24) · [Раздел](#tokenization).

</details>

<a name="t24"></a>

<details>
<summary><strong>T24 · Byte Latent Transformer · BLT</strong> · 2024</summary>

**[Byte Latent Transformer: Patches Scale Better Than Tokens](https://arxiv.org/abs/2412.09871v1)**

**Авторы:** Artidoro Pagnoni и соавторы. **Первая публикация:** 2024-12-13. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** BLT динамически объединяет байты в patches по предсказуемости текста; тяжёлый latent transformer работает с patches, локальные модули — с байтами. Исследование масштабируется до 8B параметров и 4T байтов, сравнивает модели при заданных FLOPs.

**Условия и границы.** 4T — байты, не 4T subword токенов. Качество и экономия зависят от patching, локальных encoder/decoder и распределения текста. Отсутствие фиксированного словаря не делает обработку длинных входов бесплатной.

**Читать рядом:** [ByT5](#t23) · [SuperBPE](#t25) · [Раздел](#tokenization).

</details>

<a name="t25"></a>

<details>
<summary><strong>T25 · SuperBPE</strong> · 2025</summary>

**[SuperBPE: Space Travel for Language Models](https://arxiv.org/abs/2503.13423v3)**

**Авторы:** Alisa Liu и соавторы. **Первая публикация:** 2025-03-17. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Обучение словаря сначала выделяет subwords, затем разрешает units через пробелы. При словаре 200k текст кодируется до 33% меньшим числом токенов. В matched-compute опытах с 8B LLM авторы получают +4,0 процентного пункта среднего качества на 30 задачах и +8,2 пункта MMLU.

**Условия и границы.** Одинаковое число токенов не означает одинаковый объём исходного текста. Указанная экономия inference относится к протоколу авторов. Плотная сегментация должна проверяться вместе с vocabulary size, скоростью декодирования, языками и задачами на строки.

**Читать рядом:** [Byte Latent Transformer · BLT](#t24) · [CoBPE · 2026](#t26) · [Раздел](#tokenization).

</details>

<a name="t26"></a>

<details>
<summary><strong>T26 · CoBPE · 2026</strong> · 2026</summary>

**[More Than Words: Compositional Tokenization for Efficient Language Models](https://arxiv.org/abs/2610.05597v1)**

**Авторы:** Yuval Reif и соавторы. **Первая публикация:** 2026-10-04. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.1–4.2 и таблица 2: compute и raw-text exposure.

**Вклад и результат.** Токен состоит из базовой лексической единицы и модификаторов поверхности; модель совместно предсказывает структуру. При близком train compute на 780M/1.3B модели последовательности сокращаются на 30%; среднее по 30 задачам растёт 30,4→31,6 и 33,3→34,6.

**Условия и границы.** В основной английской абляции одинаков token budget, но CoBPE показывает модели больше исходного текста. Входное и выходное представления также меняются. Перенос на большие многоязычные модели пока нельзя считать установленным.

**Читать рядом:** [SuperBPE](#t25) · [Как оценивать tokenizer · 2026](#t27) · [Раздел](#tokenization).

</details>

<a name="t27"></a>

<details>
<summary><strong>T27 · Как оценивать tokenizer · 2026</strong> · 2026</summary>

**[No Single Tokenizer Feature Reliably Predicts Downstream Language Model Performance](https://arxiv.org/abs/2610.21679v2)**

**Авторы:** Antonio Lopardo и соавторы. **Первая публикация:** 2026-10-15. **Редакция:** v2.

**Охват проверки:** Выборочно: §6, §6.1–6.2: перенос корреляций между suites.

**Вклад и результат.** Анализ 159 моделей и более 200 model–language оценок на девяти языках: ни одна из проверенных intrinsic метрик не предсказывает downstream качество устойчиво между семействами, языками и задачами. Даже сильные локальные корреляции могут менять знак при переносе.

**Условия и границы.** Это не утверждение, что токенизация не важна: разные tokenizers дают разные результаты. Вывод касается надёжности простых proxy-метрик. U-statistic тоже не становится универсальным критерием; нужен controlled pretraining и оценка целевых задач.

**Читать рядом:** [CoBPE · 2026](#t26) · [Alignment without Transfer · 2026](#t28) · [Раздел](#tokenization).

</details>

<a name="t28"></a>

<details>
<summary><strong>T28 · Alignment without Transfer · 2026</strong> · 2026</summary>

**[Alignment without Transfer: Tokenization Impacts Cross-lingual Representations during Multilingual Language Model Pretraining](https://arxiv.org/abs/2611.27491v1)**

**Авторы:** Jonathan von Rad и соавторы. **Первая публикация:** 2026-11-20. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.2: bilingual transfer и matched exposure.

**Вклад и результат.** 39 mono-/bilingual моделей на 1B параметров обучены с вариациями tokenizer на английском, немецком, французском, арабском и китайском. Более справедливое распределение словаря усиливает alignment и sharing знаний, но cross-lingual transfer существенно не улучшается.

**Условия и границы.** Transfer сравнивается при одинаковом количестве токенов целевого языка; направление языковой пары существенно. Межалфавитный разрыв сохраняется. Улучшение внутренней метрики представлений поэтому нельзя само по себе выдавать за улучшение переноса знаний.

**Читать рядом:** [Как оценивать tokenizer · 2026](#t27) · [Раздел](#tokenization).

</details>

<a name="attention"></a>

### 04 · Attention и длинный контекст

**11 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t29"></a>

<details>
<summary><strong>T29 · RoPE / RoFormer</strong> · 2021</summary>

**[RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864v5)**

**Авторы:** Jianlin Su и соавторы. **Первая публикация:** 2021-04-20. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Rotary position embedding кодирует позицию вращением query/key; скалярное произведение получает зависимость от относительного смещения. Работа связывает позиционное представление с устройством attention и проверяет его на языковых задачах.

**Условия и границы.** RoPE сам по себе не гарантирует работу на сколь угодно длинном контексте. Важны частоты, обученная длина, масштабирование позиций и последующее обучение. Различать математическое свойство относительных позиций и качество long-context retrieval.

**Читать рядом:** [ALiBi](#t30) · [Раздел](#attention).

</details>

<a name="t30"></a>

<details>
<summary><strong>T30 · ALiBi</strong> · 2021</summary>

**[Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation](https://arxiv.org/abs/2108.12409v2)**

**Авторы:** Ofir Press и соавторы. **Первая публикация:** 2021-08-27. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Линейный позиционный bias добавляется к attention scores вместо отдельных embeddings позиций. Модель 1.3B, обученная на длине 1024, экстраполирует на 2048 с качеством сравнения с sinusoidal моделью, обученной на 2048; сообщается 11% экономии времени и памяти.

**Условия и границы.** Выигрыш относится к конкретной архитектуре и длинам. Экстраполяция 1k→2k не доказывает надёжную работу на миллионах токенов. Языковой perplexity и способность извлекать факты с дальних позиций проверяются отдельно.

**Читать рядом:** [RoPE / RoFormer](#t29) · [Grouped-Query Attention · GQA](#t31) · [Раздел](#attention).

</details>

<a name="t31"></a>

<details>
<summary><strong>T31 · Grouped-Query Attention · GQA</strong> · 2023</summary>

**[GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245v3)**

**Авторы:** Joshua Ainslie и соавторы. **Первая публикация:** 2023-05-22. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Группы query heads делят key/value heads. Авторы показывают промежуточную точку между MHA и MQA: близкое к MHA качество с высокой скоростью inference. Переобучение существующих MHA checkpoints использует около 5% исходного pretraining compute.

**Условия и границы.** Основной выигрыш связан с KV cache и inference, а не гарантированным ускорением всей тренировки. Число KV-групп и длина контекста меняют компромисс. Не путать head sharing с выбором sparse attention pattern.

**Читать рядом:** [DeepSeek-V2 и MLA](#t80) · [ALiBi](#t30) · [FlashAttention](#t32) · [Раздел](#attention).

</details>

<a name="t32"></a>

<details>
<summary><strong>T32 · FlashAttention</strong> · 2022</summary>

**[FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135v2)**

**Авторы:** Tri Dao и соавторы. **Первая публикация:** 2022-05-27. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** IO-aware tiling позволяет вычислять точный dense attention, избегая материализации полной матрицы в HBM. Работа показывает сильную экономию памяти и ускорение; один из примеров — примерно 3× end-to-end для GPT-2 при длине 1k.

**Условия и границы.** Вычислительная сложность dense attention остаётся квадратичной по длине. Линейная дополнительная память не означает линейное число FLOPs. Ускорение зависит от baseline, batch, dtype и GPU; точность здесь — математическая, с обычными floating-point различиями.

**Читать рядом:** [Grouped-Query Attention · GQA](#t31) · [FlashAttention-2](#t33) · [Раздел](#attention).

</details>

<a name="t33"></a>

<details>
<summary><strong>T33 · FlashAttention-2</strong> · 2023</summary>

**[FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning](https://arxiv.org/abs/2307.08691v1)**

**Авторы:** Tri Dao. **Первая публикация:** 2023-07-17. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Перераспределение работы между thread blocks и warps уменьшает лишние операции и улучшает загрузку GPU. Авторы получают примерно 2× относительно первой версии и 50–73% теоретической производительности A100 в attention kernels.

**Условия и границы.** Kernel utilization и MFU всей модели — разные величины. Множитель относительно FlashAttention-1 не переносится автоматически на современные kernels или всю тренировку. Полезно читать вместе с исходной IO-моделью и последующими поколениями GPU.

**Читать рядом:** [FlashAttention](#t32) · [FlashAttention-3](#t34) · [Раздел](#attention).

</details>

<a name="t34"></a>

<details>
<summary><strong>T34 · FlashAttention-3</strong> · 2024</summary>

**[FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision](https://arxiv.org/abs/2407.08608v2)**

**Авторы:** Jay Shah и соавторы. **Первая публикация:** 2024-07-11. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Для Hopper переработаны асинхронный pipeline и низкая точность. На H100 FP16 реализация даёт примерно 1,5–2× относительно FA2, до 740 TFLOP/s; FP8 вариант достигает около 1,2 PFLOP/s в измерениях авторов.

**Условия и границы.** Это оптимизация под архитектуру Hopper и определённые формы attention. Изменение численной ошибки FP8 сравнивается с выбранным FP8 baseline; нельзя читать скорость kernel как ускорение всех optimizer steps или переносить её на любой GPU.

**Читать рядом:** [FlashAttention-2](#t33) · [Native Sparse Attention · NSA](#t35) · [Раздел](#attention).

</details>

<a name="t35"></a>

<details>
<summary><strong>T35 · Native Sparse Attention · NSA</strong> · 2025</summary>

**[Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089v2)**

**Авторы:** Jingyang Yuan и соавторы. **Первая публикация:** 2025-02-16. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Три ветви attention объединяют сжатие контекста, выбор нужных блоков и локальное окно. Механизм проектируется совместно с kernels и обучается end-to-end; эксперименты показывают эффективность при контексте 64k, включая training и decoding.

**Условия и границы.** NSA меняет вычисляемое внимание, тогда как FlashAttention оптимизирует точное dense attention. Выигрыш по длинному контексту требует сопоставления качества, бюджета обучения и полноты retrieval; sparse не означает автоматически лучше на всех длинах.

**Читать рядом:** [FlashAttention-3](#t34) · [FlashAttention-4 · 2026](#t36) · [Раздел](#attention).

</details>

<a name="t36"></a>

<details>
<summary><strong>T36 · FlashAttention-4 · 2026</strong> · 2026</summary>

**[FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling](https://arxiv.org/abs/2603.05451v1)**

**Авторы:** Ted Zadouri и соавторы. **Первая публикация:** 2026-03-05. **Редакция:** v1.

**Охват проверки:** Выборочно: §5–6: B200, baselines, параметры benchmark, compile time.

**Вклад и результат.** Переработка pipeline под Blackwell учитывает, что tensor cores растут быстрее пропускной способности памяти и вычисления экспоненты. На B200 BF16 FA4 достигает до 1,3× относительно cuDNN 9.13 и 2,7× относительно Triton; пик — 1613 TFLOP/s, около 71%.

**Условия и границы.** Это attention microbenchmarks на заданных формах и длинах, не ускорение обучения целой LLM. Новые cuDNN уже включают часть техник. Упомянутые 20–30× относятся к времени компиляции CuTe-DSL kernels относительно C++ templates.

**Читать рядом:** [Native Sparse Attention · NSA](#t35) · [LongRoPE](#t37) · [Раздел](#attention).

</details>

<a name="t37"></a>

<details>
<summary><strong>T37 · LongRoPE</strong> · 2024</summary>

**[LongRoPE: Extending LLM Context Window Beyond 2 Million Tokens](https://arxiv.org/abs/2402.13753v1)**

**Авторы:** Yiran Ding и соавторы. **Первая публикация:** 2024-02-21. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Неравномерная интерполяция RoPE и прогрессивное расширение позволяют довести поддерживаемое окно до 2048k. Авторы используют до 1 000 fine-tuning шагов на длинах до 256k, затем дополнительную интерполяцию; отдельно восстанавливают short-context качество.

**Условия и границы.** Работа относится к расширению уже обученной модели и служит мостом к continued pretraining. Поддерживаемая длина, perplexity, needle retrieval и полноценное рассуждение по всему документу — разные показатели; длинное окно увеличивает стоимость.

**Читать рядом:** [YaRN · редакция 2026](#t94) · [Lost in the Middle](#t95) · [FlashAttention-4 · 2026](#t36) · [Раздел](#attention).

</details>

<a name="t94"></a>

<details>
<summary><strong>T94 · YaRN · редакция 2026</strong> · 2023</summary>

**[YaRN: Efficient Context Window Extension of Large Language Models](https://arxiv.org/abs/2309.00071v3)**

**Авторы:** Bowen Peng и соавторы. **Первая публикация:** 2023-08-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Compute-efficient расширение RoPE context window позволяет использовать контексты заметно длиннее исходного обучения. В abstract авторы сообщают примерно в 10 раз меньше training tokens и в 2,5 раза меньше шагов относительно прежних методов расширения.

**Условия и границы.** Множители относятся к указанным авторами baselines, а не любому способу long-context training. Первая публикация — 2023; здесь закреплена v3 от 6 февраля 2026. По одному abstract нельзя утверждать, какие изменения внесены именно в эту редакцию. Длина окна не гарантирует одинаковое качество по всем позициям.

**Читать рядом:** [RoPE / RoFormer](#t29) · [LongRoPE](#t37) · [Lost in the Middle](#t95) · [Раздел](#attention).

</details>

<a name="t95"></a>

<details>
<summary><strong>T95 · Lost in the Middle</strong> · 2023</summary>

**[Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172v3)**

**Авторы:** Nelson F. Liu и соавторы. **Первая публикация:** 2023-07-06. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В multi-document QA и key-value retrieval качество заметно зависит от позиции нужной информации. Для изученных моделей результаты часто выше, когда релевантный фрагмент находится в начале или конце контекста, и хуже в середине, даже у моделей с длинным окном.

**Условия и границы.** Это диагностика использования контекста, а не метод предобучения. Исходные модели и протоколы относятся к 2023 году; форму кривой нужно заново измерять для современных систем. Работа важна как противовес сравнению архитектур только по максимально допустимому числу токенов.

**Читать рядом:** [ALiBi](#t30) · [LongRoPE](#t37) · [Ring Attention](#t84) · [Раздел](#attention).

</details>

<a name="moe"></a>

### 05 · Mixture-of-Experts

**12 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t38"></a>

<details>
<summary><strong>T38 · Sparsely-Gated MoE</strong> · 2017</summary>

**[Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538v1)**

**Авторы:** Noam Shazeer и соавторы. **Первая публикация:** 2017-01-23. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Ранний масштабный пример conditional computation: router выбирает малую долю экспертных сетей на вход. Реализован MoE-слой с ёмкостью до 137B параметров, существенно увеличивающий число доступных весов без пропорционального роста вычислений на токен.

**Условия и границы.** Исходная система использует LSTM, а не современный Transformer. Sparse activation не устраняет хранение всех экспертов, маршрутизацию и балансировку. Читать как источник архитектурной идеи, а не benchmark против сегодняшних dense LLM.

**Читать рядом:** [GShard](#t39) · [Раздел](#moe).

</details>

<a name="t39"></a>

<details>
<summary><strong>T39 · GShard</strong> · 2020</summary>

**[GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding](https://arxiv.org/abs/2006.16668v1)**

**Авторы:** Dmitry Lepikhin и соавторы. **Первая публикация:** 2020-06-30. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Автоматическое шардирование сочетается с conditional computation. Для многоязычного NMT обучена MoE-модель 600B на 2048 TPU v3 примерно за четыре дня; показано масштабирование перевода из 100 языков в английский.

**Условия и границы.** Числа относятся к TPU-системе и переводу, не к универсальному causal pretraining. Программирование шардирования и качество маршрутизации — разные вклады. Нельзя сравнивать 600B total с 600B dense только по названию размера.

**Читать рядом:** [Sparsely-Gated MoE](#t38) · [Switch Transformers](#t40) · [Раздел](#moe).

</details>

<a name="t40"></a>

<details>
<summary><strong>T40 · Switch Transformers</strong> · 2021</summary>

**[Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](https://arxiv.org/abs/2101.03961v3)**

**Авторы:** William Fedus и соавторы. **Первая публикация:** 2021-01-11. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Top-1 routing упрощает выбор экспертов и позволяет увеличивать ёмкость вплоть до триллионного диапазона. Исследуются устойчивое обучение и BF16; в отдельных T5-подобных конфигурациях сообщается до 7× ускорения предобучения относительно dense baseline.

**Условия и границы.** Top-1 — компромисс, а не универсально лучший router. Выигрыши зависят от модели, задачи и системы. Нужно смотреть capacity, dropped tokens, auxiliary loss и разницу между total/active параметрами; encoder–decoder отличается от современных causal MoE.

**Читать рядом:** [GShard](#t39) · [ST-MoE](#t41) · [Раздел](#moe).

</details>

<a name="t41"></a>

<details>
<summary><strong>T41 · ST-MoE</strong> · 2022</summary>

**[ST-MoE: Designing Stable and Transferable Sparse Expert Models](https://arxiv.org/abs/2202.08906v2)**

**Авторы:** Barret Zoph и соавторы. **Первая публикация:** 2022-02-17. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Исследование стабильности sparse experts и переноса на downstream fine-tuning. ST-MoE-32B содержит 269B total параметров при compute, сопоставимом с dense 32B; важен акцент на устойчивом обучении и переносимости, а не только pretraining loss.

**Условия и границы.** Сильное качество дообучения не следует автоматически из sparse pretraining. Результаты привязаны к encoder–decoder и исследованным настройкам. Для конкретных loss terms и воспроизведения нужен основной текст: здесь проверен библиографический паспорт и abstract.

**Читать рядом:** [Switch Transformers](#t40) · [Mixtral 8×7B](#t42) · [Раздел](#moe).

</details>

<a name="t42"></a>

<details>
<summary><strong>T42 · Mixtral 8×7B</strong> · 2024</summary>

**[Mixtral of Experts](https://arxiv.org/abs/2401.04088v1)**

**Авторы:** Albert Q. Jiang и соавторы. **Первая публикация:** 2024-01-08. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В каждом слое восемь FFN experts, из которых на токен выбираются два. У модели около 47B total и 13B active параметров, окно 32k. Она показывает сильные результаты при существенно меньшем active compute, чем большой dense baseline.

**Условия и границы.** Название 8×7B не означает 56B независимых параметров: часть архитектуры общая. Total memory остаётся большой. Mixtral Base и Instruct имеют разные стадии обучения; instruction scores не изолируют преимущества MoE-предобучения.

**Читать рядом:** [ST-MoE](#t41) · [DeepSeekMoE](#t43) · [Раздел](#moe).

</details>

<a name="t43"></a>

<details>
<summary><strong>T43 · DeepSeekMoE</strong> · 2024</summary>

**[DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066v1)**

**Авторы:** Damai Dai и соавторы. **Первая публикация:** 2024-01-11. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Fine-grained expert segmentation и shared experts помогают разделять общие и специализированные знания. Изучены масштабы 2B, 16B и 145B; для 16B сообщается качество уровня Llama 2 7B при примерно 40% её вычислений в протоколе авторов.

**Условия и границы.** Active FLOPs, число экспертов и распределённые затраты — разные оси. Сравнение не делает модели одинаковыми по данным или памяти. Важно смотреть специализацию, routing и общий рецепт, а не интерпретировать экспертов как готовые человеческие темы.

**Читать рядом:** [DeepSeek-V2 и MLA](#t80) · [Mixtral 8×7B](#t42) · [DeepSeek-V3](#t44) · [Раздел](#moe).

</details>

<a name="t44"></a>

<details>
<summary><strong>T44 · DeepSeek-V3</strong> · 2024</summary>

**[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437v2)**

**Авторы:** DeepSeek-AI и соавторы. **Первая публикация:** 2024-12-27. **Редакция:** v2.

**Охват проверки:** Выборочно: введение, таблица 1 и оговорка о training costs.

**Вклад и результат.** 671B total / 37B active, 14.8T токенов: MoE сочетается с MLA, балансировкой, multi-token prediction и FP8. Отчёт указывает 2.664M H800 GPU-hours на предобучение; вместе с context extension и post-training — 2.788M.

**Условия и границы.** Оценка $5.576M использует $2 за GPU-hour и относится к официальному обучению; предыдущие исследования и абляции исключены. Это не полная стоимость проекта. Отдельно сравнивать Base и Chat; «auxiliary-loss-free» балансировка не означает отсутствия любых дополнительных loss в системе.

**Читать рядом:** [DeepSeekMoE](#t43) · [DeepSeek-V4 · 2026](#t45) · [Раздел](#moe).

</details>

<a name="t45"></a>

<details>
<summary><strong>T45 · DeepSeek-V4 · 2026</strong> · 2026</summary>

**[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348v1)**

**Авторы:** DeepSeek-AI и соавторы. **Первая публикация:** 2026-04-26. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.2: параметры Flash/Pro и training setups.

**Вклад и результат.** Preview включает Pro 1.6T total / 49B active и Flash 284B / 13B. Совмещены compressed/sparse attention, mHC и Muon. В разделе pretraining: 33T токенов для Pro и 32T для Flash, контекст до 1M.

**Условия и границы.** Заявленные 27% single-token inference FLOPs и 10% KV cache относительно V3.2 относятся к контексту 1M, а не к полной стоимости предобучения. Максимальные reasoning scores относятся к post-training и выбранному effort. Открытые веса не означают открытый исходный корпус.

**Читать рядом:** [DeepSeek-V3](#t44) · [OLMoE](#t46) · [Раздел](#moe).

</details>

<a name="t46"></a>

<details>
<summary><strong>T46 · OLMoE</strong> · 2024</summary>

**[OLMoE: Open Mixture-of-Experts Language Models](https://arxiv.org/abs/2409.02060v2)**

**Авторы:** Niklas Muennighoff и соавторы. **Первая публикация:** 2024-09-03. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Открытая MoE-модель 7B total / 1B active обучена на 5T токенов. Релиз включает данные, код, веса и логи; исследуются маршрутизация и специализация. Удобный материал для изучения sparse training вне закрытого промышленного стека.

**Условия и границы.** Не сравнивать её 1B active с dense 1B по памяти, числу хранимых весов или полной цене запуска. Base и Instruct разделены. «Fully open» проверяется по конкретным артефактам, версии данных и доступности промежуточных checkpoints.

**Читать рядом:** [DeepSeek-V4 · 2026](#t45) · [Раздел](#moe).

</details>

<a name="t80"></a>

<details>
<summary><strong>T80 · DeepSeek-V2 и MLA</strong> · 2024</summary>

**[DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434v5)**

**Авторы:** DeepSeek-AI и соавторы. **Первая публикация:** 2024-05-07. **Редакция:** v5.

**Охват проверки:** Выборочно: §2.1.2: MLA compression; введение: сравнение с DeepSeek 67B · [HTML-текст](https://arxiv.org/html/2405.04434v5).

**Вклад и результат.** 236B total / 21B active, 8.1T обучающих токенов. Multi-head Latent Attention сжимает K/V в low-rank latent vector; DeepSeekMoE уменьшает active FFN compute. Относительно DeepSeek 67B отчёт заявляет на 93,3% меньший KV cache и до 5,76× максимального generation throughput.

**Условия и границы.** Сравнение с DeepSeek 67B не изолирует одну MLA: меняются архитектура и полный рецепт. Throughput относится к inference и зависит от batch/длины; уменьшение cache не равно такому же уменьшению train memory. Base, SFT и RL варианты имеют разные результаты.

**Читать рядом:** [Grouped-Query Attention · GQA](#t31) · [DeepSeekMoE](#t43) · [DeepSeek-V3](#t44) · [Раздел](#moe).

</details>

<a name="t81"></a>

<details>
<summary><strong>T81 · GLaM</strong> · 2021</summary>

**[GLaM: Efficient Scaling of Language Models with Mixture-of-Experts](https://arxiv.org/abs/2112.06905v2)**

**Авторы:** Nan Du и соавторы. **Первая публикация:** 2021-12-13. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Generalist Language Model использует sparse experts для увеличения ёмкости при меньшем active compute. Крупнейшая модель содержит 1.2T total параметров. Авторы сообщают в среднем более сильное zero-/one-shot качество на 29 NLP задачах относительно GPT-3 при примерно трети энергии обучения и половине inference FLOPs.

**Условия и границы.** Энергия, FLOPs и wall-clock — разные меры. Межсемейное сравнение с GPT-3 не является matched-data абляцией MoE против dense. Для оценки собственного кластера нужны active parameters, оборудование, маршрутизация и communication costs; 1.2T не означает dense compute такого размера.

**Читать рядом:** [GPT-3](#t02) · [GShard](#t39) · [Switch Transformers](#t40) · [Раздел](#moe).

</details>

<a name="t82"></a>

<details>
<summary><strong>T82 · MegaBlocks: dropless MoE</strong> · 2022</summary>

**[MegaBlocks: Efficient Sparse Training with Mixture-of-Experts](https://arxiv.org/abs/2211.15841v1)**

**Авторы:** Trevor Gale и соавторы. **Первая публикация:** 2022-11-29. **Редакция:** v1.

**Охват проверки:** Выборочно: §5: A100 setup, dense/Tutel сравнения; описание dropless blocks · [HTML-текст](https://arxiv.org/html/2211.15841v1).

**Вклад и результат.** Expert computation выражается через block-sparse операции, чтобы обрабатывать неравномерные назначения без dropping tokens и избыточного padding. Исследуются microbenchmarks и end-to-end обучение на The Pile. Относительно dense Megatron baselines при том же validation loss показано около 1,8–2,4× ускорения.

**Условия и границы.** Systems comparison проводится на A100 SXM4 80GB с конкретными версиями CUDA/CUTLASS; сравнения с Tutel используют разные режимы padding/capacity. Это не универсальные множители для современных MoE. Dropless сохраняет токены, но не устраняет дисбаланс нагрузки и стоимость пересылки.

**Читать рядом:** [Switch Transformers](#t40) · [OLMoE](#t46) · [Olmo-core 3 · 2026](#t63) · [Раздел](#moe).

</details>

<a name="alternatives"></a>

### 06 · Блоки и альтернативные архитектуры

**12 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t47"></a>

<details>
<summary><strong>T47 · RetNet</strong> · 2023</summary>

**[Retentive Network: A Successor to Transformer for Large Language Models](https://arxiv.org/abs/2307.08621v4)**

**Авторы:** Yutao Sun и соавторы. **Первая публикация:** 2023-07-17. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Retention допускает parallel, recurrent и chunkwise-recurrent представления. Это связывает параллельное обучение со сжатым состоянием при генерации и предлагает альтернативу хранению полного KV cache.

**Условия и границы.** Постоянное по длине состояние не означает постоянную стоимость генерации всей последовательности. Качество зависит от задач и режима вычислений; сравнение с Transformer требует одинакового train compute и проверки дальнего retrieval.

**Читать рядом:** [Hyena](#t48) · [Раздел](#alternatives).

</details>

<a name="t48"></a>

<details>
<summary><strong>T48 · Hyena</strong> · 2023</summary>

**[Hyena Hierarchy: Towards Larger Convolutional Language Models](https://arxiv.org/abs/2302.10866v3)**

**Авторы:** Michael Poli и соавторы. **Первая публикация:** 2023-02-21. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Длинные свёртки и gating заменяют attention-оператор. В опытах языкового моделирования авторы получают сопоставимое качество с меньшими train FLOPs; для оператора на длине 64k сообщается ускорение порядка 100× относительно attention.

**Условия и границы.** 100× — сравнение операторов на очень длинных последовательностях, а не всего обучения LLM. Поиск конкретного факта, аппаратная эффективность и throughput модели требуют отдельной оценки; длинная свёртка не эквивалентна dense attention по функциям.

**Читать рядом:** [RetNet](#t47) · [Mamba](#t49) · [Раздел](#alternatives).

</details>

<a name="t49"></a>

<details>
<summary><strong>T49 · Mamba</strong> · 2023</summary>

**[Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752v2)**

**Авторы:** Albert Gu и соавторы. **Первая публикация:** 2023-12-01. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Selective state space model делает параметры динамики зависимыми от входа и реализует hardware-aware scan. Авторы масштабируют языковые модели до 3B и показывают конкурентное качество; заявленный выигрыш throughput до 5× относится к их сравнению с Transformer.

**Условия и границы.** Линейное масштабирование по длине не гарантирует превосходства во всех задачах. Фиксированное состояние может ограничивать точное извлечение из контекста. Сопоставлять режим generation, batch, длину и активные вычисления, а не только асимптотику.

**Читать рядом:** [Hyena](#t48) · [Mamba-2 / SSD](#t50) · [Раздел](#alternatives).

</details>

<a name="t50"></a>

<details>
<summary><strong>T50 · Mamba-2 / SSD</strong> · 2024</summary>

**[Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](https://arxiv.org/abs/2405.21060v1)**

**Авторы:** Tri Dao и соавторы. **Первая публикация:** 2024-05-31. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** State Space Duality связывает structured SSM с представлением attention через структурированные матрицы. Новый core Mamba-2 ускоряет вычисления относительно Mamba примерно в 2–8 раз в экспериментах авторов и улучшает практическую пригодность SSM.

**Условия и границы.** 2–8× относится к core и условиям измерений, а не любой end-to-end модели. Связь операторов математическая; она не делает их способности тождественными. Сильные практические модели могут комбинировать SSD и обычный attention.

**Читать рядом:** [Mamba](#t49) · [Gated DeltaNet](#t51) · [Раздел](#alternatives).

</details>

<a name="t51"></a>

<details>
<summary><strong>T51 · Gated DeltaNet</strong> · 2024</summary>

**[Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464v3)**

**Авторы:** Songlin Yang и соавторы. **Первая публикация:** 2024-12-09. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Комбинация gating и delta rule улучшает управление рекуррентной памятью: состояние может не только затухать, но и адресно обновляться. Авторы сравнивают чистые и гибридные варианты с Mamba2 и другими эффективными последовательностными моделями.

**Условия и границы.** Качество гибрида нельзя приписать одной recurrent компоненте. Смотреть пропорции full-attention слоёв, длительность обучения и задачи на recall. Линейный recurrent шаг не устраняет компромисс между размером состояния и точностью хранения.

**Читать рядом:** [Mamba-2 / SSD](#t50) · [mHC · версия 2026](#t52) · [Раздел](#alternatives).

</details>

<a name="t52"></a>

<details>
<summary><strong>T52 · mHC · версия 2026</strong> · 2025</summary>

**[mHC: Manifold-Constrained Hyper-Connections](https://arxiv.org/abs/2512.24880v2)**

**Авторы:** Zhenda Xie и соавторы. **Первая публикация:** 2025-12-31. **Редакция:** v2.

**Охват проверки:** Выборочно: §4.3: overhead; §5.1–5.3: 27B и таблица 4.

**Вклад и результат.** Расширенный residual stream ограничивается специальным manifold, чтобы сохранять устойчивую передачу сигнала. В 27B опыте mHC улучшает MMLU 59,0→63,4 и GSM8K 46,7→53,8 относительно baseline. Авторы оценивают дополнительное время около 6,7% при expansion n=4 с оптимизированными kernels.

**Условия и границы.** Это изменение межблочных связей, совместимое с другими архитектурными решениями, а не новый routing MoE. Надбавка времени зависит от реализации. Первая версия — 31 декабря 2025; здесь v2 от 5 января 2026.

**Читать рядом:** [Gated DeltaNet](#t51) · [LLaDA](#t53) · [Раздел](#alternatives).

</details>

<a name="t53"></a>

<details>
<summary><strong>T53 · LLaDA</strong> · 2025</summary>

**[Large Language Diffusion Models](https://arxiv.org/abs/2502.09992v3)**

**Авторы:** Shen Nie и соавторы. **Первая публикация:** 2025-02-14. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Masked diffusion language model обучается с нуля, включая 8B масштаб. В отличие от next-token предсказания, модель восстанавливает случайно скрытые токены; после SFT демонстрируются instruction-following и сильные результаты ряда задач.

**Условия и границы.** Двунаправленная реконструкция, авторегрессионный likelihood и число decoding steps требуют аккуратного сравнения. Качество instruct не является чистой оценкой pretraining. Параллельная генерация не гарантирует меньше FLOPs или меньшую задержку при любой настройке.

**Читать рядом:** [mHC · версия 2026](#t52) · [Compute gap diffusion / AR · 2026](#t54) · [Раздел](#alternatives).

</details>

<a name="t54"></a>

<details>
<summary><strong>T54 · Compute gap diffusion / AR · 2026</strong> · 2026</summary>

**[Revisiting the 16x Pretraining Compute Gap between Diffusion and Autoregressive Language Models](https://arxiv.org/abs/2610.17590v2)**

**Авторы:** Guanghan Wang и соавторы. **Первая публикация:** 2026-10-13. **Редакция:** v2.

**Охват проверки:** Выборочно: §6: выводы, ограничения fit, seed и sampler.

**Вклад и результат.** Около 1 700 моделей и десять вариантов пересматривают тезис о 16× train compute. Exact likelihood даёт 12,8×; block diffusion с encoder–decoder — 7,8× при block 32, 4,6× при 8 и 3,0× при 4 в исследованной постановке.

**Условия и границы.** Использован один seed, общий набор learning-rate/batch настроек и локальные scaling fits. Likelihood зависит от правила раскрытия масок. Уменьшение блока меняет степень параллельности; эти множители не описывают непосредственно wall-clock или качество на любой задаче.

**Читать рядом:** [LLaDA](#t53) · [RWKV](#t55) · [Раздел](#alternatives).

</details>

<a name="t55"></a>

<details>
<summary><strong>T55 · RWKV</strong> · 2023</summary>

**[RWKV: Reinventing RNNs for the Transformer Era](https://arxiv.org/abs/2305.13048v2)**

**Авторы:** Bo Peng и соавторы. **Первая публикация:** 2023-05-22. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Receptance Weighted Key Value сочетает параллелизуемое обучение с рекуррентным inference. Исходная работа масштабируется до 14B и сравнивает языковое моделирование с Transformers близкого размера.

**Условия и границы.** Карточка относится к исходной статье, а не всем последующим поколениям RWKV. Постоянная по длине память recurrent state не означает независимую от длины стоимость всего ответа. Дальнее копирование и точный retrieval проверять отдельно.

**Читать рядом:** [Compute gap diffusion / AR · 2026](#t54) · [Раздел](#alternatives).

</details>

<a name="t73"></a>

<details>
<summary><strong>T73 · RMSNorm</strong> · 2019</summary>

**[Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467v1)**

**Авторы:** Biao Zhang и соавторы. **Первая публикация:** 2019-10-16. **Редакция:** v1.

**Охват проверки:** Выборочно: таблица 1: invariance; abstract: задачи и running time · [HTML-текст](https://arxiv.org/html/1910.07467v1).

**Вклад и результат.** Нормализация по root mean square сохраняет инвариантность к масштабу, отказавшись от вычитания среднего, характерного для LayerNorm. Авторы показывают сопоставимое качество на нескольких архитектурах и задачах при меньших затратах; в исходных экспериментах снижение running time составляет 7–64%.

**Условия и границы.** Диапазон времени относится к разным моделям и задачам, включая RNN, а не к гарантированному ускорению большой LLM. Таблица 1 явно различает invariance RMSNorm и LayerNorm: это не полностью эквивалентные операции. Читать как источник одного из базовых компонентов Transformer.

**Читать рядом:** [Transformer](#t01) · [SwiGLU и GEGLU](#t74) · [Исходная LLaMA](#t78) · [Раздел](#alternatives).

</details>

<a name="t74"></a>

<details>
<summary><strong>T74 · SwiGLU и GEGLU</strong> · 2020</summary>

**[GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202v1)**

**Авторы:** Noam Shazeer. **Первая публикация:** 2020-02-12. **Редакция:** v1.

**Охват проверки:** Выборочно: описание matched parameter/compute setup и таблица 1 · [HTML-текст](https://arxiv.org/html/2002.05202v1).

**Вклад и результат.** GLU-подобные feed-forward блоки сравниваются с ReLU/GELU при согласованных параметрах и вычислениях. В таблице 1 после 524 288 шагов held-out log-perplexity составляет 1,677 для ReLU, 1,633 для GEGLU и 1,636 для SwiGLU. Это объясняет интерес к gated FFN независимо от MoE.

**Условия и границы.** В GLU три матрицы вместо двух, поэтому автор уменьшает внутреннюю ширину FFN. Сравнение без этой поправки изменило бы compute budget. Исходная задача — span reconstruction в text-to-text модели, а не controlled benchmark современных decoder-only LLM на всех масштабах.

**Читать рядом:** [Transformer](#t01) · [RMSNorm](#t73) · [Исходная LLaMA](#t78) · [Раздел](#alternatives).

</details>

<a name="t87"></a>

<details>
<summary><strong>T87 · RETRO: retrieval при предобучении</strong> · 2021</summary>

**[Improving language models by retrieving from trillions of tokens](https://arxiv.org/abs/2112.04426v3)**

**Авторы:** Sebastian Borgeaud и соавторы. **Первая публикация:** 2021-12-08. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Retrieval-Enhanced Transformer обучается обращаться к найденным текстовым chunks через encoder и chunked cross-attention. С базой на 2T токенов авторы получают качество языкового моделирования на The Pile, сопоставимое с GPT-3/Jurassic-1 при примерно в 25 раз меньшем числе параметров.

**Условия и границы.** Сэкономленные model parameters не учитывают объём внешней базы, её индекс, retriever и retrieval latency. Это архитектура с retrieval, участвующим в обучении, а не только добавление документов в prompt готовой модели. QA после fine-tuning — отдельный результат от исходного language modeling.

**Читать рядом:** [GPT-3](#t02) · [Chinchilla](#t04) · [Llama 3](#t64) · [Раздел](#alternatives).

</details>

<a name="training"></a>

### 07 · Распределённое обучение

**12 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t56"></a>

<details>
<summary><strong>T56 · Megatron-LM</strong> · 2019</summary>

**[Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053v4)**

**Авторы:** Mohammad Shoeybi и соавторы. **Первая публикация:** 2019-09-17. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Простой tensor model parallelism внутри Transformer позволяет обучать многомиллиардные модели, которые не помещаются на один GPU. Работа показывает, как разделять матричные операции слоя с ограниченным числом дополнительных коммуникаций.

**Условия и границы.** Модельный параллелизм требует подходящего interconnect. Эта статья — исходный метод; современный Megatron-Core содержит гораздо больше возможностей. Результаты старого оборудования полезны для понимания схемы, но не как текущий throughput baseline.

**Читать рядом:** [ZeRO](#t57) · [Раздел](#training).

</details>

<a name="t57"></a>

<details>
<summary><strong>T57 · ZeRO</strong> · 2019</summary>

**[ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/abs/1910.02054v3)**

**Авторы:** Samyam Rajbhandari и соавторы. **Первая публикация:** 2019-10-04. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Избыточное хранение состояний оптимизатора, градиентов и параметров между data-parallel workers устраняется поэтапным шардированием. Это расширяет доступный размер модели без полного копирования всех training states на каждом ускорителе.

**Условия и границы.** Разные стадии ZeRO имеют разные требования к памяти и коммуникациям. Снижение памяти не означает пропорционального ускорения. CPU/NVMe offload — отдельные решения и дополнительные bottlenecks, их нельзя автоматически приписать исходному методу.

**Читать рядом:** [Megatron-LM](#t56) · [Megatron · 3D parallelism](#t58) · [Раздел](#training).

</details>

<a name="t58"></a>

<details>
<summary><strong>T58 · Megatron · 3D parallelism</strong> · 2021</summary>

**[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473v5)**

**Авторы:** Deepak Narayanan и соавторы. **Первая публикация:** 2021-04-09. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Tensor, pipeline и data parallelism объединяются для крупных GPU clusters. Работа объясняет совместное планирование схем и издержки коммуникаций; это одна из основных опор современного distributed pretraining.

**Условия и границы.** Выбирать степени параллелизма нужно вместе с batch, памятью, topology и microbatches. Больше GPU не обязательно означает выше efficiency. Приведённые конфигурации не являются оптимальными настройками любого кластера.

**Читать рядом:** [GPipe](#t83) · [Ring Attention](#t84) · [DeepSpeed Ulysses](#t85) · [ZeRO](#t57) · [Меньше activation recomputation](#t59) · [Раздел](#training).

</details>

<a name="t59"></a>

<details>
<summary><strong>T59 · Меньше activation recomputation</strong> · 2022</summary>

**[Reducing Activation Recomputation in Large Transformer Models](https://arxiv.org/abs/2205.05198v1)**

**Авторы:** Vijay Korthikanti и соавторы. **Первая публикация:** 2022-05-10. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Selective recomputation и sequence parallelism уменьшают память activations и лишний backward compute. Авторы показывают, что необязательно пересчитывать каждый Transformer block полностью, чтобы уложиться в GPU memory.

**Условия и границы.** Результат зависит от того, какие activations занимают память и как устроен parallelism. Экономию состояния оптимизатора и activations считать отдельно. Recompute меняет число выполненных FLOPs, поэтому MFU/HFU и время сравнивать с явным определением метрики.

**Читать рядом:** [Megatron · 3D parallelism](#t58) · [Zero Bubble Pipeline](#t60) · [Раздел](#training).

</details>

<a name="t60"></a>

<details>
<summary><strong>T60 · Zero Bubble Pipeline</strong> · 2023</summary>

**[Zero Bubble Pipeline Parallelism](https://arxiv.org/abs/2401.10241v1)**

**Авторы:** Penghui Qi и соавторы. **Первая публикация:** 2023-11-30. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Backward разделяется на вычисление input gradients и weight gradients; независимые части заполняют простой pipeline. В arXiv v1 авторы сообщают до +23% throughput к 1F1B при близком лимите памяти, до +31% при ослабленном.

**Условия и границы.** Название не гарантирует нулевые bubbles для произвольного расписания и hardware. В ICLR версии заголовок и опубликованные числа отличаются: нужно цитировать выбранную версию. Здесь зафиксирован arXiv v1, а не смешаны результаты разных редакций.

**Читать рядом:** [Меньше activation recomputation](#t59) · [Muon в большом обучении](#t61) · [Раздел](#training).

</details>

<a name="t61"></a>

<details>
<summary><strong>T61 · Muon в большом обучении</strong> · 2025</summary>

**[Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982v1)**

**Авторы:** Jingyuan Liu и соавторы. **Первая публикация:** 2025-02-24. **Редакция:** v1.

**Охват проверки:** Выборочно: §2.2 и §3.2: weight decay, update RMS, scaling fits.

**Вклад и результат.** Матричная ортогонализация updates дополняется weight decay и согласованным масштабом RMS. В dense scaling опытах примерно 399M–1.5B fitted curve даёт качество AdamW при около 52% его train FLOPs. Дополнительно опубликована MoE Moonlight 16B.

**Условия и границы.** Это отношение вычислений до сопоставимого loss в конкретных scaling fits, а не гарантированные 2× wall-clock. Важны сильный AdamW baseline, стоимость Newton–Schulz и распределённая реализация. Оптимизаторы для embeddings и остальных параметров могут различаться.

**Читать рядом:** [AdamW: decoupled weight decay](#t75) · [Zero Bubble Pipeline](#t60) · [TorchTitan](#t62) · [Раздел](#training).

</details>

<a name="t62"></a>

<details>
<summary><strong>T62 · TorchTitan</strong> · 2024</summary>

**[TorchTitan: One-stop PyTorch native solution for production ready LLM pre-training](https://arxiv.org/abs/2410.06511v3)**

**Авторы:** Wanchao Liang и соавторы. **Первая публикация:** 2024-10-09. **Редакция:** v3.

**Охват проверки:** Выборочно: §3: таблица 2, 8B/128 H100 и другие конфигурации.

**Вклад и результат.** PyTorch-native стек объединяет FSDP, tensor/pipeline/context parallelism, compilation, Float8 и distributed checkpoints. В опыте Llama 3.1 8B на 128 H100 throughput растёт с 5645 до 9319 tokens/s/GPU после compile+Float8, то есть +65,08%.

**Условия и границы.** Для 70B и 405B приведены другие приросты и конфигурации. Их нельзя перемножать или объявлять универсальным ускорением. Статья фиксирует версию 2025; актуальный репозиторий развивается отдельно и может иметь иной набор функций.

**Читать рядом:** [Muon в большом обучении](#t61) · [Olmo-core 3 · 2026](#t63) · [Раздел](#training).

</details>

<a name="t63"></a>

<details>
<summary><strong>T63 · Olmo-core 3 · 2026</strong> · 2026</summary>

**[Introducing Olmo-core 3: Open, scalable training infrastructure for large MoEs](https://allenai.org/blog/olmocore3)**

**Авторы:** Ai2. **Первая публикация:** 2026-10-01. **Редакция:** официальный релиз · 2026-10-01.

**Охват проверки:** Официальный релиз.

**Вклад и результат.** Переработанный MoE-стек сохраняет experts на GPU и маршрутизирует к ним tokens. В контролируемом опыте переход от 8 к 128 experts при четырёх active и около 3.2B active параметров увеличивает total 4.6B→47B, снижая throughput менее чем на 5%.

**Условия и границы.** Это официальный systems release от 1 октября 2026, а не независимый benchmark. Отдельный MXFP8 опыт на четырёх B300 даёт около +21% throughput к BF16 при равномерной нагрузке экспертов. Не переносить его напрямую на любой routing или interconnect.

**Читать рядом:** [TorchTitan](#t62) · [Раздел](#training).

</details>

<a name="t75"></a>

<details>
<summary><strong>T75 · AdamW: decoupled weight decay</strong> · 2017</summary>

**[Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101v3)**

**Авторы:** Ilya Loshchilov и соавторы. **Первая публикация:** 2017-11-14. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Работа показывает, что L2-регуляризация loss и weight decay перестают быть эквивалентны при адаптивном оптимизаторе вроде Adam. Decoupled decay отделяет сжатие весов от градиентного update; в исходных экспериментах улучшается generalization и удобнее настраиваются параметры регуляризации.

**Условия и границы.** Основные эмпирические результаты относятся к image classification, не к предобучению LLM. Статья объясняет различие алгоритмов, но не задаёт универсальный weight decay для любого корпуса, batch или schedule. Числа из современного рецепта нельзя приписывать этой исходной работе.

**Читать рядом:** [Muon в большом обучении](#t61) · [MIR и SoftQ · 2026](#t09) · [μP и μTransfer](#t10) · [Раздел](#training).

</details>

<a name="t83"></a>

<details>
<summary><strong>T83 · GPipe</strong> · 2018</summary>

**[GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism](https://arxiv.org/abs/1811.06965v5)**

**Авторы:** Yanping Huang и соавторы. **Первая публикация:** 2018-11-16. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Pipeline parallelism разбивает последовательность слоёв между ускорителями и использует microbatches, чтобы одновременно обрабатывать разные части большого batch. Среди демонстраций — Transformer на 6B параметров и 128 слоёв для многоязычного перевода и крупная модель изображений.

**Условия и границы.** Почти линейное ускорение в выбранных конфигурациях не гарантирует его для любого разбиения: важны баланс stages, microbatches и память activations. Это исходная работа о pipeline, предшествующая современным расписаниям 1F1B и Zero Bubble.

**Читать рядом:** [Megatron-LM](#t56) · [Megatron · 3D parallelism](#t58) · [Zero Bubble Pipeline](#t60) · [Раздел](#training).

</details>

<a name="t84"></a>

<details>
<summary><strong>T84 · Ring Attention</strong> · 2023</summary>

**[Ring Attention with Blockwise Transformers for Near-Infinite Context](https://arxiv.org/abs/2310.01889v4)**

**Авторы:** Hao Liu и соавторы. **Первая публикация:** 2023-10-03. **Редакция:** v4.

**Охват проверки:** Выборочно: §2–3: blockwise attention, кольцо, условия перекрытия коммуникаций · [HTML-текст](https://arxiv.org/html/2310.01889v4).

**Вклад и результат.** Query blocks распределяются по устройствам, а K/V blocks циркулируют по кольцу. Attention вычисляется блоками без изменения dense operator; пересылки перекрываются вычислениями. Это позволяет увеличивать помещающийся контекст вместе с числом устройств, преодолевая память одной GPU/TPU.

**Условия и границы.** Перекрытие скрывает коммуникации, только если block compute занимает достаточно времени относительно передачи. «Near-infinite» в заголовке не означает бесплатный контекст или линейный общий dense-attention FLOP budget. Системную поддержку длины нужно отделять от качества retrieval и reasoning.

**Читать рядом:** [FlashAttention](#t32) · [DeepSpeed Ulysses](#t85) · [Lost in the Middle](#t95) · [Раздел](#training).

</details>

<a name="t85"></a>

<details>
<summary><strong>T85 · DeepSpeed Ulysses</strong> · 2023</summary>

**[DeepSpeed Ulysses: System Optimizations for Enabling Training of Extreme Long Sequence Transformer Models](https://arxiv.org/abs/2309.14509v2)**

**Авторы:** Sam Ade Jacobs и соавторы. **Первая публикация:** 2023-09-25. **Редакция:** v2.

**Охват проверки:** Выборочно: §3.1–3.2: sequence/head redistribution и communication analysis; evaluation setup · [HTML-текст](https://arxiv.org/html/2309.14509v2).

**Вклад и результат.** Sequence partitioning совмещается с all-to-all: перед attention каждый GPU получает полную последовательность для своей части heads, после attention данные снова распределяются по sequence. Оценка до 256 A100 включает dense/sparse attention, масштабирование и convergence.

**Условия и границы.** Постоянство communication volume в теоретическом анализе относится к совместному пропорциональному увеличению длины и устройств. Это не нулевой network traffic. Деление по heads и свойства collective operations ограничивают удобные конфигурации; способ отличается от циркуляции K/V в Ring Attention.

**Читать рядом:** [Ring Attention](#t84) · [Megatron · 3D parallelism](#t58) · [TorchTitan](#t62) · [Раздел](#training).

</details>

<a name="reports"></a>

### 08 · Открытые отчёты и обзоры

**14 работ** · [Карта](#atlas) · [Начало](#top)

<a name="t64"></a>

<details>
<summary><strong>T64 · Llama 3</strong> · 2024</summary>

**[The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783v3)**

**Авторы:** Aaron Grattafiori и соавторы. **Первая публикация:** 2024-07-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Большой technical report семейства dense моделей, включая 405B: данные, архитектура, инфраструктура, оценка и post-training рассматриваются в одной системе. Полезен как пример того, сколько взаимосвязанных решений скрывается за словом «предобучение».

**Условия и границы.** Полный исходный корпус не опубликован. Open weights не равны воспроизводимому data pipeline. В этом сборнике проверен abstract и паспорт; отдельные точные показатели из таблиц не пересказываются без чтения соответствующих разделов.

**Читать рядом:** [OLMo](#t65) · [Раздел](#reports).

</details>

<a name="t65"></a>

<details>
<summary><strong>T65 · OLMo</strong> · 2024</summary>

**[OLMo: Accelerating the Science of Language Models](https://arxiv.org/abs/2402.00838v4)**

**Авторы:** Dirk Groeneveld и соавторы. **Первая публикация:** 2024-02-01. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Открытые модели и артефакты возвращают исследователям доступ к данным, training code, логам и процессу построения LLM. Работа полезна как исходная точка научно исследуемого предобучения, а не только релиз готового checkpoint.

**Условия и границы.** Открытость нужно проверять по конкретному релизу и стадиям. Оригинальный OLMo не описывает автоматически OLMo 2, Olmo 3 или поздние hybrid модели. Качество сравнивать в контексте даты и выбранной evaluation suite.

**Читать рядом:** [Llama 3](#t64) · [OLMo 2](#t66) · [Раздел](#reports).

</details>

<a name="t66"></a>

<details>
<summary><strong>T66 · OLMo 2</strong> · 2024</summary>

**[2 OLMo 2 Furious](https://arxiv.org/abs/2501.00656v3)**

**Авторы:** Team OLMo и соавторы. **Первая публикация:** 2024-12-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Семейство dense 7B, 13B и 32B с открытыми данными, рецептами, логами и тысячами промежуточных checkpoints. Авторы фокусируются на стабильности обучения и эффективности каждого токена, изменяя и архитектуру, и training recipe.

**Условия и границы.** Первичная дата arXiv — 31 декабря 2024, несмотря на ID 2501.00656. Улучшение полного рецепта не изолирует вклад каждого изменения. Для заявлений о конкретных абляциях здесь недостаточно abstract: они требуют отдельного чтения.

**Читать рядом:** [OLMo](#t65) · [Olmo 3](#t67) · [Раздел](#reports).

</details>

<a name="t67"></a>

<details>
<summary><strong>T67 · Olmo 3</strong> · 2025</summary>

**[Olmo 3](https://arxiv.org/abs/2512.13961v2)**

**Авторы:** Team Olmo: Allyson Ettinger и соавторы. **Первая публикация:** 2025-12-15. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Отчёт представляет 7B/32B модели и model flow: связь последовательных стадий, данных, checkpoints и зависимостей. Открытые промежуточные артефакты позволяют изучать, какие свойства появляются на разных этапах обучения.

**Условия и границы.** Карточка фиксирует v2 от 14 апреля 2026; первая публикация — декабрь 2025. Семейство включает post-training, поэтому reasoning/chat результаты нельзя приписать base pretraining. Поздние исправления evaluation в Olmicro также важны при сравнении таблиц.

**Читать рядом:** [OLMo 2](#t66) · [Qwen3](#t68) · [Раздел](#reports).

</details>

<a name="t68"></a>

<details>
<summary><strong>T68 · Qwen3</strong> · 2025</summary>

**[Qwen3 Technical Report](https://arxiv.org/abs/2505.09388v1)**

**Авторы:** An Yang и соавторы. **Первая публикация:** 2025-05-14. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Technical report охватывает dense и MoE модели от 0.6B до 235B, многоязычность и дальнейшее обучение reasoning. Полезен для сопоставления архитектур внутри одного большого семейства и связи масштаба с выбранной стадией обучения.

**Условия и границы.** Гибрид thinking/non-thinking относится к поведению после post-training. Итоговые reasoning benchmarks не измеряют изолированно качество исходного корпуса или MoE. Карточка относится к Qwen3 2025, не к последующим семействам.

**Читать рядом:** [Olmo 3](#t67) · [SmolLM3 · открытый рецепт](#t69) · [Раздел](#reports).

</details>

<a name="t69"></a>

<details>
<summary><strong>T69 · SmolLM3 · открытый рецепт</strong> · 2025</summary>

**[SmolLM3: smol, multilingual, long-context reasoner](https://huggingface.co/blog/smollm3)**

**Авторы:** Elie Bakouch и соавторы · Hugging Face. **Первая публикация:** 2025-07-08. **Редакция:** официальный blueprint · снимок 2026-12-02.

**Охват проверки:** Выборочно: Architecture and training details; Data mixture and training stages.

**Вклад и результат.** Официальный blueprint 3B модели описывает три стадии примерно 11T-токенного pretraining с изменяющимися долями web/code/math. Абляции 3B на 50–100B токенов обосновывают решения; опубликованы архитектура, смесь и training configs.

**Условия и границы.** Разобраны pretraining и architecture sections, не весь релиз. Mid-training, long-context extension и reasoning post-training учитывать отдельно. В основном тексте источника округлённые token counts отличаются между сводкой и стадиями; здесь не выдаётся ложная точность.

**Читать рядом:** [Qwen3](#t68) · [Olmicro · 2026](#t70) · [Раздел](#reports).

</details>

<a name="t70"></a>

<details>
<summary><strong>T70 · Olmicro · 2026</strong> · 2026</summary>

**[Olmicro: Scaling Down to Accelerate the Science of Language Models](https://allenai.org/papers/olmicro)**

**Авторы:** Yashas Samaga и соавторы. **Первая публикация:** 2026-11. **Редакция:** публичный отчёт · снимок 2026-12-02.

**Охват проверки:** Выборочно: abstract; приложение D.2; README: checkpoints и data reproducibility.

**Вклад и результат.** Пять hybrid base моделей 275M–2.7B с Gated DeltaNet/full attention в пропорции 4:1. Отчёт использует бюджет 2 000 токенов на non-embedding параметр и последующие стадии. Релиз содержит промежуточные checkpoints и optimizer states; приложение D.2 разбирает исправления evaluation.

**Условия и границы.** Публичные данные позволяют точнее воспроизводить pretraining, но не гарантируют bitwise identity. README сообщает о 0,18% отличий mid-training данных для двух размеров и другой выборке long-context данных. Название «fully open» не следует трактовать как полную идентичность всех стадий.

**Читать рядом:** [SmolLM3 · открытый рецепт](#t69) · [Pythia](#t71) · [Раздел](#reports).

</details>

<a name="t71"></a>

<details>
<summary><strong>T71 · Pythia</strong> · 2023</summary>

**[Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling](https://arxiv.org/abs/2304.01373v2)**

**Авторы:** Stella Biderman и соавторы. **Первая публикация:** 2023-04-03. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Контролируемый набор из 16 моделей 70M–12B обучен на общедоступных данных в одинаковом порядке; для каждой опубликованы 154 checkpoints и инструменты реконструкции dataloader. Исследуются memorization, частотные эффекты и динамика обучения.

**Условия и границы.** Это исследовательский стенд своего поколения, а не попытка показать максимальный score сегодняшнего small LLM. Контролируемый порядок данных делает сравнения полезнее, но архитектурные и compute различия между размерами всё равно сохраняются.

**Читать рядом:** [Olmicro · 2026](#t70) · [Обзор архитектур MoE · 2026](#t72) · [Раздел](#reports).

</details>

<a name="t72"></a>

<details>
<summary><strong>T72 · Обзор архитектур MoE · 2026</strong> · 2026</summary>

**[The Evolution of Mixture-of-Experts Architectures in Large Language Models: Routing, Topology, Load Balancing, and Expert Parallelism](https://arxiv.org/abs/2608.08650v1)**

**Авторы:** Jiguo Li. **Первая публикация:** 2026-08-09. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Technical survey систематизирует sparse модели по пяти связанным осям: granularity experts, topology, свобода routing, область балансировки и структура исполнения. Полезен как навигация от архитектурной идеи к нагрузке на распределённую систему.

**Условия и границы.** Обзор не является новым controlled benchmark и не подтверждает независимо каждое число из цитируемых моделей. Для результатов возвращаться к первичным статьям; сравнение поколений требует учёта данных, active compute и оборудования.

**Читать рядом:** [Pythia](#t71) · [Раздел](#reports).

</details>

<a name="t76"></a>

<details>
<summary><strong>T76 · T5 и C4</strong> · 2019</summary>

**[Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683v4)**

**Авторы:** Colin Raffel и соавторы. **Первая публикация:** 2019-10-23. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Text-to-text постановка объединяет перевод, классификацию, QA и другие задачи. Систематически сравниваются pretraining objectives, архитектуры, данные и способы переноса; представляется C4. Работа полезна, чтобы понять span corruption, encoder–decoder обучение и происхождение часто используемого веб-корпуса.

**Условия и границы.** Карточка относится к исходному T5, а не всем поздним T5-подобным моделям. Итоговый benchmark после fine-tuning не равен качеству base pretraining. Результаты span corruption нельзя автоматически переносить на causal loss при том же количестве параметров.

**Читать рядом:** [ByT5](#t23) · [LLaDA](#t53) · [SwiGLU и GEGLU](#t74) · [Раздел](#reports).

</details>

<a name="t77"></a>

<details>
<summary><strong>T77 · PaLM и Pathways</strong> · 2022</summary>

**[PaLM: Scaling Language Modeling with Pathways](https://arxiv.org/abs/2204.02311v5)**

**Авторы:** Aakanksha Chowdhery и соавторы. **Первая публикация:** 2022-04-05. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** PaLM масштабирует dense Transformer до 540B параметров на 6144 TPU v4 с системой Pathways. Авторы исследуют few-shot задачи и наблюдают продолжение выигрыша от масштаба, включая многошаговые задачи. Важен совместный взгляд на архитектуру, training infrastructure и оценку.

**Условия и границы.** Результат объединяет размер, данные и систему; это не изолированное доказательство пользы одного компонента. Резкие изменения score на отдельных задачах не устанавливают универсальный порог возникновения способности. Исходный корпус не становится открытым благодаря публикации technical report.

**Читать рядом:** [GPT-3](#t02) · [Chinchilla](#t04) · [Llama 3](#t64) · [Раздел](#reports).

</details>

<a name="t78"></a>

<details>
<summary><strong>T78 · Исходная LLaMA</strong> · 2023</summary>

**[LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971v1)**

**Авторы:** Hugo Touvron и соавторы. **Первая публикация:** 2023-02-27. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Модели 7B–65B обучаются на публично доступных источниках. LLaMA-13B превосходит GPT-3 175B на большинстве рассмотренных benchmarks, а 65B конкурирует с Chinchilla-70B и PaLM-540B. Работа показывает сильный результат относительно небольших моделей при большом token budget.

**Условия и границы.** Публичность источников не равна публикации точного обучающего корпуса и его порядка. Сравнение с GPT-3 не фиксирует одновременно compute, данные и дату рецепта. Релиз 2023 предназначался исследовательскому сообществу; его условия не следует подменять лицензиями следующих поколений Llama.

**Читать рядом:** [Chinchilla](#t04) · [RMSNorm](#t73) · [SwiGLU и GEGLU](#t74) · [Llama 3](#t64) · [Раздел](#reports).

</details>

<a name="t79"></a>

<details>
<summary><strong>T79 · Mistral 7B</strong> · 2023</summary>

**[Mistral 7B](https://arxiv.org/abs/2310.06825v1)**

**Авторы:** Albert Q. Jiang и соавторы. **Первая публикация:** 2023-10-10. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В отчёте Mistral 7B v0.1 grouped-query attention сочетается со sliding-window attention. Модель превосходит Llama 2 13B на всех benchmarks авторской оценки и Llama 1 34B на задачах reasoning, математики и кода. Опубликованы Base и Instruct варианты.

**Условия и границы.** Заявления относятся к набору задач и сравнительным checkpoints 2023 года. Sliding window ограничивает прямую область внимания отдельного слоя, а не гарантирует идеальное использование произвольного контекста. Instruct scores и выигрыш base architecture нужно отделять друг от друга.

**Читать рядом:** [Grouped-Query Attention · GQA](#t31) · [LongRoPE](#t37) · [Mixtral 8×7B](#t42) · [Раздел](#reports).

</details>

<a name="t93"></a>

<details>
<summary><strong>T93 · StarCoder2 и The Stack v2</strong> · 2024</summary>

**[StarCoder 2 and The Stack v2: The Next Generation](https://arxiv.org/abs/2402.19173v1)**

**Авторы:** Anton Lozhkov и соавторы. **Первая публикация:** 2024-02-29. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** На основе Software Heritage и дополнительных источников создаётся The Stack v2; архив охватывает 619 языков программирования. Модели StarCoder2 3B/7B/15B обучаются на 3.3–4.3T токенов. Авторы отмечают сильное качество в том числе на ряде малоресурсных языков и публикуют SWHIDs исходников.

**Условия и границы.** 619 языков архива не означает равномерное покрытие или одинаковую оценку каждого языка. Сравнения зависят от benchmark и задачи: code completion и code reasoning дают разные преимущества. Веса распространяются по OpenRAIL, а сведения о данных и права исходников нужно рассматривать отдельно.

**Читать рядом:** [The Stack](#t92) · [Textbooks Are All You Need · phi-1](#t88) · [Qwen3](#t68) · [Раздел](#reports).

</details>

<a name="libraries"></a>

## Библиотеки и открытые артефакты

Это ссылки на официальные проекты, проверенные 2 декабря 2026. Список поясняет назначение; совместимость версий и воспроизведение training runs здесь не тестировались. Длинные адреса скрыты за названиями.

<details>
<summary><strong>Обучение и parallelism · 6 проектов</strong></summary>

- [Megatron-LM / Megatron-Core](https://github.com/NVIDIA/Megatron-LM) — tensor, pipeline, data и expert parallelism; читать вместе с [Megatron · 3D parallelism](#t58).
- [DeepSpeed](https://github.com/deepspeedai/DeepSpeed) — системы оптимизации памяти и распределённого обучения, включая семейство ZeRO.
- [TorchTitan](https://github.com/pytorch/torchtitan) — PyTorch-native платформа для композиции схем parallelism и training optimizations. [Статья](#t62) фиксирует исследованную конфигурацию, репозиторий — текущее состояние.
- [Olmo-core](https://github.com/allenai/OLMo-core) — PyTorch-компоненты экосистемы OLMo; октябрьский systems release разобран в [Olmo-core 3 · 2026](#t63).
- [Nanotron](https://github.com/huggingface/nanotron) — стек параллельного обучения, использованный в рецепте [SmolLM3 · открытый рецепт](#t69).
- [μP](https://github.com/microsoft/mup) — параметризация и инструменты переноса гиперпараметров; сначала проверить условия [μP и μTransfer](#t10).

</details>

<details>
<summary><strong>Kernels и численная точность · 3 проекта</strong></summary>

- [FlashAttention](https://github.com/Dao-AILab/flash-attention) — реализации exact attention; поколения kernels имеют разные аппаратные требования. Сравнивать со своей версией библиотеки, dtype и формами тензоров.
- [Transformer Engine](https://github.com/NVIDIA/TransformerEngine) — низкая точность и оптимизированные Transformer-компоненты NVIDIA; поддержка форматов зависит от hardware и release.
- [Triton](https://github.com/triton-lang/triton) — язык и compiler для GPU kernels; средство реализации, а не готовый рецепт предобучения.

</details>

<details>
<summary><strong>Данные и токенизация · 4 проекта</strong></summary>

- [Datatrove](https://github.com/huggingface/datatrove) — composable pipelines обработки больших текстовых корпусов; связан с FineWeb.
- [Dolma toolkit](https://github.com/allenai/dolma) — подготовка и инспекция данных OLMo; snapshot данных и версия инструментов фиксируются отдельно.
- [Tokenizers](https://github.com/huggingface/tokenizers) — компоненты обучения и применения tokenizers; сохранять normalizer, pre-tokenizer, decoder и special tokens вместе со словарём.
- [SentencePiece](https://github.com/google/sentencepiece) — обработка сырых строк и subword models; библиотека описана в [SentencePiece](#t22).

</details>

<details>
<summary><strong>Оценка и исследование checkpoints · 5 проектов</strong></summary>

- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness) — оценка языковых моделей; задача включает prompt, scoring, few-shot и revision, а не только имя benchmark.
- [OLMES](https://github.com/allenai/olmes) — воспроизводимые спецификации и инструменты оценки. Для новых отчётов Ai2 смотреть также pinned harness, названный авторами; OLMES, oe-eval и olmo-eval не считать одной неизменной версией.
- [Pythia](https://github.com/EleutherAI/pythia) — модели и checkpoints для анализа training dynamics.
- [OLMoE](https://github.com/allenai/OLMoE) — открытые MoE-артефакты к [OLMoE](#t46).
- [Olmicro](https://github.com/allenai/olmicro) — код обучения, возобновления и оценки небольших hybrid models; опубликованы промежуточные состояния, условия воспроизводимости описаны отдельно.

</details>

<a name="evaluation"></a>

## Как читать результаты и не потерять условия

**Сначала определить, что фиксировали.** Одинаковые параметры, active FLOPs, train tokens, исходный текст, elapsed time и деньги — разные ограничения. Например, [CoBPE · 2026](#t26) показывает больше raw text при том же token budget, а [Muon в большом обучении](#t61) сравнивает compute до заданного loss по fitted curves.

**Разделять уровни ускорения.** Kernel TFLOP/s, tokens/s/GPU и время до целевого качества отвечают на разные вопросы. [FlashAttention-4 · 2026](#t36) — пример kernel benchmark; [TorchTitan](#t62) — training-system comparison; [Chinchilla](#t04) — сравнение распределения train compute. В отчёте [DeepSeek-V3](#t44) отдельно указаны расходы предобучения, расширения контекста и post-training.

**Фиксировать оценку.** Tokenizer, BOS/EOS, prompt format, stop sequences, sampling и число shots способны менять score без изменения весов. В [Olmicro · 2026](#t70) приложение D.2 показывает исправления таких ошибок и повторную оценку моделей. Поэтому две таблицы с одинаковым названием benchmark могут быть несопоставимы.

**Открытость проверять по артефактам.** Для исследования процесса нужны не только веса, но и snapshot корпуса, порядок данных, checkpoints, optimizer/scheduler и версии evaluation. [Pythia](#t71), [OLMo](#t65) и [OLMo 2](#t66) полезны именно доступом к траектории обучения. Доступность файлов сама по себе не является независимым воспроизведением.

<a name="bridge"></a>

## Связь с post-training

Base pretraining формирует языковые и предметные способности; дальнейшие стадии меняют способы их применения, формат ответов и оптимизируемое поведение. Граница на практике неодинакова: domain-adaptive training, annealing, instruction-like data в финальной смеси и long-context extension могут называться mid-training или continued pretraining. Важнее смотреть objective, данные и исходный checkpoint, чем только название стадии.

При чтении [Qwen3](#t68), [Olmo 3](#t67), [SmolLM3 · открытый рецепт](#t69) и [DeepSeek-V4 · 2026](#t45) нужно отдельно смотреть результаты Base и финальных reasoning/chat моделей. Разбор SFT, preference optimization, RLVR и reward models продолжает [сборник Post-training LLMs](LLM_posttraining_research.md).

<a name="reference"></a>

## Справочник читателя

[Открыть понятия и формулы](src/LLM_pretraining_architectures_research/reference.md): causal loss, scaling laws, FLOPs, tokenization metrics, dense/sparse attention, MoE, параллелизм, память обучения и различия метрик скорости. Формулы оформлены GitHub-блоками `math`; основной каталог сохраняет формат сборника статей.

<a name="sources"></a>

## Источники и пределы проверки

- **[Реестр 96 карточек](src/LLM_pretraining_architectures_research/sources.json)** — идентификатор, авторы, первая дата, версия, источник, тема, охват и проверенные разделы.
- **[Заметки проверки](src/LLM_pretraining_architectures_research/verification-notes.md)** — как отбирались источники, какие разделы прочитаны, неоднозначности дат и результатов.
- Все исследования описаны по первичным статьям и официальным отчётам. Обзор MoE помечен как вторичный научный источник; его пересказ не заменяет проверку цитируемой работы.
- Статус arXiv не равен рецензированию. Независимые запуски, аудит происхождения каждого документа и проверка лицензий всех исходных корпусов не выполнены.
- У web-отчётов без нумерованной версии зафиксирована дата доступа. Новые публикации и изменённые репозитории могут потребовать пересмотра карточек.

[Карта тем](#atlas) · [Начало](#top) · [README](README.md)
