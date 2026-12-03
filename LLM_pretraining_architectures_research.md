<a name="top"></a>

[![Предобучение и архитектуры — открыть карту тем](src/LLM_pretraining_architectures_research/cover.svg)](#atlas)

# Предобучение LLM и архитектуры · Атлас исследований

**Данные · масштаб · токенизация · вычисления · открытая наука**

**Обновлено: 3 декабря 2026 · 142 карточки · работы 2015–2026 · 8 тем · 38 корпусов · 30 ресурсов**

Сборник статей, технических отчётов и открытых рецептов о том, как строят базовые языковые модели: от выбора корпуса и единицы текста до архитектуры и обучения на кластере. У каждой работы — вклад, результаты авторов, условия сравнения и ограничения. Отдельный [практический синтез](#training-recipe) связывает источники с выбором задачи, данных и ресурсов. Это тематическая коллекция; она не претендует на исчерпывающий список всех моделей и публикаций.

[Карта тем](#atlas) · [Найти по задаче](#task-finder) · [По годам](#by-year) · [Навигация по сборнику](#catalog-tools) · [Практический рецепт](#training-recipe) · [Frontier training](#frontier-training) · [Looped transformers](#looped-transformers) · [Работы 2025–2026](#recent-2025-2026) · [По вопросу](#routes) · [Датасеты](#datasets) · [Hugging Face и практика](#practical-resources) · [Библиотеки](#libraries) · [Понятия и формулы](src/LLM_pretraining_architectures_research/reference.md)

<details>
<summary><strong>Навигация по всему сборнику</strong></summary>

- **Начало:** [введение](#introduction), [карта тем](#atlas), [маршруты чтения](#routes), [свежее в 2026](#latest).
- **Практический синтез:** [рецепт по задаче](#training-recipe), [память](#recipe-memory), [GPU и время](#recipe-compute), [100B–2T модели](#recipe-large), [frontier: известное и неизвестное](#frontier-training), [пилот](#recipe-pilot), [готовые маршруты](#recipe-scenarios).
- **Первые четыре темы:** [масштаб](#scaling), [данные](#data), [токенизация](#tokenization), [attention](#attention).
- **Следующие четыре:** [MoE](#moe), [альтернативные архитектуры](#alternatives), [распределённое обучение](#training), [отчёты и обзоры](#reports).
- **Ресурсы:** [каталог 38 корпусов](#datasets), [30 практических ресурсов](#practical-resources), [библиотеки](#libraries), [оценка и воспроизводимость](#evaluation), [связь с post-training](#bridge).
- **Приложения:** [справочник](#reference), [проверка источников](#sources), [машиночитаемый реестр](src/LLM_pretraining_architectures_research/sources.json).

</details>

> [!NOTE]
> **Охват чтения:** 68 карточек — выборочное чтение указанных разделов; 69 — метаданные и abstract; 2 — официальные релизы; 2 — официальные карточки моделей; 1 — abstract и официальный README. Полное чтение всех статей и приложений и независимое воспроизведение не выполнены. Числа ниже — результаты авторов, не результаты собственных запусков.

<a name="introduction"></a>

## Введение · из чего складывается базовая модель

В типичном autoregressive pretraining модель учится предсказывать следующий токен в больших массивах текста. Корпус задаёт распределение опыта, tokenizer — единицу предсказания, архитектура — способ хранить и преобразовывать контекст, а система обучения — достижимые масштаб и цену. Улучшение одного компонента часто меняет условия сравнения остальных: более плотная токенизация, например, увеличивает объём исходного текста при том же количестве токенов. Исходные точки — [GPT-3](#t02) и [Chinchilla](#t04); конкретная современная абляция — [CoBPE · 2026](#t26).

В каталоге разделены **архитектурные идеи**, **контролируемые эксперименты**, **корпуса**, **systems papers** и **отчёты моделей**. Маленькая абляция лучше изолирует причину, а большой technical report показывает работающую комбинацию. Ни размер модели, ни дата выпуска сами по себе не делают один тип свидетельства сильнее другого.

**Граница темы:** continued pretraining, mid-training и расширение контекста включены там, где они объясняют устройство базовой модели. SFT, preference optimization и RL подробно собраны в [Post-training LLMs](LLM_posttraining_research.md). Формальные доказательства и математические агенты — в [отдельном атласе](AI_Formal_Math_research.md).

<a name="atlas"></a>

## Карта тем

Вся площадь каждой плитки — ссылка на соответствующий раздел. В каждой теме работы идут от новых к старым по первой публикации; номера и ссылки сохранены. Внутри раздела можно раскрыть отдельную работу или открыть её первоисточник по полному названию.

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

<p>
<a href="#datasets" title="Открыть: Датасеты"><img src="src/LLM_pretraining_architectures_research/topics/datasets.svg" width="49%" alt="38 корпусов для предобучения — открыть каталог"></a>
<a href="#practical-resources" title="Открыть: Hugging Face и практика"><img src="src/LLM_pretraining_architectures_research/topics/practice.svg" width="49%" alt="30 практических ресурсов — открыть раздел"></a>
</p>

<p>
<a href="#training-recipe" title="Открыть практический рецепт обучения"><img src="src/LLM_pretraining_architectures_research/topics/recipe.svg" width="100%" alt="Практический рецепт обучения — задачи, память, GPU, сроки и проверка качества"></a>
</p>

<details>
<summary><strong>Текстовая карта и список всех работ</strong></summary>

**[Масштаб и законы обучения](#scaling)**

[2026-06-05 · MIR и SoftQ · 2026](#t09) · [2026-05-12 · Повторение данных в смеси · 2026](#t08) · [2026-02-10 · NCPL · прогноз по полной конфигурации](#t129) · [2024-06-27 · Почему Kaplan и Chinchilla расходятся](#t86) · [2024-04-30 · Multi-token Prediction](#t90) · [2024-04-09 · MiniCPM и Warmup–Stable–Decay](#t91) · [2024-03-25 · Data Mixing Laws](#t07) · [2023-12-31 · Beyond Chinchilla](#t06) · [2023-05-25 · Когда данные заканчиваются](#t05) · [2022-03-29 · Chinchilla](#t04) · [2022-03-07 · μP и μTransfer](#t10) · [2020-05-28 · GPT-3](#t02) · [2020-01-23 · Scaling laws · Kaplan](#t03) · [2017-06-12 · Transformer](#t01)

**[Данные и смеси](#data)**

[2026-11-24 · DAiSy · отбор данных во время обучения](#t99) · [2026-09-26 · Lev · разнообразие вместо одного quality score](#t100) · [2026-03 · Curriculum learning · порядок данных](#t104) · [2026-01-31 · DeMix · поиск смеси через model merging](#t128) · [2026-01-03 · Contamination · почему проверки Base недостаточно](#t130) · [2025-09-07 · FinePDFs · официальный релиз корпуса](#t116) · [2025-08-20 · Nemotron-CC-Math · сохранять формулы при extraction](#t113) · [2025-06-26 · FineWeb2](#t15) · [2025-04-03 · MegaMath · веб, код и синтетика](#t112) · [2025-02-27 · Mixtera](#t20) · [2024-12-23 · Data-Juicer 2.0 · система подготовки данных](#t133) · [2024-07-01 · RegMix](#t18) · [2024-06-25 · FineWeb и FineWeb-Edu](#t14) · [2024-06-17 · DataComp-LM · DCLM](#t16) · [2024-01-31 · Dolma](#t12) · [2023-08-23 · D4: deduplication и diversity](#t96) · [2023-06-20 · Textbooks Are All You Need · phi-1](#t88) · [2023-06-01 · RefinedWeb](#t13) · [2023-05-17 · DoReMi](#t17) · [2023-05-12 · TinyStories](#t89) · [2022-11-20 · The Stack](#t92) · [2021-07-14 · Deduplicating Training Data](#t19) · [2020-12-31 · The Pile](#t11)

**[Токенизация и байты](#tokenization)**

[2026-11-20 · Alignment without Transfer · 2026](#t28) · [2026-10-15 · Как оценивать tokenizer · 2026](#t27) · [2026-10-04 · CoBPE · 2026](#t26) · [2025-03-17 · SuperBPE](#t25) · [2024-12-13 · Byte Latent Transformer · BLT](#t24) · [2021-05-28 · ByT5](#t23) · [2018-08-19 · SentencePiece](#t22) · [2015-08-31 · BPE для нейросетевого NLP](#t21)

**[Attention и длинный контекст](#attention)**

[2026-03-05 · FlashAttention-4 · 2026](#t36) · [2025-05-10 · Gated Attention · нелинейность после SDPA](#t110) · [2025-02-16 · Native Sparse Attention · NSA](#t35) · [2024-07-11 · FlashAttention-3](#t34) · [2024-02-21 · LongRoPE](#t37) · [2023-08-31 · YaRN · редакция 2026](#t94) · [2023-07-17 · FlashAttention-2](#t33) · [2023-07-06 · Lost in the Middle](#t95) · [2023-05-22 · Grouped-Query Attention · GQA](#t31) · [2022-05-27 · FlashAttention](#t32) · [2021-08-27 · ALiBi](#t30) · [2021-04-20 · RoPE / RoFormer](#t29)

**[Mixture-of-Experts](#moe)**

[2026-09-17 · DeepSeek-V4.1-Flash · CED и сжатие KV](#t121) · [2026-04-26 · DeepSeek-V4 · 2026](#t45) · [2026-01-26 · LatentMoE · эксперты в меньшем пространстве](#t105) · [2024-12-27 · DeepSeek-V3](#t44) · [2024-09-03 · OLMoE](#t46) · [2024-05-07 · DeepSeek-V2 и MLA](#t80) · [2024-01-11 · DeepSeekMoE](#t43) · [2024-01-08 · Mixtral 8×7B](#t42) · [2022-11-29 · MegaBlocks: dropless MoE](#t82) · [2022-02-17 · ST-MoE](#t41) · [2021-12-13 · GLaM](#t81) · [2021-01-11 · Switch Transformers](#t40) · [2020-06-30 · GShard](#t39) · [2017-01-23 · Sparsely-Gated MoE](#t38)

**[Блоки и альтернативные архитектуры](#alternatives)**

[2026-11-03 · ARLoop · attention residuals для looped LLM](#t142) · [2026-11-02 · Архитектура зависит от домена данных](#t102) · [2026-10-13 · Compute gap diffusion / AR · 2026](#t54) · [2026-09-29 · LIFT · передача латентного состояния между токенами](#t103) · [2026-09-01 · SMELT · looping при согласованных бюджетах](#t141) · [2026-08-31 · Qwen3.8-Next · архитектура и стабильность](#t119) · [2026-05-11 · Fully Looped Transformer · стабильность повторов](#t140) · [2026-04-03 · Olmo Hybrid · открытый контроль Transformer / GDN](#t127) · [2026-03-16 · Attention Residuals · внимание по глубине](#t126) · [2026-01-12 · Engram · условная память рядом с MoE](#t125) · [2025-12-31 · mHC · версия 2026](#t52) · [2025-10-30 · Kimi Linear · KDA и MLA](#t109) · [2025-10-29 · Ouro · LoopLM и обучаемая глубина](#t139) · [2025-02-24 · Latent Thoughts · reasoning против memorization](#t138) · [2025-02-14 · LLaDA](#t53) · [2025-02-07 · Huginn · предобучение с recurrent depth](#t137) · [2025-01-14 · MiniMax-01 · Lightning Attention и миллионы токенов](#t115) · [2024-12-18 · ModernBERT · предобучение encoder-only моделей](#t132) · [2024-12-09 · Gated DeltaNet](#t51) · [2024-05-31 · Mamba-2 / SSD](#t50) · [2023-12-01 · Mamba](#t49) · [2023-07-17 · RetNet](#t47) · [2023-05-22 · RWKV](#t55) · [2023-02-21 · Hyena](#t48) · [2021-12-08 · RETRO: retrieval при предобучении](#t87) · [2020-02-12 · SwiGLU и GEGLU](#t74) · [2019-10-16 · RMSNorm](#t73) · [2018-07-10 · Universal Transformer · истоки recurrent depth](#t136)

**[Распределённое обучение](#training)**

[2026-12-01 · Spectral Control · декабрь 2026](#t107) · [2026-10-01 · Olmo-core 3 · 2026](#t63) · [2026-06-16 · Small Initialization · стабильность начинается до первого шага](#t101) · [2026-02-04 · Head Parallel · коммуникации MoE](#t106) · [2025-04-07 · Dion · распределённые matrix updates](#t134) · [2025-02-24 · Muon в большом обучении](#t61) · [2024-10-25 · COAT · FP8 не только в GEMM](#t135) · [2024-10-09 · TorchTitan](#t62) · [2023-11-30 · Zero Bubble Pipeline](#t60) · [2023-10-03 · Ring Attention](#t84) · [2023-09-25 · DeepSpeed Ulysses](#t85) · [2022-05-10 · Меньше activation recomputation](#t59) · [2021-04-09 · Megatron · 3D parallelism](#t58) · [2019-10-04 · ZeRO](#t57) · [2019-09-17 · Megatron-LM](#t56) · [2018-11-16 · GPipe](#t83) · [2017-11-14 · AdamW: decoupled weight decay](#t75)

**[Открытые отчёты и обзоры](#reports)**

[2026-11 · Olmicro · 2026](#t70) · [2026-10-24 · Kimi K3.1 Pro · официальный релиз](#t118) · [2026-10-17 · DeepSeek-V4.1-Flash-1017 · обновление](#t122) · [2026-08-11 · Qwen3.8 · открытая модель 2.4T-A95B](#t120) · [2026-08-09 · Обзор архитектур MoE · 2026](#t72) · [2026-07-27 · Kimi K3 · предобучение модели 2.8T](#t117) · [2026-06-12 · Nemotron 3 Ultra · NVFP4 и гибридный MoE](#t98) · [2026-05-21 · Обзор · membership inference и contamination](#t131) · [2026-03-28 · daVinci-LLM · наука о предобучении](#t97) · [2026-02-28 · Qwen3-Coder-Next · mid-training для агентов](#t123) · [2026-02-17 · GLM-5 · Muon Split, MLA и DSA](#t124) · [2025-12-15 · Olmo 3](#t67) · [2025-07-28 · Kimi K2 · MuonClip на триллионной модели](#t108) · [2025-07-08 · SmolLM3 · открытый рецепт](#t69) · [2025-05-14 · Qwen3](#t68) · [2025-03-25 · Gemma 3 · distillation и локальный attention](#t114) · [2025-02-04 · SmolLM2 · как меняют смесь по ходу обучения](#t111) · [2024-12-31 · OLMo 2](#t66) · [2024-07-31 · Llama 3](#t64) · [2024-02-29 · StarCoder2 и The Stack v2](#t93) · [2024-02-01 · OLMo](#t65) · [2023-10-10 · Mistral 7B](#t79) · [2023-04-03 · Pythia](#t71) · [2023-02-27 · Исходная LLaMA](#t78) · [2022-04-05 · PaLM и Pathways](#t77) · [2019-10-23 · T5 и C4](#t76)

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

<a name="task-finder"></a>

## Что найти по своей задаче

Каждый маршрут связывает **исследования**, **готовые артефакты** и **условия проверки результата**. Это предметный указатель к сборнику: начинать можно с конкретной задачи, а не с чтения всех работ подряд. Для просмотра используйте [годы и темы](#by-year), [корпуса](#datasets) и [инструменты](#practical-resources) в этом документе.

<details open>
<summary><strong>01 · Хочу обучить свою модель и оценить бюджет</strong></summary>

Начать с [практического рецепта](#training-recipe), [GPU и сроков](#recipe-compute), [крупных dense/MoE](#recipe-large). Для выбора масштаба — [Chinchilla](#t04), [данные ограничены](#t05), [NCPL](#t129); для изучения рабочего проекта — [Smol Playbook](#u02), [Marin](#u10), [Olmo 3](#t67). До большого запуска нужен [pilot](#recipe-pilot) и measured throughput: расчётное время не заменяет измерения.

</details>

<details>
<summary><strong>02 · Нужен корпус: очистка, дедупликация, PDF и mixture</strong></summary>

Выбрать [корпус](#datasets) и закрепить [revision](#u08). Построить pipeline на [DataTrove](#u19), [Data-Juicer](#u20) или [NeMo Curator](#u21); PDF — [olmOCR](#u22) и [Docling](#u23). Смысл фильтров изучить по [FineWeb](#t14), [DCLM](#t16), [Lev](#t100); доли смеси — [DoReMi](#t17), [RegMix](#t18), [DeMix](#t128), [DAiSy](#t99). Выход: сохранённые manifests, dedup protocol, sample weights и held-out splits; размер корпуса сам не определяет лучший recipe.

</details>

<details>
<summary><strong>03 · Обучаю на русском или нескольких языках</strong></summary>

Начать с [FineWeb2](#pd03), [HPLT 3.0](#pd18), [CulturaX](#pd17), [MADLAD](#pd19); оценивать качество своего language-script subset. Tokenizer — [SentencePiece](#t22), [SuperBPE](#t25), [CoBPE](#t26), [ограничения tokenizer metrics](#t27). Сохранять per-language held-out loss, downstream scores и объём исходного текста: одинаковые tokens разных tokenizer не означают одинаковые данные. Готовый универсальный русскоязычный recipe здесь не подтверждён.

</details>

<details>
<summary><strong>04 · Хочу сильную модель для кода, математики или науки</strong></summary>

Код: [Stack-Edu](#pd22), [Nemotron Code](#pd23), [StarCoder2](#t93), [Qwen3-Coder-Next](#t123). Математика: [FineMath](#pd24), [MegaMath](#pd26), [Nemotron-CC-Math](#t113); наука — [peS2o](#pd30). Отличать данные для next-token training от SFT trajectories и benchmark-derived QA. Верифицируемые RL environments собраны в [Post-training](LLM_posttraining_research.md#training-resources), формальные доказательства — в [Formal Math](AI_Formal_Math_research.md).

</details>

<details>
<summary><strong>05 · Выбираю dense, MoE, hybrid или conditional memory</strong></summary>

Dense baseline — [Llama 3](#t64); MoE — [DeepSeekMoE](#t43), [OLMoE](#t46), [обзор](#t72). Hybrid — [Gated DeltaNet](#t51), [Olmo Hybrid](#t127), [Kimi Linear](#t109), [Qwen3.8-Next](#t119). Lookup memory — [Engram](#t125); mixing по глубине — [mHC](#t52), [Attention Residuals](#t126). Сравнивать time-to-quality, total memory и training/inference costs раздельно: active parameters не определяют память всех весов.

</details>

<details>
<summary><strong>06 · Нужен длинный контекст или мультимодальное предобучение</strong></summary>

Контекст: [RoPE](#t29), [YaRN](#t94), [Ring Attention](#t84), [Ulysses](#t85), [Lost in the Middle](#t95). Современные системы — [Kimi K3](#t117), [DeepSeek-V4.1](#t121), [Olmo Hybrid](#t127). Для interleaved данных — [OBELICS](#pd37), [MINT-1T](#pd38). Context length в config не доказывает retrieval/reasoning на полной длине; encoder cost, image-token budget, alignment и dedup требуют отдельной оценки.

</details>

<details>
<summary><strong>07 · Не хватает памяти или обучение нестабильно</strong></summary>

Память: [ZeRO](#t57), [activation recomputation](#t59), [FlashAttention](#t32), [COAT](#t135). Оптимизация: [AdamW](#t75), [Muon](#t61), [Dion](#t134), [Small Initialization](#t101), [Spectral Control](#t107); у последнего пока только abstract. Для low precision — [Transformer Engine](#u25). Сопоставлять loss spikes с LR, grad norms, activation/attention statistics и bad batches; [раздел диагностики](#recipe-debug) задаёт порядок проверок. Переход на FP8 сам по себе не исправляет instability.

</details>

<details>
<summary><strong>08 · Собираю training stack, проверяю скорость и resume</strong></summary>

Training — [библиотеки](#libraries), [Megatron Bridge](#u24), [TorchTitan](#t62), [Olmo-core](#t63). Диагностика bottleneck — [PyTorch Profiler](#u28); распределённое сохранение — [DCP](#u29), экспорт tensors — [Safetensors](#u30). При pilot проверить повторный запуск с checkpoint, совпадение data cursor/RNG и logits после conversion. Замерять steady-state tokens/s и полное время с I/O отдельно; сохранение весов не равно сохранению всего состояния обучения.

</details>

<details>
<summary><strong>09 · Проверяю качество, contamination и достоверность сравнения</strong></summary>

Инструменты — [LM Evaluation Harness](#u26), [LightEval](#u27). Пределы contamination detection — [обзор PDE](#t131); [контролируемый эксперимент](#t130) показывает, почему аудит нужен и после post-training. [Правила чтения результатов](#evaluation) и [журнал источников](#sources) помогают различать Base/instruct, benchmark versions, model-reported scores и независимые проверки. Одинаковое название задачи недостаточно: нужен evaluation manifest.

</details>

<details>
<summary><strong>10 · Мне нужны embeddings / классификатор, а не генерация</strong></summary>

В этом случае полезен encoder-only маршрут: [ModernBERT](#t132), [T5](#t76), [ретривальный контекст RETRO](#t87). Проверить downstream training, pooling и retrieval metrics; generative benchmark decoder-модели не измеряет качество embeddings. Полный обзор embedding models и retrieval learning находится за пределами этого сборника: [RAG и поиск](RAG_research.md).

</details>

**Граница полноты.** Основной фокус — текстовые LLM, их данные и training systems. Мультимодальность и encoder-only здесь представлены как связанные маршруты, а не исчерпывающие обзоры. Полного покрытия всех model releases, языков, аппаратных платформ и privacy-preserving training нет. Отсутствие результата в поиске означает пробел коллекции, а не отсутствие работы. Для новой карточки нужны первоисточник, первая дата, точная версия, условия результата и честный reading scope; [реестры и проверка](#sources).

<a name="catalog-tools"></a>

## Навигация по сборнику

**Весь сборник читается прямо на GitHub:** нажмите год, раскройте его список и выберите работу; ссылка ведёт к полной карточке ниже. В каждом году работы сгруппированы по темам, внутри темы — от новых к старым. В восьми основных разделах действует тот же порядок. Дата видна в заголовке закрытой карточки; номера T постоянные и не задают хронологию.

- **По времени:** [2026](#year-2026) · [2025](#year-2025) · [2024](#year-2024) · [все годы](#by-year).
- **По теме:** [масштаб](#scaling) · [данные](#data) · [токенизация](#tokenization) · [attention](#attention) · [MoE](#moe) · [архитектуры](#alternatives) · [обучение](#training) · [отчёты и обзоры](#reports).
- **По задаче:** [маршруты](#task-finder) · [вопросы](#routes) · [рецепт обучения](#training-recipe).
- **Практические материалы:** [38 корпусов](#datasets) · [30 ресурсов](#practical-resources) · [библиотеки](#libraries).

Для поиска названия или ID используйте поиск браузера (`Ctrl+F` / `⌘F`); для поиска внутри описания сначала раскройте нужную карточку. Переключаемая сортировка и комбинируемые фильтры в обычном Markdown на GitHub недоступны: их заменяют готовые указатели по годам и темам.

**Правило дат:** для статей — первая submission, для web-материалов — явно указанная дата анонса или карточки. Обновление версии не меняет место исходной статьи. Если известен только месяц, запись стоит после датированных дней этого месяца; день не выдумывается. У T104 известна дата proceedings, но самая ранняя версия не установлена; у T120 используется дата первой загрузки model card, что отмечено в описании. Одинаковые даты упорядочены по постоянному ID. У ресурсов без закреплённой первой даты стоит «Без даты в реестре»; дата проверки не превращается в год релиза.

<a name="by-year"></a>

## Указатель по годам

[2026 · 40](#year-2026) · [2025 · 23](#year-2025) · [2024 · 26](#year-2024) · [2023 · 21](#year-2023) · [2022 · 8](#year-2022) · [2021 · 8](#year-2021) · [2020 · 5](#year-2020) · [2019 · 4](#year-2019) · [2018 · 3](#year-2018) · [2017 · 3](#year-2017) · [2015 · 1](#year-2015)

<a name="year-2026"></a>

<details>
<summary><strong>2026 · 40 работ</strong></summary>

**[Масштаб и законы обучения](#scaling) · 3**

- **2026-06-05** · [T09 · MIR и SoftQ · 2026](#t09)
- **2026-05-12** · [T08 · Повторение данных в смеси · 2026](#t08)
- **2026-02-10** · [T129 · NCPL · прогноз по полной конфигурации](#t129)

**[Данные и смеси](#data) · 5**

- **2026-11-24** · [T99 · DAiSy · отбор данных во время обучения](#t99)
- **2026-09-26** · [T100 · Lev · разнообразие вместо одного quality score](#t100)
- **2026-03** · [T104 · Curriculum learning · порядок данных](#t104)
- **2026-01-31** · [T128 · DeMix · поиск смеси через model merging](#t128)
- **2026-01-03** · [T130 · Contamination · почему проверки Base недостаточно](#t130)

**[Токенизация и байты](#tokenization) · 3**

- **2026-11-20** · [T28 · Alignment without Transfer · 2026](#t28)
- **2026-10-15** · [T27 · Как оценивать tokenizer · 2026](#t27)
- **2026-10-04** · [T26 · CoBPE · 2026](#t26)

**[Attention и длинный контекст](#attention) · 1**

- **2026-03-05** · [T36 · FlashAttention-4 · 2026](#t36)

**[Mixture-of-Experts](#moe) · 3**

- **2026-09-17** · [T121 · DeepSeek-V4.1-Flash · CED и сжатие KV](#t121)
- **2026-04-26** · [T45 · DeepSeek-V4 · 2026](#t45)
- **2026-01-26** · [T105 · LatentMoE · эксперты в меньшем пространстве](#t105)

**[Блоки и альтернативные архитектуры](#alternatives) · 10**

- **2026-11-03** · [T142 · ARLoop · attention residuals для looped LLM](#t142)
- **2026-11-02** · [T102 · Архитектура зависит от домена данных](#t102)
- **2026-10-13** · [T54 · Compute gap diffusion / AR · 2026](#t54)
- **2026-09-29** · [T103 · LIFT · передача латентного состояния между токенами](#t103)
- **2026-09-01** · [T141 · SMELT · looping при согласованных бюджетах](#t141)
- **2026-08-31** · [T119 · Qwen3.8-Next · архитектура и стабильность](#t119)
- **2026-05-11** · [T140 · Fully Looped Transformer · стабильность повторов](#t140)
- **2026-04-03** · [T127 · Olmo Hybrid · открытый контроль Transformer / GDN](#t127)
- **2026-03-16** · [T126 · Attention Residuals · внимание по глубине](#t126)
- **2026-01-12** · [T125 · Engram · условная память рядом с MoE](#t125)

**[Распределённое обучение](#training) · 4**

- **2026-12-01** · [T107 · Spectral Control · декабрь 2026](#t107)
- **2026-10-01** · [T63 · Olmo-core 3 · 2026](#t63)
- **2026-06-16** · [T101 · Small Initialization · стабильность начинается до первого шага](#t101)
- **2026-02-04** · [T106 · Head Parallel · коммуникации MoE](#t106)

**[Открытые отчёты и обзоры](#reports) · 11**

- **2026-11** · [T70 · Olmicro · 2026](#t70)
- **2026-10-24** · [T118 · Kimi K3.1 Pro · официальный релиз](#t118)
- **2026-10-17** · [T122 · DeepSeek-V4.1-Flash-1017 · обновление](#t122)
- **2026-08-11** · [T120 · Qwen3.8 · открытая модель 2.4T-A95B](#t120)
- **2026-08-09** · [T72 · Обзор архитектур MoE · 2026](#t72)
- **2026-07-27** · [T117 · Kimi K3 · предобучение модели 2.8T](#t117)
- **2026-06-12** · [T98 · Nemotron 3 Ultra · NVFP4 и гибридный MoE](#t98)
- **2026-05-21** · [T131 · Обзор · membership inference и contamination](#t131)
- **2026-03-28** · [T97 · daVinci-LLM · наука о предобучении](#t97)
- **2026-02-28** · [T123 · Qwen3-Coder-Next · mid-training для агентов](#t123)
- **2026-02-17** · [T124 · GLM-5 · Muon Split, MLA и DSA](#t124)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2025"></a>

<details>
<summary><strong>2025 · 23 работ</strong></summary>

**[Данные и смеси](#data) · 5**

- **2025-09-07** · [T116 · FinePDFs · официальный релиз корпуса](#t116)
- **2025-08-20** · [T113 · Nemotron-CC-Math · сохранять формулы при extraction](#t113)
- **2025-06-26** · [T15 · FineWeb2](#t15)
- **2025-04-03** · [T112 · MegaMath · веб, код и синтетика](#t112)
- **2025-02-27** · [T20 · Mixtera](#t20)

**[Токенизация и байты](#tokenization) · 1**

- **2025-03-17** · [T25 · SuperBPE](#t25)

**[Attention и длинный контекст](#attention) · 2**

- **2025-05-10** · [T110 · Gated Attention · нелинейность после SDPA](#t110)
- **2025-02-16** · [T35 · Native Sparse Attention · NSA](#t35)

**[Блоки и альтернативные архитектуры](#alternatives) · 7**

- **2025-12-31** · [T52 · mHC · версия 2026](#t52)
- **2025-10-30** · [T109 · Kimi Linear · KDA и MLA](#t109)
- **2025-10-29** · [T139 · Ouro · LoopLM и обучаемая глубина](#t139)
- **2025-02-24** · [T138 · Latent Thoughts · reasoning против memorization](#t138)
- **2025-02-14** · [T53 · LLaDA](#t53)
- **2025-02-07** · [T137 · Huginn · предобучение с recurrent depth](#t137)
- **2025-01-14** · [T115 · MiniMax-01 · Lightning Attention и миллионы токенов](#t115)

**[Распределённое обучение](#training) · 2**

- **2025-04-07** · [T134 · Dion · распределённые matrix updates](#t134)
- **2025-02-24** · [T61 · Muon в большом обучении](#t61)

**[Открытые отчёты и обзоры](#reports) · 6**

- **2025-12-15** · [T67 · Olmo 3](#t67)
- **2025-07-28** · [T108 · Kimi K2 · MuonClip на триллионной модели](#t108)
- **2025-07-08** · [T69 · SmolLM3 · открытый рецепт](#t69)
- **2025-05-14** · [T68 · Qwen3](#t68)
- **2025-03-25** · [T114 · Gemma 3 · distillation и локальный attention](#t114)
- **2025-02-04** · [T111 · SmolLM2 · как меняют смесь по ходу обучения](#t111)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2024"></a>

<details>
<summary><strong>2024 · 26 работ</strong></summary>

**[Масштаб и законы обучения](#scaling) · 4**

- **2024-06-27** · [T86 · Почему Kaplan и Chinchilla расходятся](#t86)
- **2024-04-30** · [T90 · Multi-token Prediction](#t90)
- **2024-04-09** · [T91 · MiniCPM и Warmup–Stable–Decay](#t91)
- **2024-03-25** · [T07 · Data Mixing Laws](#t07)

**[Данные и смеси](#data) · 5**

- **2024-12-23** · [T133 · Data-Juicer 2.0 · система подготовки данных](#t133)
- **2024-07-01** · [T18 · RegMix](#t18)
- **2024-06-25** · [T14 · FineWeb и FineWeb-Edu](#t14)
- **2024-06-17** · [T16 · DataComp-LM · DCLM](#t16)
- **2024-01-31** · [T12 · Dolma](#t12)

**[Токенизация и байты](#tokenization) · 1**

- **2024-12-13** · [T24 · Byte Latent Transformer · BLT](#t24)

**[Attention и длинный контекст](#attention) · 2**

- **2024-07-11** · [T34 · FlashAttention-3](#t34)
- **2024-02-21** · [T37 · LongRoPE](#t37)

**[Mixture-of-Experts](#moe) · 5**

- **2024-12-27** · [T44 · DeepSeek-V3](#t44)
- **2024-09-03** · [T46 · OLMoE](#t46)
- **2024-05-07** · [T80 · DeepSeek-V2 и MLA](#t80)
- **2024-01-11** · [T43 · DeepSeekMoE](#t43)
- **2024-01-08** · [T42 · Mixtral 8×7B](#t42)

**[Блоки и альтернативные архитектуры](#alternatives) · 3**

- **2024-12-18** · [T132 · ModernBERT · предобучение encoder-only моделей](#t132)
- **2024-12-09** · [T51 · Gated DeltaNet](#t51)
- **2024-05-31** · [T50 · Mamba-2 / SSD](#t50)

**[Распределённое обучение](#training) · 2**

- **2024-10-25** · [T135 · COAT · FP8 не только в GEMM](#t135)
- **2024-10-09** · [T62 · TorchTitan](#t62)

**[Открытые отчёты и обзоры](#reports) · 4**

- **2024-12-31** · [T66 · OLMo 2](#t66)
- **2024-07-31** · [T64 · Llama 3](#t64)
- **2024-02-29** · [T93 · StarCoder2 и The Stack v2](#t93)
- **2024-02-01** · [T65 · OLMo](#t65)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2023"></a>

<details>
<summary><strong>2023 · 21 работ</strong></summary>

**[Масштаб и законы обучения](#scaling) · 2**

- **2023-12-31** · [T06 · Beyond Chinchilla](#t06)
- **2023-05-25** · [T05 · Когда данные заканчиваются](#t05)

**[Данные и смеси](#data) · 5**

- **2023-08-23** · [T96 · D4: deduplication и diversity](#t96)
- **2023-06-20** · [T88 · Textbooks Are All You Need · phi-1](#t88)
- **2023-06-01** · [T13 · RefinedWeb](#t13)
- **2023-05-17** · [T17 · DoReMi](#t17)
- **2023-05-12** · [T89 · TinyStories](#t89)

**[Attention и длинный контекст](#attention) · 4**

- **2023-08-31** · [T94 · YaRN · редакция 2026](#t94)
- **2023-07-17** · [T33 · FlashAttention-2](#t33)
- **2023-07-06** · [T95 · Lost in the Middle](#t95)
- **2023-05-22** · [T31 · Grouped-Query Attention · GQA](#t31)

**[Блоки и альтернативные архитектуры](#alternatives) · 4**

- **2023-12-01** · [T49 · Mamba](#t49)
- **2023-07-17** · [T47 · RetNet](#t47)
- **2023-05-22** · [T55 · RWKV](#t55)
- **2023-02-21** · [T48 · Hyena](#t48)

**[Распределённое обучение](#training) · 3**

- **2023-11-30** · [T60 · Zero Bubble Pipeline](#t60)
- **2023-10-03** · [T84 · Ring Attention](#t84)
- **2023-09-25** · [T85 · DeepSpeed Ulysses](#t85)

**[Открытые отчёты и обзоры](#reports) · 3**

- **2023-10-10** · [T79 · Mistral 7B](#t79)
- **2023-04-03** · [T71 · Pythia](#t71)
- **2023-02-27** · [T78 · Исходная LLaMA](#t78)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2022"></a>

<details>
<summary><strong>2022 · 8 работ</strong></summary>

**[Масштаб и законы обучения](#scaling) · 2**

- **2022-03-29** · [T04 · Chinchilla](#t04)
- **2022-03-07** · [T10 · μP и μTransfer](#t10)

**[Данные и смеси](#data) · 1**

- **2022-11-20** · [T92 · The Stack](#t92)

**[Attention и длинный контекст](#attention) · 1**

- **2022-05-27** · [T32 · FlashAttention](#t32)

**[Mixture-of-Experts](#moe) · 2**

- **2022-11-29** · [T82 · MegaBlocks: dropless MoE](#t82)
- **2022-02-17** · [T41 · ST-MoE](#t41)

**[Распределённое обучение](#training) · 1**

- **2022-05-10** · [T59 · Меньше activation recomputation](#t59)

**[Открытые отчёты и обзоры](#reports) · 1**

- **2022-04-05** · [T77 · PaLM и Pathways](#t77)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2021"></a>

<details>
<summary><strong>2021 · 8 работ</strong></summary>

**[Данные и смеси](#data) · 1**

- **2021-07-14** · [T19 · Deduplicating Training Data](#t19)

**[Токенизация и байты](#tokenization) · 1**

- **2021-05-28** · [T23 · ByT5](#t23)

**[Attention и длинный контекст](#attention) · 2**

- **2021-08-27** · [T30 · ALiBi](#t30)
- **2021-04-20** · [T29 · RoPE / RoFormer](#t29)

**[Mixture-of-Experts](#moe) · 2**

- **2021-12-13** · [T81 · GLaM](#t81)
- **2021-01-11** · [T40 · Switch Transformers](#t40)

**[Блоки и альтернативные архитектуры](#alternatives) · 1**

- **2021-12-08** · [T87 · RETRO: retrieval при предобучении](#t87)

**[Распределённое обучение](#training) · 1**

- **2021-04-09** · [T58 · Megatron · 3D parallelism](#t58)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2020"></a>

<details>
<summary><strong>2020 · 5 работ</strong></summary>

**[Масштаб и законы обучения](#scaling) · 2**

- **2020-05-28** · [T02 · GPT-3](#t02)
- **2020-01-23** · [T03 · Scaling laws · Kaplan](#t03)

**[Данные и смеси](#data) · 1**

- **2020-12-31** · [T11 · The Pile](#t11)

**[Mixture-of-Experts](#moe) · 1**

- **2020-06-30** · [T39 · GShard](#t39)

**[Блоки и альтернативные архитектуры](#alternatives) · 1**

- **2020-02-12** · [T74 · SwiGLU и GEGLU](#t74)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2019"></a>

<details>
<summary><strong>2019 · 4 работ</strong></summary>

**[Блоки и альтернативные архитектуры](#alternatives) · 1**

- **2019-10-16** · [T73 · RMSNorm](#t73)

**[Распределённое обучение](#training) · 2**

- **2019-10-04** · [T57 · ZeRO](#t57)
- **2019-09-17** · [T56 · Megatron-LM](#t56)

**[Открытые отчёты и обзоры](#reports) · 1**

- **2019-10-23** · [T76 · T5 и C4](#t76)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2018"></a>

<details>
<summary><strong>2018 · 3 работ</strong></summary>

**[Токенизация и байты](#tokenization) · 1**

- **2018-08-19** · [T22 · SentencePiece](#t22)

**[Блоки и альтернативные архитектуры](#alternatives) · 1**

- **2018-07-10** · [T136 · Universal Transformer · истоки recurrent depth](#t136)

**[Распределённое обучение](#training) · 1**

- **2018-11-16** · [T83 · GPipe](#t83)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2017"></a>

<details>
<summary><strong>2017 · 3 работ</strong></summary>

**[Масштаб и законы обучения](#scaling) · 1**

- **2017-06-12** · [T01 · Transformer](#t01)

**[Mixture-of-Experts](#moe) · 1**

- **2017-01-23** · [T38 · Sparsely-Gated MoE](#t38)

**[Распределённое обучение](#training) · 1**

- **2017-11-14** · [T75 · AdamW: decoupled weight decay](#t75)

[Все годы](#by-year) · [Карта](#atlas)

</details>

<a name="year-2015"></a>

<details>
<summary><strong>2015 · 1 работ</strong></summary>

**[Токенизация и байты](#tokenization) · 1**

- **2015-08-31** · [T21 · BPE для нейросетевого NLP](#t21)

[Все годы](#by-year) · [Карта](#atlas)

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

<a name="looped-transformers"></a>

## Looped transformers · вычислительная глубина без новых весов

**Идея:** один и тот же блок с общими весами повторяется несколько раз перед предсказанием токена. Это рекуррентность **по глубине**; [Mamba](#t49) и [RWKV](#t55) прежде всего описывают перенос состояния **по последовательности**. Явный CoT добавляет текстовые токены и тоже может сочетаться с looping.

**Маршрут чтения:** [Universal Transformer · 2018](#t136) · [Huginn · 2025](#t137) · [Reasoning / memorization · 2025](#t138) · [Ouro · 2025](#t139) · [стабильность FLT · 2026](#t140) · [SMELT · согласованные бюджеты · 2026](#t141) · [ARLoop · ноябрь 2026](#t142).

**Что учитывать при обучении и сравнении:**

- **Стоимость повторов:** считать уникальные веса, фактически исполненные блоки, forward и backward отдельно. При truncated backward эти числа различаются; оценка `6 × unique parameters × tokens` без поправок не подходит.
- **Контроль эксперимента:** фиксировать данные, токены, FLOPs, параметры и KV-cache либо явно объяснять различия. Совпадающий размер файла весов ещё не означает одинаковую стоимость.
- **Глубина и устойчивость:** сравнивать fixed и sampled depth, отслеживать нормы hidden states и градиентов; проверять каждый inference loop count. Успешный перенос за обученную глубину не гарантирован.
- **Практическая эффективность:** измерять latency, tokens/s и память с конкретной cache policy. Parameter efficiency, FLOP efficiency и wall-clock speedup — разные результаты.

Это исследовательский маршрут, а не уже установленный стандарт обучения frontier-моделей. Самые полезные открытые training artifacts здесь — [Huginn](#t137), [Ouro](#t139) и [ARLoop](#t142); эксперименты в этой коллекции не воспроизводились.

[Карта](#atlas) · [Все годы](#by-year) · [Крупные модели](#frontier-training)

<a name="recent-2025-2026"></a>

## Свежая подборка · 2025–2026

### Looped transformers · добавлено T136–T142

Семь работ: истоки 2018 года, три работы 2025 и три 2026; у FLT проверена редакция от 1 декабря 2026. [Маршрут и правила сравнения](#looped-transformers) · [последняя работа ARLoop](#t142).

### Дополнение по пробелам: T125–T135

**11 новых работ:** семь с первой публикацией 2026 года, одна 2025 и три 2024 с важными поздними редакциями. Покрывают lookup memory, residual mixing, открытый hybrid baseline, data mixture search, forecasting, contamination, encoder-only pretraining, data processing, distributed optimizers и FP8 memory. [Маршруты по задаче](#task-finder) связывают их с практическими инструментами. У Attention Residuals проверены abstract и официальный README; это явно отличается от чтения paper.

### Новые отчёты и релизы · добавлено 3 декабря 2026

- **Kimi:** [K3 · technical report](#t117) и [K3.1 Pro · официальный релиз](#t118).
- **Qwen:** [Qwen3.8-Next · абляции и стабильность](#t119), [Qwen3.8 · 2.4T-A95B](#t120), [Qwen3-Coder-Next · mid-training](#t123).
- **DeepSeek:** [V4.1-Flash · technical report](#t121) и [V4.1-Flash-1017 · обновление](#t122).
- **Другой полезный рецепт 2026:** [GLM-5 · Muon Split и DSA](#t124).

Восемь новых карточек отделяют Base-абляции от финальных agent scores и официальные model cards от научных статей. Для пяти статей прочитаны указанные фрагменты HTML, для трёх релизов — указанные официальные разделы; полного чтения всех отчётов не заявляется. [Список 2026](#year-2026) включает и ранее добавленные работы. Обновления API и весов не всегда сопровождаются новой статьёй.

**Предыдущее расширение T97–T116: 20 карточек — 11 работ 2026 года, 8 работ 2025 года и 1 релиз корпуса 2025 года.** Это дополнение к уже включённым FineWeb2, NSA, SuperBPE, Qwen3, SmolLM3, Olmo 3 и работам 2026 из следующего раздела. Исторические статьи остаются основой, а этот блок позволяет сразу перейти к современным рецептам.

- **Декабрь–ноябрь 2026:** [Spectral Control · 1 декабря](#t107), [DAiSy · 24 ноября](#t99), [архитектуры под домен · 2 ноября](#t102). У Spectral Control пока проверены только metadata/abstract.
- **Данные и curriculum:** [daVinci-LLM · 2026](#t97), [Lev · 2026](#t100), [curriculum learning · EACL 2026](#t104), [SmolLM2 · 2025](#t111).
- **Архитектуры:** [LatentMoE · 2026](#t105), [LIFT · 2026](#t103), [Gated Attention · 2025](#t110), [Kimi Linear · 2025](#t109), [MiniMax-01 · 2025](#t115).
- **Большое обучение и стабильность:** [Nemotron 3 Ultra · 2026](#t98), [Head Parallel · 2026](#t106), [Small Initialization · 2026](#t101), [Kimi K2 · 2025 / v2 2026](#t108), [Gemma 3 · 2025](#t114).
- **Корпуса и извлечение текста:** [MegaMath · 2025](#t112), [Nemotron-CC-Math · 2025 / v2 ноябрь 2026](#t113), [FinePDFs · релиз 2025](#t116); перейти к [38 датасетам](#datasets).

**Что открыть первым.** Для открытого процесса предобучения — [daVinci](#t97) и [SmolLM2](#t111); для новой архитектуры — [LatentMoE](#t105) и [Kimi Linear](#t109); для свежей curation — [DAiSy](#t99) и [Lev](#t100). Список выделяет полезность для изучения, а не ранжирует модели по общему leaderboard.

<a name="latest"></a>

## Работы и обновления 2026 · что полезно проверить

**Данные и токенизация.** [Повторение данных в смеси · 2026](#t08) исследует повторение редкого корпуса в смеси, [MIR и SoftQ · 2026](#t09) — регуляризацию при ограниченных данных. Октябрьские [CoBPE · 2026](#t26) и [Как оценивать tokenizer · 2026](#t27) дополняют друг друга: новый tokenizer может помогать, но одной простой метрики его качества недостаточно. Ноябрьская [Alignment without Transfer · 2026](#t28) разделяет alignment представлений и реальный межъязыковой transfer.

**Архитектура и система.** [FlashAttention-4 · 2026](#t36) показывает новые bottlenecks Blackwell; [DeepSeek-V4 · 2026](#t45) соединяет sparse/compressed attention, mHC и Muon в большом MoE. [Olmo-core 3 · 2026](#t63) — открытый systems release с условиями замера throughput. [Compute gap diffusion / AR · 2026](#t54) пересматривает стоимость diffusion pretraining, сохраняя явные ограничения scaling fits.

**Обновления прежних работ.** [mHC · версия 2026](#t52) впервые появилась в конце 2025, но здесь используется январская v2. [Mixtera](#t20) — работа 2025 с редакцией 2026; [Olmo 3](#t67) — отчёт 2025 с апрельской v2. [Обзор архитектур MoE · 2026](#t72) помогает связать поколения MoE; [Olmicro · 2026](#t70) даёт свежий небольшой стенд и разбор ошибок evaluation.

**Свежая редакция прежней работы:** [YaRN v3](#t94) опубликована 6 февраля 2026. Карточка сохраняет год первой публикации 2023 и не приписывает всей статье новизну этой версии.

<a name="training-recipe"></a>

## Практический синтез · от задачи до обученной модели

**Решения · память · GPU · токены · сроки · данные · контроль качества**

Этот раздел связывает исследования с решениями для своего проекта. Он рассчитан прежде всего на **dense autoregressive LLM**. Для MoE, hybrid, diffusion и distillation нужны дополнительные расчёты; малое число active parameters не определяет память всего обучения.

**Как различать утверждения.** **Результат авторов** сопровождается ссылкой на работу. **Расчёт** получен по указанным формулам. **Стартовая гипотеза** — предложенная здесь конфигурация для эксперимента. **Синтез** — практический вывод из нескольких источников, который нужно проверить на своей задаче. Универсального лучшего recipe для всех размеров, языков и бюджетов эти работы не устанавливают. Раздел опирается на проверенные фрагменты источников; он не означает полного прочтения всех 135 работ или независимого воспроизведения.

[Сверка с Ultra-Scale](#recipe-ultrascale) · [Parallel layout](#recipe-parallel) · [Выбрать путь](#recipe-task) · [Что следует из работ](#recipe-evidence) · [Память](#recipe-memory) · [GPU и время](#recipe-compute) · [100B–2T модели](#recipe-large) · [Диск и кластер](#recipe-infrastructure) · [Данные](#recipe-data) · [Архитектура](#recipe-architecture) · [Настройки](#recipe-hyperparameters) · [Пробные запуски](#recipe-pilot) · [Основное обучение](#recipe-run) · [Оценка](#recipe-evaluation) · [Три сценария](#recipe-scenarios) · [Диагностика](#recipe-debug) · [Паспорт запуска](#recipe-manifest)

> [!NOTE]
> **Проверка рекомендаций · 3 декабря 2026.** Пересмотрены все подразделы этого практического синтеза, связанные маршруты, выбор данных и расчётный скрипт. Найдены и исправлены ограничения memory accounting, accumulation/loss, warmup и порядка работы с test. [Журнал сверки и источники](src/LLM_pretraining_architectures_research/verification-notes.md#training-recommendations-audit) фиксирует охват; это не подтверждение полного чтения всех исследований.

> [!IMPORTANT]
> **Сначала выбрать задачу, затем размер.** Для первого воспроизводимого from-scratch проекта стартовая гипотеза — **125–350M**, короткий контекст, один понятный корпус и простой dense baseline. Для предметной модели сначала сравнить continued pretraining открытой Base-модели. Масштаб **1–3B с сотнями миллиардов токенов** уже требует отдельного проекта по данным, инфраструктуре и оценке. Числа ниже помогают оценить порядок затрат; они не обещают определённый уровень качества.

<a name="recipe-task"></a>

### 01 · Что именно вы хотите получить

| Задача | Первый вариант для сравнения | Что потребуется | Как понять, что обучение помогло |
| --- | --- | --- | --- |
| Разобраться в предобучении, проверить свою идею | From scratch 125–350M | Небольшой воспроизводимый корпус, простой training loop, полные checkpoints | Held-out loss, профиль скорости, сравнение с тем же baseline |
| Модель для определённого домена или русского языка | Continued pretraining подходящей Base-модели | Предметный корпус, смесь для сохранения общих способностей, бюджет пилота | Предметные задачи плюс общие и языковые regressions |
| Изменить стиль, формат, следование инструкциям | SFT существующей модели | Хорошие instruction examples и отдельный eval | Task success и соблюдение формата; [сборник post-training](LLM_posttraining_research.md) |
| Добавить актуальные изменяемые сведения | Сначала baseline с retrieval; затем сравнить с adaptation | Индекс/поиск, проверка извлечения и ответа | Точность на закрытом наборе вопросов с источниками |
| Свой tokenizer, новый язык, лицензированный corpus, научный baseline | From scratch с явной причиной отказа от готовой Base | Достаточные данные, tokenizer study, полный цикл обучения | Польза относительно подходящих открытых моделей при сопоставимых затратах |
| Новая MoE / recurrent / diffusion архитектура | Сначала контролируемые небольшие сравнения | Одинаковые данные и бюджет, свой FLOP/memory accounting, kernels | Качество при одинаковых compute и условиях, затем масштабирование |

**Синтез.** Увеличение параметров — только один способ потратить бюджет. Если модель уже подходит по языку и возможностям, полезно сначала проверить более дешёвый путь адаптации. Если цель — исследование архитектуры или контроль всего происхождения данных, обучение с нуля может быть центральной частью задачи. Выбор сравнивать с альтернативами — инженерное решение, не результат одной статьи.

<a name="recipe-evidence"></a>

### 02 · Какие выводы из исследований действительно меняют рецепт

| Свидетельство | Практическое следствие | Что не следует заключать |
| --- | --- | --- |
| [Chinchilla](#t04), [проверка scaling methodology](#t86), [Beyond Chinchilla](#t06) | Подбирать параметры и токены совместно; учитывать также будущую цену inference | «20 токенов на параметр всегда достаточно» |
| [FineWeb](#t14), [DCLM](#t16), [FineWeb2](#t15) | Включить extraction, фильтрацию и dedup в исследовательский бюджет; оценивать нужные языки отдельно | Один educational score оптимален для любого домена |
| [Повторение данных](#t05), [смеси при ограниченных данных](#t08) | Считать exposure каждого источника, а не только общий D | Десять проходов заменяют десять независимых корпусов |
| [DoReMi](#t17), [RegMix](#t18), [DAiSy](#t99), [Lev](#t100) | Сравнить хотя бы несколько смесей и проверить сохранение разнообразия | Стоимость выбора данных равна нулю; proxy гарантированно переносится на большой run |
| [SmolLM2](#t111), [SmolLM3](#t69), [daVinci](#t97) | Следить за разными доменами по ходу обучения; сохранять точки для проверки новых mixtures и decay | Любое позднее добавление math/code или QA улучшит все способности |
| [ZeRO](#t57), [TorchTitan](#t62), [Ultra-Scale Playbook](#u01) | Память, коммуникации и скорость измерять на целевом layout | Суммарная VRAM равна доступной памяти для activations |
| [Muon](#t61), [Kimi K2](#t108), [Small Initialization](#t101) | Оптимизатор, инициализация, normalization и precision проверять совместно | Замена одной строки optimizer даёт заявленный gain в чужой системе |
| [Olmicro](#t70), [Lost in the Middle](#t95), [Gemma 3](#t114) | Проверять evaluation protocol и полезность контекста, отличать Base от Instruct | Один score или поддерживаемое окно полностью описывает качество модели |

**Синтез.** Самый переносимый подход — воспроизводимый baseline, качественные данные, короткие контролируемые сравнения и измерение стоимости до целевого качества. Конкретный tokenizer, число heads, доли доменов и learning rate переносятся хуже и требуют своих опытов.

<a name="recipe-memory"></a>

### 03 · Размер модели и память: что должно поместиться

**Расчёт зависит от реализации.** Ниже три примера учёта AdamW states. Они **не задают универсальный диапазон памяти**: состав постоянных и временных копий нужно смотреть в коде и profiler.

| Пример layout | Веса BF16 | Master weights FP32 | Moments FP32 | Gradients / accumulation | Сумма, байт/параметр |
| --- | ---: | ---: | ---: | --- | ---: |
| BF16 gradient buffer | 2 | 4 | 8 | 2 · BF16 | 16 |
| Единственный FP32 gradient buffer | 2 | 4 | 8 | 4 · FP32 | 18 |
| BF16 gradients и отдельный FP32 accumulation buffer | 2 | 4 | 8 | 2 + 4 | 20 |

18N описано в [HF training anatomy v4.50.0](https://huggingface.co/docs/transformers/v4.50.0/model_memory_anatomy); отдельный accumulation buffer — в [Ultra-Scale Playbook](#u01). **Не складывать эти схемы между собой.** В [FSDP2 mixed precision](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html) FP32 sharded parameters и временные BF16 unsharded copies имеют другой lifecycle: нельзя автоматически считать две постоянные полные модели. Dtype optimizer, reduction и accumulation проверять раздельно. Activations, live gathers, buffers и allocator overhead добавляются поверх соответствующего layout.

Все GB в таблицах — **десятичные**, 10⁹ байтов; интерфейс GPU может показывать GiB. Весовой файл BF16 не является оценкой памяти обучения.

| Dense параметры | Только BF16 weights, GB | Примеры states 16–18N, GB | Отдельный FP32 accumulation: 20N, GB | Стартовый layout для примерки на GPU 80 GB |
| --- | ---: | ---: | ---: | --- |
| 125M | 0.25 | 2.0–2.25 | 2.5 | 1 GPU; для учебного опыта можно исследовать 24 GB |
| 350M | 0.70 | 5.6–6.3 | 7 | 1 GPU; уменьшать microbatch при необходимости |
| 1B | 2 | 16–18 | 20 | 1 GPU; несколько GPU чаще нужны ради времени |
| 3B | 6 | 48–54 | 60 | Пробовать 2–4 GPU с sharding; 1 GPU возможен при подходящем microbatch и memory layout |
| 7B | 14 | 112–126 | 140 | Пробовать 4–8 GPU с FSDP/ZeRO-3 |
| 13B | 26 | 208–234 | 260 | Пробовать 8–16 GPU с sharding |
| 32B | 64 | 512–576 | 640 | Пробовать 16–32 GPU; проверить необходимость TP/PP |
| 70B | 140 | 1120–1260 | 1400 | Пробовать 32–64 GPU; topology и параллелизм становятся отдельным исследованием |
| 100B | 200 | 1600–1800 | 2000 | Пробовать 64–128 GPU с sharding/TP/PP; срок считать отдельно |
| 175B | 350 | 2800–3150 | 3500 | Пробовать 128–256 GPU; проверить live layers и communication buffers |
| 405B | 810 | 6480–7290 | 8100 | Пробовать 256–512 GPU; это примерка памяти, а не кластер полного pretraining |
| 1T dense | 2000 | 16 000–18 000 | 20000 | Пробовать 512–1024 GPU; для горизонта месяцев может потребоваться значительно больше |

**Стартовая гипотеза, не измеренный fit.** Последний столбец — конфигурации для profiling при контексте около 2K–4K, небольшом microbatch и подходящем checkpointing. Это **не минимум GPU и не гарантия отсутствия OOM**. Изменение context, vocabulary, logits implementation, dtype или sharding группы меняет результат. При 32K/128K контексте этой таблицы недостаточно.

<details>
<summary><strong>Почему деление 18N на число GPU не даёт точную VRAM</strong></summary>

```math
M_{\mathrm{GPU}} \approx
M_{\mathrm{states,local}}+
M_{\mathrm{activations}}+
M_{\mathrm{live\ layers}}+
M_{\mathrm{buffers}}.
```

Если все перечисленные states шардированы одинаково, выбранный объём (например, 16N, 18N или 20N) делится на S, где S — размер **группы sharding**, а не обязательно всех G GPU кластера. Во время работы layer weights собираются, есть prefetch и communication buffers. Activations не обязаны делиться на S; при отключённой gradient synchronization часть gradients также может быть unsharded. DDP реплицирует состояния; gradient accumulation не уменьшает память весов и optimizer. При TP/PP нужна оценка по конкретному partition. У MoE для состояний считать total parameters.

Например, у 7B выбранный layout 18N даёт 126 GB states, а 20N — 140 GB. На четырёх идеально шардирующих GPU это 31.5 или 35 GB на GPU **до** остальных частей. Остаток нельзя заранее считать полностью свободным для batch. [Документация PyTorch FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html) описывает реальный lifecycle sharded/unsharded параметров.

</details>

<a name="recipe-ultrascale"></a>

### 03а · Что проверено в Ultra-Scale Playbook

В [HTML-книге](https://nanotron-ultrascale-playbook.static.hf.space/index.html) прочитаны разделы о памяти, recomputation, accumulation, DP/ZeRO, TP/SP, CP, PP, EP, подборе конфигурации и mixed precision. Это прежде всего systems-материал, а не готовая смесь данных и LR recipe.

Её порядок: **поместить шаг → обеспечить global batch → измерить throughput**. Benchmark-срез: 1–64 узла по 8 H100, context 4096, global batch 1M. Его лучшие layouts не гарантируют результат на другой сети. Порог DP=512 и TP=8 не является физическим пределом. Обсуждение FP8 отмечено как состояние начала 2025; актуальные возможности проверять по [Transformer Engine](#u25) и конкретному отчёту модели.

<a name="recipe-parallel"></a>

### 03б · Как подобрать parallel layout

**Инженерный синтез.** Подбирать конфигурацию при фиксированных model/context/global batch и критериях numerics. Пилот должен включать optimizer step и несколько последующих steps: lazy initialization, live gathers и накопление градиентов меняют peak. Сначала измерить baseline, затем менять одну ось и проверять time-to-quality, а не только tokens/s.

| Наблюдаемый bottleneck | Кандидат для проверки | Ограничение |
| --- | --- | --- |
| Модель и states уже помещаются локально | DDP и выбор microbatch/accumulation | Больше replicas меняет global batch; scaling ограничен коммуникациями |
| Не помещаются optimizer/gradients | ZeRO-1/2 или sharded DP | Эти стадии не делят все weights и не устраняют activations |
| Не помещаются полные states, но вычисляемая группа слоёв помещается | FSDP/ZeRO-3 | Нужны unsharded working set, prefetch и collective buffers |
| Слишком велик один слой или его промежуточные tensors | TP и при поддержке SP / loss parallel | TP требует быстрых связей; SP для norm/residual не равен CP полного контекста |
| Главная проблема — длинная последовательность | CP / подходящий distributed attention, activation checkpointing | Проверять masks, causal load balance и реальный attention cost |
| Не помещается/неэффективен полный model partition | PP вместе с подходящими TP и DP/sharding | Баланс stages, microbatches и расписание определяют bubble и activation peak |
| MoE capacity распределена по устройствам | EP и mapping групп остальных блоков | All-to-all, routing imbalance, shared experts и replica groups требуют своего accounting |

Источники деталей: [FSDP2 lifecycle и precision](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html), [PyTorch TP/SP/loss parallel](https://docs.pytorch.org/tutorials/intermediate/TP_tutorial.html), [PP schedules](https://docs.pytorch.org/docs/2.15/distributed.pipelining.html), [Ring Attention](#t84), [DeepSeek-V3](#t44). TP располагать внутри наиболее быстрых групп, если это подтверждает topology/profile; не требовать TP=8 от любого узла.

**Не перемножать все названия parallelism.** Для обычного dense mesh с независимыми осями G = R_data × TP × PP × CP. SP в этом соглашении использует TP ranks; EP в ряде стеков переиспользует data-parallel ranks. Для MoE нужно читать определения групп конкретного framework. Пример: 64 GPU, TP=4, PP=2, CP=1 дают R_data=8; при b_micro=1, s=4096, A=64 global batch равен 2,097,152, а не умножается ещё на все 64 GPU. [Llama 3 §3.3, таблица 4](https://arxiv.org/html/2407.21783v3) даёт опубликованные конфигурации TP/CP/PP/DP для сравнения.

<a name="recipe-compute"></a>

### 04 · Сколько GPU и времени: два отдельных бюджета токенов

**Расчёт.** Приближение для обычного dense Transformer:

```math
C \approx 6ND,
\qquad
t_{\mathrm{days}} \approx
\frac{6ND}{G\,r\,10^{12}\,a\,86400}.
```

N — параметры, D — **обработанные входные позиции с повторами** при явно заданном учёте padding/masked positions, G — число GPU, r — эффективная скорость **полезных model FLOPs** одного GPU в TFLOP/s во время training, a — доля календарного времени, оставшаяся для него после evaluation, сохранений и простоев. В r уже отражаются рекомпутация, kernels, коммуникации и IO внутри замеренного training step; не вычитать их второй раз. Если замер охватывает весь run, использовать a = 1. [Chinchilla, приложение F](https://arxiv.org/html/2203.15556v1) сравнивает распространённое приближение 6ND с более подробным подсчётом, включающим attention и logits. Это не точный counter всех kernels; при длинном контексте и иной архитектуре нужна своя оценка.

**Допущения следующей таблицы:** r = **200 TFLOP/s/GPU**, a = **0.8**, условное линейное масштабирование. Это выбранные для иллюстрации значения, **не замер H100 и не прогноз производительности конкретного кластера**. На маленьких моделях, большом числе устройств или слабой сети такая скорость может оказаться недостижимой. GPU в столбце — сценарий для расчёта срока, он отличается от memory layout выше.

**Почему два D:** 20N — грубый исторический ориентир для compute allocation, а не универсальный оптимум. 200N — просто десятикратно более длинный сценарий для сравнения, тоже не рецепт гарантированного качества. Современные overtrained small models могут проходить гораздо больше; например, [SmolLM2](#t111) использует примерно 11T токенов при 1.7B параметров. Уникальный корпус при этом может быть значительно меньше D.

<!-- planning-table:start -->
| Параметры | D = 20N, B токенов | D = 200N, B токенов | GPU в сценарии | Дни при 20N | Дни при 200N |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0.125B | 2.5 | 25 | 1 | 0.14 | 1.36 |
| 0.35B | 7 | 70 | 4 | 0.27 | 2.66 |
| 1B | 20 | 200 | 8 | 1.09 | 10.85 |
| 3B | 60 | 600 | 32 | 2.44 | 24.41 |
| 7B | 140 | 1400 | 64 | 6.65 | 66.46 |
| 13B | 260 | 2600 | 128 | 11.46 | 114.61 |
| 32B | 640 | 6400 | 512 | 17.36 | 173.61 |
| 70B | 1400 | 14000 | 2048 | 20.77 | 207.69 |
| 100B | 2000 | 20000 | 4096 | 21.19 | 211.93 |
| 175B | 3500 | 35000 | 8192 | 32.45 | 324.51 |
| 405B | 8100 | 81000 | 16384 | 86.90 | 869.04 |
| 1000B | 20000 | 200000 | 65536 | 132.45 | 1324.55 |
<!-- planning-table:end -->

**Источник чисел:** собственный расчёт по [явным допущениям](src/LLM_pretraining_architectures_research/planning-scenarios.json); воспроизводится [локальным калькулятором](src/LLM_pretraining_architectures_research/planning.py). Доли дня в верхних строках — результат арифметики при принятом r; overhead короткого запуска и низкая загрузка маленькой модели легко его меняют. Таблица не устанавливает достигнутые benchmark scores.

**При больших N:** строка 1T / 200N означает 200T предъявленных токенов. Это арифметический сценарий, а не рекомендация найти столько уникальных данных или обязательно обучать так долго. Для отдельного сравнения крупных моделей с одинаковым D см. [15T-сценарий](#recipe-large-dense).

**Чувствительность.** Если реальная r = 100 вместо 200 TFLOP/s, время удваивается. Если r = 350, время умножается примерно на 0.57. Это варианты допущения, не доверительный интервал. Скорость 200 на 8 GPU нельзя без опыта переносить на 2048 GPU. [Официальная спецификация H100](https://www.nvidia.com/en-us/data-center/h100/) публикует peak и отмечает sparsity; peak другого dtype или sparse peak нельзя выдавать за скорость dense BF16 обучения.

<details>
<summary><strong>Разобранный пример: 3B на 600B токенов</strong></summary>

**Расчёт при тех же допущениях:** 1.08 × 10²² model FLOPs; 15 000 GPU-hours собственно training; при a = 0.8 — 18 750 выделенных GPU-hours. Это около **24.4 дня на 32 GPU** либо **97.7 дня на 8 GPU**, если r действительно одинакова в двух конфигурациях. Возможность поместить модель на 8 GPU не делает срок таким же, как на 32.

Если аренда оплачивается по выделенному времени, стоимость этих GPU равна 18 750 × p, где p — ваш фактический тариф за GPU-hour. Данные, CPU/storage/network, пробные запуски, команда и post-training сюда не включены. Конкретная рыночная цена здесь не предполагается.

Предпочтительный прогноз после пилота — по **измеренному cluster throughput**, а не предполагаемому r:

```math
t_{\mathrm{days}} \approx
\frac{D}{q_{\mathrm{cluster}}\,a\,86400},
\qquad
K \approx \frac{D}{B_{\mathrm{tokens}}}.
```

q_cluster — суммарная скорость обработки входных позиций всеми независимыми data replicas за полные optimizer steps, включая accumulation; B_tokens — те же позиции за optimizer step; K — число updates при постоянном batch. Не умножать q на G, TP, PP или CP второй раз. **D и q должны считать одинаковые позиции**. Отдельно записать число non-padding и loss-bearing tokens: prompt/masked positions могут требовать compute, хотя не входят в нормировку loss. При изменении batch schedule K считают по стадиям, а не по одному усреднённому B. При смене длины, batch или layout измерить q заново.

**MFU и скорость — разные показатели.** Для MFU нужен согласованный model FLOP counter и peak того же dtype/режима hardware. Recompute не входит в полезные model FLOPs, но входит во время; измеренный r уже отражает его стоимость. Доля рабочего времени a учитывает только потери вне измеренного окна. Если q измерен end-to-end со всеми eval/save/простаями, a=1; иначе эти потери будут списаны дважды.

Для примера D = 600B и B_tokens = 2 097 152 получается около 286 103 updates. Если измеренный q = 500 000 tokens/s, a = 0.8, оценка — около 17.4 дня. Это отдельный гипотетический throughput-сценарий, не дополнительное ускорение поверх строки 24.4 дня.

</details>

<details>
<summary><strong>Пересчитать под свою модель</strong></summary>

Из корня репозитория:

```bash
python src/LLM_pretraining_architectures_research/planning.py \
  --params-b 3 --tokens-b 600 --gpus 32 \
  --effective-tflops 200 --availability 0.8
```

Вывод — JSON с compute, временем, памятью состояний и условным объёмом token IDs/checkpoint. Скрипт использует только стандартную библиотеку, не скачивает данные и не запускает обучение. Он не моделирует attention overhead, activations, сеть и нелинейное масштабирование. `--table` воспроизводит таблицу по сохранённому JSON; индивидуальные CLI-параметры относятся к одиночному расчёту. Для крупных dense и MoE есть [дополнительные режимы](#recipe-large-moe).

</details>

<a name="recipe-large"></a>

### 04а · Крупные модели: 100B–1T dense и 0.5–2T MoE

**Здесь задача меняется:** нужно выбрать одновременно архитектуру, длину обучения, topology кластера, доступный срок и процедуру восстановления. Наличие памяти под состояния ещё не означает, что весь run укладывается в приемлемые сроки. [Dense-таблица памяти](#recipe-memory) и [сценарии 20N/200N](#recipe-compute) теперь включают 100B, 175B, 405B и 1T. 1T dense здесь — расчётный сценарий, а не утверждение о конкретной выпущенной модели.

[Dense: общий горизонт](#recipe-large-dense) · [MoE: total и active](#recipe-large-moe) · [Реальные запуски](#recipe-large-evidence) · [Кластер](#recipe-large-cluster) · [Порядок масштабирования](#recipe-large-route)

<a name="recipe-large-dense"></a>

#### Dense · сравнение при одинаковых 15T токенов

**Расчёт, а не benchmark.** Чтобы отделить размер модели от роста D, ниже всем моделям назначено **15T предъявленных токенов**. Сохраняются условные r = 200 model TFLOP/s/GPU, a = 0.8 и линейное scaling. Это не оптимальный D для каждой модели. Количество GPU выбрано для иллюстрации сроков, а не получено из memory fit или закона scaling efficiency.

<!-- planning-large-table:start -->
| Dense размер | D, T токенов | GPU в сценарии | Дни | Выделенные GPU-hours, млн | Checkpoint 14N, TB |
| --- | ---: | ---: | ---: | ---: | ---: |
| 100B | 15 | 8192 | 79.47 | 15.62 | 1.40 |
| 175B | 15 | 16384 | 69.54 | 27.34 | 2.45 |
| 405B | 15 | 32768 | 80.47 | 63.28 | 5.67 |
| 1000B | 15 | 65536 | 99.34 | 156.25 | 14.00 |
<!-- planning-large-table:end -->

**Источник:** [расчётные сценарии](src/LLM_pretraining_architectures_research/planning-scenarios.json), вывод `planning.py --large-table`. Большие числа GPU не подтверждены тестом пропускной способности. Например, расчётная строка 405B использует 32 768 GPU; опубликованный Llama 3 405B запуск ниже использовал **до 16K H100**, другой recipe и измеренную производительность. Это разные виды свидетельств.

**Как читать масштаб.** У 1T dense BF16 weights занимают около **2 TB**, training states в примерах AdamW layouts — **16–20 TB**, один checkpoint 14N — около **14 TB**. Один уникальный uint32 stream на 15T токенов занимает около **60 TB**, без raw, metadata и intermediates. Больший context и vocabulary добавляют затраты, которые 6ND не отражает полностью. Удвоение N при фиксированном D удваивает этот compute proxy; при одновременном D = 20N затраты растут примерно квадратично с N.

<a name="recipe-large-moe"></a>

#### MoE · большая ёмкость не равна маленькому обучению

Для MoE нужно как минимум два числа: **N_total** для памяти параметров и optimizer и **N_active** для грубой оценки вычислений на токен. У одного training batch могут задействоваться все эксперты. EP распределяет их по GPU, но создаёт all-to-all, требования к балансировке и зависимости от расположения устройств. Shared/dense слои и embeddings считаются по реальному config.

```math
M_{\mathrm{states}} \approx b_{\mathrm{state}}N_{\mathrm{total}},
\quad b_{\mathrm{state}}\in\{16,18,20\},
\qquad
C_{\mathrm{proxy}} \approx 6N_{\mathrm{active}}D.
```

**Вторая формула — схематический proxy, не полный FLOP counter и не гарантированная нижняя граница.** Определение active parameters зависит от отчёта. Attention, routing, MTP, shared blocks, hybrid operators и разные precision paths требуют отдельного учёта. Реальное время определяется также сетью, load imbalance и packing; нельзя обещать ускорение N_total / N_active относительно dense.

**Следующая таблица — приведение разных архитектур к условным примерам AdamW layouts 16/18/20 байт/параметр. Это не опубликованная VRAM этих запусков.** В реальных recipes используются Muon/MuonClip, FP8/NVFP4 и иные представления состояний. Headline parameter counts округлены; точный footprint считать по сохранённому config. Для Kimi K2 взяты около 1.04T из введения отчёта, а не округлённый ярлык 1T.

<!-- planning-moe-table:start -->
| Модель / сценарий | Total, B | Active, B | BF16 weights, TB | Примеры Adam states 16–20N, TB | Только states: идеальный минимум GPU 80 GB при 20N |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nemotron 3 Ultra · headline | 550 | 55 | 1.10 | 8.80–11.00 | 138 |
| DeepSeek-V3 · headline | 671 | 37 | 1.34 | 10.74–13.42 | 168 |
| Kimi K2 · около 1.04T | 1040 | 32 | 2.08 | 16.64–20.80 | 260 |
| DeepSeek-V4-Pro · preview | 1600 | 49 | 3.20 | 25.60–32.00 | 400 |
| Условный 2T-A100B | 2000 | 100 | 4.00 | 32.00–40.00 | 500 |
<!-- planning-moe-table:end -->

**Идеальный минимум последнего столбца** = округление вверх 20N_total / 80 GB. Он учитывает только состояния при идеальном распределении без копий, activations, live gathers, buffers и резерва. Это арифметическая граница **в принятом layout**, не минимальная рабочая конфигурация, не подходящая EP/TP-разбивка и не число GPU для нужного срока. Для иного optimizer/dtype она меняется. Строка 2T-A100B — полностью условный пример; другие строки используют параметры [Nemotron Ultra](#t98), [DeepSeek-V3](#t44), [Kimi K2](#t108) и [DeepSeek-V4 preview](#t45).

**Разобранный пример.** У условного 1T-A32B MoE в этих layouts 16–20 TB training states, хотя в вычислении токена участвуют около 32B параметров. На 15T токенов 6N_activeD даёт 2.88 × 10²⁴ proxy FLOPs. Даже при такой sparsity нужны данные, optimizer всех параметров и эффективная EP-сеть. Число 31.25 = 1000/32 — отношение параметров, а не измеренный speedup обучения.

<details>
<summary><strong>Калькулятор: память по total, compute proxy по active</strong></summary>

Пример для headline параметров Kimi K2; результат не является замером запуска Kimi:

```bash
python src/LLM_pretraining_architectures_research/planning.py \
  --params-b 1040 --active-params-b 32 --tokens-b 15500 \
  --gpus 8192 --effective-tflops 200 --availability 0.8
```

`--params-b` всегда задаёт total для памяти; `--active-params-b` меняет только вычислительный proxy. JSON явно помечает такой расчёт как MoE approximation. Без active-аргумента работает прежний dense режим. Предполагаемая effective rate сама должна быть измерена в этой же системе счёта FLOPs; dense rate нельзя автоматически переносить на MoE. Для реального запуска предпочтительнее measured cluster tokens/s и фактический memory profile.

`--large-table` воспроизводит dense 15T таблицу, `--moe-table` — условную память MoE. Режимы таблиц используют сохранённые сценарии, а не параметры одиночного CLI-расчёта.

</details>

<a name="frontier-training"></a>

#### Frontier training · что известно и чего для воспроизведения не хватает

**Открытые отчёты дают части рабочего процесса, но не полный рецепт для любой frontier-модели.** Ни открытые веса, ни большой размер сами по себе не означают frontier capability или воспроизводимое обучение. Для инженерного планирования читать [Llama 3](#t64), [DeepSeek-V3](#t44), [Kimi K2](#t108), [Nemotron Ultra](#t98), затем более новые [DeepSeek-V4](#t45), [Kimi K3](#t117), [Qwen3.8-Next](#t119), [GLM-5](#t124). Граница прочитанного указана в каждой карточке.

- **Есть опубликованные свидетельства:** отдельные архитектуры и абляции, бюджеты токенов, настройки точности и optimizer, устройство параллелизма, восстановление после сбоев. Объём раскрытия различается по отчётам; [примеры запусков ниже](#recipe-large-evidence).
- **Нельзя считать известным для всех моделей:** точный состав и происхождение всей смеси, последовательность её обновлений, полный перебор гиперпараметров и неудачных запусков, все kernels и коммуникационные настройки, полная стоимость R&D. Если отчёт этого не раскрывает, поле остаётся неизвестным.
- **Нельзя выводить автоматически:** победу новой архитектуры на крупнейшем масштабе из маленькой абляции; эффективность pretraining из итогового instruct/agent score; календарный срок из одних FLOPs. Разделять Base, mid-training, SFT, RL, distillation и inference budget.
- **До решения о большом запуске:** воспроизводимый меньший baseline, scaling pilots, проверка данных и contamination, измерение throughput и памяти, тест восстановления и отдельный бюджет R&D. Это предлагаемый порядок проверки, а не гарантия достижения frontier качества.

[Looped transformers](#looped-transformers) — дополнительная архитектурная гипотеза. Сейчас включённые работы не подтверждают, что looping является необходимым или оптимальным выбором для frontier training.

<a name="recipe-large-evidence"></a>

#### Что опубликованные большие запуски подтверждают на практике

| Работа | Архитектура и объём | Опубликованные условия | Что учитывать в своём плане |
| --- | --- | --- | --- |
| [Llama 3 · 405B](https://arxiv.org/html/2407.21783v3) | Dense 405B | До 16K H100; BF16 MFU 38–43% для показанных конфигураций; effective training time >90% | TP/PP/CP/DP, сеть и recovery настраивались совместно; проценты не гарантированы другому кластеру |
| [DeepSeek-V3](https://arxiv.org/html/2412.19437v2) | MoE, headline 671B / 37B active; 14.8T токенов | 2048 H800; 2.664M H800 GPU-hours предобучения | 2.788M относятся ко всем официальным стадиям; R&D/абляции не включены; FP8 и overlap являются частью recipe |
| [Kimi K2](https://arxiv.org/html/2507.20534v2) | Около 1.04T total / 32B active; 15.5T токенов | H800-узлы: 8 GPU, 2 TB host RAM, NVLink/NVSwitch; межузловые 8 × 400 Gbit/s RoCE | Это пример устройства узла, не достаточная спецификация всего кластера и не раскрытое здесь общее число GPU |
| [Nemotron 3 Ultra · 2026](https://arxiv.org/html/2606.15007v1) | Hybrid MoE 550B / 55B active; 20T токенов | LatentMoE, MTP и mixed NVFP4 pretraining с чувствительными компонентами в большей точности | 4-битные GEMM не означают 4-битный optimizer или исчезновение total-state памяти |
| [DeepSeek-V4-Pro · preview 2026](https://arxiv.org/html/2606.19348v1) | MoE 1.6T / 49B active; 33T токенов | Muon + AdamW для части параметров; curriculum 4K → 16K → 64K → 1M | Это архитектурный и training report; окно 1M требует собственного FLOP/activation accounting, а не прямого применения короткого 6ND сценария |

**Источник чисел — авторские отчёты, выбранные разделы инфраструктуры и training setup.** Условия этих работ не складываются в один «идеальный кластер». Например, reported GPU-hours на H800 нельзя напрямую умножить на отношение пиков H100/B200 и получить новый срок. Так же inference throughput из Nemotron не равен throughput предобучения.

<a name="recipe-large-cluster"></a>

#### Что дополнительно требуется после 100B

| Система | Решение, которое нужно проверить | Причина |
| --- | --- | --- |
| Parallel layout | DP/sharding, TP внутри быстрых групп, PP и при необходимости CP; для MoE — EP | Умножение числа GPU не обеспечивает линейную скорость и может увеличить communications на токен |
| Global batch | Согласовать replicas, microbatch, accumulation и длину; проверить число updates | Слишком много data replicas может вынудить увеличить batch или оставить GPU недозагруженными |
| Сеть | Полный node-to-node/collective profile, oversubscription, tail latency, размещение групп | TP/all-gather и EP all-to-all имеют разные требования; средняя полоса не описывает медленные хвосты |
| Checkpoint / restart | Sharded async save, staging и consistency, резервные точки; restore на целевом масштабе | Checkpoint может занимать TB; синхронные остановки и полные сборки на CPU становятся дорогими |
| Надёжность | Автоматическое обнаружение зависших ranks, сохранение data cursor, проверенные restart procedures | У Llama 3 в 54-дневном snapshot было 466 interruptions: это конкретное наблюдение, не универсальная частота |
| Данные | Версионированный поток, шардирование, повторение по источникам, возможность доставлять поток без starvation | Десятки T предъявленных токенов не означают такой же объём уникального полезного текста |
| Эксперименты | Proxy runs, scaling fit в проверенном диапазоне, подтверждение на целевой архитектуре | Ошибка смеси или LR, найденная после месяцев большого run, съедает гораздо больше бюджета |
| Ресурсы площадки | Питание, охлаждение, CPU/storage/network, запасные компоненты и пропускная способность checkpoint storage | GPU-hours учитывают только часть инфраструктуры; один большой run требует эксплуатации, а не только training script |

**Расчёт storage bottleneck.** Checkpoint dense 405B в принятом layout — около 5.67 TB. Если вся система записи устойчиво даёт **10 GB/s суммарно** — это выбранное допущение, не замер оборудования — только передача байтов занимает не менее примерно **9.45 минуты**. Сериализация, coordination, staging и конкуренция с чтением добавляются. Принимать размер checkpoint и скорость нужно из своего serializer и storage benchmark; async save переносит часть задержки, но не делает запись бесплатной.

**Что меняется при переходе к более новым GPU.** Пересчитать VRAM/dtype, kernels, network topology и effective r. Сравнение только по рекламному TFLOP/s не учитывает memory bandwidth, interconnect и рабочую precision policy. Вместимость и срок проверить отдельно; FP8/FP4 recipe требует проверки сходимости, а не только поддержки операций.

<a name="recipe-large-route"></a>

#### Порядок масштабирования для такого проекта

1. **Определить цель и преимущество над открытой Base-моделью.** Для 100B+ from scratch нужны причина, качество данных и конечный eval, которые оправдывают полный цикл.
2. **Проверить несколько меньших масштабов и горизонтов.** Сохранять согласованные configs/mixtures; fit строить по собственным runs и показывать диапазон экстраполяции. MoE proxy должен сохранять важные routing/granularity особенности.
3. **Измерить целевой parallel layout.** Пилот должен нагружать настоящие kernels, optimizer, collectives, packing и checkpoints, даже если доступный data horizon пока короткий.
4. **Закрыть вопросы восстановления и данных до длинного run.** Проиграть остановку и resume, повреждённый/недоступный shard, медленный checkpoint writer и потерю worker.
5. **Пересчитать календарный срок и полный бюджет.** Отдельно основной run, ветки/неудачные опыты, data curation, CPU/storage и post-training. Влияние простоев и изменения скорости показать несколькими сценариями.
6. **Начать большой run с наблюдаемыми milestones.** Domain/language dev, instability, exposure, throughput и checkpoint здоровье; заранее определить допустимые regressions и условия отката.

**Практический выбор.** Dense 100–405B — сценарий крупных распределённых запусков; 1T dense в расчётах уже выходит на десятки тысяч GPU при горизонте месяцев. MoE 0.5–2T уменьшает часть per-token compute, но сохраняет многотерабайтные состояния и добавляет routing/сеть. Фактическое число GPU определяется совместно **fit + time-to-quality + topology**, а не headline total или active размером по отдельности.


<a name="recipe-infrastructure"></a>

### 05 · Кроме GPU: CPU, RAM, диск и сеть

**Синтез.** Подобрать GPU по VRAM недостаточно. Полный training pipeline включает извлечение и хранение текста, tokenization, перемешивание, передачу shards, checkpoints и evaluation. Конкретные лимиты определяет профиль выбранного pipeline; ниже — способ их рассчитать, а не универсальная комплектация сервера.

| Компонент | Как оценить | Практическая проверка перед масштабированием |
| --- | --- | --- |
| Token IDs на диске | Для U хранимых token positions после обработки в uint32: примерно 4U байтов плюс indices/metadata | Посчитать реальный размер shards; проверить максимальный token ID |
| Исходный текст | Измерить bytes/token на репрезентативной части **своим** tokenizer; учесть compression | Не умножать число токенов на универсальные «4 символа» для русского, кода и multilingual |
| Временные файлы | Raw + extracted + dedup intermediates + tokenized + checkpoints, которые реально сосуществуют | Проверить пик занятого диска за весь preprocessing, не только размер финального корпуса |
| Checkpoints | Если записаны BF16 weights + FP32 master + два FP32 moments — 14N без gradients; FP32 model + два FP32 moments — 12N. Считать фактически сериализуемые tensors | Замерить размер и время записи/чтения; полные состояния нужны для resume |
| Host RAM | Пиковый working set extraction/dedup/tokenization, prefetch и checkpoint staging | Проверить полный save/resume без сборки лишних full copies на каждом rank |
| CPU | Обеспечить чтение/декомпрессию/токенизацию быстрее потребления GPU | Следить за dataloader wait, CPU utilization и разницей synthetic-data/real-data throughput |
| NVMe / object storage | Рабочие shards и staging; долговременное хранение checkpoints | Измерить throughput и задержки при одновременных читателях/писателях |
| GPU interconnect и сеть узлов | Зависит от TP, sharding, PP и all-to-all у MoE | Измерить collectives и полный training step на целевом количестве узлов |

**Расчёт для 3B / 600B.** Если все 600B токенов хранятся как один уникальный uint32 stream, IDs занимают около **2.4 TB**. Если D = 600B получается двумя проходами по U = 300B, сам stream — около **1.2 TB**; повторение не требует копирования файла. Один полный checkpoint в принятом 14N layout — около **42 GB**; три одновременно сохранённых — около **126 GB** до metadata и дополнительных копий. Исходный текст и временные файлы сюда не входят. Калькулятор показывает 4D только как случай материализации всего D, а не обязательный объём при повторении.

**Checkpoint 14N — условный формат, а не обязательный размер.** В native FSDP layout FP32 model может одновременно служить master copy; при сохранении его с двумя FP32 moments получаем 12N. Дополнительный BF16 export может храниться отдельно. Нельзя добавлять master weights повторно, если serializer уже сохраняет их как model. Для 405B это 4.86 TB при 12N против 5.67 TB при 14N, до metadata и дополнительных файлов. Размер на диске и staging RAM измерять отдельно.

**Стартовая гипотеза для первого 8-GPU узла:** использовать уже собранный узел с быстрым межсоединением, sharded dataset и локальным staging; подходящий объём RAM/NVMe определить пилотом чтения и save/resume. Два сервера с восемью одинаковыми GPU могут иметь разную скорость из-за сети, CPU, расположения NUMA и storage. Подбор parallel layout рассматривается в [Ultra-Scale Playbook](#u01); CPU/NUMA/storage требования для своего узла здесь предлагается определить измерением.

<a name="recipe-data"></a>

### 06 · Собрать корпус под нужную способность

**Синтез: начинать с состава, который можно объяснить и проверить.** [Каталог корпусов](#datasets) помогает выбрать ингредиенты; готовые [Dolma 3 Mix](#pd12), [DOLMino](#pd11) и рецепты [SmolLM2](#t111) позволяют изучить реальные смеси. Их sampling weights нельзя восстанавливать только из размеров опубликованных компонентов.

| Цель | Ингредиенты для сравнения | Что измерять отдельно |
| --- | --- | --- |
| Общий английский | [FineWeb-Edu](#pd02), [DCLM](#pd07), более разнообразный web | Knowledge/reasoning и heldout разных жанров; не только average loss |
| Русский язык | Русские subsets [FineWeb2](#pd03), [FinePDFs](#pd04), [FineWiki](#pd06), [HPLT](#pd18) плюс полезная общая часть | Русская морфология, кодировки, tokenizer fertility/BPB, задачи на русском и сохранение других языков |
| Код | [Stack-Edu](#pd22), [StarCoderData](#pd21), новые code releases | Исполняемые тесты, repository/time split, доли языков программирования |
| Математика | [FineMath](#pd24), [MegaMath](#pd26), [Nemotron-CC-Math](#pd27) | Сохранность формул, ответы на новых задачах, contamination по решениям |
| Наука и длинные документы | [peS2o](#pd30), PDF и scientific components | Потери extraction, точность содержания, качество на длинных документах |
| Лицензированная предметная модель | Свой корпус с provenance, подходящая общая смесь, [Common Corpus](#pd31) как кандидат | Условия каждого источника, domain holdout, общие regressions |

**Разделение данных — до обучаемых и подбираемых преобразований.** Сохранить provenance/snapshot; фиксированными extraction/language rules выделить документы и группы близких документов, источников или repositories. Затем закрепить train/dev/test по этим группам. Train служит для обучения tokenizer и data classifiers; dev — для настройки filters/mixture. Закрытый test не использовать для выбора словаря, порогов, долей или schedule. Детерминированные правила и dedup можно применять к pool для построения групп, но пересечения train с protected eval следует удалить из train, а не устранять переносом test в train.

После фиксации split: extraction checks → выбранные quality rules → dedup внутри/между train sources и decontamination → train-only tokenizer fit → tokenization/sharding → sampling manifest. Порядок конкретных не обучаемых стадий зависит от pipeline; это не единственный универсальный DAG. Случайные строки одного документа по train/test не разделять. [HF Tokenizers training](https://huggingface.co/docs/tokenizers/training_from_memory) описывает обучение из iterator; выбор только train-части здесь — наше требование к экспериментальному протоколу. Учебный API-пример той страницы использует train+test+validation: его нельзя копировать как схему независимой оценки.

**Стартовая гипотеза для проверки смеси, не найденный оптимум:** взять baseline и два варианта с долей нужного домена 10% и 30% **по токенам**, пропорционально уменьшая остальные части. Сравнить при одинаковом D, порядке schedule и seeds, затем проверить лидеров на более длинном продолжении. Эти проценты — удобные экспериментальные точки, а не рекомендация авторов всех статей. При дефиците предметных данных они могут означать слишком много повторов.

```math
e_i \approx \frac{w_iD}{U_i}.
```

w_i — средняя доля токенов источника за run, U_i — доступные token positions после обработки, e_i — среднее exposure. U_i — не число разных token IDs словаря; при изменяемой смеси суммировать предъявления источника по стадиям. **Расчёт:** 10B уникальных math-токенов при w = 0.2 и D = 600B дают около 12 проходов. Это повод исследовать повторение, а не автоматически объявить данные непригодными. [Data-constrained scaling](#t05), [mixture repetition](#t08) и [D4](#t96) показывают, почему одинаковый общий D может означать разный опыт модели.

**Tokenizer.** При адаптации сначала сохранить tokenizer Base-модели; изменение vocabulary требует отдельной процедуры и проверки embeddings/head. Новый tokenizer обучать только на train-части. При from scratch сравнить кандидатов по нужным языкам и коду; vocab 32K/64K/128K можно использовать как **точки sweep**, учитывая embeddings/logits и число реальных символов на токен. Проверить round-trip, кириллицу, whitespace, числа, special tokens, код и редкие символы. Низкая fertility — полезный сигнал, но [анализ tokenizer metrics](#t27) не даёт свести качество к ней одной. Не переносить LR/compute сравнение между tokenizers без учёта изменившегося raw-text exposure.

<a name="recipe-architecture"></a>

### 07 · Архитектура: что брать за baseline и когда усложнять

**Синтез.** Для проекта, где основная цель — данные или прикладное качество, выбрать поддерживаемый dense decoder и **целиком зафиксировать проверенный config** открытого рецепта подходящего масштаба. [SmolLM2](#t111), [SmolLM3](#t69), [OLMo](#t65) и [Olmicro](#t70) дают исходные точки. Число параметров считать из фактической модели: vocabulary, tied embeddings и GQA меняют N; ярлык «1B» недостаточен.

| Компонент | Базовое решение | Когда исследовать другой вариант |
| --- | --- | --- |
| Objective | Causal next-token prediction, понятная политика EOS и document boundaries | Новая научная задача: MTP, diffusion, latent-state supervision |
| Normalization / FFN / positions | Сохранить RMSNorm/SwiGLU/RoPE или другой **согласованный** стек выбранного recipe | Есть matched-compute ablation и проверка численной стабильности |
| Attention implementation | Поддерживаемый efficient exact attention для выбранных dtype, masks и hardware | Sparse или recurrent attention даёт проверяемую экономию на вашей длине |
| KV heads | Сохранить MHA/GQA конфигурацию baseline | Inference/KV память становится целью и есть quality comparison |
| Контекст | Начать с 2K–4K для пилота, если задача допускает | Показано, что задачи требуют длиннее; тогда отдельный context curriculum и budget |
| MoE | Добавлять при обоснованной задаче ёмкости/compute и доступной EP-инфраструктуре | Есть команда и стенд для routing, load balance, all-to-all, checkpointing |
| Hybrid / linear attention | Сначала исследовательская ветка | Задачи на память/длинный контекст, поддерживаемые kernels, контролируемое сравнение |

**Почему не собрать сразу все новые идеи.** [Gated Attention](#t110), [LatentMoE](#t105), [Kimi Linear](#t109), [MuonClip](#t108), [mHC](#t52) и [NVFP4](#t98) меняют разные части системы. Их gains измерены при разных recipes. Совместное использование требует нового опыта; перемножать опубликованные ускорения или складывать приросты score нельзя. Для первого крупного run проще менять одну исследуемую ось относительно работающей конфигурации.

<a name="recipe-hyperparameters"></a>

### 08 · Стартовые настройки и как их выбирать

**Стартовая гипотеза для учебного dense опыта 125–350M на 5–20B токенов**, а не оптимальные значения для всех размеров:

| Настройка | Начальная конфигурация для пилота | Проверка перед основным run |
| --- | --- | --- |
| Precision | BF16 при поддержке hardware; накопление и optimizer по выбранному стеку | Сверить dtype состояний, NaN/Inf, loss и memory peak |
| Optimizer | AdamW; beta1 = 0.9, beta2 = 0.95, epsilon = 1e-8 | Политика weight decay/исключений должна соответствовать recipe |
| Weight decay | 0.1 как начальная точка | Сравнить при изменении длительности и данных; не смешивать с L2 loss |
| Peak LR | Взять η₀ из выбранного открытого config; как собственный pilot sweep проверить 0.5η₀, η₀ и 2η₀ | Не переносить абсолютный LR между parameterizations, optimizer и batch; короткий победитель требует подтверждения |
| Gradient clipping | Global norm 1.0 как старт | Проверить, какая доля steps клиппируется; постоянный clipping может скрывать проблему |
| Context | 2048, затем при необходимости 4096 | Сохранить одинаковую политику packing/masks при сравнениях |
| Global batch | 65 536–262 144 training tokens/update как сетка | Считать optimizer updates; рост tokens/s может ухудшить data efficiency |
| Schedule | Воспроизвести warmup в updates и decay выбранного recipe; для короткого опыта около 1% — только авторская пробная точка | Не переносить 1% пропорционально на длинный run; при batch schedule перевод steps↔tokens меняется |
| Seed | Фиксировать seed; повторить важное сравнение с другим | Разделить эффект изменения и случайный разброс |

Значения таблицы — **предложенный здесь начальный sweep**, он не запускался. Сетка global batch и множители LR — авторские пробные точки, не найденный оптимум. Для 1–70B взять исходные настройки соответствующего открытого рецепта и адаптировать их по контролируемым опытам. [SmolLM2](#t111) и [Smol Training Playbook](#u02) демонстрируют разные LR, batch и schedule; это примеры зависимости настроек от масштаба и горизонта, а не конфликт рекомендаций.

**Источник ориентиров и пределы.** [Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/) обсуждает β=(0.9,0.95), clipping=1 и decay=0.1 как распространённые настройки, но LR и warmup рассматривает отдельно по масштабу/горизонту. Для SmolLM3 выбран 2e-4 после 3B/100B-token sweeps; это не LR для любого 125M–70B. Warmup не обязан быть постоянной долей D. Например, [Kimi K2 §2.5](https://arxiv.org/html/2507.20534v2) использует 500 warmup steps при 15.5T, а не 1% всех токенов. У любого большого run фиксировать единицу schedule: updates или tokens.

Для масштаба batch полезен проверяемый [nanoGPT 124M config](https://github.com/karpathy/nanoGPT/blob/master/config/train_gpt2.py): 12 sequences × 1024 × 5 accumulation × 8 replicas = 491,520 tokens/update. 600,000 updates дают 294.912B токенов, округлённо 300B в комментарии config. Это другая длительность, не наш учебный 20B рецепт; annotation времени на A100 не переносится на другой GPU.

**Batch считать по data replicas.** Для одинаковых плотных последовательностей:

```math
B_{\mathrm{tokens}} =
R_{\mathrm{data}}\,b_{\mathrm{micro}}\,s\,A.
```

R_data — независимые data replicas, b_micro — sequences на microbatch одной replica, s — длина, A — accumulation steps. TP/PP/CP ranks не добавляют независимых примеров; FSDP обычно входит в data-parallel измерение. Для variable-length/packing суммировать реальные tokens. **Расчёт:** R = 8, b = 1, s = 4096, A = 64 дают 2 097 152 tokens/update. Это отдельный крупный batch-пример, не настройка учебной таблицы.

**Accumulation должен сохранять выбранный objective.** При token-mean causal LM и неодинаковом числе valid labels нельзя просто усреднить средние loss каждого microbatch. Нужна сумма NLL / общее число учитываемых labels за global update; padding и ignore_index исключаются, а shift учитывается. При DDP проверить, как библиотека усредняет gradients между ranks: нельзя добавить второй world-size divisor. [HF: Fixing Gradient Accumulation](https://huggingface.co/blog/gradient_accumulation) разбирает именно эту ошибку. Практическая проверка — сравнить gradients одного и того же global batch целиком и разбитого на microbatches с фиксированным RNG/без dropout.

Для [DDP no_sync](https://docs.pytorch.org/docs/2.15/generated/torch.nn.parallel.DistributedDataParallel.html) forward и backward промежуточных microbatches должны быть внутри context; последняя backward синхронизирует update. У [FSDP2 accumulation](https://docs.pytorch.org/docs/2.15/distributed.fsdp.fully_shard.html) другая API и память несинхронизированных gradients. Накопление не бесплатно и не уменьшает states до 1/A; его equivalence зависит также от stochastic/stateful операций.

**WSD или cosine.** Для заранее выбранной длительности cosine прост для сравнения. Если важны продолжения и отдельные decay-ветки, WSD удобен, как в [MiniCPM](#t91) и [SmolLM2](#t111). При оценке конечного качества нужна decay-стадия; нельзя считать ещё не отожжённый checkpoint окончательным проигравшим. При изменении global batch заново проверять LR и число updates.

<a name="recipe-pilot"></a>

### 09 · Пробные запуски: до большого расхода вычислений

1. **Проверить несколько десятков документов вручную.** Нужные языки, текст/код, сохранность формул, повторяющиеся шаблоны, пустые строки и PII; проверить tokenized sample и EOS.
2. **Пройти один training step и полный save/resume.** Сохранить weights, optimizer, scheduler, RNG, data cursor/sampler. Продолжение должно читать следующие данные, а не начинать поток заново. Численная идентичность зависит от kernels и topology, но шаг и положение в данных должны восстанавливаться.
3. **Переобучить крошечный фиксированный batch.** Loss должен уверенно снижаться. Отдельно проверить next-token shift и masking: модель не должна видеть целевые токены через ошибку causal mask.
4. **Измерить целевую конфигурацию.** После compile/warmup измерить несколько сотен стабильных steps: median и p95 времени, tokens/s, peak allocated/reserved memory, data wait, communication, время checkpoint/eval. Длительность и количество steps — рабочий ориентир, увеличить при нестабильных измерениях.
5. **Сделать scaling-проверку.** Измерить 1/несколько GPU и целевой узел/кластер при нужных batch/context. Различать strong scaling (тот же global batch) и weak scaling (растёт batch); они проверяют разные вещи. Сопоставить data accounting; не объявлять линейный speedup только по microbenchmark collective.
6. **Сравнить baseline и ограниченный набор изменений.** Одинаковые D, tokenizer, schedule и evaluation. Для переносимых выводов — несколько seeds и более длинное подтверждение; для полезного первого проекта достаточно небольшого числа объяснимых альтернатив.
7. **Пересчитать основной run.** Использовать measured q, доступность a, размер shards и checkpoints. Сначала проверить, что оставшегося бюджета хватает до выбранной конечной точки вместе с evaluation/decay.

**Как замерять корректно.** GPU операции асинхронны: wall-clock окно должно дождаться завершения device work. [PyTorch benchmark Timer](https://docs.pytorch.org/docs/2.15/benchmark_utils.html) делает warmup и нужную synchronization. Для full-loop timing фиксировать границы окна с согласованным окончанием работы ranks; не вставлять sync после каждого kernel ради «точности». Измерять complete optimizer steps вместе с loader, если q используется для календарного прогноза; synthetic и real data сравнивать отдельно. Peak memory брать после optimizer initialization и на худшем rank, включая первые steps и сохранение. Указать, измеряет ли profiler allocated tensors, reserved allocator или device-wide memory.

**Стартовая гипотеза по резерву:** при первом проекте не тратить весь лимит на один run; например, выделить 15% доступных GPU-hours на pipeline/пилоты, 70% на основной run и 15% на validation, повтор и восстановление. Это управленческая схема, не эмпирический закон и не добавка, уже включённая в таблицу времени. На новой архитектуре доля экспериментов может быть больше.

<a name="recipe-run"></a>

### 10 · Основное обучение: что менять и что сохранять

**Синтез.** Зафиксировать baseline manifest; сначала достигнуть устойчивой траектории, затем проверять вмешательства отдельными ветками. [SmolLM2](#t111) и [daVinci](#t97) показывают пользу domain-specific мониторинга; они не устанавливают один curriculum для всех задач.

- **Начало:** зафиксированная проверенная смесь и schedule; warmup, валидация градиентов и скорости. Размер корпуса не сокращать произвольно после пилота. Проверить, что source sampling соответствует запланированным **токенам**, а не числу документов.
- **Стабильная фаза:** отслеживать heldout по доменам/языкам, training loss, gradient norm, LR, update/weight statistics, throughput и exposure. Для MoE — load/overflow/dropped tokens и router health.
- **Промежуточные точки:** сохранять checkpoints, на которых можно сравнить новую смесь и продолжение без неё. Для смены корпуса особенно проверять regression общего и языкового качества.
- **Decay / annealing:** сравнить конечные точки при одинаковой конечной цене. Позднее увеличение quality/math/code долей — гипотеза для своей задачи; удерживать достаточно общих данных, если их качество нужно сохранить.
- **Расширение контекста:** отдельная стадия со своим memory/compute/profile и оценкой длинных задач. RoPE scaling и больший `max_position_embeddings` сами по себе не подтверждают полезный длинный контекст.
- **Завершение:** final Base checkpoint, evaluation report, экспорт tokenizer/config, полный resume checkpoint и data/code manifests. После этого отдельно планировать [SFT и RL](LLM_posttraining_research.md), если требуется assistant.

**Сохранение на согласованной границе.** Простой resume делать после завершённого optimizer update; иначе нужны ещё partial accumulated gradients и номер microstep. Для asynchronous save проверить завершение staging/upload и согласованность всех ranks до объявления checkpoint пригодным, удаления предыдущей точки или завершения процесса. Сохранить data cursor и состояния RNG с той же логической границы. [DCP async_save](https://docs.pytorch.org/docs/2.15/distributed.checkpoint.html) различает staging/upload completion; файл весов сам по себе не подтверждает завершённый resume checkpoint.

**Частота checkpoint — компромисс.** Измерить время записи и допустимую потерю прогресса. Например, если сохранение занимает 2 минуты и выполняется каждый час, запись расходует около 3.3% этого часа; это отдельный расчёт, не рекомендация сохранять ровно раз в час. Хранить несколько последних точек и защищённые milestones; проверить процедуру восстановления до первого сбоя. [PyTorch Distributed Checkpoint](https://docs.pytorch.org/docs/2.15/distributed.checkpoint.html) — один из источников по сохранению распределённых состояний.

<a name="recipe-evaluation"></a>

### 11 · Как определить, получилась ли нужная модель

| Проверка | Что фиксировать | Что считать сигналом для пересмотра |
| --- | --- | --- |
| Validation loss по источникам | Неизменные holdouts, tokenizer, границы контекста | Train улучшается, а нужный domain holdout ухудшается |
| Общие способности | Prompt/scoring/shots, версии задач, одинаковый Base protocol | Domain gain сопровождается неприемлемой потерей общих навыков |
| Русский и другие целевые языки | Отдельные задания и качество генераций, а не только перевод английского score | Aggregate улучшается за счёт English, нужный язык не меняется |
| Код и математика | Новые/дедуплицированные задачи, unit tests/verifier, sampling budget | Рост score исчезает после проверки contamination или при новом наборе |
| Длинный контекст | Длины/позиции, retrieval и реальное reasoning по документам | Needle работает, многодокументные задачи деградируют |
| Memorization и нежелательные данные | Доступные проверки воспроизведения, provenance и retained data | Модель воспроизводит нежелательные длинные фрагменты |
| Стоимость | Измеренные GPU-hours, данные/preprocessing и failed runs отдельно | Улучшение не окупает увеличение cost-to-target-quality для вашей задачи |

**Синтез.** Сформулировать критерии до основных запусков: например, предметный score должен вырасти, а выбранные общие метрики не выходить за заранее определённый regression budget. Число и пороги зависят от применения. Закрытый test не использовать для подбора фильтров/смеси; для разработки служит отдельный dev. Итоговые heldouts и benchmark contamination проверять также после post-training. Повторно использованный benchmark со временем перестаёт быть независимым test.

Base-модель не обязана хорошо отвечать в чате без SFT. После post-training оценить её заново; [post-training сборник](LLM_posttraining_research.md) продолжает этот этап. LoRA/QLoRA снижает часть памяти адаптации, но не превращает оценку полного from-scratch обучения в оценку adapter training.

<a name="recipe-scenarios"></a>

### 12 · Три готовых маршрута для планирования

<details open>
<summary><strong>А · Первый исследовательский run: примерно 300M</strong></summary>

**Цель:** проверить весь pipeline или одну гипотезу о данных/архитектуре. **Стартовая гипотеза:** dense decoder из существующего config, 2K context, BF16, AdamW; один язык и один понятный corpus/sample; **20B предъявленных токенов** как выбранная конечная точка. Это учебный run, не обещание конкурентной универсальной модели.

**Оборудование:** примерять на одной GPU 24–80 GB при небольшом microbatch; фактический fit и срок измерить. Около 4.8/5.4/6.0 GB states в примерах 16/18/20N, до activations. Если измеренный cluster q = 30 000 tokens/s и a = 0.8, то 20B займут около **9.6 дня**; сама скорость здесь предположена. Рекомендации LR/batch для пилота — [выше](#recipe-hyperparameters).

**Нужно подготовить:** snapshot корпуса, tokenizer study, отдельный holdout, training/eval scripts, checkpoint recovery, manifest и логи. **Результат проекта:** обученный Base checkpoint и сравнение с baseline, где видно, какие данные и сколько ресурсов потребовались.

</details>

<details>
<summary><strong>Б · Предметная или русскоязычная модель: сначала adaptation</strong></summary>

**Цель:** улучшить конкретные способности при доступном бюджете. Выбрать подходящую открытую Base-модель, сохранить её tokenizer и исходный config. Сравнить исходную модель, короткое continued pretraining и при необходимости SFT; отделить знание домена от формата ответа.

**Стартовая гипотеза:** сначала domain-only и смесь с general replay в коротких ветках, одинаковый budget и отдельные domain/general/language holdouts. Величина replay и LR подбираются на pilots; from-scratch peak LR автоматически не переносится. Объём токенов выбирать по уникальному предметному корпусу и кривой dev-качества, а не назначать «триллион» по размеру модели.

**Ресурсы:** full-parameter CPT сохраняет память optimizer/gradients; меньший D сокращает время, но не число байтов состояний выбранного AdamW layout (примеры — 16/18/20N). Adapter baseline может быть дешевле и заслуживает сравнения. **Контроль:** domain gain, сохранение общих/русскоязычных способностей, contamination и одинаковый inference protocol.

</details>

<details>
<summary><strong>В · Свой Base 1–3B: полноценный проект</strong></summary>

**Цель:** контролировать данные и модель с нуля при обоснованном отличии от открытых Base-моделей. Выбрать открытый dense recipe, сначала воспроизвести его уменьшенный вариант. Дальше — свой corpus, tokenizer, mixture ablations и полный eval.

**Численный пример, не минимальное требование:** 3B, D = 600B, 32 GPU класса 80 GB; память states в примерах layouts — 48/54/60 GB в сумме. При r = 200 TFLOP/s/GPU, a = 0.8 — около 24.4 дня основного run. Срок и количество GPU проверить измерением сети и training q. На восьми GPU тот же условный compute даёт около 97.7 дня; выбор topology может дополнительно изменить скорость.

**Нужно подготовить:** сотни миллиардов токенов с объяснимыми повторениями, место под raw/intermediates/IDs, полные checkpoints, multi-node обучение, мониторинг и восстановление, отдельные branch experiments и оценку. **Окончание:** проверить достигнутое качество и стоимость против открытых альтернатив. Достижение 600B само по себе не доказывает превосходства над 1–3B моделями, обученными на гораздо больших и иных смесях.

</details>

<a name="recipe-debug"></a>

### 13 · Что делать, если обучение идёт плохо

| Симптом | Сначала проверить | Следующий контролируемый опыт |
| --- | --- | --- |
| OOM | Dtype optimizer/gradients, activations, logits, live layer gathers, buffers | Уменьшить microbatch; checkpointing; подходящий sharding; снова измерить throughput |
| GPU загружены, tokens/s мало | Полный step profile, размер матриц, packing, kernels, collectives | Сравнить synthetic-data и real-data step; менять один bottleneck |
| GPU простаивают | Data wait, CPU/decompression, доступ к shards и cache | Локальный pretokenized sample и более простой loader |
| NaN или spikes | LR/warmup, gradients, attention logits, inputs, precision | Ветвь из здорового checkpoint с одной изменённой настройкой; проверить вредные shards |
| Train loss падает, dev нет | Exposure, dedup, train/dev distribution, tokenizer, формат masking | Меньше повторений/иная смесь; контролируемое продолжение из общей точки |
| Код/математика не растут | Extraction и tests, sampling нужного домена, difficulty, contamination | Изменить доменную долю/качество в ветке, сохранив general control |
| Русский ухудшается | Долю русских токенов, language ID, fertility и отдельный holdout | Смесь/replay и LR pilot с измерением языковых regressions |
| Resume меняет данные или результаты | Cursor, RNG, sampler, accumulation boundary и состояния optimizer | Сравнить непрерывный run и run с остановкой при одинаковом data manifest |

Таблица — диагностический порядок, не автоматический диагноз. Например, [Small Initialization](#t101) и [Kimi K2](#t108) показывают конкретные механизмы instability; они не доказывают, что любой spike лечится их методом.

<a name="recipe-manifest"></a>

### 14 · Что должно остаться после эксперимента

- **Постановка:** задача, baseline, dev/test, целевые языки, regression budget, ограничения времени и compute.
- **Данные:** source/revision, права и provenance, splits, extraction/dedup/decontamination, U и D по источникам, weights/exposure, shard checksums.
- **Модель:** полный config, точное N/active N, tokenizer/revision, vocabulary, objectives, masks, context curriculum, initialization.
- **Training:** code commit, зависимости, precision, optimizer/groups, LR/batch schedule, accumulation, seeds, parallel layout и topology.
- **Вычисления:** measured q, memory peaks, число GPU и модель hardware, время steps/eval/checkpoint/простоев, фактические GPU-hours, failed runs отдельно.
- **Восстановление:** weights, master weights/optimizer при необходимости, scheduler, RNG, global step, consumed tokens и data cursor. Проверить чтение checkpoint.
- **Отчёт:** кривые, конечные checkpoints, полный protocol evaluation, результаты и разброс важных сравнений, известные ограничения.

**После выбора маршрута:** [найти исходные работы](#papers) · [выбрать корпуса](#datasets) · [открыть практические материалы](#practical-resources) · [пересчитать ресурсы](src/LLM_pretraining_architectures_research/planning.py) · [вернуться к карте](#atlas).


<a name="papers"></a>

## Каталог исследований

Номера **T01–T135** — постоянные адреса карточек. Год относится к первой публикации или релизу, а проверенная редакция указана отдельно. **Паспорт / abstract** и **Abstract + официальный README** не означают чтения основного текста статьи; для **выборочного чтения** перечислены просмотренные разделы. Все величины B/T в описаниях означают миллиарды/триллионы; единицу — параметры, токены или байты — нужно читать рядом с числом.

<a name="scaling"></a>

### 01 · Масштаб и законы обучения

**14 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t09"></a>

<details>
<summary><strong>T09 · MIR и SoftQ · 2026</strong> · 2026-06-05</summary>

**[Data-Constrained Language Model Pretraining: Improved Regularization and Scaling Laws](https://arxiv.org/abs/2606.06888v2)**

**Авторы:** Zhiwei Xu и соавторы. **Первая публикация:** 2026-06-05. **Редакция:** v2.

**Охват проверки:** Выборочно: §3.4: setup, validation loss, baseline; abstract SoftQ.

**Вклад и результат.** Masked-input regularization добавляет вспомогательный next-token loss на маскированном входе. На моделях 72M–1.4B при ограниченном корпусе MIR улучшает validation loss сверх сильного weight decay. Для 1.4B на 100M уникальных DCLM-токенов средний loss меняется с 3,347 на 3,317. SoftQ описывает взаимодействие размера модели и данных.

**Условия и границы.** Эквивалент примерно 1,3× уникальных данных получен из fitted scaling law, а не добавлением реального корпуса. Проверка не доказывает такой же эффект в single-pass многотриллионном обучении; стоимость вспомогательного loss нужно учитывать.

**Читать рядом:** [Повторение данных в смеси · 2026](#t08) · [μP и μTransfer](#t10) · [Раздел](#scaling).

</details>

<a name="t08"></a>

<details>
<summary><strong>T08 · Повторение данных в смеси · 2026</strong> · 2026-05-12</summary>

**[Scaling Laws for Mixture Pretraining Under Data Constraints](https://arxiv.org/abs/2605.12715v2)**

**Авторы:** Anastasiia Sedova и соавторы. **Первая публикация:** 2026-05-12. **Редакция:** v2.

**Охват проверки:** Выборочно: §4: repetition; §22: ограничения и масштаб.

**Вклад и результат.** Более 2 000 запусков показывают: добавление общих данных позволяет многократно использовать редкий целевой корпус. В изученных смесях полезное повторение достигает 15–20 раз. Repetition-aware закон учитывает и насыщение целевых токенов, и регуляризацию общими данными.

**Условия и границы.** Крупнейшая модель — 939M; используется одна GPT-2-подобная архитектура. Гиперпараметры не оптимизировались совместно со смесью. Поэтому 15–20 эпох нельзя переносить как готовое правило на 70B модель или произвольный корпус.

**Читать рядом:** [Data Mixing Laws](#t07) · [MIR и SoftQ · 2026](#t09) · [Раздел](#scaling).

</details>

<a name="t129"></a>

<details>
<summary><strong>T129 · NCPL · прогноз по полной конфигурации</strong> · 2026-02-10</summary>

**[Configuration-to-Performance Scaling Law with Neural Ansatz](https://arxiv.org/abs/2602.10300v1)**

**Авторы:** Huaqing Zhang, Kaiyue Wen, Tengyu Ma. **Первая публикация:** 2026-02-10. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §4.1–4.2 и таблица 1.

**Вклад и результат.** Нейросетевой predictor учитывает N, D, optimizer и hyperparameters. После фильтрации используются 2549 Marin и 2581 StepLaw logs. На Marin OOD NCPL ft 1.7B получает final-loss MAE 0.0168 против 0.0240 у Chinchilla-law baseline, Spearman 0.9299 против 0.7670. Это прогноз loss; подбор LR/batch на StepLaw даёт losses, сопоставимые с fitted power-law baseline.

**Условия и границы.** OOD означает модели крупнее 430M внутри исследованного диапазона примерно до 1.2B, не проверенную экстраполяцию на 70B–1T. Нестабильные и прерванные runs исключены: predictor не проверен как детектор аварий. В некоторых OOD случаях предлагает завышенный LR. Улучшение над N/D baseline частично связано с дополнительными признаками.

**Читать рядом:** [Chinchilla](#t04) · [μP](#t10) · [Открытые logs](https://huggingface.co/datasets/zhqwqwq/NCPL-Pretraining-Logs) · [Раздел](#scaling).

</details>

<a name="t86"></a>

<details>
<summary><strong>T86 · Почему Kaplan и Chinchilla расходятся</strong> · 2024-06-27</summary>

**[Resolving Discrepancies in Compute-Optimal Scaling of Language Models](https://arxiv.org/abs/2406.19146v4)**

**Авторы:** Tomer Porian и соавторы. **Первая публикация:** 2024-06-27. **Редакция:** v4.

**Охват проверки:** Выборочно: введение и Figure 1: output-layer cost, warmup, optimizer tuning · [HTML-текст](https://arxiv.org/html/2406.19146v4).

**Вклад и результат.** Воспроизведение scaling experiments на OpenWebText2 и RefinedWeb объясняет расхождение тремя факторами: стоимость output layer, длительность warmup и настройка optimizer в зависимости от масштаба. После поправок найденное распределение compute согласуется с Chinchilla; исследование опирается на 900+ запусков.

**Условия и границы.** По выводу авторов, аккуратный learning-rate decay не является необходимым объяснением расхождения. Работа не делает один набор коэффициентов универсальным: меняются предположения о вычислениях и настройке малых моделей. Полезна как проверка методологии scaling fits, а не очередная формула без контекста.

**Читать рядом:** [Scaling laws · Kaplan](#t03) · [Chinchilla](#t04) · [μP и μTransfer](#t10) · [Раздел](#scaling).

</details>

<a name="t90"></a>

<details>
<summary><strong>T90 · Multi-token Prediction</strong> · 2024-04-30</summary>

**[Better & Faster Large Language Models via Multi-token Prediction](https://arxiv.org/abs/2404.19737v1)**

**Авторы:** Fabian Gloeckle и соавторы. **Первая публикация:** 2024-04-30. **Редакция:** v1.

**Охват проверки:** Выборочно: §2, таблица 1 и таблицы S3/S5: heads, decoding, температуры и overhead · [HTML-текст](https://arxiv.org/html/2404.19737v1).

**Вклад и результат.** Общий trunk и несколько heads предсказывают несколько следующих токенов. Для 13B авторы сообщают на 12% больше решённых HumanEval и на 17% MBPP задач относительно next-token baseline; heads также поддерживают self-speculative decoding. Таблица S5 отдельно показывает training overhead при разных размерах моделей: например, 1,09× времени для 13B и четырёх heads относительно next-token baseline.

**Условия и границы.** 12%/17% — относительный прирост числа решений, а не столько же процентных пунктов accuracy. До 3× относится к inference с конкретной процедурой decoding. В таблице 1 sampling temperatures выбраны по test scores; это oracle-подбор, важный для интерпретации pass@k.

**Читать рядом:** [GPT-3](#t02) · [DeepSeek-V3](#t44) · [LLaDA](#t53) · [Раздел](#scaling).

</details>

<a name="t91"></a>

<details>
<summary><strong>T91 · MiniCPM и Warmup–Stable–Decay</strong> · 2024-04-09</summary>

**[MiniCPM: Unveiling the Potential of Small Language Models with Scalable Training Strategies](https://arxiv.org/abs/2404.06395v3)**

**Авторы:** Shengding Hu и соавторы. **Первая публикация:** 2024-04-09. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** MiniCPM исследует малые модели с 1.2B и 2.4B non-embedding параметров и перенос масштабных решений через небольшие эксперименты. WSD schedule отделяет длинную stable phase от decay, облегчая продолжение обучения, domain adaptation и исследование разных token budgets.

**Условия и границы.** Заявления о более высоком оптимальном data/model ratio относятся к исследованному рецепту. WSD не гарантирует превосходства над хорошо настроенным cosine на любом бюджете; сравнивать полный token/compute budget и длительность финального decay. Non-embedding и total параметры различаются.

**Читать рядом:** [Chinchilla](#t04) · [Beyond Chinchilla](#t06) · [SmolLM3 · открытый рецепт](#t69) · [Раздел](#scaling).

</details>

<a name="t07"></a>

<details>
<summary><strong>T07 · Data Mixing Laws</strong> · 2024-03-25</summary>

**[Data Mixing Laws: Optimizing Data Mixtures by Predicting Language Modeling Performance](https://arxiv.org/abs/2403.16952v2)**

**Авторы:** Jiasheng Ye и соавторы. **Первая публикация:** 2024-03-25. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Предсказание loss смеси строится из небольших экспериментов с разными долями источников. В опыте с 1B моделью и 100B токенов подобранная смесь достигает качества стандартной смеси RedPajama, для которого той требовалось на 48% больше шагов.

**Условия и границы.** Выигрыш относится к определённым источникам и validation distribution. Fit нужно проверять при переносе на другой масштаб, языки и задачи. Оптимизация среднего loss может скрывать ухудшение отдельного домена.

**Читать рядом:** [Beyond Chinchilla](#t06) · [Повторение данных в смеси · 2026](#t08) · [Раздел](#scaling).

</details>

<a name="t06"></a>

<details>
<summary><strong>T06 · Beyond Chinchilla</strong> · 2023-12-31</summary>

**[Beyond Chinchilla-Optimal: Accounting for Inference in Language Model Scaling Laws](https://arxiv.org/abs/2401.00448v3)**

**Авторы:** Nikhil Sardana и соавторы. **Первая публикация:** 2023-12-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В оптимизацию добавлена стоимость inference. При большом числе будущих запросов выгоднее обучить меньшую модель дольше, чем выбирать размер только по стоимости предобучения. Авторы проверяют расширенные scaling laws на 47 моделях, включая режимы до 10 000 токенов на параметр.

**Условия и границы.** Оптимальный размер зависит от принятой модели стоимости serving и ожидаемого спроса. Это расчёт жизненного цикла модели, а не утверждение, что меньшее число параметров всегда лучше.

**Читать рядом:** [Когда данные заканчиваются](#t05) · [Data Mixing Laws](#t07) · [Раздел](#scaling).

</details>

<a name="t05"></a>

<details>
<summary><strong>T05 · Когда данные заканчиваются</strong> · 2023-05-25</summary>

**[Scaling Data-Constrained Language Models](https://arxiv.org/abs/2305.16264v5)**

**Авторы:** Niklas Muennighoff и соавторы. **Первая публикация:** 2023-05-25. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Более 400 запусков до 9B параметров и 900B обучающих токенов исследуют повторение ограниченного корпуса. В проверенных условиях до четырёх эпох дают близкую пользу к дополнительным уникальным данным; далее предельная отдача падает. Предложены scaling laws с эффективными ресурсами.

**Условия и границы.** Это не запрет на обучение более четырёх эпох. Оптимум зависит от бюджета, регуляризации и состава корпуса; смесь редких целевых данных с общими данными ведёт себя иначе, чем многократное повторение единственного источника.

**Читать рядом:** [Chinchilla](#t04) · [Beyond Chinchilla](#t06) · [Раздел](#scaling).

</details>

<a name="t04"></a>

<details>
<summary><strong>T04 · Chinchilla</strong> · 2022-03-29</summary>

**[Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556v1)**

**Авторы:** Jordan Hoffmann и соавторы. **Первая публикация:** 2022-03-29. **Редакция:** v1.

**Охват проверки:** Выборочно: §3: методы fit, allocation, таблицы 2–3.

**Вклад и результат.** Более 400 моделей использованы для оценки оптимального распределения бюджета между параметрами и токенами. Три метода дают близкие темпы роста обоих ресурсов. Chinchilla 70B с четырьмя объёмами данных Gopher превосходит Gopher 280B при сопоставимом train compute; MMLU — 67,5%.

**Условия и границы.** Около 20 токенов на параметр — ориентир конкретного режима, а не обязательный рецепт. Методы fit дают разные точные оптимумы. Расходы массового inference и ограниченный запас уникальных данных требуют другой постановки.

**Читать рядом:** [Почему Kaplan и Chinchilla расходятся](#t86) · [MiniCPM и Warmup–Stable–Decay](#t91) · [Scaling laws · Kaplan](#t03) · [Когда данные заканчиваются](#t05) · [Раздел](#scaling).

</details>

<a name="t10"></a>

<details>
<summary><strong>T10 · μP и μTransfer</strong> · 2022-03-07</summary>

**[Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer](https://arxiv.org/abs/2203.03466v2)**

**Авторы:** Greg Yang и соавторы. **Первая публикация:** 2022-03-07. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Maximal Update Parametrization позволяет переносить многие гиперпараметры с маленькой модели на большую. Приведены опыты с Transformer и ResNet; настройка через 40M модель улучшает опубликованный результат GPT-3 6.7B при затратах на tuning около 7% его pretraining cost.

**Условия и границы.** Перенос работает в согласованной параметризации и семействе архитектур. Это не разрешение без проверки переносить learning rate между любыми глубинами, MoE, optimizer или batch size. Отдельно различать стоимость поиска и основного запуска.

**Читать рядом:** [MIR и SoftQ · 2026](#t09) · [Раздел](#scaling).

</details>

<a name="t02"></a>

<details>
<summary><strong>T02 · GPT-3</strong> · 2020-05-28</summary>

**[Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165v4)**

**Авторы:** Tom B. Brown и соавторы. **Первая публикация:** 2020-05-28. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Авторы обучили авторегрессионную модель на 175B параметров и показали широкий набор задач в zero-, one- и few-shot режимах. Примеры задачи передаются в контексте; при оценке не требуется обновлять веса под каждую задачу. Работа связывает масштаб предобучения с in-context learning.

**Условия и границы.** Few-shot в этой статье не означает supervised fine-tuning. Результат сильно зависит от задачи, prompt и присутствия похожих текстов в данных; большой размер сам по себе не обеспечивает надёжного рассуждения.

**Читать рядом:** [Transformer](#t01) · [Scaling laws · Kaplan](#t03) · [Раздел](#scaling).

</details>

<a name="t03"></a>

<details>
<summary><strong>T03 · Scaling laws · Kaplan</strong> · 2020-01-23</summary>

**[Scaling Laws for Neural Language Models](https://arxiv.org/abs/2001.08361v1)**

**Авторы:** Jared Kaplan и соавторы. **Первая публикация:** 2020-01-23. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Систематические эмпирические зависимости языкового loss от параметров, данных и вычислений: степенные тренды наблюдаются на диапазоне в несколько порядков. Работа сделала возможным планирование больших запусков по серии меньших моделей.

**Условия и границы.** Предложенное распределение compute позже пересмотрено Chinchilla. Коэффициенты зависят от данных, архитектуры, расписания и режима обучения; зависимость cross-entropy не является законом роста любого downstream score.

**Читать рядом:** [GPT-3](#t02) · [Chinchilla](#t04) · [Раздел](#scaling).

</details>

<a name="t01"></a>

<details>
<summary><strong>T01 · Transformer</strong> · 2017-06-12</summary>

**[Attention Is All You Need](https://arxiv.org/abs/1706.03762v7)**

**Авторы:** Ashish Vaswani и соавторы. **Первая публикация:** 2017-06-12. **Редакция:** v7.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Архитектура encoder–decoder на attention без рекуррентных и свёрточных слоёв. На WMT14 English–German получены 28,4 BLEU; English–French — 41,8 BLEU после 3,5 дня на восьми GPU. Параллельное обучение последовательностей стало основой последующих LLM.

**Условия и границы.** Исходный эксперимент — машинный перевод, а не современное decoder-only предобучение. BLEU и затраты 2017 года не служат сравнением с сегодняшними моделями. Читать ради устройства блоков, multi-head attention и positional encoding.

**Читать рядом:** [RMSNorm](#t73) · [SwiGLU и GEGLU](#t74) · [GPT-3](#t02) · [Раздел](#scaling).

</details>

<a name="data"></a>

### 02 · Данные и смеси

**23 карточки** · [Карта](#atlas) · [Начало](#top)

<a name="t99"></a>

<details>
<summary><strong>T99 · DAiSy · отбор данных во время обучения</strong> · 2026-11-24</summary>

**[DAiSy: Online Data Selection by Adaptive Utility Estimation for LLM Pretraining](https://arxiv.org/abs/2611.32294v1)**

**Авторы:** Simin Fan и Martin Jaggi. **Дата:** 2026-11-24. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §3.2–3.3; §4: setup, target sets и baselines.

**Вклад и результат.** Линейный scorer на замороженных embeddings учится предсказывать полезность документов по градиентным сигналам обычных training steps. Он выбирает документы из окна кандидатов без отдельного полного backward для каждого кандидата. Основной стенд — 124M и 720M, по 33.6B токенов; рассмотрены benchmark-targeted и web-targeted режимы.

**Условия и границы.** Цена embeddings, обновления target-градиента и scorer не исчезает. В task-targeted опытах используются train-части benchmark; web-targeted режим исключает такой доступ. Результат нельзя переносить на frontier pretraining без проверки масштаба и полного compute.

**Открыть рядом:** [DoReMi](#t17) · [RegMix](#t18) · [FineWeb-Edu](#pd02) · [Раздел](#data).

</details>

<a name="t100"></a>

<details>
<summary><strong>T100 · Lev · разнообразие вместо одного quality score</strong> · 2026-09-26</summary>

**[Towards Scalable Data Diversification for Language Model Pretraining via Leverage Score Sampling](https://arxiv.org/abs/2609.32484v1)**

**Авторы:** Zailin Ma и соавторы. **Дата:** 2026-09-26. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §4.1–4.2, таблица 1: смеси, метрики, selection ratios.

**Вклад и результат.** Leverage-score отбор расширяет семантическое покрытие корпуса. При 50% отборе CommonCrawl средняя accuracy семи задач составляет 48.17 против 47.83 у DiSF и 46.86 у DSIR. Авторы также исследуют потерю кодового содержания после quality filtering. До 72× — ускорение процедуры отбора относительно DiSF.

**Условия и границы.** Разница 48.17 − 46.86 = 1.31 процентного пункта, а не относительных процента. Код оценивается в том числе через bits-per-byte, не только решённые задачи. Прирост Vendi score и скорость curation не равны ускорению всего обучения.

**Открыть рядом:** [D4](#t96) · [DCLM](#t16) · [StarCoderData](#pd21) · [Раздел](#data).

</details>

<a name="t104"></a>

<details>
<summary><strong>T104 · Curriculum learning · порядок данных</strong> · 2026-03</summary>

**[Beyond Random Sampling: Efficient Language Model Pretraining via Curriculum Learning](https://aclanthology.org/2026.eacl-long.271/)**

**Авторы:** Yang Zhang и соавторы. **Дата:** 2026-03. **Редакция:** EACL 2026.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** EACL 2026: более 200 моделей, до 100B токенов, три curriculum-стратегии и шесть difficulty signals. По abstract, для достижения baseline в ранней и средней фазах требуется на 18–45% меньше шагов; curriculum как warmup перед random sampling сохраняет улучшения.

**Условия и границы.** Основной текст в этом расширении не прочитан; численные утверждения ограничены abstract proceedings. Меньшее число шагов до промежуточного baseline не равно такому же сокращению стоимости полного обучения. Дата здесь — мартовская публикация EACL, не установленная первая дата препринта.

**Открыть рядом:** [DAiSy](#t99) · [CulturaX](#pd17) · [Scaling](#scaling) · [Раздел](#data).

</details>

<a name="t128"></a>

<details>
<summary><strong>T128 · DeMix · поиск смеси через model merging</strong> · 2026-01-31</summary>

**[Decouple Searching from Training: Scaling Data Mixing via Model Merging for Large Language Model Pre-training](https://arxiv.org/abs/2602.00747v3)**

**Авторы:** Shengrui Li и соавторы. **Первая публикация:** 2026-01-31. **Редакция:** v3 · 2026-05-29.

**Охват проверки:** Выборочно — HTML: §3 setup, таблицы 1–2.

**Вклад и результат.** Обучить component models, затем оценивать смеси через weighted merging вместо нового training для каждого ratio. На Qwen3-1.7B setup и 112 proxies таблица 2: DeMix при train cost 211B получает macro Spearman 0.81; training-based proxy при 1344B — 0.82. На 351B — 0.80, поэтому больше search cost не гарантирует монотонного улучшения. Проверка переноса включает 8B.

**Условия и границы.** B в таблице — эквивалент token-cost поиска, не число параметров и не final train budget. Бесплатного поиска нет: component training и оценка стоят ресурсов. Таблица 1 оценивает benchmark run в 0.3 H800 GPUh именно в этом setup. Корреляция proxy не доказывает глобальный оптимум смеси на новом масштабе.

**Читать рядом:** [RegMix](#t18) · [DoReMi](#t17) · [DAiSy](#t99) · [Раздел](#data).

</details>

<a name="t130"></a>

<details>
<summary><strong>T130 · Contamination · почему проверки Base недостаточно</strong> · 2026-01-03</summary>

**[The Impact of Post-training on Data Contamination](https://arxiv.org/abs/2601.06103v1)**

**Авторы:** Muhammed Yusuf Kocyigit, Caglar Yildirim. **Первая публикация:** 2026-01-03. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §3 и начало §4, abstract для общего вывода.

**Вклад и результат.** Контролируемое continued pretraining: Qwen2.5 0.5B/1.5B и Gemma3 1B/4B, 25B токенов. Пять копий GSM8K/MBPP test inserted в первые 2B, затем более 23B последующего обучения. Ранний score spike ослабевает к Base checkpoint, но SFT и GRPO могут снова проявить эффект утечки. Авторы также проверяют GSMPlus и HumanEval для оценки переноса.

**Условия и границы.** Нулевая видимая прибавка в Base не доказывает отсутствие запоминания. Дизайн — продолжение существующих моделей и искусственная ранняя contamination, не все варианты full pretraining. SFT/GRPO сопоставлены примерно по update steps, не полному compute. Вывод не означает, что RL очищает данные или делает benchmark безусловно надёжным.

**Читать рядом:** [Обзор exposure](#t131) · [Оценка](#evaluation) · [Post-training](LLM_posttraining_research.md) · [Раздел](#data).

</details>

<a name="t116"></a>

<details>
<summary><strong>T116 · FinePDFs · официальный релиз корпуса</strong> · 2025-09-07</summary>

**[FinePDFs](https://huggingface.co/datasets/HuggingFaceFW/finepdfs)**

**Авторы:** Hynek Kydlíček, Guilherme Penedo и Leandro von Werra. **Дата:** 2025-09-07. **Редакция:** web / dataset card, доступ 2026-12-03.

**Охват проверки:** Выборочно. Проверены: dataset card: comparison, ~36B-token ablations, changelog и extraction limitations.

**Вклад и результат.** Около 3T токенов из 475M PDF-документов в 1733 языках. Абляции обучают 1.67B-модели примерно на 36B токенов; смешивание PDF с HTML-корпусом улучшает результаты. Авторы рекомендуют в своём стенде держать PDF ниже 25% смеси. Документы в среднем длиннее HTML-корпусов.

**Условия и границы.** Дата первого релиза взята из changelog v1.0.0, а не из даты crawl. Это техническая dataset card, не отдельная рецензированная статья. Ошибки OCR, таблиц, порядка текста и неполные страницы остаются. В card есть расхождение 105/106 CommonCrawl snapshots; точное число здесь не закрепляется.

**Открыть рядом:** [FinePDFs](#pd04) · [FinePDFs-Edu](#pd05) · [FineWeb2](#t15) · [Раздел](#data).

</details>

<a name="t113"></a>

<details>
<summary><strong>T113 · Nemotron-CC-Math · сохранять формулы при extraction</strong> · 2025-08-20</summary>

**[Nemotron-CC-Math: A 133 Billion-Token-Scale High Quality Math Pretraining Dataset](https://arxiv.org/abs/2508.15096v2)**

**Авторы:** Rabeeh Karimi Mahabadi и соавторы. **Дата:** 2025-08-20. **Редакция:** v2.

**Охват проверки:** Выборочно. Проверены: §3: setup и два annealing budgets, таблица 1.

**Вклад и результат.** Lynx и LLM-cleaning сохраняют MathJax, KaTeX, MathML и код. Выпущены 133B токенов 3+ и вложенные 52B токенов 4+. Для оценки берут промежуточную Nemotron-T 8B после 9T токенов, меняют math-часть на 30% смеси и продолжают обучение на 100B либо 300B токенов.

**Условия и границы.** Числа +4.8…+12.6 на MATH из abstract относятся к разным baselines/режимам, не одному универсальному приросту. Это annealing ablation, а не независимое обучение каждой 8B-модели с нуля. Первая версия 2025; проверенная v2 вышла 26 ноября 2026.

**Открыть рядом:** [Скачать корпус](#pd27) · [FineMath](#pd24) · [MegaMath](#t112) · [Раздел](#data).

</details>

<a name="t15"></a>

<details>
<summary><strong>T15 · FineWeb2</strong> · 2025-06-26</summary>

**[FineWeb2: One Pipeline to Scale Them All -- Adapting Pre-Training Data Processing to Every Language](https://arxiv.org/abs/2506.20920v1)**

**Авторы:** Guilherme Penedo и соавторы. **Первая публикация:** 2025-06-26. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Показано, как адаптировать очистку веб-данных к множеству языков. Абляции проведены на девяти языках; результатом стал корпус более чем для 1 000 языков: около 20TB текста и 5B документов. Значимый вклад — воспроизводимая многоязычная обработка, а не только размер.

**Условия и границы.** Тысяча языков в релизе не означает тысячу одинаково подробно оценённых языков. Проверять language identification, письменности, доступные тесты и потерю редких разновидностей при фильтрации. Байты и число документов не равны token budget.

**Читать рядом:** [FineWeb и FineWeb-Edu](#t14) · [DataComp-LM · DCLM](#t16) · [Раздел](#data).

</details>

<a name="t112"></a>

<details>
<summary><strong>T112 · MegaMath · веб, код и синтетика</strong> · 2025-04-03</summary>

**[MegaMath: Pushing the Limits of Open Math Corpora](https://arxiv.org/abs/2504.02807v1)**

**Авторы:** Fan Zhou и соавторы. **Дата:** 2025-04-03. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §2.5 и таблица 1; §3.1–3.2: setup и extraction ablation.

**Вклад и результат.** 371.6B токенов по Llama-2 tokenizer: 279B web, 28.1B math-related code и 64.5B синтетики. Авторы сохраняют формулы при HTML extraction и проверяют этапы на TinyLlama с бюджетами 5/15/55B. В extraction ablation Core Avg меняется с 22.0 у обычной trafilatura до 23.8 после math-оптимизаций.

**Условия и границы.** Web-Pro является частью web-группы; повторно суммировать его с 279B нельзя. Code/Synth отличаются происхождением и лицензиями. Сравнение extraction на proxy не доказывает такой же эффект на frontier модели; token counts зависят от tokenizer.

**Открыть рядом:** [Корпус MegaMath](#pd26) · [Nemotron-CC-Math](#t113) · [daVinci](#t97) · [Раздел](#data).

</details>

<a name="t20"></a>

<details>
<summary><strong>T20 · Mixtera</strong> · 2025-02-27</summary>

**[Mixtera: A Data Plane for Foundation Model Training](https://arxiv.org/abs/2502.19790v3)**

**Авторы:** Maximilian Böther и соавторы. **Первая публикация:** 2025-02-27. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Отдельная data plane позволяет задавать смесь декларативно и менять её во время обучения, не переписывая dataloader. Система поддерживает запросы к метаданным и эксперименты с динамическими смесями; в тестах масштабируется до 256 GH200 без превращения подачи данных в bottleneck.

**Условия и границы.** Это исследование инфраструктуры данных, а не новая LLM или доказательство оптимальности какой-либо смеси. Результат throughput зависит от хранения, запросов и окружения. Версия v3 опубликована в феврале 2026; первая работа — 2025.

**Читать рядом:** [Deduplicating Training Data](#t19) · [Раздел](#data).

</details>

<a name="t133"></a>

<details>
<summary><strong>T133 · Data-Juicer 2.0 · система подготовки данных</strong> · 2024-12-23</summary>

**[Data-Juicer 2.0: Cloud-Scale Adaptive Data Processing for and with Foundation Models](https://arxiv.org/abs/2501.14755v3)**

**Авторы:** Daoyuan Chen и соавторы. **Первая публикация:** 2024-12-23. **Редакция:** v3 · 2025-10-29.

**Охват проверки:** Выборочно — HTML: §5.2–5.3, §6.1–6.5.

**Вклад и результат.** Composable operators, адаптивное исполнение, статистика после стадий и восстановление pipeline. В эксперименте Ray MinHash dedup на 5TB занимает 285.43 минуты на 640 CPU cores и 168.10 минуты на 1280; рост ресурсов не даёт линейного ускорения. На маленьких text workloads Ray overhead способен ухудшать результат; выбор standalone/Ray/cloud engine зависит от масштаба и I/O.

**Условия и границы.** Это время обработки данных, не ускорение обучения и не прирост качества модели. Cloud storage и engine влияют на числа; опубликованное сравнение с GPU Curator использует другой объём и hardware, поэтому из него нельзя вывести честный универсальный рейтинг. Первая submission — декабрь 2024, несмотря на ID 2501 и редакцию 2025.

**Читать рядом:** [DataTrove](#u19) · [Data-Juicer repository](#u20) · [NeMo Curator](#u21) · [Раздел](#data).

</details>

<a name="t18"></a>

<details>
<summary><strong>T18 · RegMix</strong> · 2024-07-01</summary>

**[RegMix: Data Mixture as Regression for Language Model Pre-training](https://arxiv.org/abs/2407.01492v2)**

**Авторы:** Qian Liu и соавторы. **Первая публикация:** 2024-07-01. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Вместо большого отдельного оптимизатора смеси авторы обучают много маленьких моделей и регрессию «пропорции → качество». Исходная сетка: 512 моделей на 1M параметров и 1B токенов; проверка включает более крупные модели и смеси.

**Условия и границы.** Маленькая proxy должна сохранять полезный порядок смесей при масштабировании. Экономия относительно DoReMi относится к опубликованной процедуре поиска. Валидация на одном распределении не гарантирует универсально лучшей смеси.

**Читать рядом:** [DoReMi](#t17) · [Deduplicating Training Data](#t19) · [Раздел](#data).

</details>

<a name="t14"></a>

<details>
<summary><strong>T14 · FineWeb и FineWeb-Edu</strong> · 2024-06-25</summary>

**[The FineWeb Datasets: Decanting the Web for the Finest Text Data at Scale](https://arxiv.org/abs/2406.17557v2)**

**Авторы:** Guilherme Penedo и соавторы. **Первая публикация:** 2024-06-25. **Редакция:** v2.

**Охват проверки:** Выборочно: §4: educational classifier, абляция 1.71B/350B.

**Вклад и результат.** FineWeb содержит 15T токенов из 96 snapshots Common Crawl. Educational classifier выделяет FineWeb-Edu на 1,3T. В абляции с 1.71B моделью на 350B токенов educational filtering поднимает MMLU примерно с 33% до 37%, ARC — с 46% до 57%.

**Условия и границы.** Критерий качества обучен на оценках Llama-3-70B-Instruct и ориентирован на образовательный текст. Прирост на knowledge benchmarks не означает равный выигрыш для всех доменов. Стоимость разметки и фильтрации — отдельная часть бюджета.

**Читать рядом:** [RefinedWeb](#t13) · [FineWeb2](#t15) · [Раздел](#data).

</details>

<a name="t16"></a>

<details>
<summary><strong>T16 · DataComp-LM · DCLM</strong> · 2024-06-17</summary>

**[DataComp-LM: In search of the next generation of training sets for language models](https://arxiv.org/abs/2406.11794v4)**

**Авторы:** Jeffrey Li и соавторы. **Первая публикация:** 2024-06-17. **Редакция:** v4.

**Охват проверки:** Выборочно: §4.5–4.6; §5 и таблица 8; приложение Q.2 / таблица 30; сопоставление с таблицей 33.

**Вклад и результат.** Бенчмарк фиксирует условия сравнения подготовки данных: pool 240T токенов, модели 412M–7B, 53 задачи. Финальный 7B checkpoint в таблице 8 получает 63,7% MMLU (около 64%): обучение использует смесь DCLM-baseline, StarCoder и ProofPile2, cooldown, model souping и расширение контекста; в этой таблице указан бюджет 2.6T токенов.

**Условия и границы.** Результат финального checkpoint нельзя приписать одной фильтрации веба: меняются состав данных и стадии обучения. 240T — исходный pool, а не train budget. Отдельная mixing-абляция показывает, что добавление источников не всегда помогает уже хорошо фильтрованному вебу. Сравнение с другими семействами не является matched-data абляцией.

**Читать рядом:** [FineWeb2](#t15) · [DoReMi](#t17) · [Раздел](#data).

</details>

<a name="t12"></a>

<details>
<summary><strong>T12 · Dolma</strong> · 2024-01-31</summary>

**[Dolma: an Open Corpus of Three Trillion Tokens for Language Model Pretraining Research](https://arxiv.org/abs/2402.00159v2)**

**Авторы:** Luca Soldaini и соавторы. **Первая публикация:** 2024-01-31. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Открытый англоязычный корпус примерно на 3T токенов и инструменты его подготовки: фильтрация, дедупликация и инспекция данных. Связка корпуса с обучением OLMo делает исследуемой значительную часть цепочки от сырого текста до модели.

**Условия и границы.** Карточка относится к исходной Dolma, а не всем последующим версиям. Доступный pipeline не отменяет необходимости проверять конкретный snapshot, настройки очистки, лицензии исходных компонентов и состав validation.

**Читать рядом:** [The Stack](#t92) · [The Pile](#t11) · [RefinedWeb](#t13) · [Раздел](#data).

</details>

<a name="t96"></a>

<details>
<summary><strong>T96 · D4: deduplication и diversity</strong> · 2023-08-23</summary>

**[D4: Improving LLM Pretraining via Document De-Duplication and Diversification](https://arxiv.org/abs/2308.12284v1)**

**Авторы:** Kushal Tirumala и соавторы. **Первая публикация:** 2023-08-23. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.1–4.4: fixed compute/data, цена отбора и validation distributions · [HTML-текст](https://arxiv.org/html/2308.12284v1).

**Вклад и результат.** Дедупликация и отбор по embeddings помогают выбрать разнообразный корпус. В опыте OPT 6.7B на 100B токенов отобранные данные достигают baseline perplexity примерно на 20% меньшим числом update steps. В отдельном ограниченном-data опыте удачно выбранные повторы полезнее случайных новых токенов.

**Условия и границы.** 20% меньше steps не равно 20% чистой экономии с учётом отбора: для 6.7B авторы вычитают около 888 GPU-hours подготовки из 4300 сэкономленных. Предсказания для 65B/175B — экстраполяции. Web-snapshot validation может ухудшаться, даже когда другие показатели растут.

**Читать рядом:** [Deduplicating Training Data](#t19) · [Когда данные заканчиваются](#t05) · [Повторение данных в смеси · 2026](#t08) · [Раздел](#data).

</details>

<a name="t88"></a>

<details>
<summary><strong>T88 · Textbooks Are All You Need · phi-1</strong> · 2023-06-20</summary>

**[Textbooks Are All You Need](https://arxiv.org/abs/2306.11644v2)**

**Авторы:** Suriya Gunasekar и соавторы. **Первая публикация:** 2023-06-20. **Редакция:** v2.

**Охват проверки:** Выборочно: §2.3–3: phi-1-base, epochs, CodeExercises и fine-tuning · [HTML-текст](https://arxiv.org/html/2306.11644v2).

**Вклад и результат.** Для 1.3B кодовой модели отбираются около 6B токенов веб-кода/текста и создаётся около 1B синтетических учебных материалов и упражнений. Phi-1-base достигает примерно 29% HumanEval; после fine-tuning на CodeExercises итоговый phi-1 получает 50,6% HumanEval и 55,5% MBPP pass@1.

**Условия и границы.** Смешивать final phi-1 и base нельзя: большой прирост связан с отдельной стадией упражнений. 7B размера корпуса не означает 7B seen tokens — pretraining повторяет данные. Нужно учитывать генератор GPT-3.5, стоимость подготовки и пределы проверки benchmark overlap.

**Читать рядом:** [FineWeb и FineWeb-Edu](#t14) · [TinyStories](#t89) · [StarCoder2 и The Stack v2](#t93) · [Раздел](#data).

</details>

<a name="t13"></a>

<details>
<summary><strong>T13 · RefinedWeb</strong> · 2023-06-01</summary>

**[The RefinedWeb Dataset for Falcon LLM: Outperforming Curated Corpora with Web Data, and Web Data Only](https://arxiv.org/abs/2306.01116v1)**

**Авторы:** Guilherme Penedo и соавторы. **Первая публикация:** 2023-06-01. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Фильтрованный и дедуплицированный Common Crawl позволяет обучать сильные модели без обязательного добавления вручную собранных корпусов. Авторы получили около 5T токенов и объявили публичный extract 600B; опубликованы модели 1.3B и 7.5B.

**Условия и границы.** Основной исследовательский корпус и публичная выборка различаются. Вывод касается проверенного набора задач и обработки веба; он не означает бесполезность кода, математики, книг или многоязычных источников в другом режиме.

**Читать рядом:** [Dolma](#t12) · [FineWeb и FineWeb-Edu](#t14) · [Раздел](#data).

</details>

<a name="t17"></a>

<details>
<summary><strong>T17 · DoReMi</strong> · 2023-05-17</summary>

**[DoReMi: Optimizing Data Mixtures Speeds Up Language Model Pretraining](https://arxiv.org/abs/2305.10429v4)**

**Авторы:** Sang Michael Xie и соавторы. **Первая публикация:** 2023-05-17. **Редакция:** v4.

**Охват проверки:** Выборочно: §3.1–3.2, Figure 3; proxy/reference budget и one-shot evaluation.

**Вклад и результат.** Веса доменов подбираются с помощью небольших reference и proxy моделей на 280M параметров, затем используются для обучения 8B. На The Pile средний exact match по пяти generative one-shot задачам растёт на 6,5 процентного пункта; baseline quality достигается примерно за 75k вместо 200k шагов (около 2,6× по числу шагов). [§3 и Figure 3](https://arxiv.org/html/2305.10429v4).

**Условия и границы.** Подбор требует двух малых моделей: reference и proxy, суммарно около 8% FLOPs полного 8B запуска в указанной конфигурации. Это дополнение к стоимости основного обучения, поэтому 2,6× по шагам не равно гарантированному end-to-end speedup. Веса зависят от корпуса и tokenizer; сравнение с oracle weights в GLaM использует другой протокол, чем The Pile.

**Читать рядом:** [DataComp-LM · DCLM](#t16) · [RegMix](#t18) · [Раздел](#data).

</details>

<a name="t89"></a>

<details>
<summary><strong>T89 · TinyStories</strong> · 2023-05-12</summary>

**[TinyStories: How Small Can Language Models Be and Still Speak Coherent English?](https://arxiv.org/abs/2305.07759v2)**

**Авторы:** Ronen Eldan и соавторы. **Первая публикация:** 2023-05-12. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Синтетические короткие рассказы с ограниченным словарём, созданные GPT-3.5/GPT-4, позволяют обучать модели меньше 10M параметров, генерирующие связные многоабзацные истории. Авторы предлагают GPT-4 grading по нескольким качествам текста, включая грамматику и согласованность.

**Условия и границы.** Узкое контролируемое распределение не доказывает общую компетентность маленькой LLM на произвольном тексте. Оценка другой LLM может иметь смещения; нужна проверка человеком и независимыми задачами. Бюджет и знания генератора синтетических данных не исчезают из происхождения корпуса.

**Читать рядом:** [Textbooks Are All You Need · phi-1](#t88) · [Pythia](#t71) · [Olmicro · 2026](#t70) · [Раздел](#data).

</details>

<a name="t92"></a>

<details>
<summary><strong>T92 · The Stack</strong> · 2022-11-20</summary>

**[The Stack: 3 TB of permissively licensed source code](https://arxiv.org/abs/2211.15533v1)**

**Авторы:** Denis Kocetkov и соавторы. **Первая публикация:** 2022-11-20. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Корпус 3.1TB permissively licensed кода на 30 языках сопровождается описанием сбора, governance и процедурой удаления. В опытах с Python decoders на 350M near-deduplication улучшает результаты; на выбранных text-to-code benchmarks удаётся воспроизвести сильное качество только на permissive subset.

**Условия и границы.** Лицензионный фильтр не является универсальной гарантией происхождения и совместимости любого файла. Карточка описывает первоначальный Stack, а не v2. Размер raw corpus в TB не равен числу training tokens, а Python-абляции не покрывают одинаково все языки.

**Читать рядом:** [Deduplicating Training Data](#t19) · [StarCoder2 и The Stack v2](#t93) · [Dolma](#t12) · [Раздел](#data).

</details>

<a name="t19"></a>

<details>
<summary><strong>T19 · Deduplicating Training Data</strong> · 2021-07-14</summary>

**[Deduplicating Training Data Makes Language Models Better](https://arxiv.org/abs/2107.06499v2)**

**Авторы:** Katherine Lee и соавторы. **Первая публикация:** 2021-07-14. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Дедупликация уменьшает запоминание и утечку между train и test, одновременно улучшая обучение. В опубликованных экспериментах модели воспроизводят запомненный текст примерно в десять раз реже; авторы анализируют и повторяющиеся фрагменты, и почти одинаковые документы.

**Условия и границы.** Дедупликация не является полной защитой приватности. Exact, substring и near-duplicate методы удаляют разные виды повторов. Очистка train–test overlap и удаление дублей внутри train решают связанные, но разные задачи.

**Читать рядом:** [D4: deduplication и diversity](#t96) · [RegMix](#t18) · [Mixtera](#t20) · [Раздел](#data).

</details>

<a name="t11"></a>

<details>
<summary><strong>T11 · The Pile</strong> · 2020-12-31</summary>

**[The Pile: An 800GB Dataset of Diverse Text for Language Modeling](https://arxiv.org/abs/2101.00027v1)**

**Авторы:** Leo Gao и соавторы. **Первая публикация:** 2020-12-31. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Корпус 825 GiB из 22 компонентов объединил веб, научные, технические и другие тексты. Статья показывает ценность разнообразия источников для языкового моделирования и стала важной общей базой открытых экспериментов.

**Условия и границы.** Первичная публикация — 31 декабря 2020, хотя arXiv ID начинается с 2101. Объём в байтах нельзя напрямую сравнивать с триллионами токенов. У компонентов разные происхождение, лицензии и распределения.

**Читать рядом:** [Dolma](#t12) · [Раздел](#data).

</details>

<a name="tokenization"></a>

### 03 · Токенизация и байты

**8 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t28"></a>

<details>
<summary><strong>T28 · Alignment without Transfer · 2026</strong> · 2026-11-20</summary>

**[Alignment without Transfer: Tokenization Impacts Cross-lingual Representations during Multilingual Language Model Pretraining](https://arxiv.org/abs/2611.27491v1)**

**Авторы:** Jonathan von Rad и соавторы. **Первая публикация:** 2026-11-20. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.2: bilingual transfer и matched exposure.

**Вклад и результат.** 39 mono-/bilingual моделей на 1B параметров обучены с вариациями tokenizer на английском, немецком, французском, арабском и китайском. Более справедливое распределение словаря усиливает alignment и sharing знаний, но cross-lingual transfer существенно не улучшается.

**Условия и границы.** Transfer сравнивается при одинаковом количестве токенов целевого языка; направление языковой пары существенно. Межалфавитный разрыв сохраняется. Улучшение внутренней метрики представлений поэтому нельзя само по себе выдавать за улучшение переноса знаний.

**Читать рядом:** [Как оценивать tokenizer · 2026](#t27) · [Раздел](#tokenization).

</details>

<a name="t27"></a>

<details>
<summary><strong>T27 · Как оценивать tokenizer · 2026</strong> · 2026-10-15</summary>

**[No Single Tokenizer Feature Reliably Predicts Downstream Language Model Performance](https://arxiv.org/abs/2610.21679v2)**

**Авторы:** Antonio Lopardo и соавторы. **Первая публикация:** 2026-10-15. **Редакция:** v2.

**Охват проверки:** Выборочно: §6, §6.1–6.2: перенос корреляций между suites.

**Вклад и результат.** Анализ 159 моделей и более 200 model–language оценок на девяти языках: ни одна из проверенных intrinsic метрик не предсказывает downstream качество устойчиво между семействами, языками и задачами. Даже сильные локальные корреляции могут менять знак при переносе.

**Условия и границы.** Это не утверждение, что токенизация не важна: разные tokenizers дают разные результаты. Вывод касается надёжности простых proxy-метрик. U-statistic тоже не становится универсальным критерием; нужен controlled pretraining и оценка целевых задач.

**Читать рядом:** [CoBPE · 2026](#t26) · [Alignment without Transfer · 2026](#t28) · [Раздел](#tokenization).

</details>

<a name="t26"></a>

<details>
<summary><strong>T26 · CoBPE · 2026</strong> · 2026-10-04</summary>

**[More Than Words: Compositional Tokenization for Efficient Language Models](https://arxiv.org/abs/2610.05597v1)**

**Авторы:** Yuval Reif и соавторы. **Первая публикация:** 2026-10-04. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.1–4.2 и таблица 2: compute и raw-text exposure.

**Вклад и результат.** Токен состоит из базовой лексической единицы и модификаторов поверхности; модель совместно предсказывает структуру. При близком train compute на 780M/1.3B модели последовательности сокращаются на 30%; среднее по 30 задачам растёт 30,4→31,6 и 33,3→34,6.

**Условия и границы.** В основной английской абляции одинаков token budget, но CoBPE показывает модели больше исходного текста. Входное и выходное представления также меняются. Перенос на большие многоязычные модели пока нельзя считать установленным.

**Читать рядом:** [SuperBPE](#t25) · [Как оценивать tokenizer · 2026](#t27) · [Раздел](#tokenization).

</details>

<a name="t25"></a>

<details>
<summary><strong>T25 · SuperBPE</strong> · 2025-03-17</summary>

**[SuperBPE: Space Travel for Language Models](https://arxiv.org/abs/2503.13423v3)**

**Авторы:** Alisa Liu и соавторы. **Первая публикация:** 2025-03-17. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Обучение словаря сначала выделяет subwords, затем разрешает units через пробелы. При словаре 200k текст кодируется до 33% меньшим числом токенов. В matched-compute опытах с 8B LLM авторы получают +4,0 процентного пункта среднего качества на 30 задачах и +8,2 пункта MMLU.

**Условия и границы.** Одинаковое число токенов не означает одинаковый объём исходного текста. Указанная экономия inference относится к протоколу авторов. Плотная сегментация должна проверяться вместе с vocabulary size, скоростью декодирования, языками и задачами на строки.

**Читать рядом:** [Byte Latent Transformer · BLT](#t24) · [CoBPE · 2026](#t26) · [Раздел](#tokenization).

</details>

<a name="t24"></a>

<details>
<summary><strong>T24 · Byte Latent Transformer · BLT</strong> · 2024-12-13</summary>

**[Byte Latent Transformer: Patches Scale Better Than Tokens](https://arxiv.org/abs/2412.09871v1)**

**Авторы:** Artidoro Pagnoni и соавторы. **Первая публикация:** 2024-12-13. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** BLT динамически объединяет байты в patches по предсказуемости текста; тяжёлый latent transformer работает с patches, локальные модули — с байтами. Исследование масштабируется до 8B параметров и 4T байтов, сравнивает модели при заданных FLOPs.

**Условия и границы.** 4T — байты, не 4T subword токенов. Качество и экономия зависят от patching, локальных encoder/decoder и распределения текста. Отсутствие фиксированного словаря не делает обработку длинных входов бесплатной.

**Читать рядом:** [ByT5](#t23) · [SuperBPE](#t25) · [Раздел](#tokenization).

</details>

<a name="t23"></a>

<details>
<summary><strong>T23 · ByT5</strong> · 2021-05-28</summary>

**[ByT5: Towards a token-free future with pre-trained byte-to-byte models](https://arxiv.org/abs/2105.13626v3)**

**Авторы:** Linting Xue и соавторы. **Первая публикация:** 2021-05-28. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Byte-to-byte encoder–decoder обходится без обучаемого subword словаря. Авторы демонстрируют конкурентное качество, улучшенную устойчивость к шуму и полезные свойства на задачах, чувствительных к написанию.

**Условия и границы.** Token-free здесь означает отсутствие subword segmentation; байты всё равно дискретные входные единицы. Последовательности становятся длиннее. Результаты encoder–decoder нельзя автоматически переносить на causal LLM той же заявленной размерности.

**Читать рядом:** [SentencePiece](#t22) · [Byte Latent Transformer · BLT](#t24) · [Раздел](#tokenization).

</details>

<a name="t22"></a>

<details>
<summary><strong>T22 · SentencePiece</strong> · 2018-08-19</summary>

**[SentencePiece: A simple and language independent subword tokenizer and detokenizer for Neural Text Processing](https://arxiv.org/abs/1808.06226v1)**

**Авторы:** Taku Kudo и соавторы. **Первая публикация:** 2018-08-19. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Токенизация и обучение словаря прямо на сырых строках, без обязательной отдельной сегментации по словам. Реализация с C++ и Python помогла сделать preprocessing воспроизводимым и пригодным для языков с разными правилами пробелов.

**Условия и границы.** SentencePiece — библиотека и формат обработки, а не название одного алгоритма: важно различать BPE, unigram, нормализацию и special tokens. Сравнение в исходной работе — NMT, а не современный benchmark всех LLM tokenizers.

**Читать рядом:** [BPE для нейросетевого NLP](#t21) · [ByT5](#t23) · [Раздел](#tokenization).

</details>

<a name="t21"></a>

<details>
<summary><strong>T21 · BPE для нейросетевого NLP</strong> · 2015-08-31</summary>

**[Neural Machine Translation of Rare Words with Subword Units](https://arxiv.org/abs/1508.07909v5)**

**Авторы:** Rico Sennrich и соавторы. **Первая публикация:** 2015-08-31. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Subword units позволяют переводить редкие и ранее не встречавшиеся слова без фиксированного словаря целых слов. На WMT15 авторы сообщают улучшения до +1,1 BLEU для English–German и +1,3 для English–Russian относительно baseline с обратным словарным переводом.

**Условия и границы.** Это адаптация BPE к NMT, опубликованная сначала в 2015 и на ACL 2016. Современный byte-level BPE имеет дополнительные детали; исторические результаты нельзя объявлять прямой абляцией tokenizer для decoder-only LLM.

**Читать рядом:** [SentencePiece](#t22) · [Раздел](#tokenization).

</details>

<a name="attention"></a>

### 04 · Attention и длинный контекст

**12 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t36"></a>

<details>
<summary><strong>T36 · FlashAttention-4 · 2026</strong> · 2026-03-05</summary>

**[FlashAttention-4: Algorithm and Kernel Pipelining Co-Design for Asymmetric Hardware Scaling](https://arxiv.org/abs/2603.05451v1)**

**Авторы:** Ted Zadouri и соавторы. **Первая публикация:** 2026-03-05. **Редакция:** v1.

**Охват проверки:** Выборочно: §5–6: B200, baselines, параметры benchmark, compile time.

**Вклад и результат.** Переработка pipeline под Blackwell учитывает, что tensor cores растут быстрее пропускной способности памяти и вычисления экспоненты. На B200 BF16 FA4 достигает до 1,3× относительно cuDNN 9.13 и 2,7× относительно Triton; пик — 1613 TFLOP/s, около 71%.

**Условия и границы.** Это attention microbenchmarks на заданных формах и длинах, не ускорение обучения целой LLM. Новые cuDNN уже включают часть техник. Упомянутые 20–30× относятся к времени компиляции CuTe-DSL kernels относительно C++ templates.

**Читать рядом:** [Native Sparse Attention · NSA](#t35) · [LongRoPE](#t37) · [Раздел](#attention).

</details>

<a name="t110"></a>

<details>
<summary><strong>T110 · Gated Attention · нелинейность после SDPA</strong> · 2025-05-10</summary>

**[Gated Attention for Large Language Models: Non-linearity, Sparsity, and Attention-Sink-Free](https://arxiv.org/abs/2505.06708v1)**

**Авторы:** Zihan Qiu и соавторы. **Дата:** 2025-05-10. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §3.1–3.2, таблица 1: model sizes, бюджет и gating variants.

**Вклад и результат.** Head-specific sigmoid gate после SDPA улучшает качество и стабильность attention. В таблице 1 на 400B токенов 15B-MoE: average PPL 6.026 → 5.761, MMLU 58.79 → 60.82; gate добавляет около 201M параметров. Исследованы расположение, granularity и формы gating.

**Условия и границы.** Пул содержит 3.5T токенов, но конкретная абляция таблицы 1 обучена на 400B: это не 3.5T на каждый вариант. Добавленная ёмкость контролируется дополнительными baselines. Здесь закреплена arXiv v1; таблицы conference version могут отличаться.

**Открыть рядом:** [Small Initialization](#t101) · [GQA](#t31) · [Attention](#attention) · [Раздел](#attention).

</details>

<a name="t35"></a>

<details>
<summary><strong>T35 · Native Sparse Attention · NSA</strong> · 2025-02-16</summary>

**[Native Sparse Attention: Hardware-Aligned and Natively Trainable Sparse Attention](https://arxiv.org/abs/2502.11089v2)**

**Авторы:** Jingyang Yuan и соавторы. **Первая публикация:** 2025-02-16. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Три ветви attention объединяют сжатие контекста, выбор нужных блоков и локальное окно. Механизм проектируется совместно с kernels и обучается end-to-end; эксперименты показывают эффективность при контексте 64k, включая training и decoding.

**Условия и границы.** NSA меняет вычисляемое внимание, тогда как FlashAttention оптимизирует точное dense attention. Выигрыш по длинному контексту требует сопоставления качества, бюджета обучения и полноты retrieval; sparse не означает автоматически лучше на всех длинах.

**Читать рядом:** [FlashAttention-3](#t34) · [FlashAttention-4 · 2026](#t36) · [Раздел](#attention).

</details>

<a name="t34"></a>

<details>
<summary><strong>T34 · FlashAttention-3</strong> · 2024-07-11</summary>

**[FlashAttention-3: Fast and Accurate Attention with Asynchrony and Low-precision](https://arxiv.org/abs/2407.08608v2)**

**Авторы:** Jay Shah и соавторы. **Первая публикация:** 2024-07-11. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Для Hopper переработаны асинхронный pipeline и низкая точность. На H100 FP16 реализация даёт примерно 1,5–2× относительно FA2, до 740 TFLOP/s; FP8 вариант достигает около 1,2 PFLOP/s в измерениях авторов.

**Условия и границы.** Это оптимизация под архитектуру Hopper и определённые формы attention. Изменение численной ошибки FP8 сравнивается с выбранным FP8 baseline; нельзя читать скорость kernel как ускорение всех optimizer steps или переносить её на любой GPU.

**Читать рядом:** [FlashAttention-2](#t33) · [Native Sparse Attention · NSA](#t35) · [Раздел](#attention).

</details>

<a name="t37"></a>

<details>
<summary><strong>T37 · LongRoPE</strong> · 2024-02-21</summary>

**[LongRoPE: Extending LLM Context Window Beyond 2 Million Tokens](https://arxiv.org/abs/2402.13753v1)**

**Авторы:** Yiran Ding и соавторы. **Первая публикация:** 2024-02-21. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Неравномерная интерполяция RoPE и прогрессивное расширение позволяют довести поддерживаемое окно до 2048k. Авторы используют до 1 000 fine-tuning шагов на длинах до 256k, затем дополнительную интерполяцию; отдельно восстанавливают short-context качество.

**Условия и границы.** Работа относится к расширению уже обученной модели и служит мостом к continued pretraining. Поддерживаемая длина, perplexity, needle retrieval и полноценное рассуждение по всему документу — разные показатели; длинное окно увеличивает стоимость.

**Читать рядом:** [YaRN · редакция 2026](#t94) · [Lost in the Middle](#t95) · [FlashAttention-4 · 2026](#t36) · [Раздел](#attention).

</details>

<a name="t94"></a>

<details>
<summary><strong>T94 · YaRN · редакция 2026</strong> · 2023-08-31</summary>

**[YaRN: Efficient Context Window Extension of Large Language Models](https://arxiv.org/abs/2309.00071v3)**

**Авторы:** Bowen Peng и соавторы. **Первая публикация:** 2023-08-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Compute-efficient расширение RoPE context window позволяет использовать контексты заметно длиннее исходного обучения. В abstract авторы сообщают примерно в 10 раз меньше training tokens и в 2,5 раза меньше шагов относительно прежних методов расширения.

**Условия и границы.** Множители относятся к указанным авторами baselines, а не любому способу long-context training. Первая публикация — 2023; здесь закреплена v3 от 6 февраля 2026. По одному abstract нельзя утверждать, какие изменения внесены именно в эту редакцию. Длина окна не гарантирует одинаковое качество по всем позициям.

**Читать рядом:** [RoPE / RoFormer](#t29) · [LongRoPE](#t37) · [Lost in the Middle](#t95) · [Раздел](#attention).

</details>

<a name="t33"></a>

<details>
<summary><strong>T33 · FlashAttention-2</strong> · 2023-07-17</summary>

**[FlashAttention-2: Faster Attention with Better Parallelism and Work Partitioning](https://arxiv.org/abs/2307.08691v1)**

**Авторы:** Tri Dao. **Первая публикация:** 2023-07-17. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Перераспределение работы между thread blocks и warps уменьшает лишние операции и улучшает загрузку GPU. Авторы получают примерно 2× относительно первой версии и 50–73% теоретической производительности A100 в attention kernels.

**Условия и границы.** Kernel utilization и MFU всей модели — разные величины. Множитель относительно FlashAttention-1 не переносится автоматически на современные kernels или всю тренировку. Полезно читать вместе с исходной IO-моделью и последующими поколениями GPU.

**Читать рядом:** [FlashAttention](#t32) · [FlashAttention-3](#t34) · [Раздел](#attention).

</details>

<a name="t95"></a>

<details>
<summary><strong>T95 · Lost in the Middle</strong> · 2023-07-06</summary>

**[Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172v3)**

**Авторы:** Nelson F. Liu и соавторы. **Первая публикация:** 2023-07-06. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В multi-document QA и key-value retrieval качество заметно зависит от позиции нужной информации. Для изученных моделей результаты часто выше, когда релевантный фрагмент находится в начале или конце контекста, и хуже в середине, даже у моделей с длинным окном.

**Условия и границы.** Это диагностика использования контекста, а не метод предобучения. Исходные модели и протоколы относятся к 2023 году; форму кривой нужно заново измерять для современных систем. Работа важна как противовес сравнению архитектур только по максимально допустимому числу токенов.

**Читать рядом:** [ALiBi](#t30) · [LongRoPE](#t37) · [Ring Attention](#t84) · [Раздел](#attention).

</details>

<a name="t31"></a>

<details>
<summary><strong>T31 · Grouped-Query Attention · GQA</strong> · 2023-05-22</summary>

**[GQA: Training Generalized Multi-Query Transformer Models from Multi-Head Checkpoints](https://arxiv.org/abs/2305.13245v3)**

**Авторы:** Joshua Ainslie и соавторы. **Первая публикация:** 2023-05-22. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Группы query heads делят key/value heads. Авторы показывают промежуточную точку между MHA и MQA: близкое к MHA качество с высокой скоростью inference. Переобучение существующих MHA checkpoints использует около 5% исходного pretraining compute.

**Условия и границы.** Основной выигрыш связан с KV cache и inference, а не гарантированным ускорением всей тренировки. Число KV-групп и длина контекста меняют компромисс. Не путать head sharing с выбором sparse attention pattern.

**Читать рядом:** [DeepSeek-V2 и MLA](#t80) · [ALiBi](#t30) · [FlashAttention](#t32) · [Раздел](#attention).

</details>

<a name="t32"></a>

<details>
<summary><strong>T32 · FlashAttention</strong> · 2022-05-27</summary>

**[FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness](https://arxiv.org/abs/2205.14135v2)**

**Авторы:** Tri Dao и соавторы. **Первая публикация:** 2022-05-27. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** IO-aware tiling позволяет вычислять точный dense attention, избегая материализации полной матрицы в HBM. Работа показывает сильную экономию памяти и ускорение; один из примеров — примерно 3× end-to-end для GPT-2 при длине 1k.

**Условия и границы.** Вычислительная сложность dense attention остаётся квадратичной по длине. Линейная дополнительная память не означает линейное число FLOPs. Ускорение зависит от baseline, batch, dtype и GPU; точность здесь — математическая, с обычными floating-point различиями.

**Читать рядом:** [Grouped-Query Attention · GQA](#t31) · [FlashAttention-2](#t33) · [Раздел](#attention).

</details>

<a name="t30"></a>

<details>
<summary><strong>T30 · ALiBi</strong> · 2021-08-27</summary>

**[Train Short, Test Long: Attention with Linear Biases Enables Input Length Extrapolation](https://arxiv.org/abs/2108.12409v2)**

**Авторы:** Ofir Press и соавторы. **Первая публикация:** 2021-08-27. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Линейный позиционный bias добавляется к attention scores вместо отдельных embeddings позиций. Модель 1.3B, обученная на длине 1024, экстраполирует на 2048 с качеством сравнения с sinusoidal моделью, обученной на 2048; сообщается 11% экономии времени и памяти.

**Условия и границы.** Выигрыш относится к конкретной архитектуре и длинам. Экстраполяция 1k→2k не доказывает надёжную работу на миллионах токенов. Языковой perplexity и способность извлекать факты с дальних позиций проверяются отдельно.

**Читать рядом:** [RoPE / RoFormer](#t29) · [Grouped-Query Attention · GQA](#t31) · [Раздел](#attention).

</details>

<a name="t29"></a>

<details>
<summary><strong>T29 · RoPE / RoFormer</strong> · 2021-04-20</summary>

**[RoFormer: Enhanced Transformer with Rotary Position Embedding](https://arxiv.org/abs/2104.09864v5)**

**Авторы:** Jianlin Su и соавторы. **Первая публикация:** 2021-04-20. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Rotary position embedding кодирует позицию вращением query/key; скалярное произведение получает зависимость от относительного смещения. Работа связывает позиционное представление с устройством attention и проверяет его на языковых задачах.

**Условия и границы.** RoPE сам по себе не гарантирует работу на сколь угодно длинном контексте. Важны частоты, обученная длина, масштабирование позиций и последующее обучение. Различать математическое свойство относительных позиций и качество long-context retrieval.

**Читать рядом:** [ALiBi](#t30) · [Раздел](#attention).

</details>

<a name="moe"></a>

### 05 · Mixture-of-Experts

**14 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t121"></a>

<details>
<summary><strong>T121 · DeepSeek-V4.1-Flash · CED и сжатие KV</strong> · 2026-09-17</summary>

**[DeepSeek-V4.1-Flash: Pushing the Limits of KV Cache Compression](https://arxiv.org/abs/2609.19969v1)**

**Авторы:** DeepSeek-AI. **Первая публикация / дата записи:** 2026-09-17. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: введение, §3.2.2, §4.1–4.2.

**Вклад и результат.** Мультимодальный backbone 552B: Causal Encoder–Decoder активирует 8B при prefill и 16B при decode. Предобучение на 45T токенов: sparse attention с нуля при 64K, расширение до 1M на 34T. CSA2 с межслойным reuse и FP4 KV даёт global KV cache 890 bytes/token — около четверти V4-Flash; persistent cache с SWA Bounded Replay — около одной восьмой. Batch фиксирован на 100.6M токенов.

**Условия и границы.** Это размеры конкретных частей inference cache, не всей памяти обучения. Bounded Replay приблизителен и не математически эквивалентен полному проходу. Разные active counts для prefill/decode делают единую оценку 6ND по одному active N особенно грубой. Статья опубликована 17 сентября; API-анонс был 10 сентября.

**Читать рядом:** [DeepSeek-V4 preview](#t45) · [Обновление 1017](#t122) · [Веса](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash) · [Раздел](#moe).

</details>

<a name="t45"></a>

<details>
<summary><strong>T45 · DeepSeek-V4 · 2026</strong> · 2026-04-26</summary>

**[DeepSeek-V4: Towards Highly Efficient Million-Token Context Intelligence](https://arxiv.org/abs/2606.19348v1)**

**Авторы:** DeepSeek-AI и соавторы. **Первая публикация:** 2026-04-26. **Редакция:** v1.

**Охват проверки:** Выборочно: §4.2: параметры Flash/Pro и training setups.

**Вклад и результат.** Preview включает Pro 1.6T total / 49B active и Flash 284B / 13B. Совмещены compressed/sparse attention, mHC и Muon. В разделе pretraining: 33T токенов для Pro и 32T для Flash, контекст до 1M.

**Условия и границы.** Заявленные 27% single-token inference FLOPs и 10% KV cache относительно V3.2 относятся к контексту 1M, а не к полной стоимости предобучения. Максимальные reasoning scores относятся к post-training и выбранному effort. Открытые веса не означают открытый исходный корпус.

**Читать рядом:** [DeepSeek-V3](#t44) · [OLMoE](#t46) · [Раздел](#moe).

</details>

<a name="t105"></a>

<details>
<summary><strong>T105 · LatentMoE · эксперты в меньшем пространстве</strong> · 2026-01-26</summary>

**[LatentMoE: Toward Optimal Accuracy per FLOP and Parameter in Mixture of Experts](https://arxiv.org/abs/2601.18089v1)**

**Авторы:** Venmugil Elango и соавторы. **Дата:** 2026-01-26. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: введение/Figure 1; §4–4.1: параметры моделей и compression ablations.

**Вклад и результат.** Проекция перед expert routing переносит вычисления и передачу токенов в меньшее latent space. Сэкономленный бюджет можно потратить на большее число total и active experts. Исследованы Transformer MoE до 95B total / 8B active и гибрид Mamba–attention; в абляциях сжатие до 4× сохраняет качество.

**Условия и границы.** У работы есть разные конфигурации: сохранить качество и уменьшить стоимость либо повысить качество при близкой стоимости. Их преимущества нельзя складывать. Теоретическая экономия трафика не гарантирует такое же end-to-end ускорение.

**Открыть рядом:** [Nemotron Ultra](#t98) · [Head Parallel](#t106) · [Spectral Control](#t107) · [Раздел](#moe).

</details>

<a name="t44"></a>

<details>
<summary><strong>T44 · DeepSeek-V3</strong> · 2024-12-27</summary>

**[DeepSeek-V3 Technical Report](https://arxiv.org/abs/2412.19437v2)**

**Авторы:** DeepSeek-AI и соавторы. **Первая публикация:** 2024-12-27. **Редакция:** v2.

**Охват проверки:** Выборочно: введение, таблица 1 и оговорка о training costs.

**Вклад и результат.** 671B total / 37B active, 14.8T токенов: MoE сочетается с MLA, балансировкой, multi-token prediction и FP8. Отчёт указывает 2.664M H800 GPU-hours на предобучение; вместе с context extension и post-training — 2.788M.

**Условия и границы.** Оценка $5.576M использует $2 за GPU-hour и относится к официальному обучению; предыдущие исследования и абляции исключены. Это не полная стоимость проекта. Отдельно сравнивать Base и Chat; «auxiliary-loss-free» балансировка не означает отсутствия любых дополнительных loss в системе.

**Читать рядом:** [DeepSeekMoE](#t43) · [DeepSeek-V4 · 2026](#t45) · [Раздел](#moe).

</details>

<a name="t46"></a>

<details>
<summary><strong>T46 · OLMoE</strong> · 2024-09-03</summary>

**[OLMoE: Open Mixture-of-Experts Language Models](https://arxiv.org/abs/2409.02060v2)**

**Авторы:** Niklas Muennighoff и соавторы. **Первая публикация:** 2024-09-03. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Открытая MoE-модель 7B total / 1B active обучена на 5T токенов. Релиз включает данные, код, веса и логи; исследуются маршрутизация и специализация. Удобный материал для изучения sparse training вне закрытого промышленного стека.

**Условия и границы.** Не сравнивать её 1B active с dense 1B по памяти, числу хранимых весов или полной цене запуска. Base и Instruct разделены. «Fully open» проверяется по конкретным артефактам, версии данных и доступности промежуточных checkpoints.

**Читать рядом:** [DeepSeek-V4 · 2026](#t45) · [Раздел](#moe).

</details>

<a name="t80"></a>

<details>
<summary><strong>T80 · DeepSeek-V2 и MLA</strong> · 2024-05-07</summary>

**[DeepSeek-V2: A Strong, Economical, and Efficient Mixture-of-Experts Language Model](https://arxiv.org/abs/2405.04434v5)**

**Авторы:** DeepSeek-AI и соавторы. **Первая публикация:** 2024-05-07. **Редакция:** v5.

**Охват проверки:** Выборочно: §2.1.2: MLA compression; введение: сравнение с DeepSeek 67B · [HTML-текст](https://arxiv.org/html/2405.04434v5).

**Вклад и результат.** 236B total / 21B active, 8.1T обучающих токенов. Multi-head Latent Attention сжимает K/V в low-rank latent vector; DeepSeekMoE уменьшает active FFN compute. Относительно DeepSeek 67B отчёт заявляет на 93,3% меньший KV cache и до 5,76× максимального generation throughput.

**Условия и границы.** Сравнение с DeepSeek 67B не изолирует одну MLA: меняются архитектура и полный рецепт. Throughput относится к inference и зависит от batch/длины; уменьшение cache не равно такому же уменьшению train memory. Base, SFT и RL варианты имеют разные результаты.

**Читать рядом:** [Grouped-Query Attention · GQA](#t31) · [DeepSeekMoE](#t43) · [DeepSeek-V3](#t44) · [Раздел](#moe).

</details>

<a name="t43"></a>

<details>
<summary><strong>T43 · DeepSeekMoE</strong> · 2024-01-11</summary>

**[DeepSeekMoE: Towards Ultimate Expert Specialization in Mixture-of-Experts Language Models](https://arxiv.org/abs/2401.06066v1)**

**Авторы:** Damai Dai и соавторы. **Первая публикация:** 2024-01-11. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Fine-grained expert segmentation и shared experts помогают разделять общие и специализированные знания. Изучены масштабы 2B, 16B и 145B; для 16B сообщается качество уровня Llama 2 7B при примерно 40% её вычислений в протоколе авторов.

**Условия и границы.** Active FLOPs, число экспертов и распределённые затраты — разные оси. Сравнение не делает модели одинаковыми по данным или памяти. Важно смотреть специализацию, routing и общий рецепт, а не интерпретировать экспертов как готовые человеческие темы.

**Читать рядом:** [DeepSeek-V2 и MLA](#t80) · [Mixtral 8×7B](#t42) · [DeepSeek-V3](#t44) · [Раздел](#moe).

</details>

<a name="t42"></a>

<details>
<summary><strong>T42 · Mixtral 8×7B</strong> · 2024-01-08</summary>

**[Mixtral of Experts](https://arxiv.org/abs/2401.04088v1)**

**Авторы:** Albert Q. Jiang и соавторы. **Первая публикация:** 2024-01-08. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В каждом слое восемь FFN experts, из которых на токен выбираются два. У модели около 47B total и 13B active параметров, окно 32k. Она показывает сильные результаты при существенно меньшем active compute, чем большой dense baseline.

**Условия и границы.** Название 8×7B не означает 56B независимых параметров: часть архитектуры общая. Total memory остаётся большой. Mixtral Base и Instruct имеют разные стадии обучения; instruction scores не изолируют преимущества MoE-предобучения.

**Читать рядом:** [ST-MoE](#t41) · [DeepSeekMoE](#t43) · [Раздел](#moe).

</details>

<a name="t82"></a>

<details>
<summary><strong>T82 · MegaBlocks: dropless MoE</strong> · 2022-11-29</summary>

**[MegaBlocks: Efficient Sparse Training with Mixture-of-Experts](https://arxiv.org/abs/2211.15841v1)**

**Авторы:** Trevor Gale и соавторы. **Первая публикация:** 2022-11-29. **Редакция:** v1.

**Охват проверки:** Выборочно: §5: A100 setup, dense/Tutel сравнения; описание dropless blocks · [HTML-текст](https://arxiv.org/html/2211.15841v1).

**Вклад и результат.** Expert computation выражается через block-sparse операции, чтобы обрабатывать неравномерные назначения без dropping tokens и избыточного padding. Исследуются microbenchmarks и end-to-end обучение на The Pile. Относительно dense Megatron baselines при том же validation loss показано около 1,8–2,4× ускорения.

**Условия и границы.** Systems comparison проводится на A100 SXM4 80GB с конкретными версиями CUDA/CUTLASS; сравнения с Tutel используют разные режимы padding/capacity. Это не универсальные множители для современных MoE. Dropless сохраняет токены, но не устраняет дисбаланс нагрузки и стоимость пересылки.

**Читать рядом:** [Switch Transformers](#t40) · [OLMoE](#t46) · [Olmo-core 3 · 2026](#t63) · [Раздел](#moe).

</details>

<a name="t41"></a>

<details>
<summary><strong>T41 · ST-MoE</strong> · 2022-02-17</summary>

**[ST-MoE: Designing Stable and Transferable Sparse Expert Models](https://arxiv.org/abs/2202.08906v2)**

**Авторы:** Barret Zoph и соавторы. **Первая публикация:** 2022-02-17. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Исследование стабильности sparse experts и переноса на downstream fine-tuning. ST-MoE-32B содержит 269B total параметров при compute, сопоставимом с dense 32B; важен акцент на устойчивом обучении и переносимости, а не только pretraining loss.

**Условия и границы.** Сильное качество дообучения не следует автоматически из sparse pretraining. Результаты привязаны к encoder–decoder и исследованным настройкам. Для конкретных loss terms и воспроизведения нужен основной текст: здесь проверен библиографический паспорт и abstract.

**Читать рядом:** [Switch Transformers](#t40) · [Mixtral 8×7B](#t42) · [Раздел](#moe).

</details>

<a name="t81"></a>

<details>
<summary><strong>T81 · GLaM</strong> · 2021-12-13</summary>

**[GLaM: Efficient Scaling of Language Models with Mixture-of-Experts](https://arxiv.org/abs/2112.06905v2)**

**Авторы:** Nan Du и соавторы. **Первая публикация:** 2021-12-13. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Generalist Language Model использует sparse experts для увеличения ёмкости при меньшем active compute. Крупнейшая модель содержит 1.2T total параметров. Авторы сообщают в среднем более сильное zero-/one-shot качество на 29 NLP задачах относительно GPT-3 при примерно трети энергии обучения и половине inference FLOPs.

**Условия и границы.** Энергия, FLOPs и wall-clock — разные меры. Межсемейное сравнение с GPT-3 не является matched-data абляцией MoE против dense. Для оценки собственного кластера нужны active parameters, оборудование, маршрутизация и communication costs; 1.2T не означает dense compute такого размера.

**Читать рядом:** [GPT-3](#t02) · [GShard](#t39) · [Switch Transformers](#t40) · [Раздел](#moe).

</details>

<a name="t40"></a>

<details>
<summary><strong>T40 · Switch Transformers</strong> · 2021-01-11</summary>

**[Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity](https://arxiv.org/abs/2101.03961v3)**

**Авторы:** William Fedus и соавторы. **Первая публикация:** 2021-01-11. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Top-1 routing упрощает выбор экспертов и позволяет увеличивать ёмкость вплоть до триллионного диапазона. Исследуются устойчивое обучение и BF16; в отдельных T5-подобных конфигурациях сообщается до 7× ускорения предобучения относительно dense baseline.

**Условия и границы.** Top-1 — компромисс, а не универсально лучший router. Выигрыши зависят от модели, задачи и системы. Нужно смотреть capacity, dropped tokens, auxiliary loss и разницу между total/active параметрами; encoder–decoder отличается от современных causal MoE.

**Читать рядом:** [GShard](#t39) · [ST-MoE](#t41) · [Раздел](#moe).

</details>

<a name="t39"></a>

<details>
<summary><strong>T39 · GShard</strong> · 2020-06-30</summary>

**[GShard: Scaling Giant Models with Conditional Computation and Automatic Sharding](https://arxiv.org/abs/2006.16668v1)**

**Авторы:** Dmitry Lepikhin и соавторы. **Первая публикация:** 2020-06-30. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Автоматическое шардирование сочетается с conditional computation. Для многоязычного NMT обучена MoE-модель 600B на 2048 TPU v3 примерно за четыре дня; показано масштабирование перевода из 100 языков в английский.

**Условия и границы.** Числа относятся к TPU-системе и переводу, не к универсальному causal pretraining. Программирование шардирования и качество маршрутизации — разные вклады. Нельзя сравнивать 600B total с 600B dense только по названию размера.

**Читать рядом:** [Sparsely-Gated MoE](#t38) · [Switch Transformers](#t40) · [Раздел](#moe).

</details>

<a name="t38"></a>

<details>
<summary><strong>T38 · Sparsely-Gated MoE</strong> · 2017-01-23</summary>

**[Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer](https://arxiv.org/abs/1701.06538v1)**

**Авторы:** Noam Shazeer и соавторы. **Первая публикация:** 2017-01-23. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Ранний масштабный пример conditional computation: router выбирает малую долю экспертных сетей на вход. Реализован MoE-слой с ёмкостью до 137B параметров, существенно увеличивающий число доступных весов без пропорционального роста вычислений на токен.

**Условия и границы.** Исходная система использует LSTM, а не современный Transformer. Sparse activation не устраняет хранение всех экспертов, маршрутизацию и балансировку. Читать как источник архитектурной идеи, а не benchmark против сегодняшних dense LLM.

**Читать рядом:** [GShard](#t39) · [Раздел](#moe).

</details>

<a name="alternatives"></a>

### 06 · Блоки и альтернативные архитектуры

**28 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t142"></a>

<details>
<summary><strong>T142 · ARLoop · attention residuals для looped LLM</strong> · 2026-11-03</summary>

**[ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/abs/2611.05234v1)**

**Авторы:** Yuekun Yao, Yupei Du, Dawei Zhu, Huan Sun. **Первая публикация:** 2026-11-03. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §5–6, таблица 3; официальный репозиторий — назначение и ссылки.

**Вклад и результат.** Attention по глубине и sliding window помогают использовать повторные вычисления. При одинаковых 0.6B, 180B токенов и R=3: 7/8 задач лучше PreNormLoop, GSM8K +5.2 п.п., MBPP +3.1 п.п. Также выпущена 1.2B-модель на 500B токенов с R=3.

**Условия и границы.** Сравнение с Huginn/Qwen в таблице 3 не уравнивает все данные и бюджеты. Авторы используют фиксированную глубину после небольших сравнений с dynamic recurrence; это не универсальный запрет на adaptive compute. Доказательств преимущества на frontier scale нет; код здесь не запускался.

**Артефакты:** [Код и рецепты](https://github.com/OSU-NLP-Group/ARLoop).

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="t102"></a>

<details>
<summary><strong>T102 · Архитектура зависит от домена данных</strong> · 2026-11-02</summary>

**[Language Models Can Benefit from Domain-Specific Inductive Biases](https://arxiv.org/abs/2611.03756v1)**

**Авторы:** Damien Teney и соавторы. **Дата:** 2026-11-02. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §4: семь datasets, transfer нелинейностей и multiple seeds.

**Вклад и результат.** Вместо фиксированных activation functions исследуются обучаемые splines, настроенные на конкретный домен. В более чем 6000 небольших запусках авторы находят улучшения на семи datasets, но перенос асимметричен: настройки для естественного языка помогают другим языковым данным, математические могут ухудшать язык и код.

**Условия и границы.** Это NeurIPS 2026 Position Paper Track с экспериментальным стендом небольших моделей. Warmup для подбора нелинейностей стоит compute; результат не доказывает превосходство отдельной архитектуры для каждого домена при frontier-scale смеси.

**Открыть рядом:** [SwiGLU](#t74) · [TinyStories](#pd34) · [Данные и смеси](#data) · [Раздел](#alternatives).

</details>

<a name="t54"></a>

<details>
<summary><strong>T54 · Compute gap diffusion / AR · 2026</strong> · 2026-10-13</summary>

**[Revisiting the 16x Pretraining Compute Gap between Diffusion and Autoregressive Language Models](https://arxiv.org/abs/2610.17590v2)**

**Авторы:** Guanghan Wang и соавторы. **Первая публикация:** 2026-10-13. **Редакция:** v2.

**Охват проверки:** Выборочно: §6: выводы, ограничения fit, seed и sampler.

**Вклад и результат.** Около 1 700 моделей и десять вариантов пересматривают тезис о 16× train compute. Exact likelihood даёт 12,8×; block diffusion с encoder–decoder — 7,8× при block 32, 4,6× при 8 и 3,0× при 4 в исследованной постановке.

**Условия и границы.** Использован один seed, общий набор learning-rate/batch настроек и локальные scaling fits. Likelihood зависит от правила раскрытия масок. Уменьшение блока меняет степень параллельности; эти множители не описывают непосредственно wall-clock или качество на любой задаче.

**Читать рядом:** [LLaDA](#t53) · [RWKV](#t55) · [Раздел](#alternatives).

</details>

<a name="t103"></a>

<details>
<summary><strong>T103 · LIFT · передача латентного состояния между токенами</strong> · 2026-09-29</summary>

**[Pretraining Latent Information Feedback Transformers with Teacher Supervision](https://arxiv.org/abs/2609.38149v1)**

**Авторы:** Dor Tirosh, Ido Amos и Mor Geva. **Дата:** 2026-09-29. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §5.1–5.2: benchmark families, matched tokens и matched compute.

**Вклад и результат.** LIFT учится предсказывать следующий токен и состояние, подготовленное teacher-моделью; при генерации передаёт собственное состояние дальше. На 135M–1B при одинаковых токенах perplexity ниже на 5–5.5%; выигрывает 33 из 36 downstream сравнений. Отдельно приведены сравнения при одинаковых training FLOPs.

**Условия и границы.** В compute-matched опытах более дешёвый Transformer видит больше данных. Цена подготовки teacher states и train–inference сдвиг требуют отдельного учёта. Результат 8× по данным относится к синтетической state-tracking задаче, не всему языковому обучению.

**Открыть рядом:** [Mamba](#t49) · [Gated DeltaNet](#t51) · [Kimi Linear](#t109) · [Раздел](#alternatives).

</details>

<a name="t141"></a>

<details>
<summary><strong>T141 · SMELT · looping при согласованных бюджетах</strong> · 2026-09-01</summary>

**[SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://arxiv.org/abs/2609.01343v1)**

**Авторы:** Shaowen Wang и соавторы. **Первая публикация:** 2026-09-01. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §3 overview, §4.1–4.3, сравнение бюджетов и область fit.

**Вклад и результат.** Средняя половина слоёв выполняется дважды; MoE позволяет согласовать per-token FLOPs, total non-embedding параметры и KV-cache с baseline. Исследована сетка до 54B non-embedding параметров. Раздельные scaling fits дают 6.8–18.0% экономии training FLOPs при одинаковом validation loss в показанных бюджетах.

**Условия и границы.** Это оценка по fitted compute-optimal frontier, не измеренная экономия GPU-hours. Sparse fit поддержан диапазоном 1.3e19–2.2e21 FLOPs; точка 1e22 — экстраполяция. Дальнейший перенос к frontier training требует новых запусков; 54B total нельзя читать как 54B active.

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="t119"></a>

<details>
<summary><strong>T119 · Qwen3.8-Next · архитектура и стабильность</strong> · 2026-08-31</summary>

**[On the Design of Qwen3.8-Next Architecture: Evaluation, Efficiency, and Training Stability](https://arxiv.org/abs/2608.30320v1)**

**Авторы:** Zihan Qiu и соавторы. **Первая публикация / дата записи:** 2026-08-31. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: введение, §3.3 заключительная абляция, §4 и таблица 11.

**Вклад и результат.** Backbone 125B/6B плюс отдельные 51B n-gram embeddings вне ускорителя; GDN/QSA, Gated Residual и Muon. Base-модель опережает Qwen3.7-Plus-Base на 8 из 14 тестов, уступая на остальных не более 2.6 пункта: около трети active parameters, трети training tokens и 1/9 training FLOPs. Например, MMLU-Pro 73.23 против 70.90; MATH 72.78 против 74.38. Увеличение n-gram словаря улучшает loss, но downstream gain насыщается.

**Условия и границы.** Сравниваются полные recipes, не изолированный эффект GR. 1/9 FLOPs не равно девятикратному ускорению кластера. SWEBench-Pretrain оценивает сходство patches, а не стандартный SWE-bench pass rate. 51B embeddings нужно учитывать отдельно от backbone; released post-trained card также содержит 4B MTP.

**Читать рядом:** [Gated DeltaNet](#t51) · [mHC](#t52) · [Официальные веса](https://huggingface.co/Qwen/Qwen3.8-Flash-Next) · [Раздел](#alternatives).

</details>

<a name="t140"></a>

<details>
<summary><strong>T140 · Fully Looped Transformer · стабильность повторов</strong> · 2026-05-11</summary>

**[Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/abs/2605.18797v4)**

**Авторы:** Rao Fu и соавторы. **Первая публикация:** 2026-05-11. **Редакция:** v4 · 2026-12-01.

**Охват проверки:** Выборочно — HTML: §4–5.4, таблицы 1–2; первая дата по submission history.

**Вклад и результат.** Предыдущее recurrent state доступно каждому слою, а Attention Injection использует существующие attention-проекции. В Base/6-loop среднее пяти downstream-задач растёт с 37.32 до 42.89: +5.57 п.п., или около 14.9% относительно LT. Проверенные варианты с 12 повторами обучаются стабильно.

**Условия и границы.** Стабильность не равна лучшему качеству: результат при совпадающей train/test глубине улучшается до 9 повторов, затем снижается при 12. При выходе за обученную глубину возможен обвал. Настройки Small/Base и FineWeb-Edu не подтверждают перенос на крупнейшие модели.

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="t127"></a>

<details>
<summary><strong>T127 · Olmo Hybrid · открытый контроль Transformer / GDN</strong> · 2026-04-03</summary>

**[Olmo Hybrid: From Theory to Practice and Back](https://arxiv.org/abs/2604.03444v4)**

**Авторы:** William Merrill и соавторы. **Первая публикация:** 2026-04-03. **Редакция:** v4 · 2026-06-15.

**Охват проверки:** Выборочно — HTML: §2.1–2.3, figure 1 и таблицы 1–2.

**Вклад и результат.** В 7B-модели 75% SWA layers Olmo 3 заменены Gated DeltaNet: соотношение GDN/attention 3:1. По figure 1 тот же Common Crawl loss достигается с 35% меньшим числом токенов, та же MMLU accuracy — с 49% меньшим. Таблица pretrain: math aggregate 23.3 → 27.0, MMLU-Pro 31.2 → 35.7; code aggregate 19.6 → 17.1.

**Условия и границы.** Это близкий, но не абсолютно идентичный контроль: 7.0B против 6.8B, изменены heads и отдельные hyperparameters. Нельзя объявлять превосходство на каждой задаче: code и GenQA после pretrain ниже. Экономия относится к указанным точкам качества, не универсальной скидке на весь training run. Теоремы expressivity полностью здесь не разобраны.

**Читать рядом:** [Gated DeltaNet](#t51) · [Olmo 3](#t67) · [Официальный training recipe](https://github.com/allenai/OLMo-core/blob/main/src/scripts/official/OLMo-hybrid/README.md) · [Раздел](#alternatives).

</details>

<a name="t126"></a>

<details>
<summary><strong>T126 · Attention Residuals · внимание по глубине</strong> · 2026-03-16</summary>

**[Attention Residuals](https://arxiv.org/abs/2603.15031v1)**

**Авторы:** Kimi Team. **Первая публикация:** 2026-03-16. **Редакция:** v1.

**Охват проверки:** Abstract + официальный README — arXiv metadata/abstract; официальный репозиторий: Overview, Block AttnRes, Results.

**Вклад и результат.** Вместо фиксированной суммы residual outputs — learned softmax attention к предыдущим представлениям. Block AttnRes агрегирует блоки и уменьшает потребность хранить всю историю слоёв. В официальном README для Kimi Linear 48B/3B и 1.4T токенов: GPQA-Diamond 36.9 → 44.4, HumanEval 59.1 → 62.2. Scaling comparison сообщает matching loss baseline с 1.25× большим compute.

**Условия и границы.** Основной текст статьи в доступном arXiv HTML не отобразился: это карточка abstract и официального README, не отметка о полном или выборочном чтении paper. Условия и все абляции полного отчёта здесь не проверены. 1.25× — сравнение compute до loss, не измеренный speedup; 1.4T — абляция, а не весь token budget релиза Kimi Linear.

**Читать рядом:** [Официальный README](https://github.com/MoonshotAI/Attention-Residuals) · [mHC](#t52) · [Kimi K3](#t117) · [Раздел](#alternatives).

</details>

<a name="t125"></a>

<details>
<summary><strong>T125 · Engram · условная память рядом с MoE</strong> · 2026-01-12</summary>

**[Conditional Memory via Scalable Lookup: A New Axis of Sparsity for Large Language Models](https://arxiv.org/abs/2601.07372v2)**

**Авторы:** Xin Cheng и соавторы. **Первая публикация:** 2026-01-12. **Редакция:** v2 · 2026-07-12.

**Охват проверки:** Выборочно — HTML: §4.1 и основная таблица сравнения.

**Вклад и результат.** Engram добавляет lookup по hashed n-grams как отдельную ось sparse capacity. При 262B токенов, одинаковом curriculum и 3.8B active без token embeddings MoE-27B и Engram-27B имеют одинаковые 26.7B total. У Engram 5.7B параметров перенесены из experts в память: MMLU 57.4 → 60.4, MMLU-Redux 60.6 → 64.0, BBH 50.9 → 55.9, HumanEval 37.8 → 40.8.

**Условия и границы.** Память не бесплатна: отдельно учитывать таблицы, host RAM, optimizer и передачи. Active count в таблице исключает token embeddings. Не путать +3.0 пункта MMLU с +3.4 MMLU-Redux; abstract обобщает эти числа иначе. Engram-40B уже не iso-total baseline. Результат относится к этому эксперименту, не ко всем MoE.

**Читать рядом:** [DeepSeek-V4.1](#t121) · [Qwen3.8-Next](#t119) · [RETRO](#t87) · [Раздел](#alternatives).

</details>

<a name="t52"></a>

<details>
<summary><strong>T52 · mHC · версия 2026</strong> · 2025-12-31</summary>

**[mHC: Manifold-Constrained Hyper-Connections](https://arxiv.org/abs/2512.24880v2)**

**Авторы:** Zhenda Xie и соавторы. **Первая публикация:** 2025-12-31. **Редакция:** v2.

**Охват проверки:** Выборочно: §4.3: overhead; §5.1–5.3: 27B и таблица 4.

**Вклад и результат.** Расширенный residual stream ограничивается специальным manifold, чтобы сохранять устойчивую передачу сигнала. В 27B опыте mHC улучшает MMLU 59,0→63,4 и GSM8K 46,7→53,8 относительно baseline. Авторы оценивают дополнительное время около 6,7% при expansion n=4 с оптимизированными kernels.

**Условия и границы.** Это изменение межблочных связей, совместимое с другими архитектурными решениями, а не новый routing MoE. Надбавка времени зависит от реализации. Первая версия — 31 декабря 2025; здесь v2 от 5 января 2026.

**Читать рядом:** [Gated DeltaNet](#t51) · [LLaDA](#t53) · [Раздел](#alternatives).

</details>

<a name="t109"></a>

<details>
<summary><strong>T109 · Kimi Linear · KDA и MLA</strong> · 2025-10-30</summary>

**[Kimi Linear: An Expressive, Efficient Attention Architecture](https://arxiv.org/abs/2510.26692v2)**

**Авторы:** Kimi Team. **Дата:** 2025-10-30. **Редакция:** v2.

**Охват проверки:** Выборочно. Проверены: §5.4.1: сопоставимый рецепт 1.4T и релиз 5.7T; evaluation setup.

**Вклад и результат.** Гибрид Kimi Delta Attention и MLA, 48B total / 3B active. Контролируемые сравнения используют общие 1.4T токенов, MuonClip и WSD; выпущенный checkpoint обучен на 5.7T. Авторы сообщают до 75% сокращения KV cache и до ~6× throughput decoding на контексте 1M.

**Условия и границы.** 1.4T-абляции и 5.7T-релиз — разные checkpoints. Экономия относится к inference в конкретном long-context режиме. Модель сохраняет full-attention слои; это не полностью линейная архитектура. Base и Instruct оценки разделены.

**Открыть рядом:** [Gated DeltaNet](#t51) · [MiniMax-01](#t115) · [Base-веса](#u17) · [Раздел](#alternatives).

</details>

<a name="t139"></a>

<details>
<summary><strong>T139 · Ouro · LoopLM и обучаемая глубина</strong> · 2025-10-29</summary>

**[Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/abs/2510.25741v1)**

**Авторы:** Rui-Jie Zhu и соавторы. **Первая публикация:** 2025-10-29. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §3.2–3.3, §4.3–4.5, §5.3, таблица 5.

**Вклад и результат.** Семейство 1.4B/2.6B: entropy-regularized распределение выхода и отдельное обучение gates. Таблица 5 раскрывает стадии 3T + 3T + 1.4T + 20B + 300B токенов (около 7.7T). После нестабильного режима с 8 повторами авторы переходят к 4; это полезный пример неудачного масштабирования глубины.

**Условия и границы.** Base и Thinking/SFT нельзя смешивать. При выходе за обученную глубину 4 качество не растёт монотонно. Попытки DAPO/GRPO не дали значимого выигрыша поверх SFT; объяснения насыщением и инфраструктурой остаются гипотезами авторов. В тексте есть упрощение «всё обучение до 4 шагов», противоречащее описанию ранней стадии 8→4.

**Артефакты:** [Проект, модели и код](https://ouro-llm.github.io/).

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="t138"></a>

<details>
<summary><strong>T138 · Latent Thoughts · reasoning против memorization</strong> · 2025-02-24</summary>

**[Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416v1)**

**Авторы:** Nikunj Saunshi и соавторы. **Первая публикация:** 2025-02-24. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §3.1–3.3, таблица 3; теоретические доказательства не проверены.

**Вклад и результат.** На 250B токенов Pile сравниваются 24-слойный 1B baseline, компактный baseline и looped вариант с сопоставимой эффективной глубиной/FLOPs. В таблице 3 модель 12 слоёв × 2 получает Math Word Problems 34.3 против 29.3 у 24-слойной; validation perplexity при этом хуже: 7.90 против 7.40.

**Условия и границы.** Преимущество зависит от задач: reasoning и хранение фактов ведут себя по-разному. Сравнение при равных параметрах и при равных FLOPs отвечает на разные вопросы. Это не свидетельство общего превосходства рекуррентности и не эксперимент frontier-scale.

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="t53"></a>

<details>
<summary><strong>T53 · LLaDA</strong> · 2025-02-14</summary>

**[Large Language Diffusion Models](https://arxiv.org/abs/2502.09992v3)**

**Авторы:** Shen Nie и соавторы. **Первая публикация:** 2025-02-14. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Masked diffusion language model обучается с нуля, включая 8B масштаб. В отличие от next-token предсказания, модель восстанавливает случайно скрытые токены; после SFT демонстрируются instruction-following и сильные результаты ряда задач.

**Условия и границы.** Двунаправленная реконструкция, авторегрессионный likelihood и число decoding steps требуют аккуратного сравнения. Качество instruct не является чистой оценкой pretraining. Параллельная генерация не гарантирует меньше FLOPs или меньшую задержку при любой настройке.

**Читать рядом:** [mHC · версия 2026](#t52) · [Compute gap diffusion / AR · 2026](#t54) · [Раздел](#alternatives).

</details>

<a name="t137"></a>

<details>
<summary><strong>T137 · Huginn · предобучение с recurrent depth</strong> · 2025-02-07</summary>

**[Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/abs/2502.05171v2)**

**Авторы:** Jonas Geiping и соавторы. **Первая публикация:** 2025-02-07. **Редакция:** v2 · 2025-02-17.

**Охват проверки:** Выборочно — HTML: §3–4.2, training setup и truncated backpropagation.

**Вклад и результат.** 3.5B уникальных параметров и 800B токенов; layout 2–4–2 при среднем числе повторов 32 даёт эффективную глубину 132. В обучении число повторов семплируется и синхронизируется между workers; backward проходит только последние 8 повторов. Вход повторно подаётся в recurrent block, используются специальные нормировки и инициализация.

**Условия и границы.** Это одна крупная траектория с небольшой серией абляций, а не доказанная frontier recipe. Усечённый backward меняет стоимость и градиент: 6ND с уникальными параметрами недостаточно. Полный forward всё равно оплачивает все повторы; произвольная экстраполяция глубины не гарантирована.

**Артефакты:** [Код и конфигурации](https://github.com/seal-rg/recurrent-pretraining) · [Веса](https://huggingface.co/tomg-group-umd/huginn-0125).

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="t115"></a>

<details>
<summary><strong>T115 · MiniMax-01 · Lightning Attention и миллионы токенов</strong> · 2025-01-14</summary>

**[MiniMax-01: Scaling Foundation Models with Lightning Attention](https://arxiv.org/abs/2501.08313v1)**

**Авторы:** MiniMax. **Дата:** 2025-01-14. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §4.1.1–4.1.3: quality, разнообразие и repetition-aware proxy.

**Вклад и результат.** Гибрид Lightning Attention и softmax attention с MoE: 456B total / 45.9B active. В отчёте заявлены 1M training context и экстраполяция до 4M при inference. Для оценки данных авторы используют proxy MoE 8B total / 1B active на 40B токенов и учитывают число повторений будущего большого run.

**Условия и границы.** Авторы отмечают, что полное удаление низкооценённых документов может ухудшить downstream качество: quality filtering не заменяет контроль разнообразия. 4M окна не означает одинаковое качество на всех long-context задачах; сравнения финальных chat-моделей включают post-training.

**Открыть рядом:** [Kimi Linear](#t109) · [Data constraints](#t08) · [Lev](#t100) · [Раздел](#alternatives).

</details>

<a name="t132"></a>

<details>
<summary><strong>T132 · ModernBERT · предобучение encoder-only моделей</strong> · 2024-12-18</summary>

**[Smarter, Better, Faster, Longer: A Modern Bidirectional Encoder for Fast, Memory Efficient, and Long Context Finetuning and Inference](https://arxiv.org/abs/2412.13663v2)**

**Авторы:** Benjamin Warner и соавторы. **Первая публикация:** 2024-12-18. **Редакция:** v2 · 2024-12-19.

**Охват проверки:** Выборочно — HTML: §2.1.3–2.2.2.

**Вклад и результат.** Возвращает в карту encoder-only маршрут: 149M/395M, 2T токенов преимущественно English/code/science; MLM masking 30%, без NSP. Современный tokenizer, unpadding и packing с >99% efficiency. StableAdamW и WSD-style schedule; после 1.7T при 1024 контекст расширяют до 8192 на ещё 300B. Large инициализируют из Base; при plateau learning rate перезапускают ниже.

**Условия и границы.** Это предобучение представлений для downstream retrieval/classification, не готовая chat LLM. Финальные retrieval scores требуют конкретного downstream training. >99% — packing efficiency, не GPU utilization. Большая модель использует weight tiling и rollback, поэтому её recipe нельзя считать независимым random-init повтором Base.

**Читать рядом:** [T5](#t76) · [RoPE](#t29) · [Официальная модель](https://huggingface.co/answerdotai/ModernBERT-base) · [Раздел](#alternatives).

</details>

<a name="t51"></a>

<details>
<summary><strong>T51 · Gated DeltaNet</strong> · 2024-12-09</summary>

**[Gated Delta Networks: Improving Mamba2 with Delta Rule](https://arxiv.org/abs/2412.06464v3)**

**Авторы:** Songlin Yang и соавторы. **Первая публикация:** 2024-12-09. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Комбинация gating и delta rule улучшает управление рекуррентной памятью: состояние может не только затухать, но и адресно обновляться. Авторы сравнивают чистые и гибридные варианты с Mamba2 и другими эффективными последовательностными моделями.

**Условия и границы.** Качество гибрида нельзя приписать одной recurrent компоненте. Смотреть пропорции full-attention слоёв, длительность обучения и задачи на recall. Линейный recurrent шаг не устраняет компромисс между размером состояния и точностью хранения.

**Читать рядом:** [Mamba-2 / SSD](#t50) · [mHC · версия 2026](#t52) · [Раздел](#alternatives).

</details>

<a name="t50"></a>

<details>
<summary><strong>T50 · Mamba-2 / SSD</strong> · 2024-05-31</summary>

**[Transformers are SSMs: Generalized Models and Efficient Algorithms Through Structured State Space Duality](https://arxiv.org/abs/2405.21060v1)**

**Авторы:** Tri Dao и соавторы. **Первая публикация:** 2024-05-31. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** State Space Duality связывает structured SSM с представлением attention через структурированные матрицы. Новый core Mamba-2 ускоряет вычисления относительно Mamba примерно в 2–8 раз в экспериментах авторов и улучшает практическую пригодность SSM.

**Условия и границы.** 2–8× относится к core и условиям измерений, а не любой end-to-end модели. Связь операторов математическая; она не делает их способности тождественными. Сильные практические модели могут комбинировать SSD и обычный attention.

**Читать рядом:** [Mamba](#t49) · [Gated DeltaNet](#t51) · [Раздел](#alternatives).

</details>

<a name="t49"></a>

<details>
<summary><strong>T49 · Mamba</strong> · 2023-12-01</summary>

**[Mamba: Linear-Time Sequence Modeling with Selective State Spaces](https://arxiv.org/abs/2312.00752v2)**

**Авторы:** Albert Gu и соавторы. **Первая публикация:** 2023-12-01. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Selective state space model делает параметры динамики зависимыми от входа и реализует hardware-aware scan. Авторы масштабируют языковые модели до 3B и показывают конкурентное качество; заявленный выигрыш throughput до 5× относится к их сравнению с Transformer.

**Условия и границы.** Линейное масштабирование по длине не гарантирует превосходства во всех задачах. Фиксированное состояние может ограничивать точное извлечение из контекста. Сопоставлять режим generation, batch, длину и активные вычисления, а не только асимптотику.

**Читать рядом:** [Hyena](#t48) · [Mamba-2 / SSD](#t50) · [Раздел](#alternatives).

</details>

<a name="t47"></a>

<details>
<summary><strong>T47 · RetNet</strong> · 2023-07-17</summary>

**[Retentive Network: A Successor to Transformer for Large Language Models](https://arxiv.org/abs/2307.08621v4)**

**Авторы:** Yutao Sun и соавторы. **Первая публикация:** 2023-07-17. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Retention допускает parallel, recurrent и chunkwise-recurrent представления. Это связывает параллельное обучение со сжатым состоянием при генерации и предлагает альтернативу хранению полного KV cache.

**Условия и границы.** Постоянное по длине состояние не означает постоянную стоимость генерации всей последовательности. Качество зависит от задач и режима вычислений; сравнение с Transformer требует одинакового train compute и проверки дальнего retrieval.

**Читать рядом:** [Hyena](#t48) · [Раздел](#alternatives).

</details>

<a name="t55"></a>

<details>
<summary><strong>T55 · RWKV</strong> · 2023-05-22</summary>

**[RWKV: Reinventing RNNs for the Transformer Era](https://arxiv.org/abs/2305.13048v2)**

**Авторы:** Bo Peng и соавторы. **Первая публикация:** 2023-05-22. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Receptance Weighted Key Value сочетает параллелизуемое обучение с рекуррентным inference. Исходная работа масштабируется до 14B и сравнивает языковое моделирование с Transformers близкого размера.

**Условия и границы.** Карточка относится к исходной статье, а не всем последующим поколениям RWKV. Постоянная по длине память recurrent state не означает независимую от длины стоимость всего ответа. Дальнее копирование и точный retrieval проверять отдельно.

**Читать рядом:** [Compute gap diffusion / AR · 2026](#t54) · [Раздел](#alternatives).

</details>

<a name="t48"></a>

<details>
<summary><strong>T48 · Hyena</strong> · 2023-02-21</summary>

**[Hyena Hierarchy: Towards Larger Convolutional Language Models](https://arxiv.org/abs/2302.10866v3)**

**Авторы:** Michael Poli и соавторы. **Первая публикация:** 2023-02-21. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Длинные свёртки и gating заменяют attention-оператор. В опытах языкового моделирования авторы получают сопоставимое качество с меньшими train FLOPs; для оператора на длине 64k сообщается ускорение порядка 100× относительно attention.

**Условия и границы.** 100× — сравнение операторов на очень длинных последовательностях, а не всего обучения LLM. Поиск конкретного факта, аппаратная эффективность и throughput модели требуют отдельной оценки; длинная свёртка не эквивалентна dense attention по функциям.

**Читать рядом:** [RetNet](#t47) · [Mamba](#t49) · [Раздел](#alternatives).

</details>

<a name="t87"></a>

<details>
<summary><strong>T87 · RETRO: retrieval при предобучении</strong> · 2021-12-08</summary>

**[Improving language models by retrieving from trillions of tokens](https://arxiv.org/abs/2112.04426v3)**

**Авторы:** Sebastian Borgeaud и соавторы. **Первая публикация:** 2021-12-08. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Retrieval-Enhanced Transformer обучается обращаться к найденным текстовым chunks через encoder и chunked cross-attention. С базой на 2T токенов авторы получают качество языкового моделирования на The Pile, сопоставимое с GPT-3/Jurassic-1 при примерно в 25 раз меньшем числе параметров.

**Условия и границы.** Сэкономленные model parameters не учитывают объём внешней базы, её индекс, retriever и retrieval latency. Это архитектура с retrieval, участвующим в обучении, а не только добавление документов в prompt готовой модели. QA после fine-tuning — отдельный результат от исходного language modeling.

**Читать рядом:** [GPT-3](#t02) · [Chinchilla](#t04) · [Llama 3](#t64) · [Раздел](#alternatives).

</details>

<a name="t74"></a>

<details>
<summary><strong>T74 · SwiGLU и GEGLU</strong> · 2020-02-12</summary>

**[GLU Variants Improve Transformer](https://arxiv.org/abs/2002.05202v1)**

**Авторы:** Noam Shazeer. **Первая публикация:** 2020-02-12. **Редакция:** v1.

**Охват проверки:** Выборочно: описание matched parameter/compute setup и таблица 1 · [HTML-текст](https://arxiv.org/html/2002.05202v1).

**Вклад и результат.** GLU-подобные feed-forward блоки сравниваются с ReLU/GELU при согласованных параметрах и вычислениях. В таблице 1 после 524 288 шагов held-out log-perplexity составляет 1,677 для ReLU, 1,633 для GEGLU и 1,636 для SwiGLU. Это объясняет интерес к gated FFN независимо от MoE.

**Условия и границы.** В GLU три матрицы вместо двух, поэтому автор уменьшает внутреннюю ширину FFN. Сравнение без этой поправки изменило бы compute budget. Исходная задача — span reconstruction в text-to-text модели, а не controlled benchmark современных decoder-only LLM на всех масштабах.

**Читать рядом:** [Transformer](#t01) · [RMSNorm](#t73) · [Исходная LLaMA](#t78) · [Раздел](#alternatives).

</details>

<a name="t73"></a>

<details>
<summary><strong>T73 · RMSNorm</strong> · 2019-10-16</summary>

**[Root Mean Square Layer Normalization](https://arxiv.org/abs/1910.07467v1)**

**Авторы:** Biao Zhang и соавторы. **Первая публикация:** 2019-10-16. **Редакция:** v1.

**Охват проверки:** Выборочно: таблица 1: invariance; abstract: задачи и running time · [HTML-текст](https://arxiv.org/html/1910.07467v1).

**Вклад и результат.** Нормализация по root mean square сохраняет инвариантность к масштабу, отказавшись от вычитания среднего, характерного для LayerNorm. Авторы показывают сопоставимое качество на нескольких архитектурах и задачах при меньших затратах; в исходных экспериментах снижение running time составляет 7–64%.

**Условия и границы.** Диапазон времени относится к разным моделям и задачам, включая RNN, а не к гарантированному ускорению большой LLM. Таблица 1 явно различает invariance RMSNorm и LayerNorm: это не полностью эквивалентные операции. Читать как источник одного из базовых компонентов Transformer.

**Читать рядом:** [Transformer](#t01) · [SwiGLU и GEGLU](#t74) · [Исходная LLaMA](#t78) · [Раздел](#alternatives).

</details>

<a name="t136"></a>

<details>
<summary><strong>T136 · Universal Transformer · истоки recurrent depth</strong> · 2018-07-10</summary>

**[Universal Transformers](https://arxiv.org/abs/1807.03819v3)**

**Авторы:** Mostafa Dehghani и соавторы. **Первая публикация:** 2018-07-10. **Редакция:** v3 · 2019-03-05.

**Охват проверки:** Выборочно — HTML: §2–2.2, §3.1; метаданные первой публикации.

**Вклад и результат.** Общий self-attention/transition блок многократно обновляет представления позиций; ACT позволяет выбирать число шагов для каждой позиции. Это ранняя основа разделения уникальных параметров и вычислительной глубины. В bAbI авторы исследуют reasoning с дополнительным кодированием фактов.

**Условия и границы.** Это преимущественно encoder–decoder и задачи до современной эпохи LLM. Результаты специализированного bAbI-варианта не подтверждают универсального выигрыша в decoder-only pretraining. Условия теоретической вычислительной мощности не равны доказательству обучаемости.

**Читать рядом:** [Маршрут looped transformers](#looped-transformers) · [Граница frontier recipe](#frontier-training) · [Раздел](#alternatives).

</details>

<a name="training"></a>

### 07 · Распределённое обучение

**17 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t107"></a>

<details>
<summary><strong>T107 · Spectral Control · декабрь 2026</strong> · 2026-12-01</summary>

**[Spectral Control for LatentMoE](https://arxiv.org/abs/2612.01316v1)**

**Авторы:** Danyal Ahmed и соавторы. **Дата:** 2026-12-01. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Свежий препринт адаптирует Spectron к общим low-rank факторам экспертов LatentMoE. Abstract сообщает снижение held-out perplexity относительно Muon на 1.4%, 1.5% и 1.3% при масштабах 0.4B-A0.1B, 1.4B-A0.3B и 2.5B-A0.5B; stress tests изучают spikes при повышенном learning rate.

**Условия и границы.** HTML полного текста недоступен при проверке; карточка основана на паспорте и abstract. Это относительное снижение perplexity, не прирост accuracy в процентных пунктах. Устойчивость stress test не доказывает отсутствие сбоев у значительно большей модели.

**Открыть рядом:** [LatentMoE](#t105) · [Muon](#t61) · [Инициализация](#t101) · [Раздел](#training).

</details>

<a name="t63"></a>

<details>
<summary><strong>T63 · Olmo-core 3 · 2026</strong> · 2026-10-01</summary>

**[Introducing Olmo-core 3: Open, scalable training infrastructure for large MoEs](https://allenai.org/blog/olmocore3)**

**Авторы:** Ai2. **Первая публикация:** 2026-10-01. **Редакция:** официальный релиз · 2026-10-01.

**Охват проверки:** Официальный релиз.

**Вклад и результат.** Переработанный MoE-стек сохраняет experts на GPU и маршрутизирует к ним tokens. В контролируемом опыте переход от 8 к 128 experts при четырёх active и около 3.2B active параметров увеличивает total 4.6B→47B, снижая throughput менее чем на 5%.

**Условия и границы.** Это официальный systems release от 1 октября 2026, а не независимый benchmark. Отдельный MXFP8 опыт на четырёх B300 даёт около +21% throughput к BF16 при равномерной нагрузке экспертов. Не переносить его напрямую на любой routing или interconnect.

**Читать рядом:** [TorchTitan](#t62) · [Раздел](#training).

</details>

<a name="t101"></a>

<details>
<summary><strong>T101 · Small Initialization · стабильность начинается до первого шага</strong> · 2026-06-16</summary>

**[Small Initialization Matters for Large Language Models](https://arxiv.org/abs/2606.17945v2)**

**Авторы:** Liangkai Hang и соавторы. **Дата:** 2026-06-16. **Редакция:** v2.

**Охват проверки:** Выборочно. Проверены: §2.1: scaling initialization, RMSNorm epsilon и gated attention.

**Вклад и результат.** Меньший масштаб инициализации снижает validation loss, но эффект при стандартной архитектуре ослабевает с размером: примерно 0.05 у 0.1B против 0.003 у 1.5B. Авторы связывают это с epsilon в нормализации и attention sink; уменьшение epsilon и gating возвращают преимущество в их опытах.

**Условия и границы.** Предложение использовать gamma = 1 — рекомендация авторов для исследованных конфигураций. Нельзя просто заменить initializer в любом рецепте: важна совместная настройка нормализации, residual paths и attention.

**Открыть рядом:** [Gated Attention](#t110) · [RMSNorm](#t73) · [μP](#t10) · [Раздел](#training).

</details>

<a name="t106"></a>

<details>
<summary><strong>T106 · Head Parallel · коммуникации MoE</strong> · 2026-02-04</summary>

**[Multi-Head LatentMoE and Head Parallel: Communication-Efficient and Deterministic MoE Parallelism](https://arxiv.org/abs/2602.04870v1)**

**Авторы:** Chenwei Cui и соавторы. **Дата:** 2026-02-04. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §3.3: IO-aware routing; §4.1, таблица 1: качество и часы обучения.

**Вклад и результат.** Multi-Head LatentMoE и Head Parallel заменяют зависящую от routing пересылку более регулярным обменом. На 10B токенов FineWeb-Edu вариант около 4B total обучается за 34.41 вместо 55.34 часа у MoE EP — 1.61× при близком качестве. Удвоение granularity даёт лучший средний score при 50.04 часа.

**Условия и границы.** O(1) относится к зависимости коммуникаций от числа выбранных экспертов, а не от всех размеров задачи. На меньшей модели ускорение лишь ~1.11×. Отдельный kernel и parallelism меняются совместно; не переносить результат на любой кластер.

**Открыть рядом:** [LatentMoE](#t105) · [MegaBlocks](#t82) · [FineWeb-Edu](#pd02) · [Раздел](#training).

</details>

<a name="t134"></a>

<details>
<summary><strong>T134 · Dion · распределённые matrix updates</strong> · 2025-04-07</summary>

**[Dion: Distributed Orthonormalized Updates](https://arxiv.org/abs/2504.05295v3)**

**Авторы:** Kwangjun Ahn и соавторы. **Первая публикация:** 2025-04-07. **Редакция:** v3 · 2025-09-15.

**Охват проверки:** Выборочно — HTML: §6.1–6.3, setup §6 и Appendix E таблица 8.

**Вклад и результат.** Снижает стоимость orthonormalized updates через low-rank approximation и sharding-aware дизайн. На FineWeb/FineWeb-Edu GPT-style моделях при 3B ранг d/2 или d/4 сохраняет validation loss full-rank Muon; разрыв с d/16 уменьшается при росте масштаба. В Appendix E конфигурация 3B — 63B training tokens. Small-scale 160M эксперимент сохраняет устойчивость Muon к большим batch.

**Условия и границы.** «Ранг d/4» относится к размерности матричного update, не четверти model parameters. Сохранение loss не доказывает одинакового downstream качества или ускорения любого кластера. Проверенные результаты идут до 3B и зависят от rank, network и parallelism; не подставлять их как гарантированную экономию для триллионной MoE.

**Читать рядом:** [Muon at Scale](#t61) · [Megatron](#t58) · [Профилирование](#u28) · [Раздел](#training).

</details>

<a name="t61"></a>

<details>
<summary><strong>T61 · Muon в большом обучении</strong> · 2025-02-24</summary>

**[Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982v1)**

**Авторы:** Jingyuan Liu и соавторы. **Первая публикация:** 2025-02-24. **Редакция:** v1.

**Охват проверки:** Выборочно: §2.2 и §3.2: weight decay, update RMS, scaling fits.

**Вклад и результат.** Матричная ортогонализация updates дополняется weight decay и согласованным масштабом RMS. В dense scaling опытах примерно 399M–1.5B fitted curve даёт качество AdamW при около 52% его train FLOPs. Дополнительно опубликована MoE Moonlight 16B.

**Условия и границы.** Это отношение вычислений до сопоставимого loss в конкретных scaling fits, а не гарантированные 2× wall-clock. Важны сильный AdamW baseline, стоимость Newton–Schulz и распределённая реализация. Оптимизаторы для embeddings и остальных параметров могут различаться.

**Читать рядом:** [AdamW: decoupled weight decay](#t75) · [Zero Bubble Pipeline](#t60) · [TorchTitan](#t62) · [Раздел](#training).

</details>

<a name="t135"></a>

<details>
<summary><strong>T135 · COAT · FP8 не только в GEMM</strong> · 2024-10-25</summary>

**[COAT: Compressing Optimizer states and Activation for Memory-Efficient FP8 Training](https://arxiv.org/abs/2410.19313v3)**

**Авторы:** Haocheng Xi и соавторы. **Первая публикация:** 2024-10-25. **Редакция:** v3 · 2025-02-12.

**Охват проверки:** Выборочно — HTML: §6.2.1–6.2.2, таблицы 7–8.

**Вклад и результат.** Квантует optimizer states и activations, а не только linear computation. В таблице 8 для Llama-2-7B, 4 GPU и CL=2048: peak memory BF16 55.1GB → COAT 35.6GB (1.54× меньше), throughput при максимальном batch 7730 → 11257 tokens/s/GPU. Это 1.45× по опубликованной таблице.

**Условия и границы.** В колонке throughput max microbatch различается: BF16 2, COAT 4. Значит, это capacity-aware systems result, не чистый speedup при фиксированном batch. Single-layer activation memory и total peak — разные величины. BF16 16–18N из практического калькулятора не описывает COAT; FP8 требует отдельного numerics и hardware теста.

**Читать рядом:** [Transformer Engine](#u25) · [Память](#recipe-memory) · [Репозиторий COAT](https://github.com/NVlabs/COAT) · [Раздел](#training).

</details>

<a name="t62"></a>

<details>
<summary><strong>T62 · TorchTitan</strong> · 2024-10-09</summary>

**[TorchTitan: One-stop PyTorch native solution for production ready LLM pre-training](https://arxiv.org/abs/2410.06511v3)**

**Авторы:** Wanchao Liang и соавторы. **Первая публикация:** 2024-10-09. **Редакция:** v3.

**Охват проверки:** Выборочно: §3: таблица 2, 8B/128 H100 и другие конфигурации.

**Вклад и результат.** PyTorch-native стек объединяет FSDP, tensor/pipeline/context parallelism, compilation, Float8 и distributed checkpoints. В опыте Llama 3.1 8B на 128 H100 throughput растёт с 5645 до 9319 tokens/s/GPU после compile+Float8, то есть +65,08%.

**Условия и границы.** Для 70B и 405B приведены другие приросты и конфигурации. Их нельзя перемножать или объявлять универсальным ускорением. Статья фиксирует версию 2025; актуальный репозиторий развивается отдельно и может иметь иной набор функций.

**Читать рядом:** [Muon в большом обучении](#t61) · [Olmo-core 3 · 2026](#t63) · [Раздел](#training).

</details>

<a name="t60"></a>

<details>
<summary><strong>T60 · Zero Bubble Pipeline</strong> · 2023-11-30</summary>

**[Zero Bubble Pipeline Parallelism](https://arxiv.org/abs/2401.10241v1)**

**Авторы:** Penghui Qi и соавторы. **Первая публикация:** 2023-11-30. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Backward разделяется на вычисление input gradients и weight gradients; независимые части заполняют простой pipeline. В arXiv v1 авторы сообщают до +23% throughput к 1F1B при близком лимите памяти, до +31% при ослабленном.

**Условия и границы.** Название не гарантирует нулевые bubbles для произвольного расписания и hardware. В ICLR версии заголовок и опубликованные числа отличаются: нужно цитировать выбранную версию. Здесь зафиксирован arXiv v1, а не смешаны результаты разных редакций.

**Читать рядом:** [Меньше activation recomputation](#t59) · [Muon в большом обучении](#t61) · [Раздел](#training).

</details>

<a name="t84"></a>

<details>
<summary><strong>T84 · Ring Attention</strong> · 2023-10-03</summary>

**[Ring Attention with Blockwise Transformers for Near-Infinite Context](https://arxiv.org/abs/2310.01889v4)**

**Авторы:** Hao Liu и соавторы. **Первая публикация:** 2023-10-03. **Редакция:** v4.

**Охват проверки:** Выборочно: §2–3: blockwise attention, кольцо, условия перекрытия коммуникаций · [HTML-текст](https://arxiv.org/html/2310.01889v4).

**Вклад и результат.** Query blocks распределяются по устройствам, а K/V blocks циркулируют по кольцу. Attention вычисляется блоками без изменения dense operator; пересылки перекрываются вычислениями. Это позволяет увеличивать помещающийся контекст вместе с числом устройств, преодолевая память одной GPU/TPU.

**Условия и границы.** Перекрытие скрывает коммуникации, только если block compute занимает достаточно времени относительно передачи. «Near-infinite» в заголовке не означает бесплатный контекст или линейный общий dense-attention FLOP budget. Системную поддержку длины нужно отделять от качества retrieval и reasoning.

**Читать рядом:** [FlashAttention](#t32) · [DeepSpeed Ulysses](#t85) · [Lost in the Middle](#t95) · [Раздел](#training).

</details>

<a name="t85"></a>

<details>
<summary><strong>T85 · DeepSpeed Ulysses</strong> · 2023-09-25</summary>

**[DeepSpeed Ulysses: System Optimizations for Enabling Training of Extreme Long Sequence Transformer Models](https://arxiv.org/abs/2309.14509v2)**

**Авторы:** Sam Ade Jacobs и соавторы. **Первая публикация:** 2023-09-25. **Редакция:** v2.

**Охват проверки:** Выборочно: §3.1–3.2: sequence/head redistribution и communication analysis; evaluation setup · [HTML-текст](https://arxiv.org/html/2309.14509v2).

**Вклад и результат.** Sequence partitioning совмещается с all-to-all: перед attention каждый GPU получает полную последовательность для своей части heads, после attention данные снова распределяются по sequence. Оценка до 256 A100 включает dense/sparse attention, масштабирование и convergence.

**Условия и границы.** Постоянство communication volume в теоретическом анализе относится к совместному пропорциональному увеличению длины и устройств. Это не нулевой network traffic. Деление по heads и свойства collective operations ограничивают удобные конфигурации; способ отличается от циркуляции K/V в Ring Attention.

**Читать рядом:** [Ring Attention](#t84) · [Megatron · 3D parallelism](#t58) · [TorchTitan](#t62) · [Раздел](#training).

</details>

<a name="t59"></a>

<details>
<summary><strong>T59 · Меньше activation recomputation</strong> · 2022-05-10</summary>

**[Reducing Activation Recomputation in Large Transformer Models](https://arxiv.org/abs/2205.05198v1)**

**Авторы:** Vijay Korthikanti и соавторы. **Первая публикация:** 2022-05-10. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Selective recomputation и sequence parallelism уменьшают память activations и лишний backward compute. Авторы показывают, что необязательно пересчитывать каждый Transformer block полностью, чтобы уложиться в GPU memory.

**Условия и границы.** Результат зависит от того, какие activations занимают память и как устроен parallelism. Экономию состояния оптимизатора и activations считать отдельно. Recompute меняет число выполненных FLOPs, поэтому MFU/HFU и время сравнивать с явным определением метрики.

**Читать рядом:** [Megatron · 3D parallelism](#t58) · [Zero Bubble Pipeline](#t60) · [Раздел](#training).

</details>

<a name="t58"></a>

<details>
<summary><strong>T58 · Megatron · 3D parallelism</strong> · 2021-04-09</summary>

**[Efficient Large-Scale Language Model Training on GPU Clusters Using Megatron-LM](https://arxiv.org/abs/2104.04473v5)**

**Авторы:** Deepak Narayanan и соавторы. **Первая публикация:** 2021-04-09. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Tensor, pipeline и data parallelism объединяются для крупных GPU clusters. Работа объясняет совместное планирование схем и издержки коммуникаций; это одна из основных опор современного distributed pretraining.

**Условия и границы.** Выбирать степени параллелизма нужно вместе с batch, памятью, topology и microbatches. Больше GPU не обязательно означает выше efficiency. Приведённые конфигурации не являются оптимальными настройками любого кластера.

**Читать рядом:** [GPipe](#t83) · [Ring Attention](#t84) · [DeepSpeed Ulysses](#t85) · [ZeRO](#t57) · [Меньше activation recomputation](#t59) · [Раздел](#training).

</details>

<a name="t57"></a>

<details>
<summary><strong>T57 · ZeRO</strong> · 2019-10-04</summary>

**[ZeRO: Memory Optimizations Toward Training Trillion Parameter Models](https://arxiv.org/abs/1910.02054v3)**

**Авторы:** Samyam Rajbhandari и соавторы. **Первая публикация:** 2019-10-04. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Избыточное хранение состояний оптимизатора, градиентов и параметров между data-parallel workers устраняется поэтапным шардированием. Это расширяет доступный размер модели без полного копирования всех training states на каждом ускорителе.

**Условия и границы.** Разные стадии ZeRO имеют разные требования к памяти и коммуникациям. Снижение памяти не означает пропорционального ускорения. CPU/NVMe offload — отдельные решения и дополнительные bottlenecks, их нельзя автоматически приписать исходному методу.

**Читать рядом:** [Megatron-LM](#t56) · [Megatron · 3D parallelism](#t58) · [Раздел](#training).

</details>

<a name="t56"></a>

<details>
<summary><strong>T56 · Megatron-LM</strong> · 2019-09-17</summary>

**[Megatron-LM: Training Multi-Billion Parameter Language Models Using Model Parallelism](https://arxiv.org/abs/1909.08053v4)**

**Авторы:** Mohammad Shoeybi и соавторы. **Первая публикация:** 2019-09-17. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Простой tensor model parallelism внутри Transformer позволяет обучать многомиллиардные модели, которые не помещаются на один GPU. Работа показывает, как разделять матричные операции слоя с ограниченным числом дополнительных коммуникаций.

**Условия и границы.** Модельный параллелизм требует подходящего interconnect. Эта статья — исходный метод; современный Megatron-Core содержит гораздо больше возможностей. Результаты старого оборудования полезны для понимания схемы, но не как текущий throughput baseline.

**Читать рядом:** [ZeRO](#t57) · [Раздел](#training).

</details>

<a name="t83"></a>

<details>
<summary><strong>T83 · GPipe</strong> · 2018-11-16</summary>

**[GPipe: Efficient Training of Giant Neural Networks using Pipeline Parallelism](https://arxiv.org/abs/1811.06965v5)**

**Авторы:** Yanping Huang и соавторы. **Первая публикация:** 2018-11-16. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Pipeline parallelism разбивает последовательность слоёв между ускорителями и использует microbatches, чтобы одновременно обрабатывать разные части большого batch. Среди демонстраций — Transformer на 6B параметров и 128 слоёв для многоязычного перевода и крупная модель изображений.

**Условия и границы.** Почти линейное ускорение в выбранных конфигурациях не гарантирует его для любого разбиения: важны баланс stages, microbatches и память activations. Это исходная работа о pipeline, предшествующая современным расписаниям 1F1B и Zero Bubble.

**Читать рядом:** [Megatron-LM](#t56) · [Megatron · 3D parallelism](#t58) · [Zero Bubble Pipeline](#t60) · [Раздел](#training).

</details>

<a name="t75"></a>

<details>
<summary><strong>T75 · AdamW: decoupled weight decay</strong> · 2017-11-14</summary>

**[Decoupled Weight Decay Regularization](https://arxiv.org/abs/1711.05101v3)**

**Авторы:** Ilya Loshchilov и соавторы. **Первая публикация:** 2017-11-14. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Работа показывает, что L2-регуляризация loss и weight decay перестают быть эквивалентны при адаптивном оптимизаторе вроде Adam. Decoupled decay отделяет сжатие весов от градиентного update; в исходных экспериментах улучшается generalization и удобнее настраиваются параметры регуляризации.

**Условия и границы.** Основные эмпирические результаты относятся к image classification, не к предобучению LLM. Статья объясняет различие алгоритмов, но не задаёт универсальный weight decay для любого корпуса, batch или schedule. Числа из современного рецепта нельзя приписывать этой исходной работе.

**Читать рядом:** [Muon в большом обучении](#t61) · [MIR и SoftQ · 2026](#t09) · [μP и μTransfer](#t10) · [Раздел](#training).

</details>

<a name="reports"></a>

### 08 · Открытые отчёты и обзоры

**26 карточек** · [Карта](#atlas) · [Начало](#top)

<a name="t70"></a>

<details>
<summary><strong>T70 · Olmicro · 2026</strong> · 2026-11</summary>

**[Olmicro: Scaling Down to Accelerate the Science of Language Models](https://allenai.org/papers/olmicro)**

**Авторы:** Yashas Samaga и соавторы. **Первая публикация:** 2026-11. **Редакция:** публичный отчёт · снимок 2026-12-02.

**Охват проверки:** Выборочно: abstract; приложение D.2; README: checkpoints и data reproducibility.

**Вклад и результат.** Пять hybrid base моделей 275M–2.7B с Gated DeltaNet/full attention в пропорции 4:1. Отчёт использует бюджет 2 000 токенов на non-embedding параметр и последующие стадии. Релиз содержит промежуточные checkpoints и optimizer states; приложение D.2 разбирает исправления evaluation.

**Условия и границы.** Публичные данные позволяют точнее воспроизводить pretraining, но не гарантируют bitwise identity. README сообщает о 0,18% отличий mid-training данных для двух размеров и другой выборке long-context данных. Название «fully open» не следует трактовать как полную идентичность всех стадий.

**Читать рядом:** [SmolLM3 · открытый рецепт](#t69) · [Pythia](#t71) · [Раздел](#reports).

</details>

<a name="t118"></a>

<details>
<summary><strong>T118 · Kimi K3.1 Pro · официальный релиз</strong> · 2026-10-24</summary>

**[Kimi K3.1 Pro — Model Card](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)**

**Авторы:** Moonshot AI. **Первая публикация / дата записи:** 2026-10-24. **Редакция:** web · проверено 2026-12-03.

**Охват проверки:** Официальная карточка — Model Introduction, Model Summary, Evaluation Results и условия оценки.

**Вклад и результат.** Продолжение Kimi K3 с масштабным joint RL по сотням доменов: 2.8T/104B, контекст 1,048,576 токенов. Полные Gated MLA заменены Gated DSA; указаны 69 KDA + 24 Gated DSA слоя. В таблице авторов: Terminal-Bench 4.0 — 65.7, DeepSWE v1.1 — 75.5; обычно effort=max, temperature=1.0, top-p=0.95.

**Условия и границы.** Это model card и post-training релиз, а не новый полный отчёт предобучения. Результаты зависят от scaffold и бюджета; единого сравнения со всеми карточками нет. Дата 24 октября взята из официального индекса Research и относится к анонсу, не к загрузке весов.

**Читать рядом:** [Kimi K3](#t117) · [Post-training](LLM_posttraining_research.md) · [Tech blog](https://www.kimi.ai/blog/kimi-k3-1-pro) · [Раздел](#reports).

</details>

<a name="t122"></a>

<details>
<summary><strong>T122 · DeepSeek-V4.1-Flash-1017 · обновление</strong> · 2026-10-17</summary>

**[DeepSeek-V4.1-Flash-1017 Update](https://api-docs.deepseek.com/updates/#deepseek-v41-flash-1017-update)**

**Авторы:** DeepSeek-AI. **Первая публикация / дата записи:** 2026-10-17. **Редакция:** changelog · проверено 2026-12-03.

**Охват проверки:** Официальный релиз — Запись 2026-10-17, benchmark и сноски.

**Вклад и результат.** Официальное обновление V4.1-Flash: HLE без tools — 42.6, Terminal-Bench 4.0 — 42.3, DeepSWE v1.1 — 77.0, NL2Repo-Bench — 68.2. Авторы сообщают улучшение качества, времени задачи и длины вывода. API alias deepseek-flash обновляется на эту версию.

**Условия и границы.** Changelog не раскрывает полный новый training recipe. Terminal-Bench использует Claude Code, DeepSWE — Mini-SWE-V2; HLE 44.0 со звёздочкой относится только к text subset, не ко всему HLE. Не смешивать с сентябрьской оценкой или с иной версией harness. Alias может измениться после даты проверки.

**Читать рядом:** [Техническая статья V4.1](#t121) · [Веса 1017](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017) · [Раздел](#reports).

</details>

<a name="t120"></a>

<details>
<summary><strong>T120 · Qwen3.8 · открытая модель 2.4T-A95B</strong> · 2026-08-11</summary>

**[Qwen3.8-2.4T-A95B — Model Card](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B)**

**Авторы:** Qwen Team. **Первая публикация / дата записи:** 2026-08-11. **Редакция:** web · проверено 2026-12-03.

**Охват проверки:** Официальная карточка — Model Overview, Benchmark Results и примечания.

**Вклад и результат.** Открытый post-trained checkpoint Max-класса: 2.4T total / 95B active, 92 слоя. Архитектурный цикл — три Gated DeltaNet → MoE и один Gated Attention → MoE; 512 routed experts, 10 routed + 1 shared активных. Нативный контекст 262,144, расширяемый до 1,010,000 токенов. Полезный пример масштабирования гибридной архитектуры до триллионов параметров.

**Условия и границы.** Таблица benchmark на странице подписана Qwen3.8-Max: её нельзя автоматически считать независимой оценкой скачиваемого checkpoint. У API Max есть дополнительные возможности, включая vision; открытый 2.4T card классифицирован как text causal LM. Дата — первая явная загрузка model card в истории README, не доказанная дата самого раннего анонса семейства.

**Читать рядом:** [Qwen3](#t68) · [Qwen3.8-Next](#t119) · [История карточки](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/commits/main/README.md) · [Раздел](#reports).

</details>

<a name="t72"></a>

<details>
<summary><strong>T72 · Обзор архитектур MoE · 2026</strong> · 2026-08-09</summary>

**[The Evolution of Mixture-of-Experts Architectures in Large Language Models: Routing, Topology, Load Balancing, and Expert Parallelism](https://arxiv.org/abs/2608.08650v1)**

**Авторы:** Jiguo Li. **Первая публикация:** 2026-08-09. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Technical survey систематизирует sparse модели по пяти связанным осям: granularity experts, topology, свобода routing, область балансировки и структура исполнения. Полезен как навигация от архитектурной идеи к нагрузке на распределённую систему.

**Условия и границы.** Обзор не является новым controlled benchmark и не подтверждает независимо каждое число из цитируемых моделей. Для результатов возвращаться к первичным статьям; сравнение поколений требует учёта данных, active compute и оборудования.

**Читать рядом:** [Pythia](#t71) · [Раздел](#reports).

</details>

<a name="t117"></a>

<details>
<summary><strong>T117 · Kimi K3 · предобучение модели 2.8T</strong> · 2026-07-27</summary>

**[Kimi K3: Open Frontier Intelligence](https://arxiv.org/abs/2607.24653v2)**

**Авторы:** Kimi Team. **Первая публикация / дата записи:** 2026-07-27. **Редакция:** v2 · 2026-08-07.

**Охват проверки:** Выборочно — HTML: §2 обзор архитектуры, §3.1–3.3, таблица 1.

**Вклад и результат.** Нативная мультимодальная MoE: около 2.8T параметров, 104B активных; KDA и Gated MLA, Attention Residuals, Stable LatentMoE. В §3.2 авторы сообщают примерно 2.5× выигрыш scaling efficiency относительно Kimi K2 на held-out OOD loss для совокупности изменений. При отдельной настройке LR и batch для каждого schedule cosine оказался лучше WSD. В recipe — Per-Head Muon, 1% LR warmup и weight decay 0.1.

**Условия и границы.** 2.5× — результат fitted scaling curves всей системы, не измеренное ускорение GPU и не вклад одного блока. Полная смесь, стоимость и независимое воспроизведение здесь не установлены; не переносить результат сравнения schedules без повторной настройки.

**Читать рядом:** [Kimi K2](#t108) · [Kimi Linear](#t109) · [Kimi K3.1 Pro](#t118) · [Раздел](#reports).

</details>

<a name="t98"></a>

<details>
<summary><strong>T98 · Nemotron 3 Ultra · NVFP4 и гибридный MoE</strong> · 2026-06-12</summary>

**[Nemotron 3 Ultra: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning](https://arxiv.org/abs/2606.15007v1)**

**Авторы:** NVIDIA. **Дата:** 2026-06-12. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §2.1–2.3: архитектура, NVFP4-абляции и новые данные.

**Вклад и результат.** Гибрид Mamba–attention с LatentMoE: 550B total / 55B active, 20T токенов до расширения контекста до 1M. NVFP4 используется для части GEMM, чувствительные компоненты остаются в более высокой точности. Продолжения из checkpoints 5T/10T/16T в BF16 служат проверкой расхождения loss.

**Условия и границы.** Это смешанная точность, а не все операции в 4 битах. Краткие BF16-продолжения не заменяют полный BF16-контроль на 20T. Заявленные до ~6× относятся к inference; финальные агентные scores включают SFT, RL и distillation.

**Открыть рядом:** [LatentMoE](#t105) · [Свежий код](#pd23) · [Base-веса](#u18) · [Раздел](#reports).

</details>

<a name="t131"></a>

<details>
<summary><strong>T131 · Обзор · membership inference и contamination</strong> · 2026-05-21</summary>

**[Pretraining Data Exposure in Large Language Models: A Survey of Membership Inference, Data Contamination, and Security Implications](https://arxiv.org/abs/2605.26133v1)**

**Авторы:** Ziyi Tong, Feifei Sun, Le Minh Nguyen. **Первая публикация:** 2026-05-21. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: §2–4.2, определения и taxonomy.

**Вклад и результат.** Объединяет проверку отдельного training example и exposure целого benchmark в общую схему PDE. Разделяет instance-level membership, частичное/полное dataset exposure, доступ к модели и сценарии применения. Полезен для выбора audit protocol: exact/n-gram overlap, perplexity и статистические методы проверяют разные предположения; paraphrases и частичная утечка остаются трудными случаями.

**Условия и границы.** Это вторичный обзор, а не новый benchmark, универсальный detector или свидетельство надёжности каждого цитируемого метода. В §4 threat model ориентирован на English text и query access без исходного train corpus. Membership score не является доказанным фактом происхождения конкретного документа; исходные эксперименты цитируемых методов проверяются отдельно.

**Читать рядом:** [Контролируемое исследование](#t130) · [Дедупликация](#t19) · [DCLM](#t16) · [Раздел](#reports).

</details>

<a name="t97"></a>

<details>
<summary><strong>T97 · daVinci-LLM · наука о предобучении</strong> · 2026-03-28</summary>

**[daVinci-LLM:Towards the Science of Pretraining](https://arxiv.org/abs/2603.27164v1)**

**Авторы:** Yiwei Qin и соавторы. **Дата:** 2026-03-28. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §2.2, таблица 2; §4.2: насыщение доменов и переход к QA.

**Вклад и результат.** Открытый 3B-рецепт на 8T токенов: 6T базового обучения и 2T усиления reasoning. Более 200 абляций связывают глубину обработки, состав смеси и формат данных. В наблюдаемой траектории general-knowledge задачи насыщаются раньше кода и науки; дальнейшая перестановка долей даёт убывающий эффект, после чего авторы вводят структурированные QA.

**Условия и границы.** Это конкретная траектория 3B-модели. Одновременно со смесью меняются отдельные настройки обучения; из неё нельзя вывести универсальный момент насыщения или потолок возможностей post-training. Размер пула и число предъявленных токенов различаются.

**Открыть рядом:** [Смеси OLMo](#pd12) · [MegaMath](#pd26) · [Nemotron SFT](#pd35) · [Раздел](#reports).

</details>

<a name="t123"></a>

<details>
<summary><strong>T123 · Qwen3-Coder-Next · mid-training для агентов</strong> · 2026-02-28</summary>

**[Qwen3-Coder-Next Technical Report](https://arxiv.org/abs/2603.00729v1)**

**Авторы:** Ruisheng Cao и соавторы. **Первая публикация / дата записи:** 2026-02-28. **Редакция:** v1.

**Охват проверки:** Выборочно — HTML: abstract, §3.1.3–3.2.

**Вклад и результат.** Модель 80B/3B для coding agents; релиз включает Base и instruction-tuned версии. Mid-training на триллионах токенов расширяет контекст до 262,144, совмещает next-token и FIM objectives. Best-fit packing уменьшает разрыв документов при сборке samples; пилот даёт стабильные улучшения long-horizon задач при небольшом padding. Повторяющиеся сегменты маскируют, а небольшую instruction смесь добавляют уже в mid-training для мониторинга.

**Условия и границы.** «Триллионы» в проверенном разделе не дают точного воспроизводимого token budget. Итоговое качество агента включает последующие SFT, RL и дистилляцию и не изолирует mid-training. Дата — submission 28 февраля, несмотря на мартовский arXiv ID.

**Читать рядом:** [StarCoder2](#t93) · [Qwen3](#t68) · [Post-training](LLM_posttraining_research.md) · [Раздел](#reports).

</details>

<a name="t124"></a>

<details>
<summary><strong>T124 · GLM-5 · Muon Split, MLA и DSA</strong> · 2026-02-17</summary>

**[GLM-5: from Vibe Coding to Agentic Engineering](https://arxiv.org/abs/2602.15763v2)**

**Авторы:** GLM-5 Team. **Первая публикация / дата записи:** 2026-02-17. **Редакция:** v2 · 2026-02-24.

**Охват проверки:** Выборочно — HTML: §2, §2.1, таблицы 1–3.

**Вклад и результат.** 744B total / 40B active, 256 experts, 80 слоёв; суммарно 28.5T токенов на pre-training и mid-training базовой модели. Muon Split ортогонализует attention projections по головам: в абляции MMLU у MLA меняется с 61.5 до 62.5; GQA-8 — 61.2. Внедрение DSA через continued pretraining даёт неоднородный эффект: SQuAD-128k 79.7 → 86.0, HotpotQA-128k 66.3 → 63.0.

**Условия и границы.** Это числа из конкретных абляций, не MMLU финального GLM-5. DSA не улучшает все задачи одинаково; 28.5T включает оба этапа. Post-training и остальные разделы отчёта полностью здесь не прочитаны. Не называть февральский GLM-5 последней версией всего семейства.

**Читать рядом:** [Muon at Scale](#t61) · [DeepSeek-V2](#t80) · [Веса и код](https://github.com/zai-org/GLM-5) · [Раздел](#reports).

</details>

<a name="t67"></a>

<details>
<summary><strong>T67 · Olmo 3</strong> · 2025-12-15</summary>

**[Olmo 3](https://arxiv.org/abs/2512.13961v2)**

**Авторы:** Team Olmo: Allyson Ettinger и соавторы. **Первая публикация:** 2025-12-15. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Отчёт представляет 7B/32B модели и model flow: связь последовательных стадий, данных, checkpoints и зависимостей. Открытые промежуточные артефакты позволяют изучать, какие свойства появляются на разных этапах обучения.

**Условия и границы.** Карточка фиксирует v2 от 14 апреля 2026; первая публикация — декабрь 2025. Семейство включает post-training, поэтому reasoning/chat результаты нельзя приписать base pretraining. Поздние исправления evaluation в Olmicro также важны при сравнении таблиц.

**Читать рядом:** [OLMo 2](#t66) · [Qwen3](#t68) · [Раздел](#reports).

</details>

<a name="t108"></a>

<details>
<summary><strong>T108 · Kimi K2 · MuonClip на триллионной модели</strong> · 2025-07-28</summary>

**[Kimi K2: Open Agentic Intelligence](https://arxiv.org/abs/2507.20534v2)**

**Авторы:** Kimi Team. **Дата:** 2025-07-28. **Редакция:** v2.

**Охват проверки:** Выборочно. Проверены: §2–2.1: рецепт и источник нестабильности attention logits.

**Вклад и результат.** MoE с 1T total / 32B active обучена на 15.5T токенов. MuonClip сочетает Muon с QK-Clip: после optimizer update масштабирует Q/K-проекции, сдерживая рост attention logits. В отчёте заявлено обучение без loss spikes; дополнительно описана переформулировка данных.

**Условия и границы.** Первый отчёт — июль 2025, v2 — февраль 2026. Сильные SWE-bench и agent scores относятся к Instruct после post-training; их нельзя выдавать за отдельный эффект MuonClip. Полный training corpus не опубликован как готовая воспроизводимая смесь.

**Открыть рядом:** [Muon](#t61) · [Kimi Linear](#t109) · [Сравнение Base](#evaluation) · [Раздел](#reports).

</details>

<a name="t69"></a>

<details>
<summary><strong>T69 · SmolLM3 · открытый рецепт</strong> · 2025-07-08</summary>

**[SmolLM3: smol, multilingual, long-context reasoner](https://huggingface.co/blog/smollm3)**

**Авторы:** Elie Bakouch и соавторы · Hugging Face. **Первая публикация:** 2025-07-08. **Редакция:** официальный blueprint · снимок 2026-12-02.

**Охват проверки:** Выборочно: Architecture and training details; Data mixture and training stages.

**Вклад и результат.** Официальный blueprint 3B модели описывает три стадии примерно 11T-токенного pretraining с изменяющимися долями web/code/math. Абляции 3B на 50–100B токенов обосновывают решения; опубликованы архитектура, смесь и training configs.

**Условия и границы.** Разобраны pretraining и architecture sections, не весь релиз. Mid-training, long-context extension и reasoning post-training учитывать отдельно. В основном тексте источника округлённые token counts отличаются между сводкой и стадиями; здесь не выдаётся ложная точность.

**Читать рядом:** [Qwen3](#t68) · [Olmicro · 2026](#t70) · [Раздел](#reports).

</details>

<a name="t68"></a>

<details>
<summary><strong>T68 · Qwen3</strong> · 2025-05-14</summary>

**[Qwen3 Technical Report](https://arxiv.org/abs/2505.09388v1)**

**Авторы:** An Yang и соавторы. **Первая публикация:** 2025-05-14. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Technical report охватывает dense и MoE модели от 0.6B до 235B, многоязычность и дальнейшее обучение reasoning. Полезен для сопоставления архитектур внутри одного большого семейства и связи масштаба с выбранной стадией обучения.

**Условия и границы.** Гибрид thinking/non-thinking относится к поведению после post-training. Итоговые reasoning benchmarks не измеряют изолированно качество исходного корпуса или MoE. Карточка относится к Qwen3 2025, не к последующим семействам.

**Читать рядом:** [Olmo 3](#t67) · [SmolLM3 · открытый рецепт](#t69) · [Раздел](#reports).

</details>

<a name="t114"></a>

<details>
<summary><strong>T114 · Gemma 3 · distillation и локальный attention</strong> · 2025-03-25</summary>

**[Gemma 3 Technical Report](https://arxiv.org/abs/2503.19786v1)**

**Авторы:** Gemma Team. **Дата:** 2025-03-25. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §2, таблица 1; §2.2: бюджеты и teacher distillation.

**Вклад и результат.** Семейство 1B/4B/12B/27B сочетает локальные и глобальные attention-слои 5:1 с локальным окном 1024. Предобучение использует distillation: распределение teacher аппроксимируется выборкой logits. Бюджеты моделей — 2T/4T/12T/14T токенов соответственно; крупные версии включают vision.

**Условия и границы.** Контекст 128K относится к 4B/12B/27B, у 1B — 32K и нет vision encoder. Предобучение здесь включает teacher supervision, поэтому его нельзя приравнивать к чистому next-token обучению на тех же данных. Корпус целиком не открыт.

**Открыть рядом:** [GQA](#t31) · [Длинный контекст](#attention) · [Рецепты моделей](#reports) · [Раздел](#reports).

</details>

<a name="t111"></a>

<details>
<summary><strong>T111 · SmolLM2 · как меняют смесь по ходу обучения</strong> · 2025-02-04</summary>

**[SmolLM2: When Smol Goes Big -- Data-Centric Training of a Small Language Model](https://arxiv.org/abs/2502.02737v1)**

**Авторы:** Loubna Ben Allal и соавторы. **Дата:** 2025-02-04. **Редакция:** v1.

**Охват проверки:** Выборочно. Проверены: §4.1–4.3: setup, смесь первой стадии и вмешательства.

**Вклад и результат.** 1.7B-модель обучается примерно на 11T токенов по нескольким стадиям. Открыты FineMath и Stack-Edu; смесь меняют по наблюдаемым провалам математики и кода. В первой стадии web-часть сочетает FineWeb-Edu и DCLM 60:40; код ограничивают долей 10%. Использованы 256 H100, Nanotron и WSD.

**Условия и границы.** 60:40 — доли внутри web-части, не всей смеси. Рецепт менялся в одном большом run; это не полный факторный эксперимент всех сочетаний. ~11T — предъявленные токены с повторениями, не размер уникального корпуса. Post-training описан отдельно.

**Открыть рядом:** [FineMath](#pd24) · [Stack-Edu](#pd22) · [SmolLM3](#t69) · [Раздел](#reports).

</details>

<a name="t66"></a>

<details>
<summary><strong>T66 · OLMo 2</strong> · 2024-12-31</summary>

**[2 OLMo 2 Furious](https://arxiv.org/abs/2501.00656v3)**

**Авторы:** Team OLMo и соавторы. **Первая публикация:** 2024-12-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Семейство dense 7B, 13B и 32B с открытыми данными, рецептами, логами и тысячами промежуточных checkpoints. Авторы фокусируются на стабильности обучения и эффективности каждого токена, изменяя и архитектуру, и training recipe.

**Условия и границы.** Первичная дата arXiv — 31 декабря 2024, несмотря на ID 2501.00656. Улучшение полного рецепта не изолирует вклад каждого изменения. Для заявлений о конкретных абляциях здесь недостаточно abstract: они требуют отдельного чтения.

**Читать рядом:** [OLMo](#t65) · [Olmo 3](#t67) · [Раздел](#reports).

</details>

<a name="t64"></a>

<details>
<summary><strong>T64 · Llama 3</strong> · 2024-07-31</summary>

**[The Llama 3 Herd of Models](https://arxiv.org/abs/2407.21783v3)**

**Авторы:** Aaron Grattafiori и соавторы. **Первая публикация:** 2024-07-31. **Редакция:** v3.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Большой technical report семейства dense моделей, включая 405B: данные, архитектура, инфраструктура, оценка и post-training рассматриваются в одной системе. Полезен как пример того, сколько взаимосвязанных решений скрывается за словом «предобучение».

**Условия и границы.** Полный исходный корпус не опубликован. Open weights не равны воспроизводимому data pipeline. В этом сборнике проверен abstract и паспорт; отдельные точные показатели из таблиц не пересказываются без чтения соответствующих разделов.

**Читать рядом:** [OLMo](#t65) · [Раздел](#reports).

</details>

<a name="t93"></a>

<details>
<summary><strong>T93 · StarCoder2 и The Stack v2</strong> · 2024-02-29</summary>

**[StarCoder 2 and The Stack v2: The Next Generation](https://arxiv.org/abs/2402.19173v1)**

**Авторы:** Anton Lozhkov и соавторы. **Первая публикация:** 2024-02-29. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** На основе Software Heritage и дополнительных источников создаётся The Stack v2; архив охватывает 619 языков программирования. Модели StarCoder2 3B/7B/15B обучаются на 3.3–4.3T токенов. Авторы отмечают сильное качество в том числе на ряде малоресурсных языков и публикуют SWHIDs исходников.

**Условия и границы.** 619 языков архива не означает равномерное покрытие или одинаковую оценку каждого языка. Сравнения зависят от benchmark и задачи: code completion и code reasoning дают разные преимущества. Веса распространяются по OpenRAIL, а сведения о данных и права исходников нужно рассматривать отдельно.

**Читать рядом:** [The Stack](#t92) · [Textbooks Are All You Need · phi-1](#t88) · [Qwen3](#t68) · [Раздел](#reports).

</details>

<a name="t65"></a>

<details>
<summary><strong>T65 · OLMo</strong> · 2024-02-01</summary>

**[OLMo: Accelerating the Science of Language Models](https://arxiv.org/abs/2402.00838v4)**

**Авторы:** Dirk Groeneveld и соавторы. **Первая публикация:** 2024-02-01. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Открытые модели и артефакты возвращают исследователям доступ к данным, training code, логам и процессу построения LLM. Работа полезна как исходная точка научно исследуемого предобучения, а не только релиз готового checkpoint.

**Условия и границы.** Открытость нужно проверять по конкретному релизу и стадиям. Оригинальный OLMo не описывает автоматически OLMo 2, Olmo 3 или поздние hybrid модели. Качество сравнивать в контексте даты и выбранной evaluation suite.

**Читать рядом:** [Llama 3](#t64) · [OLMo 2](#t66) · [Раздел](#reports).

</details>

<a name="t79"></a>

<details>
<summary><strong>T79 · Mistral 7B</strong> · 2023-10-10</summary>

**[Mistral 7B](https://arxiv.org/abs/2310.06825v1)**

**Авторы:** Albert Q. Jiang и соавторы. **Первая публикация:** 2023-10-10. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** В отчёте Mistral 7B v0.1 grouped-query attention сочетается со sliding-window attention. Модель превосходит Llama 2 13B на всех benchmarks авторской оценки и Llama 1 34B на задачах reasoning, математики и кода. Опубликованы Base и Instruct варианты.

**Условия и границы.** Заявления относятся к набору задач и сравнительным checkpoints 2023 года. Sliding window ограничивает прямую область внимания отдельного слоя, а не гарантирует идеальное использование произвольного контекста. Instruct scores и выигрыш base architecture нужно отделять друг от друга.

**Читать рядом:** [Grouped-Query Attention · GQA](#t31) · [LongRoPE](#t37) · [Mixtral 8×7B](#t42) · [Раздел](#reports).

</details>

<a name="t71"></a>

<details>
<summary><strong>T71 · Pythia</strong> · 2023-04-03</summary>

**[Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling](https://arxiv.org/abs/2304.01373v2)**

**Авторы:** Stella Biderman и соавторы. **Первая публикация:** 2023-04-03. **Редакция:** v2.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Контролируемый набор из 16 моделей 70M–12B обучен на общедоступных данных в одинаковом порядке; для каждой опубликованы 154 checkpoints и инструменты реконструкции dataloader. Исследуются memorization, частотные эффекты и динамика обучения.

**Условия и границы.** Это исследовательский стенд своего поколения, а не попытка показать максимальный score сегодняшнего small LLM. Контролируемый порядок данных делает сравнения полезнее, но архитектурные и compute различия между размерами всё равно сохраняются.

**Читать рядом:** [Olmicro · 2026](#t70) · [Обзор архитектур MoE · 2026](#t72) · [Раздел](#reports).

</details>

<a name="t78"></a>

<details>
<summary><strong>T78 · Исходная LLaMA</strong> · 2023-02-27</summary>

**[LLaMA: Open and Efficient Foundation Language Models](https://arxiv.org/abs/2302.13971v1)**

**Авторы:** Hugo Touvron и соавторы. **Первая публикация:** 2023-02-27. **Редакция:** v1.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Модели 7B–65B обучаются на публично доступных источниках. LLaMA-13B превосходит GPT-3 175B на большинстве рассмотренных benchmarks, а 65B конкурирует с Chinchilla-70B и PaLM-540B. Работа показывает сильный результат относительно небольших моделей при большом token budget.

**Условия и границы.** Публичность источников не равна публикации точного обучающего корпуса и его порядка. Сравнение с GPT-3 не фиксирует одновременно compute, данные и дату рецепта. Релиз 2023 предназначался исследовательскому сообществу; его условия не следует подменять лицензиями следующих поколений Llama.

**Читать рядом:** [Chinchilla](#t04) · [RMSNorm](#t73) · [SwiGLU и GEGLU](#t74) · [Llama 3](#t64) · [Раздел](#reports).

</details>

<a name="t77"></a>

<details>
<summary><strong>T77 · PaLM и Pathways</strong> · 2022-04-05</summary>

**[PaLM: Scaling Language Modeling with Pathways](https://arxiv.org/abs/2204.02311v5)**

**Авторы:** Aakanksha Chowdhery и соавторы. **Первая публикация:** 2022-04-05. **Редакция:** v5.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** PaLM масштабирует dense Transformer до 540B параметров на 6144 TPU v4 с системой Pathways. Авторы исследуют few-shot задачи и наблюдают продолжение выигрыша от масштаба, включая многошаговые задачи. Важен совместный взгляд на архитектуру, training infrastructure и оценку.

**Условия и границы.** Результат объединяет размер, данные и систему; это не изолированное доказательство пользы одного компонента. Резкие изменения score на отдельных задачах не устанавливают универсальный порог возникновения способности. Исходный корпус не становится открытым благодаря публикации technical report.

**Читать рядом:** [GPT-3](#t02) · [Chinchilla](#t04) · [Llama 3](#t64) · [Раздел](#reports).

</details>

<a name="t76"></a>

<details>
<summary><strong>T76 · T5 и C4</strong> · 2019-10-23</summary>

**[Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer](https://arxiv.org/abs/1910.10683v4)**

**Авторы:** Colin Raffel и соавторы. **Первая публикация:** 2019-10-23. **Редакция:** v4.

**Охват проверки:** Паспорт / abstract.

**Вклад и результат.** Text-to-text постановка объединяет перевод, классификацию, QA и другие задачи. Систематически сравниваются pretraining objectives, архитектуры, данные и способы переноса; представляется C4. Работа полезна, чтобы понять span corruption, encoder–decoder обучение и происхождение часто используемого веб-корпуса.

**Условия и границы.** Карточка относится к исходному T5, а не всем поздним T5-подобным моделям. Итоговый benchmark после fine-tuning не равен качеству base pretraining. Результаты span corruption нельзя автоматически переносить на causal loss при том же количестве параметров.

**Читать рядом:** [ByT5](#t23) · [LLaDA](#t53) · [SwiGLU и GEGLU](#t74) · [Раздел](#reports).

</details>

<a name="datasets"></a>

## Корпуса для предобучения · 38 отдельных записей

Здесь собраны сами данные, а не только статьи о них. Выбор опирается на открытые рецепты SmolLM, OLMo, StarCoder, Llemma, Nemotron и исследовательские baselines. **Это не рейтинг популярности:** использованные в конкретной модели корпуса отмечены явно; новый релиз с абляциями не объявляется общепринятым стандартом. Дата выпуска корпуса, дата crawl и дата обновления card — разные вещи.

[Веб и PDF](#corpora-web) · [Смеси](#corpora-mixtures) · [Языки](#corpora-multilingual) · [Код](#corpora-code) · [Математика](#corpora-math) · [Наука и документы](#corpora-science) · [Синтетика](#corpora-synthetic) · [Мультимодальность](#corpora-multimodal) · [Как выбрать](#dataset-selection) · [Hugging Face и практика](#practical-resources)

**Быстрые входы:** английская база — [FineWeb-Edu](#pd02) и [DCLM](#pd07); многоязычность — [FineWeb2](#pd03) и [HPLT 3.0](#pd18); код — [Stack-Edu](#pd22) и [Nemotron Code v3](#pd23); математика — [FineMath](#pd24), [MegaMath](#pd26), [Nemotron-CC-Math](#pd27). Изучить реальную смесь — [Dolma 3 Mix](#pd12) и [DOLMino](#pd11). Начать с малого — [TinyStories](#pd34) или sample FineWeb.

**Свежие ресурсы 2026:** [Nemotron Code v3](#pd23), [Legal v1](#pd32), [Specialized v1.2](#pd36), [Qwen3.5 Base](#u15), [Ultra Base](#u18), [CS336 2026](#u04). [FinePDFs](#pd04), [HPLT 3.0](#pd18), [Stack-Edu](#pd22) и [MegaMath](#pd26) — релизы 2025, а не работы 2026 только из-за обновления страницы.

> [!NOTE]
> **Проверка ресурсов:** официальные страницы открыты 3 декабря 2026; изучены паспорта и выбранные части card/README. Датасеты не скачивались, код не запускался, построчный аудит качества и лицензий не выполнен. В карточках отделены готовый текст, metadata и внешнее хранилище. [Реестр 68 ресурсов](src/LLM_pretraining_architectures_research/resources.json) · [Заметки проверки](src/LLM_pretraining_architectures_research/resource-notes.md).

<a name="corpora-web"></a>

### Веб, PDF и энциклопедии · 9

[PD01 · FineWeb](#pd01) · [PD02 · FineWeb-Edu](#pd02) · [PD03 · FineWeb2](#pd03) · [PD04 · FinePDFs](#pd04) · [PD05 · FinePDFs-Edu](#pd05) · [PD06 · FineWiki](#pd06) · [PD07 · DCLM-Baseline 1.0](#pd07) · [PD08 · Nemotron-CC · исходный релиз](#pd08) · [PD09 · Nemotron-CC v2](#pd09)

<a name="pd01"></a>

<details>
<summary><strong>PD01 · FineWeb</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceFW/fineweb)**

**Состав.** Очищенный английский CommonCrawl; современная card указывает более 18.5T токенов, исходный релиз — 15T.

**Где и зачем используют.** Массовый web baseline и исследования curation; [статья T14](#t14). Есть уменьшенные configs 10B/100B/350B.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Token counts посчитаны определённым tokenizer. Выбрать crawl/revision; не смешивать sample и full corpus в отчёте.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd02"></a>

<details>
<summary><strong>PD02 · FineWeb-Edu</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)**

**Состав.** Образовательный отбор FineWeb; данная card — вариант примерно 1.3T токенов с порогом score ≥ 3.

**Где и зачем используют.** Web-часть [SmolLM2](#t111), стенд [Head Parallel](#t106) и многочисленные абляции.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Другой порог score-2 даёт другой корпус. Это вложенный отбор FineWeb, поэтому простое объединение создаёт пересечения.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd03"></a>

<details>
<summary><strong>PD03 · FineWeb2</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceFW/fineweb-2)**

**Состав.** Многоязычный web corpus 2025 года с покрытием более 1000 языков и отдельными language-script subsets.

**Где и зачем используют.** Современная открытая база для multilingual pretraining; [T15](#t15).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Суммарные words/bytes нельзя без tokenizer превращать в tokens. Качество и объём существенно различаются между языками.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd04"></a>

<details>
<summary><strong>PD04 · FinePDFs</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceFW/finepdfs)**

**Состав.** Релиз 2025: около 3T токенов из PDF, 475M документов, 1733 языка; [T116](#t116).

**Где и зачем используют.** Дополнение HTML-данных длинными документами. Card проверяет смеси на 1.67B-моделях, ~36B токенов.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** OCR и heuristic extraction могут терять страницы, таблицы и формулы. Фиксировать версию и extractor; рекомендация доли PDF не универсальна.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd05"></a>

<details>
<summary><strong>PD05 · FinePDFs-Edu</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu)**

**Состав.** Образовательный отбор PDF: 350B+ токенов, 69 языков, отдельные классификаторы.

**Где и зачем используют.** Корпус для quality-focused и mid-training сравнений; связь с [FinePDFs](#pd04).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Вложен в FinePDFs. Не считать оба объёма независимыми; образовательные labels модельные, не экспертная проверка каждого документа.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd06"></a>

<details>
<summary><strong>PD06 · FineWiki</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceFW/finewiki)**

**Состав.** Структурированная многоязычная Wikipedia с текстом, метаданными, infoboxes и признаками формул.

**Где и зачем используют.** Энциклопедический компонент и источник синтетических fact-seeking QA в [Nemotron Ultra](#t98).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Нужны snapshot, язык и правила атрибуции. Энциклопедический источник и производные QA пересекаются по знаниям.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd07"></a>

<details>
<summary><strong>PD07 · DCLM-Baseline 1.0</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0)**

**Состав.** Модельно отфильтрованный CommonCrawl; card описывает около 4T токенов и 3B документов.

**Где и зачем используют.** Исследовательский baseline [DCLM](#t16), web-компонент [SmolLM2](#t111).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Официальная card ограничивает назначение research baseline. Итоговый DCLM model recipe содержит дополнительные данные и стадии; корпус не равен готовой модели.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd08"></a>

<details>
<summary><strong>PD08 · Nemotron-CC · исходный релиз</strong></summary>

**[Официальная страница / данные](https://research.nvidia.com/labs/adlr/Nemotron-CC/)**

**Состав.** Официальный релиз 2024: 6.3T токенов, включая реальные и синтетически переформулированные тексты.

**Где и зачем используют.** Пример длинного token horizon; несинтетическая часть используется в [daVinci-LLM](#t97).

**Доступ.** Внешнее хранилище CommonCrawl; ссылки и manifests на странице авторов.

**Что учесть.** Реальные unique tokens, синтетика и training exposure различаются. Это первоначальный релиз, а не v2.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="pd09"></a>

<details>
<summary><strong>PD09 · Nemotron-CC v2</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/nvidia/Nemotron-CC-v2)**

**Состав.** Обновлённый web corpus: дополнительные crawls 2024–2025, global dedup, synthetic rephrasing и QA.

**Где и зачем используют.** Опубликован как часть данных Nemotron Nano 2; связь с семейством современных Nemotron recipes.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Gated: требуется принять соглашение NVIDIA на стороне Hub. Реальная и синтетическая части не взаимозаменяемы; files не скачивались.

[К группе](#corpora-web) · [К каталогу данных](#datasets).

</details>

<a name="corpora-mixtures"></a>

### Готовые смеси и исходные pools · 6

[PD10 · Dolma](#pd10) · [PD11 · DOLMino mix 1124](#pd11) · [PD12 · Dolma 3 Mix · 32B recipe](#pd12) · [PD13 · SmolLM-Corpus · включая Cosmopedia v2](#pd13) · [PD14 · SlimPajama-627B · архив](#pd14) · [PD15 · Dolma 3 Pool](#pd15)

<a name="pd10"></a>

<details>
<summary><strong>PD10 · Dolma</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/dolma)**

**Состав.** Версионированная смесь CommonCrawl, кода, научных текстов, энциклопедий и других источников.

**Где и зачем используют.** Корпус [OLMo](#t65); открытый пример provenance, фильтрации и смеси.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** v1.6/v1.7 имеют разные состав и counts. Полный pool и фактически выбранные токены различаются; лицензии компонентов проверять отдельно.

[К группе](#corpora-mixtures) · [К каталогу данных](#datasets).

</details>

<a name="pd11"></a>

<details>
<summary><strong>PD11 · DOLMino mix 1124</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/dolmino-mix-1124)**

**Состав.** Quality-focused pool для второй стадии OLMo 2: web, science, код, математика, синтетика.

**Где и зачем используют.** Реальный annealing recipe [OLMo 2](#t66). Card разделяет 843B pool и смеси на 50B/100B/300B предъявленных токенов.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Это стадия continued pretraining, не универсальная смесь с нуля. В составе есть instruction-like и benchmark-derived данные: проверять конкретные splits.

[К группе](#corpora-mixtures) · [К каталогу данных](#datasets).

</details>

<a name="pd12"></a>

<details>
<summary><strong>PD12 · Dolma 3 Mix · 32B recipe</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/dolma3_mix-6T)**

**Состав.** Опубликованная смесь ~6T для Olmo 3; web, science PDFs, Stack-Edu, FineMath и другие источники.

**Где и зачем используют.** Современный открытый рецепт [Olmo 3](#t67); сравнивать с отдельным [pool](#pd15).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Важно различать 32B mix и старый 7B dataset: в 7B части science PDFs теперь есть [REMOVED], что мешает точному воспроизведению. Авторы рекомендуют полный 32B mix.

[К группе](#corpora-mixtures) · [К каталогу данных](#datasets).

</details>

<a name="pd13"></a>

<details>
<summary><strong>PD13 · SmolLM-Corpus · включая Cosmopedia v2</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus)**

**Состав.** Три семейства данных: Cosmopedia v2, Python-Edu, дедуплицированный FineWeb-Edu.

**Где и зачем используют.** Рецепт исходного SmolLM и небольшой открытый стенд. Cosmopedia v2 содержит ~39M синтетических документов.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Отдельный старый URL cosmopedia-v2 теперь перенаправляет сюда. Указывать config; Python-Edu содержит blob IDs и требует получения содержимого через Software Heritage.

[К группе](#corpora-mixtures) · [К каталогу данных](#datasets).

</details>

<a name="pd14"></a>

<details>
<summary><strong>PD14 · SlimPajama-627B · архив</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/cerebras-archive/SlimPajama-627B)**

**Состав.** Дедуплицированный многодоменный корпус семейства RedPajama; исторический baseline около 627B токенов.

**Где и зачем используют.** Полезен для сопоставления исследований и небольших открытых training recipes; официальный архив Cerebras.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Проверен архивный адрес, исходный cerebras/SlimPajama-627B недоступен инструменту. Не считать старый состав автоматически актуальным выбором; происхождение и условия частей различаются.

[К группе](#corpora-mixtures) · [К каталогу данных](#datasets).

</details>

<a name="pd15"></a>

<details>
<summary><strong>PD15 · Dolma 3 Pool</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/dolma3_pool)**

**Состав.** Пул более 9T токенов до quality upsampling и mixing.

**Где и зачем используют.** Эксперименты с собственным отбором и весами источников; для готовой смеси — [PD12](#pd12).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** На Hub непосредственно лежат CommonCrawl и science PDFs; остальные компоненты получают по source links. Полный pool не равен фактическому train recipe.

[К группе](#corpora-mixtures) · [К каталогу данных](#datasets).

</details>

<a name="corpora-multilingual"></a>

### Многоязычные корпуса · 4

[PD16 · C4 / mC4](#pd16) · [PD17 · CulturaX](#pd17) · [PD18 · HPLT 3.0](#pd18) · [PD19 · MADLAD-400](#pd19)

<a name="pd16"></a>

<details>
<summary><strong>PD16 · C4 / mC4</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/c4)**

**Состав.** Семейство web corpora: английский C4 и config multilingual (mC4), отдельные языки и варианты фильтрации.

**Где и зачем используют.** Историческая основа [T5](#t76), multilingual research и распространённый validation/reference corpus.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Одно семейство считается одной записью. Configs en, en.noblocklist и multilingual дают разные данные; использование в validation нельзя совмещать с утечкой из train.

[К группе](#corpora-multilingual) · [К каталогу данных](#datasets).

</details>

<a name="pd17"></a>

<details>
<summary><strong>PD17 · CulturaX</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/uonlp/CulturaX)**

**Состав.** Очищенные и дедуплицированные многоязычные данные на основе mC4 и OSCAR.

**Где и зачем используют.** База multilingual pretraining и источник в работе [curriculum learning](#t104).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** mC4/OSCAR уже входят в происхождение: смесь с ними требует межкорпусной dedup. Наличие языка в card не гарантирует качество всех его документов.

[К группе](#corpora-multilingual) · [К каталогу данных](#datasets).

</details>

<a name="pd18"></a>

<details>
<summary><strong>PD18 · HPLT 3.0</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HPLT/HPLT3.0)**

**Состав.** Релиз июля 2025: web данные в 198 language-script комбинациях, quality scores, provenance и аннотации.

**Где и зачем используют.** Крупная современная альтернатива multilingual CommonCrawl recipes; есть собственные языковые evaluation reports.

**Доступ.** Hub содержит описание; скачивание с сайта HPLT по инструкции card.

**Что учесть.** Файлы находятся вне Hub. Card отмечает исключения из global dedup для English, Russian и Chinese. Размер всего корпуса и части без English не смешивать.

[К группе](#corpora-multilingual) · [К каталогу данных](#datasets).

</details>

<a name="pd19"></a>

<details>
<summary><strong>PD19 · MADLAD-400</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/MADLAD-400)**

**Состав.** Document-level CommonCrawl, 419 языков; опубликованы clean и noisy варианты.

**Где и зачем используют.** Многоязычные LM/translation исследования и baseline для сравнения с FineWeb2/HPLT.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Clean не означает безошибочный. Фильтрация меняет recall; не объединять noisy/clean как независимые корпуса.

[К группе](#corpora-multilingual) · [К каталогу данных](#datasets).

</details>

<a name="corpora-code"></a>

### Программный код · 4

[PD20 · The Stack v2](#pd20) · [PD21 · StarCoderData](#pd21) · [PD22 · Stack-Edu](#pd22) · [PD23 · Nemotron-Pretraining-Code v3 · 2026](#pd23)

<a name="pd20"></a>

<details>
<summary><strong>PD20 · The Stack v2</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/bigcode/the-stack-v2)**

**Состав.** Большой корпус кода и метаданных Software Heritage; база следующего поколения BigCode.

**Где и зачем используют.** Источник данных [StarCoder2](#t93) и отбора [Stack-Edu](#pd22).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Различать полный Stack, отфильтрованный training subset и наличие исходного содержимого. Учесть процедуры доступа, удаления и лицензии файлов.

[К группе](#corpora-code) · [К каталогу данных](#datasets).

</details>

<a name="pd21"></a>

<details>
<summary><strong>PD21 · StarCoderData</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/bigcode/starcoderdata)**

**Состав.** Около 250B токенов, 86 языков программирования; также issues, notebooks и commits.

**Где и зачем используют.** Реальные training data StarCoder/StarCoderBase и code-компонент [SmolLM2](#t111).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Это первое поколение StarCoder, не StarCoder2Data. Репозиторные дубликаты и временной cutoff важны для code evaluation.

[К группе](#corpora-code) · [К каталогу данных](#datasets).

</details>

<a name="pd22"></a>

<details>
<summary><strong>PD22 · Stack-Edu</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceTB/stack-edu)**

**Состав.** Образовательный отбор StarCoder2Data по отдельным классификаторам языков; релиз связан со SmolLM2.

**Где и зачем используют.** Кодовый компонент [SmolLM2](#t111), [SmolLM3](#t69) и Olmo 3.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Hub может давать blob metadata, содержимое получают отдельно. В card headline 125B не совпадает с простой суммой текущей языковой таблицы: для бюджета пересчитать выбранные shards своим tokenizer.

[К группе](#corpora-code) · [К каталогу данных](#datasets).

</details>

<a name="pd23"></a>

<details>
<summary><strong>PD23 · Nemotron-Pretraining-Code v3 · 2026</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Code-v3)**

**Состав.** 146M новых файлов / 173B токенов по отчёту; cutoff GitHub — 30 сентября 2025, card creation date — май 2026.

**Где и зачем используют.** Обновление code данных для [Nemotron 3 Ultra](#t98).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Выпущены metadata repo/path/commit, не 173B токенов готового текста в Parquet. Это инкремент к v1/v2, не замена и не полный corpus.

[К группе](#corpora-code) · [К каталогу данных](#datasets).

</details>

<a name="corpora-math"></a>

### Математика · 6

[PD24 · FineMath + InfiMM-WebMath selections](#pd24) · [PD25 · OpenWebMath](#pd25) · [PD26 · MegaMath](#pd26) · [PD27 · Nemotron-CC-Math v1](#pd27) · [PD28 · Proof-Pile-2](#pd28) · [PD29 · MathPile](#pd29)

<a name="pd24"></a>

<details>
<summary><strong>PD24 · FineMath + InfiMM-WebMath selections</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceTB/finemath)**

**Состав.** FineMath-3+ 34B и вложенный FineMath-4+ 9.6B; отдельно отфильтрованы варианты InfiMM-WebMath.

**Где и зачем используют.** Математический компонент [SmolLM2](#t111) и современных открытых смесей.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Выбирать config: finemath-3plus/4plus и infiwebmath-3plus/4plus различаются. 4+ вложен в 3+; не складывать их как уникальные токены.

[К группе](#corpora-math) · [К каталогу данных](#datasets).

</details>

<a name="pd25"></a>

<details>
<summary><strong>PD25 · OpenWebMath</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/open-web-math/open-web-math)**

**Состав.** 14.7B токенов математического web-текста, 6.3M документов, сохранение LaTeX при extraction.

**Где и зачем используют.** Компонент Proof-Pile-2/Llemma, Dolma и [SmolLM2](#t111).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Уже присутствует во многих готовых смесях. Card не меняет лицензии исходных документов; decontamination требует своих holdouts.

[К группе](#corpora-math) · [К каталогу данных](#datasets).

</details>

<a name="pd26"></a>

<details>
<summary><strong>PD26 · MegaMath</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/IFM/MegaMath)**

**Состав.** Современный math corpus 2025: web, math-related code и синтетика; [T112](#t112).

**Где и зачем используют.** Проверен авторами и используется среди источников [daVinci-LLM](#t97).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Официальная ссылка LLM360/MegaMath перенаправляет в IFM/MegaMath. Вложенные Web-Pro и производные synthetic subsets считать с учётом пересечений.

[К группе](#corpora-math) · [К каталогу данных](#datasets).

</details>

<a name="pd27"></a>

<details>
<summary><strong>PD27 · Nemotron-CC-Math v1</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/nvidia/Nemotron-CC-Math-v1)**

**Состав.** 133B 3+ и вложенный 52B 4+; математика из CommonCrawl с сохранением формул.

**Где и зачем используют.** [T113](#t113) фиксирует annealing ablations; корпус также присутствует в [daVinci](#t97).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Gated условия доступа описаны на Hub. Не складывать 3+ и 4+, проверить точную разновидность и tokenizer.

[К группе](#corpora-math) · [К каталогу данных](#datasets).

</details>

<a name="pd28"></a>

<details>
<summary><strong>PD28 · Proof-Pile-2</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/EleutherAI/proof-pile-2)**

**Состав.** 55B токенов: arXiv, OpenWebMath и AlgebraicStack, включая математический и формальный код.

**Где и зачем используют.** Корпус continued pretraining Llemma 7B/34B; мост к [формальной математике](AI_Formal_Math_research.md).

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Три источника имеют разное происхождение. OpenWebMath уже внутри; formal code не означает, что весь корпус проверен theorem prover.

[К группе](#corpora-math) · [К каталогу данных](#datasets).

</details>

<a name="pd29"></a>

<details>
<summary><strong>PD29 · MathPile</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/GAIR/MathPile)**

**Состав.** Математические учебные и научные тексты, arXiv, ProofWiki, StackExchange и web.

**Где и зачем используют.** Предметный corpus для изучения math pretraining, extraction и domain adaptation.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Card указывает CC BY-NC-SA 4.0 и отдельные инструкции скачивания gzip/jsonl. Не считать свободным для любого коммерческого рецепта; лицензии исходных частей требуют учёта.

[К группе](#corpora-math) · [К каталогу данных](#datasets).

</details>

<a name="corpora-science"></a>

### Наука, документы и предметные корпуса · 3

[PD30 · peS2o](#pd30) · [PD31 · Common Corpus](#pd31) · [PD32 · Nemotron-Pretraining-Legal v1 · 2026](#pd32)

<a name="pd30"></a>

<details>
<summary><strong>PD30 · peS2o</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/allenai/peS2o)**

**Состав.** Очищенные open-access academic papers из S2ORC; несколько версий с разными cutoff и processing.

**Где и зачем используют.** Научный компонент Dolma/OLMo и DOLMino.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Выбрать версию и документировать cutoff. Case-sensitive имя Hub — peS2o; ошибки Dataset Viewer не доказывают отсутствие файлов.

[К группе](#corpora-science) · [К каталогу данных](#datasets).

</details>

<a name="pd31"></a>

<details>
<summary><strong>PD31 · Common Corpus</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/PleIAs/common_corpus)**

**Состав.** Большая многоязычная коллекция книг, науки, government/legal, кода и других источников с document-level provenance.

**Где и зачем используют.** Полезна для рецептов с явным учётом происхождения и для моделей Pleias; card обновляется и описывает расширения.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Заявления о статусе прав — позиция создателей, не проведённый здесь аудит. Исторический состав может иметь временной сдвиг; фиксировать версию и разрешённые категории.

[К группе](#corpora-science) · [К каталогу данных](#datasets).

</details>

<a name="pd32"></a>

<details>
<summary><strong>PD32 · Nemotron-Pretraining-Legal v1 · 2026</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Legal-v1)**

**Состав.** Смесь legal sources, очищенных summaries, переформатированных и синтетических задач.

**Где и зачем используют.** Компонент [Nemotron Ultra](#t98); Nano ablation в card даёт proxy LegalBench 64.6 → 74.7.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Часть subsets нужно воссоздавать скриптами. Семейства LegalBench/CaseHOLD/ContractNLI могут пересекаться с будущими evals: проверять task lineage и splits, а не только точные дубликаты.

[К группе](#corpora-science) · [К каталогу данных](#datasets).

</details>

<a name="corpora-synthetic"></a>

### Синтетика и структурированные QA · 4

[PD33 · Cosmopedia](#pd33) · [PD34 · TinyStories](#pd34) · [PD35 · Nemotron-Pretraining-SFT v1](#pd35) · [PD36 · Nemotron Specialized v1.2 · 2026](#pd36)

<a name="pd33"></a>

<details>
<summary><strong>PD33 · Cosmopedia</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceTB/cosmopedia)**

**Состав.** Синтетические textbooks, stories, blogposts и статьи; исходный релиз около 25B токенов.

**Где и зачем используют.** Открытый пример seed-based synthetic pretraining. Версия v2 находится в [SmolLM-Corpus](#pd13), отдельно повторно не считается.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Teacher, prompts и seed sources определяют покрытие. Синтетика наследует ошибки и biases; объём не доказывает независимую информационную новизну.

[К группе](#corpora-synthetic) · [К каталогу данных](#datasets).

</details>

<a name="pd34"></a>

<details>
<summary><strong>PD34 · TinyStories</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/roneneldan/TinyStories)**

**Состав.** Синтетические короткие истории с ограниченной лексикой; [T89](#t89).

**Где и зачем используют.** Удобный малый стенд для tokenizer, архитектуры, оптимизации и повторяемых экспериментов.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Результаты на упрощённом языке не экстраполируются на general-purpose LLM. Сохранять отдельные train/validation и не смешивать версии генерации.

[К группе](#corpora-synthetic) · [К каталогу данных](#datasets).

</details>

<a name="pd35"></a>

<details>
<summary><strong>PD35 · Nemotron-Pretraining-SFT v1</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1)**

**Состав.** Instruction-like / QA данные code, math и general, опубликованные в pretraining collection.

**Где и зачем используют.** Источник структурированных QA в [daVinci-LLM](#t97) и рецептах Nemotron.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Название SFT не определяет стадию использования: проверить loss masking и формат в конкретном recipe. Gated соглашение, возможные benchmark-derived источники.

[К группе](#corpora-synthetic) · [К каталогу данных](#datasets).

</details>

<a name="pd36"></a>

<details>
<summary><strong>PD36 · Nemotron Specialized v1.2 · 2026</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Specialized-v1.2)**

**Состав.** Fact-seeking из FineWiki, moral scenarios, generative и multiple-choice QA.

**Где и зачем используют.** Новые компоненты [Nemotron Ultra](#t98). Nano proxy SimpleQA в одной ablation: 40.2 → 50.2.

**Доступ.** Hub; см. Files и dataset card.

**Что учесть.** Это новые данные для совместного использования с v1/v1.1, не замена. Лицензия может храниться в каждой строке; перенос gain на большую модель не установлен.

[К группе](#corpora-synthetic) · [К каталогу данных](#datasets).

</details>

<a name="corpora-multimodal"></a>

### Мультимодальные interleaved корпуса · 2

<a name="pd37"></a>

<details>
<summary><strong>PD37 · OBELICS · interleaved image–text</strong></summary>

**[Официальная страница / данные](https://huggingface.co/datasets/HuggingFaceM4/OBELICS)**

**Состав.** Interleaved web documents: последовательности texts и image URLs с metadata, около 141M строк в текущем viewer.

**Где и зачем используют.** Открытый источник для мультимодального предобучения; сохраняет положение изображений относительно текста.

**Доступ.** Официальная Hub card/collection; отдельные subsets и файлы.

**Что учесть.** URL изображений могут перестать работать; card license не заменяет проверку прав на исходные изображения. Нужны image/text dedup, multimodal packing и контроль качества.

[К группе](#corpora-multimodal) · [К каталогу данных](#datasets).

</details>

<a name="pd38"></a>

<details>
<summary><strong>PD38 · MINT-1T · мультимодальная коллекция</strong></summary>

**[Официальная страница / данные](https://huggingface.co/collections/mlfoundations/mint-1t)**

**Состав.** Семейство HTML/PDF/arXiv subsets; исходный README сообщает 1T text tokens и 3.4B images суммарно.

**Где и зачем используют.** Данные для исследования multimodal interleaved pretraining; [официальный README](https://github.com/mlfoundations/MINT-1T).

**Доступ.** Официальная Hub card/collection; отдельные subsets и файлы.

**Что учесть.** Это коллекция нескольких repositories, не один load_dataset repo. HTML subset не равен всему 1T; фиксировать shards, image availability и tokenizer. Проверять пересечения с web/PDF корпусами.

[К группе](#corpora-multimodal) · [К каталогу данных](#datasets).

</details>

<a name="dataset-selection"></a>

### Как выбрать данные для своего эксперимента

1. **Начать с проверяемого рецепта.** [SmolLM2](#t111), [SmolLM3](#t69), [Olmo 3](#t67), [daVinci](#t97) показывают, где и когда конкретные данные добавляются в смесь. Размер pool не задаёт автоматически training proportions.
2. **Выбрать язык, домен и бюджет.** Для первого опыта достаточно маленького sample и одного источника. Умеренный multilingual корпус своего языка полезнее безусловного скачивания всех 1000+ языков.
3. **Учитывать вложенность.** FineWeb-Edu находится внутри FineWeb; FinePDFs-Edu — внутри FinePDFs; OpenWebMath — внутри Proof-Pile-2 и других mixtures. Нужно искать пересечения между источниками до sampling.
4. **Разделить train и оценку.** Фиксировать heldout до фильтрации; удалять contamination по задачам, решениям и семействам источников. Особенно внимательно — benchmark-derived QA, математика, репозитории и legal datasets.
5. **Сохранить происхождение и точный snapshot.** Repo ID, revision/commit SHA, config, split, file manifests, лицензии компонентов, tokenizer, dedup rules, sample weights, seed и число повторений. Для code metadata дополнительно нужны commit и процедура получения текста.
6. **Сравнивать по нескольким осям.** Loss, downstream tasks, language/domain coverage и стоимость curation. [Lev](#t100) показывает ограничения одного quality score; [DAiSy](#t99) — зависимость полезности от текущей модели.

<details>
<summary><strong>Минимальный просмотр корпуса через streaming</strong></summary>

Пример по [FineWeb card](https://huggingface.co/datasets/HuggingFaceFW/fineweb) и [документации Datasets](https://huggingface.co/docs/datasets/stream). Он читает небольшое число примеров и не запускает обучение. Здесь код не выполнялся. Для эксперимента заменить `main` на сохранённый commit SHA и закрепить версию `datasets`.

```python
from datasets import load_dataset

ds = load_dataset(
    "HuggingFaceFW/fineweb",
    name="sample-10BT",
    split="train",
    revision="main",  # для воспроизводимости: точный commit SHA
    streaming=True,
)
sample = ds.shuffle(seed=42, buffer_size=1000).take(3)
for row in sample:
    print(row["text"][:300])
```

`sample-10BT` означает выборку около 10B токенов исходного tokenizer, а не загрузку всех 10B при вызове `take(3)`. Shuffle с buffer не эквивалентен полному случайному перемешиванию корпуса. Для крупных runs затем нужны packing, границы документов, token accounting и восстановление состояния dataloader.

</details>

<a name="practical-resources"></a>

## Hugging Face и практические материалы · 30 ресурсов

Ссылки сгруппированы по задаче. Учебные материалы, model cards и repositories не прибавляются к числу исследовательских работ. Новые базовые модели полезны для изучения и continued pretraining; их наличие не означает открытости всех исходных training data.

<a name="practice-reading"></a>

### Материалы для изучения

<a name="u01"></a>

<details>
<summary><strong>U01 · Ultra-Scale Playbook</strong></summary>

**[Открыть ресурс](https://huggingface.co/spaces/nanotron/ultrascale-playbook)**

Иллюстрированный материал о памяти, parallelism, коммуникациях и kernels. [Прямой HTML](https://nanotron-ultrascale-playbook.static.hf.space/index.html) · [Проверка применения в нашем рецепте](#recipe-ultrascale).

**Охват чтения.** Прочитаны перечисленные [главы](#recipe-ultrascale); код и benchmarks книги здесь не запускались.

**Границы применения.** Примеры зависят от hardware и версий; не готовая гарантия throughput своего кластера.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u02"></a>

<details>
<summary><strong>U02 · Smol Training Playbook</strong></summary>

**[Открыть ресурс](https://huggingface.co/spaces/HuggingFaceTB/smol-training-playbook)**

Большой разбор создания небольших LLM: данные, архитектура, эксперименты и практические решения.

**Границы применения.** Официальный учебный web-материал; в этом расширении он не прочитан полностью и не засчитан отдельной научной статьёй.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u03"></a>

<details>
<summary><strong>U03 · Stanford CS336 · 2025</strong></summary>

**[Открыть ресурс](https://cs336.stanford.edu/spring2025/)**

Архив курса Language Modeling from Scratch с лекциями и заданиями по tokenizer, модели, systems и данным.

**Границы применения.** Зафиксированный выпуск курса, удобен для последовательного изучения; выполнение заданий здесь не проверялось.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u04"></a>

<details>
<summary><strong>U04 · Stanford CS336 · 2026</strong></summary>

**[Открыть ресурс](https://cs336.stanford.edu/)**

Актуальная проверенная страница выпуска Spring 2026 с расписанием, материалами и recordings.

**Границы применения.** Корневая страница меняется с новым выпуском; дату проверенного курса фиксируем явно.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="practice-data"></a>

### Работа с Hugging Face и данными

<a name="u05"></a>

<details>
<summary><strong>U05 · Datasets · streaming</strong></summary>

**[Открыть ресурс](https://huggingface.co/docs/datasets/stream)**

Официальная документация IterableDataset: streaming, shuffle, sharding, batching и работа с большими данными.

**Границы применения.** Streaming уменьшает потребность в полном локальном хранении; его shuffle и epoch semantics нужно учитывать при reproducibility.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u06"></a>

<details>
<summary><strong>U06 · Datasets · processing</strong></summary>

**[Открыть ресурс](https://huggingface.co/docs/datasets/process)**

map, filter, shuffle, concatenation и interleave: базовые операции над корпусом.

**Границы применения.** Методы map-style и iterable datasets различаются; большие preprocessing jobs требуют измерения RAM/IO и закреплённых версий.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u07"></a>

<details>
<summary><strong>U07 · Dataset cards</strong></summary>

**[Открыть ресурс](https://huggingface.co/docs/hub/datasets-cards)**

Как читать и описывать структуру, происхождение, назначение и metadata датасетов.

**Границы применения.** Поле license в metadata не заменяет проверку условий исходных компонентов.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u08"></a>

<details>
<summary><strong>U08 · Hub · revision и загрузка файлов</strong></summary>

**[Открыть ресурс](https://huggingface.co/docs/huggingface_hub/guides/download)**

hf_hub_download / snapshot_download, выбор revision и файлов по шаблону.

**Границы применения.** Для повторяемого эксперимента хранить commit SHA и manifests; ссылка main меняется.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u09"></a>

<details>
<summary><strong>U09 · Tokenizers · pipeline</strong></summary>

**[Открыть ресурс](https://huggingface.co/docs/tokenizers/pipeline)**

Нормализация, pre-tokenization, model и post-processing как отдельные части tokenizer.

**Границы применения.** Сравнение корпуса по числу токенов имеет смысл только с зафиксированной версией tokenizer и special tokens.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="practice-code"></a>

### Код и инструменты отбора

<a name="u10"></a>

<details>
<summary><strong>U10 · Marin</strong></summary>

**[Открыть ресурс](https://github.com/marin-community/marin)**

Открытая инфраструктура исследований foundation models: preprocessing, обучение, evaluation и configs.

**Границы применения.** Это альтернативный research stack; сверять backend и конкретный recipe, а не считать drop-in заменой PyTorch training script.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u11"></a>

<details>
<summary><strong>U11 · llm.c</strong></summary>

**[Открыть ресурс](https://github.com/karpathy/llm.c)**

Обучение LLM на C/CUDA: компактная реализация для разбора вычислений и оптимизаций.

**Границы применения.** Образовательный/исследовательский код; чтение не равно проверенному recipe современного большого MoE.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u12"></a>

<details>
<summary><strong>U12 · FineWeb-Edu classifier</strong></summary>

**[Открыть ресурс](https://huggingface.co/HuggingFaceFW/fineweb-edu-classifier)**

Готовый educational scorer для изучения model-based filtering, связанный с FineWeb-Edu.

**Границы применения.** Score не универсальная оценка полезности документа; проверять domain/language и влияние threshold.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u13"></a>

<details>
<summary><strong>U13 · FinePDFs · данные и classifiers</strong></summary>

**[Открыть ресурс](https://huggingface.co/collections/HuggingFaceFW/finepdfs)**

Официальная collection: корпус, educational subsets, language/OCR annotations и классификаторы.

**Границы применения.** Collection меняется; закреплять отдельные dataset/model revisions, не только общий адрес.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="practice-models"></a>

### Базовые модели и открытые артефакты

<a name="u14"></a>

<details>
<summary><strong>U14 · Olmo 3 · pretraining collection</strong></summary>

**[Открыть ресурс](https://huggingface.co/collections/allenai/olmo-3-pre-training)**

Pools, фактические смеси и long-context/mid-training artifacts в одном официальном месте.

**Границы применения.** Pool, mix и отдельная стадия не взаимозаменяемы. Следить за redactions и изменениями manifests.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u15"></a>

<details>
<summary><strong>U15 · Qwen3.5-2B-Base · 2026</strong></summary>

**[Открыть ресурс](https://huggingface.co/Qwen/Qwen3.5-2B-Base)**

Базовая multimodal модель для fine-tuning, in-context experiments и изучения современной hybrid architecture.

**Границы применения.** Base не означает готовый чат. Card отдельно описывает обучение control tokens; это не чисто текстовая модель.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u16"></a>

<details>
<summary><strong>U16 · SmolLM3-3B-Base · 2025</strong></summary>

**[Открыть ресурс](https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base)**

Базовые веса, config и ссылки на открытый рецепт [SmolLM3](#t69).

**Границы применения.** При сравнении с Instruct отдельно учитывать post-training, prompt format и evaluation settings.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u17"></a>

<details>
<summary><strong>U17 · Kimi Linear 48B-A3B Base · 2025</strong></summary>

**[Открыть ресурс](https://huggingface.co/moonshotai/Kimi-Linear-48B-A3B-Base)**

Базовый checkpoint hybrid KDA/MLA из [T109](#t109).

**Границы применения.** 3B active не равно 3B памяти весов: total размер 48B; kernels и runtime должны поддерживать архитектуру.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

<a name="u18"></a>

<details>
<summary><strong>U18 · Nemotron 3 Ultra Base · 2026</strong></summary>

**[Открыть ресурс](https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Ultra-550B-A55B-Base-BF16)**

Base BF16 checkpoint из [T98](#t98), отделённый от post-trained и quantized releases.

**Границы применения.** 550B total / 55B active — большой распределённый стенд. Наличие BF16 весов не означает BF16-only предобучение.

[К практическим ресурсам](#practical-resources) · [К данным](#datasets).

</details>

[Карта тем](#atlas) · [Свежая подборка](#recent-2025-2026) · [Библиотеки](#libraries).

<a name="practice-pipeline"></a>

### Инструменты подготовки корпуса

<a name="u19"></a>

<details>
<summary><strong>U19 · DataTrove · extraction, filtering, dedup</strong></summary>

**[Открыть ресурс](https://github.com/huggingface/datatrove)**

Платформенно-независимые pipeline blocks: чтение, extraction, фильтры, статистика, tokenization и dedup; local/Slurm executors. Есть примеры MinHash, sentence и exact-substring dedup.

**Границы применения.** Один input file обрабатывает один task: гигантский файл сам не распараллелится. Фиксировать normalization, hash и dedup thresholds; exact и approximate dedup решают разные задачи.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u20"></a>

<details>
<summary><strong>U20 · Data-Juicer · recipes и multimodal processing</strong></summary>

**[Открыть ресурс](https://github.com/datajuicer/data-juicer)**

Модульные data recipes для очистки, анализа и синтеза текста, изображений, audio/video; [статья](#t133).

**Границы применения.** Версия репозитория не совпадает автоматически с названием paper 2.0. Сохранять release/commit, recipe и engines. Faster curation не доказывает лучшее качество final LLM.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u21"></a>

<details>
<summary><strong>U21 · NeMo Curator · GPU data curation</strong></summary>

**[Открыть ресурс](https://github.com/NVIDIA-NeMo/Curator)**

Повторяемые pipelines для загрузки, фильтрации, дедупликации и преобразования text/image/video/audio; GPU и multi-node Ray execution.

**Границы применения.** Текущая архитектура и зависимости отличаются от старых Dask/cuDF tutorials. Подбирать release и hardware; сравнивать full pipeline, не только время одного dedup kernel.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u22"></a>

<details>
<summary><strong>U22 · olmOCR · PDF в обучающий текст</strong></summary>

**[Открыть ресурс](https://github.com/allenai/olmocr)**

Ai2 toolkit линейзации PDF и изображений; Markdown/Dolma outputs, локальный GPU или внешний inference server, pipeline для больших коллекций.

**Границы применения.** Сохранять OCR model, prompt и версию extractor; проверять reading order, формулы, таблицы, язык и пропуски на ручном sample. OCR output не является достоверной копией каждого символа.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u23"></a>

<details>
<summary><strong>U23 · Docling · структура и форматы документов</strong></summary>

**[Открыть ресурс](https://github.com/docling-project/docling)**

Разбор PDF и других документов: layout, reading order, tables, code/formulas; единый DoclingDocument и Markdown/JSON export.

**Границы применения.** Сравнивать extractor на своём типе документов. Держать raw source, страницы и provenance; export в Markdown может не сохранить всю структуру оригинала.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="practice-systems"></a>

### Training systems, precision и сохранение

<a name="u24"></a>

<details>
<summary><strong>U24 · Megatron Bridge · обучение и HF conversion</strong></summary>

**[Открыть ресурс](https://github.com/NVIDIA-NeMo/Megatron-Bridge)**

PyTorch-native pretraining и другие training recipes; двусторонняя конверсия Hugging Face ↔ Megatron Core с механизмами проверки соответствия.

**Границы применения.** Проверять поддержку точной архитектуры, dtype и release. Успешная загрузка checkpoint не доказывает равенство logits: использовать conversion verification на сохранённых inputs.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u25"></a>

<details>
<summary><strong>U25 · Transformer Engine · FP8 / FP4 training</strong></summary>

**[Открыть ресурс](https://github.com/NVIDIA/TransformerEngine)**

NVIDIA kernels и low-precision recipes: GEMM, attention, normalization, Transformer/MoE modules; PyTorch/JAX и parallelism integrations.

**Границы применения.** Доступность FP8/MXFP8/NVFP4 зависит от поколения GPU, операций и версии. Название FP8 не означает, что все training states хранятся в 8 битах; сравнивать BF16 baseline и numerics.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u28"></a>

<details>
<summary><strong>U28 · PyTorch Profiler · время и память операторов</strong></summary>

**[Открыть ресурс](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html)**

CPU/accelerator activity, operator times, shapes и tensor memory. Первый инструмент для поиска bottleneck в pilot training loop.

**Границы применения.** record_shapes/profile_memory добавляют overhead. Отделять warmup/compile и измерять steady state; trace не равен сквозному времени обучения с I/O и сбоями.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u29"></a>

<details>
<summary><strong>U29 · Distributed Checkpoint · сохранение и resume</strong></summary>

**[Открыть ресурс](https://docs.pytorch.org/docs/2.15/distributed.checkpoint.html)**

PyTorch DCP для распределённых state_dict: local shards, planners/storage и asynchronous saving.

**Границы применения.** Документация не гарантирует backwards compatibility между версиями PyTorch. Для resume сохранять также optimizer, scheduler, RNG, data cursor и tokenizer; проверять восстановление коротким прогоном, не только наличие файлов.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u30"></a>

<details>
<summary><strong>U30 · Safetensors · формат весов</strong></summary>

**[Открыть ресурс](https://huggingface.co/docs/safetensors/index)**

Формат сериализации tensors без pickle, с быстрым доступом и zero-copy возможностями. Полезен для экспорта весов и артефактов модели.

**Границы применения.** Это формат tensors, а не полный training checkpoint. Сам по себе не сохраняет data order, optimizer, RNG, конфигурацию и provenance.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="practice-audit"></a>

### Оценка checkpoints

<a name="u26"></a>

<details>
<summary><strong>U26 · LM Evaluation Harness · few-shot и loglikelihood</strong></summary>

**[Открыть ресурс](https://github.com/EleutherAI/lm-evaluation-harness)**

Стандартные задачи и backend integrations для оценки LLM, включая Transformers и vLLM; фиксируемые task configs и few-shot protocols.

**Границы применения.** Сохранять harness commit, task YAML, prompts, BOS/EOS, tokenizer, dtype и seed. Сравнение scores из разных configs без этих условий некорректно.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

</details>

<a name="u27"></a>

<details>
<summary><strong>U27 · LightEval · оценка и per-sample результаты</strong></summary>

**[Открыть ресурс](https://github.com/huggingface/lighteval)**

Hugging Face toolkit для оценки на нескольких backends; сохраняет детальные sample-level results для диагностики и сравнения.

**Границы применения.** Одинаковое название теста не гарантирует эквивалентность другому harness. Проверять normalization, stop sequences, judge, число samples и dataset revision.

[К практическим ресурсам](#practical-resources) · [Маршруты по задаче](#task-finder).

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

- **[Реестр 142 карточек](src/LLM_pretraining_architectures_research/sources.json)** — идентификатор, авторы, первая дата, версия, источник, тема, охват и проверенные разделы.
- **[Реестр 68 ресурсов](src/LLM_pretraining_architectures_research/resources.json)** — 38 корпусов и 30 практических материалов, отдельно от 142 карточек исследований.
- **[Заметки проверки](src/LLM_pretraining_architectures_research/verification-notes.md)** — как отбирались источники, какие разделы прочитаны, неоднозначности дат и результатов.
- Исследования описаны по первичным статьям и официальным материалам. Обзоры MoE и data exposure — вторичные научные источники; их пересказ не заменяет проверку цитируемых работ. У Attention Residuals основой служат abstract и официальный README, что указано в карточке.
- Статус arXiv не равен рецензированию. Независимые запуски, аудит происхождения каждого документа и проверка лицензий всех исходных корпусов не выполнены.
- У web-отчётов без нумерованной версии зафиксирована дата доступа. Новые публикации и изменённые репозитории могут потребовать пересмотра карточек.

[Карта тем](#atlas) · [Начало](#top) · [README](README.md)
