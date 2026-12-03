<a name="top"></a>

# Предобучение LLM · Справочник читателя

**Практическое применение:** [таблицы памяти и времени, выбор рецепта и калькулятор](../../LLM_pretraining_architectures_research.md#training-recipe).

**Приложение к [сборнику исследований](../../LLM_pretraining_architectures_research.md) · 3 декабря 2026**

Понятия и упрощённые формулы для чтения статей. Они объясняют, что сравнивают авторы; точные estimators, коэффициенты и детали реализации нужно брать из выбранной версии работы.

<details>
<summary><strong>Содержание справочника</strong></summary>

- [Objective и стадии](#objective)
- [Scaling laws и бюджет](#scaling)
- [Данные и повторение](#data)
- [Токенизация и сопоставимость loss](#tokens)
- [Attention, позиции и KV cache](#attention)
- [MoE и стоимость экспертов](#moe)
- [Альтернативы attention](#alternatives)
- [Параллелизм и память](#parallel)
- [Optimizer и стабильность](#optimization)
- [Метрики и воспроизводимость](#metrics)

</details>

<a name="objective"></a>

## 01 · Что оптимизирует предобучение

**Дополнительные чтения:** [T5](../../LLM_pretraining_architectures_research.md#t76) сравнивает objectives и span corruption; [multi-token prediction](../../LLM_pretraining_architectures_research.md#t90) расширяет next-token задачу несколькими heads. Базовые блоки модели разобраны в [RMSNorm](../../LLM_pretraining_architectures_research.md#t73) и [SwiGLU / GEGLU](../../LLM_pretraining_architectures_research.md#t74): их вклад нужно отделять от изменения objective.

В causal language modeling последовательность разбивается на токены. Модель предсказывает очередной токен по префиксу; teacher forcing подаёт правильный предыдущий текст, а не собственные сгенерированные ответы.

```math
\mathcal{L}_{\mathrm{AR}}(\theta)
= -\frac{1}{\sum_{s=1}^{S} T_s}
\sum_{s=1}^{S}\sum_{t=1}^{T_s}
\log p_\theta(x_{s,t}\mid x_{s,<t}).
```

Здесь суммируются только учитываемые позиции: padding и исключённые labels в знаменатель не входят. Loss считается по токенам, поэтому его величина зависит от tokenizer. Текст может быть естественным языком, кодом, математической записью или их смесью. Исходная большая демонстрация — [GPT-3](../../LLM_pretraining_architectures_research.md#t02).

**Pretraining** обычно создаёт базовый checkpoint на широком корпусе. **Continued/domain-adaptive pretraining** продолжает обучение на новом распределении. **Mid-training** часто обозначает переходную стадию с более целевой смесью, рассуждениями или длинными последовательностями. **SFT** использует размеченные примеры поведения; **RL** оптимизирует ожидаемую награду. Граница по названию нестрогая: смотреть objective, данные и какие позиции получают loss. Продолжение — [сборник post-training](../../LLM_posttraining_research.md).

Masked diffusion использует восстановление скрытых токенов. У него другая факторизация, оценка likelihood и процедура генерации. Поэтому AR cross-entropy, diffusion ELBO и likelihood под конкретным unmasking order нельзя без поправок ставить на одну шкалу. См. [LLaDA](../../LLM_pretraining_architectures_research.md#t53) и [пересмотр compute gap](../../LLM_pretraining_architectures_research.md#t54).

<a name="scaling"></a>

## 02 · Scaling laws: какую задачу решает fit

**Проверка методологии:** [Resolving Discrepancies](../../LLM_pretraining_architectures_research.md#t86) показывает роль учёта output layer, warmup и optimizer tuning. [MiniCPM / WSD](../../LLM_pretraining_architectures_research.md#t91) — дополнительный материал о том, как организовывать эксперименты с разными длительностями обучения.

Типичная эмпирическая модель loss для dense Transformer:

```math
\widehat{L}(N,D)=E+\frac{A}{N^{\alpha}}+\frac{B}{D^{\beta}},
\qquad C_{\mathrm{train}}\approx 6ND.
```

**N** — выбранное авторами определение числа параметров, **D** — обработанные обучающие токены, **C** — train FLOPs. **E, A, B, α, β** оцениваются из запусков. В [Chinchilla](../../LLM_pretraining_architectures_research.md#t04) исследованы несколько методов fit; примерно согласованный рост N и D — вывод для изученного режима. Формула 6ND — приближение, а не полный profiler: embeddings, attention при длинном контексте, рекомпутация, дополнительные objectives и hardware execution могут менять затраты.

**IsoFLOP curve** сравнивает модели при одном бюджете вычислений, меняя N и D. Минимум validation loss на такой кривой оценивает compute-optimal allocation. **Training to convergence** решает другую задачу: для практического бюджета выгодная модель может быть далека от своего предельного качества.

В эксплуатации появляется другая целевая функция:

```math
C_{\mathrm{life}}
= C_{\mathrm{pretrain}}+C_{\mathrm{later}}
+ Q\,c_{\mathrm{request}}.
```

Q — ожидаемое количество запросов; стоимость запроса зависит от prompt/output length, batch и serving system. Это схематический бюджет в согласованных единицах, например деньгах; нельзя складывать FLOPs с GPU-hours. [Beyond Chinchilla](../../LLM_pretraining_architectures_research.md#t06) объясняет, почему при большом спросе имеет смысл дольше обучать меньшую модель.

Надёжность extrapolation ограничивают диапазон запусков, число seeds, настройка learning-rate schedule и форма закона. Маленький residual fit не доказывает правильность экстраполяции на два порядка. Данные при повторении и качество смеси также нарушают простую интерпретацию D; см. [ограниченные данные](../../LLM_pretraining_architectures_research.md#t05), [смеси 2026](../../LLM_pretraining_architectures_research.md#t08) и [SoftQ](../../LLM_pretraining_architectures_research.md#t09).

<a name="data"></a>

## 03 · Корпус: объём, качество и повторение

**Дополнительные распределения:** [The Stack](../../LLM_pretraining_architectures_research.md#t92) и [StarCoder2](../../LLM_pretraining_architectures_research.md#t93) посвящены коду; [phi-1](../../LLM_pretraining_architectures_research.md#t88) и [TinyStories](../../LLM_pretraining_architectures_research.md#t89) — отбору и синтетике. [D4](../../LLM_pretraining_architectures_research.md#t96) связывает deduplication, diversity и полезное повторение, учитывая затраты на selection.

**Unique tokens** — число token positions в сохранённом корпусе после выбранной обработки, а не число разных token IDs словаря; **seen tokens** — сколько модель фактически обработала с повторами. Если корпус размера U проходит E раз, D приблизительно равно EU, но многодоменный sampling и фильтры усложняют подсчёт. Десять повторов не равны десятикратному пополнению независимыми данными.

**Дедупликация внутри train** уменьшает повторы и memorization. **Train–test decontamination** ищет пересечение с оценочными наборами. Exact duplicates, похожие документы и общие длинные подстроки требуют разных процедур. В [работе о дедупликации](../../LLM_pretraining_architectures_research.md#t19) эти эффекты исследуются отдельно.

**Quality filter** определяет полезность через конкретный критерий: эвристику, classifier, perplexity или оценки другой модели. Фильтр может улучшить MMLU и одновременно изменить жанровый состав, стиль и языковое покрытие. [FineWeb-Edu](../../LLM_pretraining_architectures_research.md#t14) — пример образовательного критерия; [FineWeb2](../../LLM_pretraining_architectures_research.md#t15) — адаптации обработки к разным языкам.

**Data mixing** задаёт доли источников и их изменение по времени. Равномерно по документам, байтам, токенам и языкам — четыре разных смеси. Proxy-подбор весов экономит большой train compute, но требует проверить перенос на целевой масштаб. Сравнить [DoReMi](../../LLM_pretraining_architectures_research.md#t17), [RegMix](../../LLM_pretraining_architectures_research.md#t18) и [Data Mixing Laws](../../LLM_pretraining_architectures_research.md#t07).

Для описания корпуса полезны snapshot, provenance, лицензии компонентов, language identification, дедупликация, quality scores, train/validation split и порядок sampling. Публичный код фильтра без исходного snapshot не восстанавливает точный train set. Общая коллекция [The Pile](../../LLM_pretraining_architectures_research.md#t11), [Dolma](../../LLM_pretraining_architectures_research.md#t12) и [DCLM](../../LLM_pretraining_architectures_research.md#t16) показывает разные уровни открытости и контроля.

<a name="tokens"></a>

## 04 · Токенизация: почему одинаковые токены — не одинаковый текст

Pipeline включает normalization, pre-tokenization, построение словаря, segmentation и decoder. BPE, unigram и byte-level representations не взаимозаменяемы. Размер vocabulary меняет embedding/head, а segmentation — длину последовательности. [SentencePiece](../../LLM_pretraining_architectures_research.md#t22) — инструмент, который поддерживает разные подходы, а не один tokenizer.

**Fertility** обычно измеряет число токенов на слово; определение слова зависит от языка. **Compression** оценивает, сколько исходного текста приходится на токен. Плотная токенизация может дать больше текста на том же train-token budget, уменьшить число decoding steps и изменить сложность предсказания. [SuperBPE](../../LLM_pretraining_architectures_research.md#t25) и [CoBPE](../../LLM_pretraining_architectures_research.md#t26) исследуют эту связь.

Perplexity сравнима непосредственно только при согласованной единице предсказания и протоколе. Для обратимого кодирования одного и того же текста можно выразить его token NLL в bits per byte:

```math
\mathrm{BPB}
=\frac{-\sum_{t=1}^{T}\log p_\theta(x_t\mid x_{<t})}
{B_{\mathrm{text}}\log 2}.
```

B_text — число байтов исходного текста при фиксированном encoding; log — натуральный. Нужны одинаковые тексты, политика BOS/EOS, границы контекста и корректная обратимость представления. BPB нормирует единицу loss, но не делает модели одинаковыми по вычислениям и exposure.

Уменьшение fertility не гарантирует улучшения downstream задач: [анализ 159 моделей](../../LLM_pretraining_architectures_research.md#t27) показывает пределы отдельных proxy-метрик. [Alignment without Transfer](../../LLM_pretraining_architectures_research.md#t28) дополнительно отделяет улучшение представлений от cross-lingual transfer. Для byte-level подходов учитывать стоимость более длинной последовательности; [BLT](../../LLM_pretraining_architectures_research.md#t24) переносит тяжёлую обработку в adaptive patches.

<a name="attention"></a>

## 05 · Attention, позиции и память контекста

**Дополнительные чтения:** [DeepSeek-V2 / MLA](../../LLM_pretraining_architectures_research.md#t80) — latent compression KV; [YaRN](../../LLM_pretraining_architectures_research.md#t94) — расширение RoPE; [Lost in the Middle](../../LLM_pretraining_architectures_research.md#t95) — диагностика качества по позиции релевантного текста. [RETRO](../../LLM_pretraining_architectures_research.md#t87) использует внешнюю память через retrieval, включённый в обучение.

Стандартный scaled dot-product attention:

```math
\mathrm{Attention}(Q,K,V)
=\mathrm{softmax}\left(\frac{QK^{\mathsf{T}}}{\sqrt{d_k}}+M\right)V.
```

M задаёт разрешённые связи; causal mask исключает будущие позиции. При длине n полный score matrix содержит n² элементов на head. [FlashAttention](../../LLM_pretraining_architectures_research.md#t32) избегает его полной записи в HBM с помощью tiling и online softmax, сохраняя exact dense operator. Число pairwise вычислений остаётся квадратичным. [NSA](../../LLM_pretraining_architectures_research.md#t35) меняет сами связи и потому имеет другой компромисс качества.

**RoPE** преобразует Q/K с учётом позиции; **ALiBi** добавляет позиционный bias к scores. Они не задают одинаковую модель экстраполяции. **Context window** — технически поддерживаемая длина; **effective context** — длина, на которой сохраняется полезное качество задачи. Needle retrieval, many-hop reasoning и perplexity — разные проверки. См. [RoPE](../../LLM_pretraining_architectures_research.md#t29), [ALiBi](../../LLM_pretraining_architectures_research.md#t30), [LongRoPE](../../LLM_pretraining_architectures_research.md#t37).

Для обычного attention приблизительная память KV cache одного запроса:

```math
M_{\mathrm{KV}}\approx
2\,L\,n\,h_{\mathrm{KV}}\,d_h\,b.
```

L — число слоёв, n — длина сохранённого контекста, h_KV — число KV heads, d_h — размер head, b — байтов на элемент. Двойка отвечает за K и V. Batch умножает объём; packing, sliding window, quantization и распределение по GPU меняют фактическую память. Для MLA или других сжатых representations нужна собственная формула. [GQA](../../LLM_pretraining_architectures_research.md#t31) уменьшает h_KV, деля KV heads между query heads.

<a name="moe"></a>

## 06 · MoE: большая ёмкость, малый active compute

В упрощённом routed FFN:

```math
y=\sum_{e\in S(x)}g_e(x)f_e(x),
\qquad |S(x)|=k\ll E.
```

E — число доступных экспертов; router выбирает k. Здесь веса g и их нормализация заданы конкретной архитектурой. Shared experts могут добавляться отдельно. [Switch](../../LLM_pretraining_architectures_research.md#t40) изучает top-1, [Mixtral](../../LLM_pretraining_architectures_research.md#t42) — два routed experts из восьми; [DeepSeekMoE](../../LLM_pretraining_architectures_research.md#t43) — более мелкую специализацию и shared experts.

**Total parameters** характеризуют хранимую ёмкость. **Active parameters** — выбранную на токен часть вычислений по определению авторов. В течение batch/step могут использоваться все experts. Поэтому память, optimizer state и коммуникации не уменьшаются до active размера. Кроме expert FFN остаются attention, routing, embeddings и другие компоненты.

**Load balancing** не даёт нескольким experts получить всю нагрузку. **Capacity factor** ограничивает число назначенных токенов в системах с capacity; token dropping, padding и dropless execution имеют разные последствия. Router entropy и распределение нагрузки — показатели работы системы, но не доказательство человечески понятной специализации.

**Expert parallelism** распределяет experts по GPU и передаёт к ним activations. All-to-all может съесть экономию матричных вычислений. Поэтому [DeepSeek-V3](../../LLM_pretraining_architectures_research.md#t44) и [Olmo-core 3](../../LLM_pretraining_architectures_research.md#t63) полезно читать и как systems results. Для терминологии — [MoE survey](../../LLM_pretraining_architectures_research.md#t72).

<a name="alternatives"></a>

## 07 · Что именно заменяют альтернативные архитектуры

SSM и recurrent models сжимают префикс в состояние; длинные свёртки иначе передают информацию между позициями; linear attention меняет representation и порядок вычислений. Не все эти методы эквивалентны друг другу. [Mamba](../../LLM_pretraining_architectures_research.md#t49), [Mamba-2](../../LLM_pretraining_architectures_research.md#t50), [Gated DeltaNet](../../LLM_pretraining_architectures_research.md#t51), [Hyena](../../LLM_pretraining_architectures_research.md#t48) и [RWKV](../../LLM_pretraining_architectures_research.md#t55) — разные исследовательские линии.

«Constant-state inference» означает, что состояние не растёт линейно с уже обработанным контекстом. Оно не означает постоянное время генерации ответа любой длины. Для сравнения важны точное копирование, associative recall, длина, batch и качество после одинакового train compute.

**Hybrid** сочетает recurrent и full-attention layers: точный KV cache части слоёв сохраняется. Качество hybrid нельзя приписывать только recurrent operator. **mHC** меняет residual connectivity между блоками и может сочетаться с attention/MoE; **diffusion** меняет objective и порядок генерации. Эти оси не образуют один взаимоисключающий список архитектур.

<a name="parallel"></a>

## 08 · Где живут веса, activations и optimizer

**Дополнительные чтения:** [GPipe](../../LLM_pretraining_architectures_research.md#t83) вводит microbatch pipeline; [Ring Attention](../../LLM_pretraining_architectures_research.md#t84) распределяет query blocks и передаёт K/V по кольцу; [Ulysses](../../LLM_pretraining_architectures_research.md#t85) перераспределяет sequence/head dimensions через all-to-all. [MegaBlocks](../../LLM_pretraining_architectures_research.md#t82) решает проблему padding и dropping в expert computation.

- **Data parallelism:** разные данные на replicas, агрегация gradients.
- **Sharded data parallelism / ZeRO:** training states разделены между workers; нужные части собираются по мере вычислений.
- **Tensor parallelism:** одна большая операция слоя разделена между устройствами, с регулярными collective communications.
- **Pipeline parallelism:** разные слои размещены на разных stages; microbatches помогают заполнять pipeline, но появляются bubbles.
- **Sequence parallelism в TP/SP:** шардирует norm/residual activations по sequence dimension на тех же TP ranks.
- **Context parallelism:** делит полный контекст и требует обмена в attention; не новая data replica. Терминология библиотек может отличаться.
- **Expert parallelism:** разные experts находятся на разных устройствах, tokens отправляются к выбранным experts.

Основы — [Megatron](../../LLM_pretraining_architectures_research.md#t56), [ZeRO](../../LLM_pretraining_architectures_research.md#t57), [3D parallelism](../../LLM_pretraining_architectures_research.md#t58). Современная композиция — [TorchTitan](../../LLM_pretraining_architectures_research.md#t62).

Для оценки памяти отдельно считать веса, gradients, optimizer states, activations, временные buffers и communication workspace. В одном распространённом mixed-precision варианте на параметр приходится 2 байта весов + 2 gradients + 4 master weights + 4 первого момента + 4 второго момента: **16 байтов до activations и buffers**. Единственный FP32 gradient buffer вместо BF16 даёт 18N; BF16 gradients вместе с отдельным FP32 accumulation buffer — 20N. Это примеры layouts, не универсальные нижняя/верхняя границы; FSDP mixed precision имеет собственный lifecycle копий. [Подробный расчёт](../../LLM_pretraining_architectures_research.md#recipe-memory) отделяет states от activations, gathers и buffers.

**Activation checkpointing/recomputation** сохраняет часть промежуточных значений и пересчитывает остальные в backward. Память экономится ценой работы. [Selective recomputation](../../LLM_pretraining_architectures_research.md#t59) показывает, почему пересчитывать всё необязательно. [Zero Bubble](../../LLM_pretraining_architectures_research.md#t60) использует структуру backward, чтобы улучшить расписание.

<a name="optimization"></a>

## 09 · Стабильность — часть результата

**Исходный алгоритмический контекст:** [AdamW](../../LLM_pretraining_architectures_research.md#t75) объясняет, почему добавление L2 к loss при Adam отличается от decoupled weight decay. Это различие важно до сравнения конкретных коэффициентов регуляризации в современных recipes.

Optimizer, параметризация, precision и schedule связаны. [μP](../../LLM_pretraining_architectures_research.md#t10) исследует перенос настройки между масштабами. [Muon](../../LLM_pretraining_architectures_research.md#t61) — геометрию матричных updates и условия масштабирования. Более быстрое снижение train loss в начале не гарантирует лучшего финального validation loss.

Loss spikes полезно сопоставлять с gradient norm, update/weight RMS, attention logits, overflow statistics, router load и изменениями data mixture. Эти показатели помогают локализовать причину, но отдельная корреляция не устанавливает её. Для сравнения recipes учитывать число откатов, отброшенных шагов и стоимость поиска гиперпараметров.

BF16, FP16, FP8 и другие форматы имеют разные динамические диапазоны, rounding и scaling schemes. Низкая точность может ускорять матричные операции и уменьшать traffic, но требует проверки loss, convergence и kernels. Поддержка формата на hardware не означает, что вся модель и optimizer вычисляются в нём. В [DeepSeek-V3](../../LLM_pretraining_architectures_research.md#t44) precision — часть совокупного training-system design.

<a name="metrics"></a>

## 10 · Что сравнивать в таблице статьи

**FLOPs** — выполненная или оценённая работа; **FLOP/s** — скорость. **Tokens/s** зависит от tokenizer и sequence length. **Time to quality** включает сходимость; **cost to quality** добавляет цену оборудования и вспомогательных запусков. Ускорение kernel не равно ускорению обучения.

**MFU** обычно относится к полезным model FLOPs относительно теоретической производительности hardware. **HFU** может учитывать дополнительную работу, включая recompute. Определения и peak dtype необходимо читать в статье; высокая утилизация не доказывает хорошую sample efficiency. All-reduce, all-to-all, IO, checkpointing и простои входят в elapsed time, но могут не входить в числитель MFU.

Для base evaluation фиксировать dataset revision, prompt, few-shot examples, scoring, BOS/EOS, stop sequences, context truncation и seed. Для генеративных задач — ещё sampling parameters, число попыток и extraction ответа. Результат reasoning checkpoint с большим sampling budget нельзя сравнивать с single-pass base score как результат предобучения.

Воспроизводимый запуск должен описывать код и зависимости, данные и их порядок, tokenizer, initialization, seeds, parallel layout, optimizer/scheduler и восстановление dataloader. Checkpoint только с weights не возвращает training trajectory. Остановку по возможности делать на optimizer boundary; async checkpoint считать готовым только после завершения записи согласованных состояний. 12N/14N — примеры serializers, не обязательный размер файла. Даже с полными состояниями разные kernels и hardware могут дать численно различную траекторию. Открытые [Pythia](../../LLM_pretraining_architectures_research.md#t71), [OLMo 2](../../LLM_pretraining_architectures_research.md#t66) и [Olmicro](../../LLM_pretraining_architectures_research.md#t70) удобны для исследования этих вопросов.

[Вернуться к карте статей](../../LLM_pretraining_architectures_research.md#atlas) · [Начало справочника](#top)
