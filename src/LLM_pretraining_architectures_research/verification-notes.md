# Источники и журнал проверки

**Сборник:** [Предобучение LLM и архитектуры](../../LLM_pretraining_architectures_research.md)

**Срез:** 3 декабря 2026. **116 карточек**, включая 1 обзор, официальные web-релизы, технический отчёт Olmicro и dataset release FinePDFs. Статус `paper` в реестре включает arXiv technical reports; это тип источника, не отметка рецензирования.

## Что сделано

Для 111 arXiv-источников проверены название, список авторов, первая дата, текущая на момент проверки версия и abstract. Для пяти остальных — официальные web-страницы и EACL proceedings. Пересказ краткий; отсутствие карточки у другой работы не означает, что она неважна. Временной диапазон коллекции — 2015–2026; отбор тематический, не систематический bibliometric review.

Полного чтения всех 116 источников, всех приложений или независимых запусков не было. **46 карточек** дополнительно проверены по выбранным фрагментам: 43 arXiv-работы, blueprint SmolLM3, отчёт/README Olmicro и dataset card FinePDFs. **69** имеют статус «Паспорт / abstract». **1** (Olmo-core 3) — основные результаты официального анонса. Ни одной карточке не присвоен статус полного чтения.

Большинство текстов открывались как HTML. Ссылка Ai2 на Olmicro непосредственно отдаёт PDF: использован текст, предоставленный браузерным инструментом, локальная загрузка PDF не выполнялась.

## Выборочное чтение: точный охват

- **[T04 · Chinchilla](../../LLM_pretraining_architectures_research.md#t04)** — §3: методы fit, allocation, таблицы 2–3. [Текст](https://arxiv.org/html/2203.15556v1).
- **[T08 · Повторение данных в смеси · 2026](../../LLM_pretraining_architectures_research.md#t08)** — §4: repetition; §22: ограничения и масштаб. [Текст](https://arxiv.org/html/2605.12715v2).
- **[T09 · MIR и SoftQ · 2026](../../LLM_pretraining_architectures_research.md#t09)** — §3.4: setup, validation loss, baseline; abstract SoftQ. [Текст](https://arxiv.org/html/2606.06888v2).
- **[T14 · FineWeb и FineWeb-Edu](../../LLM_pretraining_architectures_research.md#t14)** — §4: educational classifier, абляция 1.71B/350B. [Текст](https://arxiv.org/html/2406.17557v2).
- **[T16 · DataComp-LM · DCLM](../../LLM_pretraining_architectures_research.md#t16)** — результат 7B; §4.5–4.6: mixing и decontamination. [Текст](https://arxiv.org/html/2406.11794v4).
- **[T26 · CoBPE · 2026](../../LLM_pretraining_architectures_research.md#t26)** — §4.1–4.2 и таблица 2: compute и raw-text exposure. [Текст](https://arxiv.org/html/2610.05597v1).
- **[T27 · Как оценивать tokenizer · 2026](../../LLM_pretraining_architectures_research.md#t27)** — §6, §6.1–6.2: перенос корреляций между suites. [Текст](https://arxiv.org/html/2610.21679v2).
- **[T28 · Alignment without Transfer · 2026](../../LLM_pretraining_architectures_research.md#t28)** — §4.2: bilingual transfer и matched exposure. [Текст](https://arxiv.org/html/2611.27491v1).
- **[T36 · FlashAttention-4 · 2026](../../LLM_pretraining_architectures_research.md#t36)** — §5–6: B200, baselines, параметры benchmark, compile time. [Текст](https://arxiv.org/html/2603.05451v1).
- **[T44 · DeepSeek-V3](../../LLM_pretraining_architectures_research.md#t44)** — введение, таблица 1 и оговорка о training costs. [Текст](https://arxiv.org/html/2412.19437v2).
- **[T45 · DeepSeek-V4 · 2026](../../LLM_pretraining_architectures_research.md#t45)** — §4.2: параметры Flash/Pro и training setups. [Текст](https://arxiv.org/html/2606.19348v1).
- **[T52 · mHC · версия 2026](../../LLM_pretraining_architectures_research.md#t52)** — §4.3: overhead; §5.1–5.3: 27B и таблица 4. [Текст](https://arxiv.org/html/2512.24880v2).
- **[T54 · Compute gap diffusion / AR · 2026](../../LLM_pretraining_architectures_research.md#t54)** — §6: выводы, ограничения fit, seed и sampler. [Текст](https://arxiv.org/html/2610.17590v2).
- **[T61 · Muon в большом обучении](../../LLM_pretraining_architectures_research.md#t61)** — §2.2 и §3.2: weight decay, update RMS, scaling fits. [Текст](https://arxiv.org/html/2502.16982v1).
- **[T62 · TorchTitan](../../LLM_pretraining_architectures_research.md#t62)** — §3: таблица 2, 8B/128 H100 и другие конфигурации. [Текст](https://arxiv.org/html/2410.06511v3).
- **[T69 · SmolLM3 · открытый рецепт](../../LLM_pretraining_architectures_research.md#t69)** — Architecture and training details; Data mixture and training stages. [Текст](https://huggingface.co/blog/smollm3).
- **[T70 · Olmicro · 2026](../../LLM_pretraining_architectures_research.md#t70)** — abstract; приложение D.2; README: checkpoints и data reproducibility. [Текст](https://allenai.org/papers/olmicro).

- **[T73 · RMSNorm](../../LLM_pretraining_architectures_research.md#t73)** — таблица 1: invariance; abstract: задачи и running time. [Текст](https://arxiv.org/html/1910.07467v1).
- **[T74 · SwiGLU и GEGLU](../../LLM_pretraining_architectures_research.md#t74)** — описание matched parameter/compute setup и таблица 1. [Текст](https://arxiv.org/html/2002.05202v1).
- **[T80 · DeepSeek-V2 и MLA](../../LLM_pretraining_architectures_research.md#t80)** — §2.1.2: MLA compression; введение: сравнение с DeepSeek 67B. [Текст](https://arxiv.org/html/2405.04434v5).
- **[T82 · MegaBlocks: dropless MoE](../../LLM_pretraining_architectures_research.md#t82)** — §5: A100 setup, dense/Tutel сравнения; описание dropless blocks. [Текст](https://arxiv.org/html/2211.15841v1).
- **[T84 · Ring Attention](../../LLM_pretraining_architectures_research.md#t84)** — §2–3: blockwise attention, кольцо, условия перекрытия коммуникаций. [Текст](https://arxiv.org/html/2310.01889v4).
- **[T85 · DeepSpeed Ulysses](../../LLM_pretraining_architectures_research.md#t85)** — §3.1–3.2: sequence/head redistribution и communication analysis; evaluation setup. [Текст](https://arxiv.org/html/2309.14509v2).
- **[T86 · Почему Kaplan и Chinchilla расходятся](../../LLM_pretraining_architectures_research.md#t86)** — введение и Figure 1: output-layer cost, warmup, optimizer tuning. [Текст](https://arxiv.org/html/2406.19146v4).
- **[T88 · Textbooks Are All You Need · phi-1](../../LLM_pretraining_architectures_research.md#t88)** — §2.3–3: phi-1-base, epochs, CodeExercises и fine-tuning. [Текст](https://arxiv.org/html/2306.11644v2).
- **[T90 · Multi-token Prediction](../../LLM_pretraining_architectures_research.md#t90)** — §2, таблица 1 и таблицы S3/S5: heads, decoding, температуры и overhead. [Текст](https://arxiv.org/html/2404.19737v1).
- **[T96 · D4: deduplication и diversity](../../LLM_pretraining_architectures_research.md#t96)** — §4.1–4.4: fixed compute/data, цена отбора и validation distributions. [Текст](https://arxiv.org/html/2308.12284v1).

- **[T17 · DoReMi](../../LLM_pretraining_architectures_research.md#t17)** — §3.1–3.2, Figure 3; две малые модели, 8% FLOPs и пять one-shot задач. [Текст](https://arxiv.org/html/2305.10429v4).

## Неоднозначности, которые сохранены явно

- **Год и ID:** The Pile впервые опубликована 31.12.2020; OLMo 2 — 31.12.2024, хотя идентификаторы начинаются с 2101 и 2501. Год карточки — первая дата, не год последней версии.
- **mHC:** первая версия 31.12.2025; использована v2 от 05.01.2026. Это не полностью новая статья 2026.
- **DeepSeek-V4:** метаданные источника указывают первую дату 26.04.2026 при ID 2606.19348. Дата записана по submission history; ID не использовался как основание для вычисления месяца.
- **Olmicro:** в BibTeX официального README указан ноябрь 2026. Для `first_published` сохранена точность до месяца (`2026-11`); утверждение о точном дне релиза не делается. Источник web-отчёта не имеет закреплённой arXiv-версии.
- **Zero Bubble:** arXiv v1 и ICLR публикация имеют различия в заголовке и численных результатах. Карточка использует v1 с 23%/31%; числа 15%/30% из ICLR с ней не смешиваются.
- **SmolLM3:** дата web-публикации — 08.07.2025. У источника есть округления и различия token counts в сводке и описании стадий. В карточке используется приблизительный общий объём; это не аудит числа токенов из всех configs.

## Численные результаты и границы интерпретации

- Для **Chinchilla** не утверждается универсальность коэффициента 20 токенов на параметр. Для новых работ о повторении сохранены ограничения по размеру моделей и данным.
- Для **CoBPE** явно указано различие raw-text exposure при сопоставимом train compute. **159 моделей** и **200+ model–language оценок** в работе о tokenizer metrics не объединены в неверное утверждение о 200 моделях.
- Для **FlashAttention-4** приведены B200, BF16 и версия cuDNN. 20–30× — время компиляции, не обучения. Более новые cuDNN могут менять сравнение.
- Для **DeepSeek-V3** 2.664M H800 GPU-hours относятся к предобучению, 2.788M — к совокупности официальных стадий. Перевод в доллары зависит от принятой авторами цены и не включает прежние исследования.
- Для **DeepSeek-V4** параметры и данные Pro/Flash различаются; экономия на контексте 1M относится к inference, а не training.
- Для **Muon** 52% — оценка train FLOPs по fitted curves при сопоставимом loss. Для **TorchTitan** приросты разных конфигураций не суммируются и не перемножаются.
- Для **Olmo-core 3** рассмотрен официальный systems benchmark, не независимый запуск. Условия MXFP8 опыта отделены от других сравнений.
- Для **Olmicro** учтены не только описание открытости, но и опубликованные различия данных между стадиями. Отчётное приложение D.2 содержит исправления evaluation; это не повод считать все прежние показатели ошибочными.

## Расширение T73–T96

Добавлены 24 ранее отсутствовавшие работы. Их IDs сохранены независимо от положения внутри тематических разделов: старые T01–T72 не переименованы. Дополнительное выборочное чтение выполнено для десяти источников; четырнадцать имеют статус «Паспорт / abstract». Полное чтение всех приложений не заявляется.

- **GLU:** учитывается уменьшение FFN width для совпадения параметров и операций; приведён log-perplexity, а не perplexity.
- **RMSNorm / AdamW:** исторические результаты на других задачах не объявлены прямой абляцией современных LLM.
- **phi-1:** 29% HumanEval у base отделены от 50,6% после CodeExercises. Размер подготовленного корпуса отделён от repeated train tokens.
- **D4:** 20% меньше update steps отделены от чистой экономии с учётом embedding/selection; оценки для 65B/175B названы экстраполяциями.
- **MTP:** 12%/17% — относительный прирост решений. Учтены oracle temperatures из таблицы 1 и измеренный overhead из S5; «нулевой overhead» из вводного описания не превращён в универсальную гарантию.
- **Ring Attention / Ulysses:** распределение последовательности и скрытие коммуникаций не объявлены снижением dense attention до линейных общих FLOPs.
- **YaRN:** проверены паспорт и abstract v3 от 06.02.2026. Содержание изменений v3 относительно прежних версий отдельно не исследовано.
- **RETRO:** сравнение по числу параметров не включает цену внешней базы и поиска.

## Как читать реестр

`sources.json` содержит 116 записей с постоянными `paper_id`, названием, первым автором/коллективом, первой датой, редакцией, ссылкой, темой и охватом. `independently_reproduced` везде `false`. Полный список соавторов доступен по ссылке статьи; сокращённое поле `authors` не является готовой BibTeX-записью.

Восемнадцать официальных software-проектов открыты и сопоставлены с назначением в коллекции. Установка, совместимость зависимостей, запуск kernels и воспроизведение моделей не проверялись. Ссылки на `main`/web-релизы изменяемы; дата доступа не превращает их в immutable snapshot. Перед воспроизведением нужна конкретная revision.

## Проверка оформления

Локально проверены наличие файлов и anchors, совпадение 96 карточек с реестром, раскрывающиеся блоки, родительские ссылки у восьми SVG-плиток и корректность XML девяти SVG. Все семь математических блоков успешно разобраны KaTeX в строгом режиме; запрещённый макрос `operatorname` не используется. Обложка и восемь плиток отрендерены локально и просмотрены. `git diff --check` прошёл. Проверка не эквивалентна проверке на сервере GitHub; Markdown не публиковался.

[К сборнику](../../LLM_pretraining_architectures_research.md#sources)

## Контроль качества · 2 декабря 2026

- **T16 / DCLM:** уточнены смесь StarCoder/ProofPile2, cooldown, model souping и context extension. 63,7% MMLU относится к финальному рецепту из таблицы 8, а не к одной фильтрации. В таблице 8 указан бюджет 2.6T, в приложении Q.2 различаются 2.5T и 2.6T checkpoints, а таблица 33 указывает 3T при тех же сводных метриках. Эти обозначения не сведены к единому точному бюджету; карточка явно ссылается на таблицу 8. [§5 и Appendix Q](https://arxiv.org/html/2406.11794v4).
- **T17 / DoReMi:** охват повышен до выборочного после чтения §3.1–3.2. Уточнены one-shot exact match на пяти задачах, 75k/200k steps и стоимость reference+proxy (8% FLOPs большого запуска). [Источник](https://arxiv.org/html/2305.10429v4).
- Проверка 96 карточек с реестром не выявила расхождений полных названий. Проверяются точные ссылки на зафиксированные редакции, существование локальных целей и anchors, а не только наличие синего текста.
- Семь display formulas успешно разобраны KaTeX в строгом режиме. Проверка синтаксиса не является независимой проверкой всех математических утверждений или серверного рендеринга GitHub.

Проверка выборочная по содержанию: остальные карточки сохраняют указанный охват. Полное чтение и независимое воспроизведение не заявляются.

## Расширение 3 декабря 2026 · T97–T116

Добавлены 19 статей/отчётов и один официальный релиз корпуса. Первая публикация и свежая редакция не смешиваются. Для EACL T104 установлена дата proceedings, но не первая дата возможного препринта. Ни один новый источник не помечен как полностью прочитанный или воспроизведённый.

- **[T97 · daVinci-LLM · наука о предобучении](../../LLM_pretraining_architectures_research.md#t97)** — Выборочно: §2.2, таблица 2; §4.2: насыщение доменов и переход к QA. [Источник](https://arxiv.org/html/2603.27164v1).
- **[T98 · Nemotron 3 Ultra · NVFP4 и гибридный MoE](../../LLM_pretraining_architectures_research.md#t98)** — Выборочно: §2.1–2.3: архитектура, NVFP4-абляции и новые данные. [Источник](https://arxiv.org/html/2606.15007v1).
- **[T99 · DAiSy · отбор данных во время обучения](../../LLM_pretraining_architectures_research.md#t99)** — Выборочно: §3.2–3.3; §4: setup, target sets и baselines. [Источник](https://arxiv.org/html/2611.32294v1).
- **[T100 · Lev · разнообразие вместо одного quality score](../../LLM_pretraining_architectures_research.md#t100)** — Выборочно: §4.1–4.2, таблица 1: смеси, метрики, selection ratios. [Источник](https://arxiv.org/html/2609.32484v1).
- **[T101 · Small Initialization · стабильность начинается до первого шага](../../LLM_pretraining_architectures_research.md#t101)** — Выборочно: §2.1: scaling initialization, RMSNorm epsilon и gated attention. [Источник](https://arxiv.org/html/2606.17945v2).
- **[T102 · Архитектура зависит от домена данных](../../LLM_pretraining_architectures_research.md#t102)** — Выборочно: §4: семь datasets, transfer нелинейностей и multiple seeds. [Источник](https://arxiv.org/html/2611.03756v1).
- **[T103 · LIFT · передача латентного состояния между токенами](../../LLM_pretraining_architectures_research.md#t103)** — Выборочно: §5.1–5.2: benchmark families, matched tokens и matched compute. [Источник](https://arxiv.org/html/2609.38149v1).
- **[T104 · Curriculum learning · порядок данных](../../LLM_pretraining_architectures_research.md#t104)** — Паспорт / abstract: метаданные и abstract. [Источник](https://aclanthology.org/2026.eacl-long.271/).
- **[T105 · LatentMoE · эксперты в меньшем пространстве](../../LLM_pretraining_architectures_research.md#t105)** — Выборочно: введение/Figure 1; §4–4.1: параметры моделей и compression ablations. [Источник](https://arxiv.org/html/2601.18089v1).
- **[T106 · Head Parallel · коммуникации MoE](../../LLM_pretraining_architectures_research.md#t106)** — Выборочно: §3.3: IO-aware routing; §4.1, таблица 1: качество и часы обучения. [Источник](https://arxiv.org/html/2602.04870v1).
- **[T107 · Spectral Control · декабрь 2026](../../LLM_pretraining_architectures_research.md#t107)** — Паспорт / abstract: метаданные и abstract. [Источник](https://arxiv.org/abs/2612.01316v1).
- **[T108 · Kimi K2 · MuonClip на триллионной модели](../../LLM_pretraining_architectures_research.md#t108)** — Выборочно: §2–2.1: рецепт и источник нестабильности attention logits. [Источник](https://arxiv.org/html/2507.20534v2).
- **[T109 · Kimi Linear · KDA и MLA](../../LLM_pretraining_architectures_research.md#t109)** — Выборочно: §5.4.1: сопоставимый рецепт 1.4T и релиз 5.7T; evaluation setup. [Источник](https://arxiv.org/html/2510.26692v2).
- **[T110 · Gated Attention · нелинейность после SDPA](../../LLM_pretraining_architectures_research.md#t110)** — Выборочно: §3.1–3.2, таблица 1: model sizes, бюджет и gating variants. [Источник](https://arxiv.org/html/2505.06708v1).
- **[T111 · SmolLM2 · как меняют смесь по ходу обучения](../../LLM_pretraining_architectures_research.md#t111)** — Выборочно: §4.1–4.3: setup, смесь первой стадии и вмешательства. [Источник](https://arxiv.org/html/2502.02737v1).
- **[T112 · MegaMath · веб, код и синтетика](../../LLM_pretraining_architectures_research.md#t112)** — Выборочно: §2.5 и таблица 1; §3.1–3.2: setup и extraction ablation. [Источник](https://arxiv.org/html/2504.02807v1).
- **[T113 · Nemotron-CC-Math · сохранять формулы при extraction](../../LLM_pretraining_architectures_research.md#t113)** — Выборочно: §3: setup и два annealing budgets, таблица 1. [Источник](https://arxiv.org/html/2508.15096v2).
- **[T114 · Gemma 3 · distillation и локальный attention](../../LLM_pretraining_architectures_research.md#t114)** — Выборочно: §2, таблица 1; §2.2: бюджеты и teacher distillation. [Источник](https://arxiv.org/html/2503.19786v1).
- **[T115 · MiniMax-01 · Lightning Attention и миллионы токенов](../../LLM_pretraining_architectures_research.md#t115)** — Выборочно: §4.1.1–4.1.3: quality, разнообразие и repetition-aware proxy. [Источник](https://arxiv.org/html/2501.08313v1).
- **[T116 · FinePDFs · официальный релиз корпуса](../../LLM_pretraining_architectures_research.md#t116)** — Выборочно: dataset card: comparison, ~36B-token ablations, changelog и extraction limitations. [Источник](https://huggingface.co/datasets/HuggingFaceFW/finepdfs).

### Уточнения результатов нового расширения

- **T99 DAiSy:** 124M/720M и 33.6B токенов; task-targeted обучение видит train-части задач. Предварительные embeddings не бесплатны.
- **T100 Lev:** 1.31 — процентного пункта относительно DSIR; до 72× относится к curation, не к pretraining.
- **T106 Head Parallel:** 34.41 против 55.34 часа в ~4B total опыте; ускорение не объявлено аппаратно независимым.
- **T107:** опубликована 1 декабря; HTML недоступен, PDF не скачивался, статус остался «Паспорт / abstract».
- **T109:** сравнения 1.4T отделены от выпущенного 5.7T checkpoint. Скорость decoding не выдана за скорость обучения.
- **T110:** таблица 1 использует 400B токенов из 3.5T пула; added parameters явно указаны.
- **T113:** это 100B/300B annealing из 9T checkpoint, math-компонент 30%; не from-scratch comparison.
- **T114:** 1B имеет 32K контекст и text-only; distillation является частью pretraining.
- **T116:** дата 07.09.2025 — changelog релиза, а не ошибочная дата блога. ID 2506.18421 в metadata card не присвоен FinePDFs как собственная статья. Внутреннее расхождение 105/106 snapshots не устранено догадкой.

Исторический раздел проверки 96 карточек выше описывает предыдущую итерацию. Актуальный реестр содержит 116 карточек; ресурсы и датасеты проверяются отдельно в `resource-notes.md` и не увеличивают число научных работ.

## Практический синтез · 3 декабря 2026

Добавлен отдельный [раздел принятия решений](../../LLM_pretraining_architectures_research.md#training-recipe). Это авторский синтез по проверенным фрагментам работ и документации, а не новый систематический обзор и не подтверждение полного чтения всех 116 источников. Число карточек и их reading scopes не изменены.

- Таблицы VRAM показывают BF16 weights и 16–18N training states отдельно от activations, live gathers и buffers. Диапазон объясняет BF16/FP32 gradients в разных layouts; sharding учитывается по своей группе.
- 20N и 200N токенов — два расчётных сценария; второй не объявлен современным оптимумом. Время предполагает effective model rate 200 TFLOP/s/GPU, availability 0.8 и линейное scaling, которое здесь не измерялось.
- `planning-scenarios.json` сохраняет допущения, `planning.py` воспроизводит арифметику без сетевых обращений. В storage оценке 4D — условный случай полного materialized seen-token stream; реальный token storage определяется U. Checkpoint 14N исключает gradients и предполагает конкретный layout.
- Hyperparameters, доли доменов, резерв бюджета и GPU layouts явно названы начальными гипотезами, не оптимальными измеренными recipes. Ни training, ни memory-fit testing не выполнены.
- Официальная [Hugging Face training anatomy v4.50.0](https://huggingface.co/docs/transformers/v4.50.0/model_memory_anatomy) проверена по разделу памяти; [PyTorch FSDP2](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html) и [Distributed Checkpoint](https://docs.pytorch.org/docs/2.15/distributed.checkpoint.html) — по назначению. [H100 specifications](https://www.nvidia.com/en-us/data-center/h100/) проверены с оговоркой sparse peak; аппаратный peak не подставлялся в расчёты как measured rate.
- Формула 6ND сверена с [Chinchilla, приложение F](https://arxiv.org/html/2203.15556v1); дополнительно просмотрены части batch/LR и budget обсуждения [Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/) и определение MFU в [Ultra-Scale Playbook](https://nanotron-ultrascale-playbook.static.hf.space/index.html). Полное чтение этих web-материалов не заявляется.

### Проверка практического раздела

Все 10 GFM-таблиц разобраны с согласованным числом ячеек. Сгенерированная таблица сроков побайтно совпала с выводом `planning.py --table`. Проверены контрольный пример 3B/600B, изменение срока при числе GPU и скорости, отклонение NaN/отрицательных входов и availability > 1. Числа являются арифметикой сценария, не benchmark.

Сохранены 116 точных ссылок карточек на источники; локальные файлы и anchors, баланс details и 11 кликабельных плиток проверены. Все 12 блоков `math` в сборнике и справочнике прошли строгий KaTeX. Новая SVG-плитка отрендерена для просмотра. `git diff --check` прошёл; публикация и training запуск не выполнялись.

## Расширение рецепта: крупные модели · 3 декабря 2026

Dense память и 20N/200N сценарии расширены до 100B, 175B, 405B и 1T. Отдельная таблица сравнивает одинаковый D = 15T при условных r = 200 TFLOP/s/GPU, a = 0.8 и заданном числе GPU. Предполагаемое scaling не проверено. 200N у 1T — 200T предъявленных токенов, не обещание качества или наличия unique data.

MoE таблица использует headline total/active counts Nemotron Ultra, DeepSeek-V3, Kimi K2 (~1.04T из введения), DeepSeek-V4-Pro preview и один гипотетический 2T-A100B. 16–18N — приведение к единому условному AdamW layout, не опубликованная память этих моделей с Muon/FP8/NVFP4. Число GPU из 18N/80 — только граница под states без остальных затрат. Active-parameter FLOPs помечены как proxy, не полный counter и не гарантированный bound.

`planning.py --active-params-b` меняет только compute basis; total параметры продолжают задавать память и checkpoint. Дополнительные режимы `--large-table` и `--moe-table` читают сохранённые сценарии.

Повторно выборочно проверены primary HTML: [Llama 3 §3.3](https://arxiv.org/html/2407.21783v3), [DeepSeek-V3 введение/таблица 1](https://arxiv.org/html/2412.19437v2), [Kimi K2 введение/§2.4.1](https://arxiv.org/html/2507.20534v2), [Nemotron Ultra введение/§2.1](https://arxiv.org/html/2606.15007v1), [DeepSeek-V4 preview §4.2](https://arxiv.org/html/2606.19348v1). Полного перечитывания и независимого benchmark не было. Published hardware/сроки отделены от расчётных сценариев.

Проверка расширения: все три расчётные таблицы совпали с CLI-выводом; проверены dense 1T/15T и MoE 1.04T-A32B, неизменность memory basis при смене active и отклонение active > total. В документе разобраны 14 GFM-таблиц, локальные ссылки/anchors, details и сохранены 116 точных источников карточек. Все 13 math-блоков в сборнике/справочнике прошли строгий KaTeX; `git diff --check` прошёл. Аппаратные измерения не выполнялись.


## Хронология, свежие модели и локальный каталог · 3 декабря 2026

Актуальная коллекция: **124 карточки**, в том числе **30 записей с первой датой 2026 года**. Исторические количества в предыдущих записях этого журнала относятся к соответствующим итерациям. Добавлены T117–T124: пять статей прочитаны выборочно по HTML, две официальные model cards и один changelog. Полное чтение всех источников и независимый benchmark не заявляются.

### Что проверено в новых источниках

- **T117 · Kimi K3:** [arXiv v2 HTML](https://arxiv.org/html/2607.24653v2), обзор §2, §3.1–3.3, таблица 1. 2.5× — fitted scaling efficiency по OOD loss всей системы, не wall-clock speedup. Первая submission 27 июля, v2 — 7 августа.
- **T118 · Kimi K3.1 Pro:** [официальная карточка](https://huggingface.co/moonshotai/Kimi-K3.1-Pro), introduction, summary, scores и условия. [Официальный Research index](https://www.kimi.ai/blog/) датирует анонс **24 октября 2026**; это не дата загрузки весов. [Tech blog](https://www.kimi.ai/blog/kimi-k3-1-pro) подтверждает происхождение через post-training K3. API/weights/анонс не приравнены друг к другу. Отдельный полный technical paper K3.1 в этом обновлении не установлен.
- **T119 · Qwen3.8-Next:** [v1 HTML](https://arxiv.org/html/2608.30320v1), введение, заключительная абляция §3.3, §4 и таблица 11. Сравнение Base с Base, 8/14 задач, FLOPs всей recipe. Backbone, offloaded n-gram tables и MTP разделены. Submission **31 августа**, не 26 августа из вторичных подборок.
- **T120 · Qwen3.8-2.4T-A95B:** [официальная model card](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B), overview и benchmark notes. [История README](https://huggingface.co/Qwen/Qwen3.8-2.4T-A95B/commits/main/README.md) содержит Upload model card 11 августа; в реестре это дата карточки, а не утверждение о самой ранней публикации всего семейства. Таблица подписана Max, поэтому её числа не переприсвоены открытому checkpoint. Нативный контекст и расширение разделены.
- **T121 · DeepSeek-V4.1-Flash:** [v1 HTML](https://arxiv.org/html/2609.19969v1), введение, §3.2.2, §4.1–4.2. Сжатие global/persistent cache относится к inference; bounded replay приближённый. Submission 17 сентября отличается от API-анонса 10 сентября.
- **T122 · DeepSeek 1017:** [официальный changelog](https://api-docs.deepseek.com/updates/), запись 17 октября и сноски. HLE whole/text subset и используемые harness различаются. Это отдельная запись релиза, не новая статья и не независимый эксперимент. В найденных первичных источниках подтверждён Flash-1017; самостоятельный отчёт V4.1-Pro здесь не установлен.
- **T123 · Qwen3-Coder-Next:** [v1 HTML](https://arxiv.org/html/2603.00729v1), abstract, §3.1.3–3.2. Mid-training, FIM, packing и masking; точный token budget из слова «триллионы» не выводится. Submission 28 февраля, несмотря на мартовский ID.
- **T124 · GLM-5:** [v2 HTML](https://arxiv.org/html/2602.15763v2), §2–2.1, таблицы 1–3. 28.5T включает pre-training + mid-training. Числа MLA/Muon Split и DSA — абляции, не оценка финального instruct checkpoint. Более поздние GLM-релизы не подменены этим февральским отчётом.

### Порядок и воспроизводимость каталога

> Историческая запись: описанный ниже локальный HTML впоследствии удалён по требованию использовать сборник непосредственно на GitHub; актуальна Markdown-навигация в конце журнала.

В восьми темах и текстовой карте работы идут по первой дате, новые сверху. Отдельный указатель группирует все 124 записи по годам. Для частичной даты YYYY-MM используется ключ YYYY-MM-00: она идёт после известных дней того же месяца. Равные даты упорядочены по числовому ID по возрастанию. Редакция не подменяет первую дату; T104 и T120 имеют явные ограничения датировки.

`LLM_pretraining_catalog.html` — автономный файл со встроенными данными и описаниями, без CDN, сетевого fetch или сервера. Для поиска не нужен интернет; внешние источники требуют сети, а ссылки на полный Markdown — соседнего файла коллекции. Поиск охватывает описания, title и authors; фильтры — year/topic/kind/review_scope. Доступны два направления даты, название и темы с новыми работами сверху. Переход на связанную карточку раскрывает её, сбрасывая мешающие фильтры.

Пересборка из корня проекта: `python src/LLM_pretraining_architectures_research/build_catalog.py`; проверка актуальности: та же команда с `--check`. Нужен пакет `markdown-it-py` только при пересборке; готовый HTML работает самостоятельно. Генератор не меняет Markdown и не обращается в сеть.

### Проверка изменения

Сравнение с HEAD подтвердило сохранение текстов всех 116 прежних карточек; изменены только видимые даты summary и положение внутри тем. Проверены 124 ID и точных основных источника, порядок восьми категорий, локальные файлы и anchors, баланс details, XML SVG. Локальный headless Chrome проверил фильтры в сочетании, поиск, пустой результат, оба направления даты, сброс и раскрытие карточки по hash при исключающих фильтрах. Просмотрены снимки desktop/mobile; горизонтального переполнения на ширине 390 px нет. Результаты источников не воспроизводились. Изменения остались локальными.


## Аудит покрытия и дополнение T125–T135 · 3 декабря 2026

Текущий срез: **135 research-карточек**, **38 корпусов**, **30 практических ресурсов**; единый HTML содержит **203 материала**. У семи новых работ первая дата — 2026, у Dion — 2025, у ModernBERT, Data-Juicer 2.0 и COAT — 2024. Год конференции или поздней редакции не подменяет первую submission. Ни эта подборка, ни число записей не доказывают исчерпывающего покрытия темы.

### Прочитанные части и существенные уточнения

- **T125 Engram:** [v2 HTML](https://arxiv.org/html/2601.07372v2), §4.1 и основная таблица; 262B токенов, 26.7B total, 3.8B active без token embedding. В таблице MMLU 57.4→60.4, MMLU-Redux 60.6→64.0: abstract-обобщение не использовано для переименования benchmark. Не все параметры квантуются/оффлоадятся одинаково.
- **T126 Attention Residuals:** [arXiv abstract](https://arxiv.org/abs/2603.15031v1) и [официальный README](https://github.com/MoonshotAI/Attention-Residuals), Overview/Block AttnRes/Results. ArXiv HTML вернул пустой основной текст. **Paper не прочитан**; статус специально отличен от «Выборочно». Results README — источник приведённых numbers, а не независимая оценка. Полный PDF не скачивался.
- **T127 Olmo Hybrid:** [v4 HTML](https://arxiv.org/html/2604.03444v4), §2.1–2.3, figure 1 и таблицы 1–2. Экономия tokens/FLOPs относится к двум matching-quality endpoints; учтены неодинаковые 7.0B/6.8B и изменения setup. Абляции не выигрывают на каждом pretrain aggregate.
- **T128 DeMix:** [v3 HTML](https://arxiv.org/html/2602.00747v3), §3, таблицы 1–2. Сравнение token-equivalent costs поиска, proxy Spearman и H800 GPUh; не объявлено бесплатным поиском или универсальным optimum.
- **T129 NCPL:** [v1 HTML](https://arxiv.org/html/2602.10300v1), §4.1–4.2 и таблица 1. Два log datasets, split по tuples, OOD >430M в ограниченном диапазоне. Исключение нестабильных/оборванных runs явно мешает интерпретации как crash predictor. Числа MAE/Spearman взяты из строки Marin OOD; улучшение относительно configuration-agnostic baseline не объявлено безусловным превосходством над всеми predictors.
- **T130 contamination:** [v1 HTML](https://arxiv.org/html/2601.06103v1), §3 и начало §4; общий итог сопоставлен с abstract. Исследуется extended pretraining, не полный training с нуля; 5 copies, первые 2B из 25B, четыре размера моделей. Отсутствие score gap в Base не равно доказанному отсутствию leakage.
- **T131 survey PDE:** [v1 HTML](https://arxiv.org/html/2605.26133v1), §2–4.2. Вторичный обзор определений и taxonomy; цитируемые работы автоматически не считаются прочитанными или подтверждёнными.
- **T132 ModernBERT:** [v2 HTML](https://arxiv.org/html/2412.13663v2), §2.1.3–2.2.2. MLM/packing/context extension, два размера, weight tiling и rollback. Не приписаны encoder checkpoint свойства chat model или готового retrieval finetune.
- **T133 Data-Juicer:** [v3 HTML](https://arxiv.org/html/2501.14755v3), §5.2–5.3 и §6.1–6.5. Время MinHash на 5TB — конкретный CPU experiment; другой hardware/data size в сопоставлении с Curator не превращён в рейтинг.
- **T134 Dion:** [v3 HTML](https://arxiv.org/html/2504.05295v3), §6 setup, §6.1–6.3, Appendix E таблица 8. Rank fractions, 3B/63B и 160M large-batch experiment не обобщены на все масштабы.
- **T135 COAT:** [v3 HTML](https://arxiv.org/html/2410.19313v3), §6.2.1–6.2.2, таблицы 7–8. Разделены single-layer activation memory и total peak. Для throughput в приведённой строке maximum microbatch увеличен с 2 до 4: это не строго фиксированный-batch speedup.

У десяти новых карточек — выборочное чтение перечисленных частей HTML; у одной — abstract + официальный README. Полного прочтения новых или прежних источников, независимого benchmark, runtime внешних библиотек и обучения моделей здесь нет.

### Навигация и проверка

Добавлены 10 маршрутов «задача → работы → инструменты → проверяемый результат», включая multilingual, code/math, multimodal, encoder-only, numerics, resume и contamination. Ограничения полноты явно обозначены. Каталог поддерживает поиск среди papers, corpora и tools; частичные и отсутствующие даты не выдумываются. Генератор читает оба JSON и описания из Markdown.

Сравнение со срезом до этой итерации подтвердило сохранение **всех 178 прежних карточек** (124 исследования + 54 ресурса) и соответствующих записей JSON без изменений. Проверены 203 уникальных ID/карточки, точные основные источники, порядок восьми тем, локальные anchors/файлы, GFM tables/details и XML SVG. Chrome проверил 37 research-записей 2026, 38 corpora, 30 tools, combined filters, поиск, пустой результат, оба направления даты, hash и переход из paper в скрытый filter-ом ресурс. Проверены desktop/mobile 390 px и отсутствие сетевых запросов при работе UI. Это не верификация результатов научных источников. Изменения локальные.

<a name="training-recommendations-audit"></a>

## Проверка рекомендаций по обучению · 3 декабря 2026

**Объект проверки:** весь практический синтез `training-recipe` (включая large dense/MoE), десять task routes, выбор корпусов, связанные определения reference.md, арифметика planning.py и использование U01. Это аудит рекомендаций и предпосылок, а не повторное полное чтение всех 135 research-карточек. Ранее проверенные фрагменты исследований учитываются согласно их reading scopes; ниже отдельно зафиксированы источники, повторно открытые для этого аудита. Training на GPU, hardware fit и независимая репликация опубликованных запусков не выполнялись.

### Ultra-Scale Playbook: фактический охват

Прочитаны HTML-разделы о памяти, recomputation, accumulation, DP/ZeRO, TP/SP, CP, PP, EP, композиции, выборе конфигурации и mixed precision; выборочно profiling и benchmark discussion. [Прямой HTML](https://nanotron-ultrascale-playbook.static.hf.space/index.html). Код, интерактивные графики, все приложения и приведённые ссылки полностью не проверены. Карточка U01 и её JSON reading scope обновлены.

### Итоги по всему практическому разделу

| Блок | Итог сверки | Изменение / предел утверждения |
| --- | --- | --- |
| Выбор задачи и масштаба | Инженерный маршрут, не эмпирический закон | 125–350M и 1–3B оставлены как авторские масштабы опыта; adaptation/retrieval — варианты для сравнения, не гарантированно лучшие методы |
| Синтез свидетельств | Обобщения ограничены соответствующими recipes | Нет универсальных 20N, смеси, scheduler или ускорения от замены optimizer; gains разных работ не складываются |
| Память dense | Требовалось дополнение | Добавлены три inventory-примера 16/18/20N и отдельная колонка 20N; диапазон больше не выглядит универсальным. Разделены постоянные sharded states и временные copies |
| Parallel layout | Ранее не хватало операционного порядка | Добавлены bottleneck → candidate → constraint, различение SP/CP и счёт data replicas; topology не заменена правилом «TP=8 везде» |
| Compute и сроки | Арифметика подтверждена | 6ND остаётся приближением; единица D согласована с measured throughput. Отдельно loss-bearing tokens, masked positions, переменный batch и двойной учёт availability |
| Large dense/MoE | Параметры и условия сверены по перечисленным ниже частям reports | Сроки расчётные; states только по total. MoE comparison теперь 16–20N с идеальным states-only минимумом по 20N; это не рабочий GPU count |
| Published large runs | Числа не переприсвоены расчётным сценариям | Hardware, MFU, effective-time ratio и GPU-hours не взаимозаменяемы; snapshot не назван полной длительностью запуска |
| CPU/storage/network | Формулы условны по format/layout | Добавлен native 12N checkpoint рядом с 14N примером. Оба исключают gradients и не предсказывают staging RAM/serialization overhead |
| Данные и splits | Порядок требовал уточнения | Freeze protected test до подбора tokenizer/filter/mixture. Train-only fit; dev для выбора. Grouping/dedup и deterministic stages не выданы за единственный DAG |
| Exposure и tokenizer | Формула верна для средней доли источника | U — token positions, не vocabulary types; переменную смесь считать по стадиям. Перенос tokenizer в CPT не рекомендован без отдельной процедуры |
| Архитектурный baseline | Авторский инженерный выбор | Согласованный config вместо произвольного набора модификаций. Окно 2K–4K — pilot assumption при подходящей задаче, не максимум современной модели |
| Hyperparameters и schedule | Часть чисел — только предложенный sweep | Абсолютный LR sweep заменён на варианты около LR из config. 1% warmup больше не переносится автоматически на длинный run. Settings AdamW не объявлены универсальными для всех optimizer/layouts |
| Accumulation / objective | Ранее был существенный пропуск | Добавлены token-weighted normalization, учёт DDP reductions, no_sync forward scope и отдельная FSDP2 accumulation memory |
| Pilot и измерения | Уточнена измерительная процедура | Async device timing, warmup/lazy optimizer initialization, худший rank, real/synthetic I/O и strong/weak scaling разделены |
| Основной run и checkpoints | Уточнена согласованность состояния | Не предписано произвольно уменьшать смесь после пилота. Resume boundary и async completion отделены от появления файла весов |
| Оценка и три сценария | Расчёты и ограничения проверены | Closed test отделён от dev. Сценарии не обещают качество; для memory также показан 20N вариант. Повторный аудит после post-training сохранён |
| Диагностика и manifest | Сохранены как проверяемые инженерные требования | Симптомы не выданы за диагноз. Полный manifest включает data cursor, RNG, optimizer, schedule, topology и определения throughput; наличие весов не доказывает resume |

### Проверенные первоисточники и необходимые различия

- **Memory:** [HF anatomy v4.50.0](https://huggingface.co/docs/transformers/v4.50.0/model_memory_anatomy), подраздел memory: 6N model copies + 8N moments + 4N gradients. [FSDP2 tutorial](https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html), lifecycle, mixed precision и state_dict: sharded FP32 и unsharded BF16 не обязаны быть двумя постоянными полными моделями. Варианты 12N/14N checkpoint — наш inventory расчёт для явно указанных tensors, не опубликованный размер конкретного serializer.
- **Distributed implementations:** [TP tutorial](https://docs.pytorch.org/tutorials/intermediate/TP_tutorial.html), SP и loss parallel; [pipeline API 2.15](https://docs.pytorch.org/docs/2.15/distributed.pipelining.html), schedules; [FSDP2 API 2.15](https://docs.pytorch.org/docs/2.15/distributed.fsdp.fully_shard.html), accumulation; [DDP 2.15](https://docs.pytorch.org/docs/2.15/generated/torch.nn.parallel.DistributedDataParallel.html), no_sync. Новая layout-таблица — инженерный синтез по механизмам, а не benchmark ранжирования этих библиотек.
- **Compute:** [Chinchilla v1, Appendix F и таблица A4](https://arxiv.org/html/2203.15556v1) непосредственно сравнивает подробный counter с 6ND. Поэтому его не выдаём за точное число всех kernels. Пример 3B/600B — 1.08e22 FLOPs, 15,000 training GPUh и 18,750 allocated GPUh при принятом a; r и scaling остаются допущениями.
- **Hyperparameters:** [Smol Training Playbook](https://huggingfacetb-smol-training-playbook.hf.space/), выбор tokenizer, optimizer/LR/warmup/batch и WSD/cosine: рассмотрены различия по горизонту и необходимость retuning. [Kimi K2 §2.5](https://arxiv.org/html/2507.20534v2) даёт конкретный короткий warmup для длинного run. Собственные grids, доменные 10%/30%, budget split 15/70/15 и масштабы учебного опыта не превращены в выводы авторов.
- **Проверяемый batch пример:** [nanoGPT train_gpt2.py](https://raw.githubusercontent.com/karpathy/nanoGPT/master/config/train_gpt2.py). Комментарий около 300B — округление 294.912B; не перенесён на наш 20B учебный сценарий. Срок из комментария для другого hardware не используется.
- **Loss:** [Fixing Gradient Accumulation](https://huggingface.co/blog/gradient_accumulation), объяснение и исправление token-level normalization. Это математическое условие token-mean objective; stochastic/stateful операции могут нарушать численное совпадение microbatch/full-batch runs.
- **Measurement:** [PyTorch benchmark Timer](https://docs.pytorch.org/docs/2.15/benchmark_utils.html), runtime-aware warmups и synchronization; локальный training throughput не измерялся.
- **Data hygiene:** [Tokenizers iterator API](https://huggingface.co/docs/tokenizers/training_from_memory) проверена как API-страница; её учебный пример объединяет train/test/validation и не служит подтверждением независимого eval protocol. Train-only fit и frozen test — наши условия корректного сравнения, указанные отдельно.
- **Resume:** [DCP 2.15](https://docs.pytorch.org/docs/2.15/distributed.checkpoint.html), async_save, AsyncSaveResponse и compatibility. Рекомендация ждать согласованное завершение записи не означает, что любой remote storage writer проверен нами.

### Повторная сверка опубликованных примеров крупных запусков

- [Llama 3 v3](https://arxiv.org/html/2407.21783v3), §3.3, таблица 4, надёжность: подтверждены показанные TP/CP/PP/DP layouts, диапазон BF16 MFU и определение effective training time; 54-дневный период остаётся snapshot. Эти числа не калибруют автоматически наш r=200 сценарий.
- [DeepSeek-V3 v2](https://arxiv.org/html/2412.19437v2), введение/таблица 1: GPUh pretraining отделены от context extension/post-training и от исключённых R&D/абляций.
- [Kimi K2 v2](https://arxiv.org/html/2507.20534v2), §2.4.1–2.4.2 и §2.5: проверены параметры узла, гибкость числа узлов, EP/PP/ZeRO и training schedule. Общее число GPU не придумано.
- [Nemotron Ultra v1](https://arxiv.org/html/2606.15007v1), §2.2 и §2.7: mixed NVFP4 не равно low-precision всей модели; rollback и изменение конечного горизонта не позволяют обещать автоматическую stability при смене dtype.
- [DeepSeek-V4 v1](https://arxiv.org/html/2606.19348v1), §4.2: контекстные стадии и token budget относятся к конкретному preview report, а не любому будущему API snapshot.

### Что подтверждено и что остаётся измерить

Подтверждена арифметика сценариев и проверены приведённые определения/условия. Learning-rate optimum, memory fit, tokens/s, лучшие смеси, стоимость эксплуатации и качество итоговой модели нельзя подтвердить чтением документации: их по-прежнему необходимо измерять на выбранном config и данных. В тексте такие значения остаются гипотезами или расчётами.

### Выполненные локальные проверки аудита

- Пять воспроизводимых standard-library tests в `test_planning.py`: dense 3B/600B, отдельные memory/checkpoint layouts, влияние GPU/r/a, total/active invariance у MoE, large dense пример и отклонение некорректных входов. Команда: `PYTHONDONTWRITEBYTECODE=1 python -m unittest discover -s src/LLM_pretraining_architectures_research -p 'test_planning.py'`.
- Все три Markdown calculation tables совпали с CLI-выводом; независимо проверены примеры exposure, optimizer updates, batch accounting, token storage, throughput-based времени и checkpoint transfer. Fixed-budget time tables не изменились.
- Детерминированный CPU toy example с Linear logits и неодинаковым числом valid labels подтвердил равенство full-batch gradients и token-normalized accumulation; простое среднее microbatch means дало другой gradient. Это проверка формулы, не training модели и не тест реального DDP/FSDP.
- Все 135 paper-карточек и прежние ресурсы, кроме дополненной U01, сохранены; 203 IDs, основные источники, локальные links/anchors, баланс details и 16 GFM tables проверены. Все 13 math blocks основного файла/справочника прошли строгий KaTeX.
- HTML пересобран и проверен на соответствие manifests. Chrome подтвердил фильтр U01 «Прочитаны разделы», прямую ссылку на книгу, counts/year/sort и отсутствие горизонтального overflow на 390 px. `git diff --check` прошёл. Изменения остались локальными.


## Навигация непосредственно в GitHub Markdown · 3 декабря 2026

По уточнению пользователя отдельный HTML-каталог, его шаблон и генератор удалены. Все 135 исследований, 38 корпусов и 30 практических ресурсов сохранены в основном Markdown вместе с описаниями и источниками. В README и маршрутах ссылки ведут в Markdown. Указатель по годам дополнен группировкой по восьми темам; внутри каждой группы сохранён порядок по первой дате, новые сверху. Карта, якоря, раскрываемые карточки и прежние ID сохранены. Произвольная интерактивная сортировка и комбинируемые фильтры не заявляются как возможности GitHub Markdown. Прежние записи о проверке локального HTML описывают удалённый вариант, а не текущую реализацию.

Проверены полнота годового указателя (135 уникальных ID), соответствие года и темы реестру, порядок дат, локальные ссылки и баланс details. Тексты исследовательских карточек и ресурсных карточек при переносе навигации не менялись.


## Looped transformers и границы frontier training · 3 декабря 2026

Добавлены T136–T142; текущий срез — 142 исследования, 40 с первой датой 2026, 23 с первой датой 2025. Семь новых карточек основаны на выборочном чтении HTML, не только abstract; теоретические доказательства и все приложения полностью не проверены. Исследования и training artifacts не запускались. Исправлен устаревший агрегат охвата чтения во вводном NOTE: теперь он соответствует реестру.

- **T136:** [Universal Transformers](https://arxiv.org/html/1807.03819v3); HTML: §2–2.2, §3.1; метаданные первой публикации.
- **T137:** [Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach](https://arxiv.org/html/2502.05171v2); HTML: §3–4.2, training setup и truncated backpropagation.
- **T138:** [Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/html/2502.17416v1); HTML: §3.1–3.3, таблица 3; теоретические доказательства не проверены.
- **T139:** [Scaling Latent Reasoning via Looped Language Models](https://arxiv.org/html/2510.25741v1); HTML: §3.2–3.3, §4.3–4.5, §5.3, таблица 5.
- **T140:** [Simply Stabilizing the Loop via Fully Looped Transformer](https://arxiv.org/html/2605.18797v4); HTML: §4–5.4, таблицы 1–2; первая дата по submission history.
- **T141:** [SMELT: Scaling Laws for Compute-Matched MoE Looped Transformers](https://arxiv.org/html/2609.01343v1); HTML: §3 overview, §4.1–4.3, сравнение бюджетов и область fit.
- **T142:** [ARLoop: Fully-Open Pre-trained Looped Transformers with Attention Residuals](https://arxiv.org/html/2611.05234v1); HTML: §5–6, таблица 3; официальный репозиторий — назначение и ссылки.

Разбор frontier training — авторский синтез существующих отчётов с указанием известных и неизвестных деталей, а не утверждение о полном чтении всех отчётов или готовности повторить закрытый запуск. Раздел looped отделяет recurrence по глубине от sequence recurrence, параметры от фактически исполненных FLOPs, fixed от dynamic depth. SMELT: экономия по fitted loss frontier не приравнена к GPU-hours; 1e22 FLOPs явно за областью fit. ARLoop: сильнее причинное сравнение 0.6B/180B/R=3, чем несогласованные сравнения с другими семействами. FLT: +14.9% — относительный прирост, не +14.9 п.п.; стабильность до 12 повторов не означает монотонного качества. Ouro: сохранено противоречие между фразой «всё обучение до 4» и таблицей/описанием ранних 8 повторов; RL без значимого прироста не объявлен общим отрицательным результатом для архитектуры.

Проверены полнота реестра, уникальность ID, даты, хронология восьми тем, карта и годовой указатель, сохранность 135 прежних research-карточек, локальные ссылки и баланс details.
