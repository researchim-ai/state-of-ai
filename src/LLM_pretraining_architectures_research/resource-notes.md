# Предобучение · проверка датасетов и практических ресурсов

**Срез:** 3 декабря 2026. **38 записей корпусов + 30 практических ресурсов.** [Каталог](../../LLM_pretraining_architectures_research.md#datasets) · [JSON](resources.json).

Открыты официальные страницы и выборочно изучены dataset/model cards, README, documentation и связанные technical reports. Это проверка назначения, адресов и отдельных существенных условий, а не полное прочтение всей документации, всех примеров или всего корпуса. Данные не скачивались, код не исполнялся, лицензии исходных документов независимо не аудировались. Все execution/download/license-audit flags в JSON — false.

## Использование и популярность

Вместо неподтверждённого рейтинга популярности указаны конкретные recipes: SmolLM2/3, OLMo/DOLMino/Dolma 3, StarCoder, Llemma, daVinci и Nemotron. `popularity_rank` равен null. HF downloads/likes динамичны и не доказывают, что ресурс массово применяется в обучении. Некоторые записи — исследовательские baselines или новые специализированные релизы, это обозначено в назначении.

## Исправленные адреса и существенные различия

- **MegaMath:** исходный официальный LLM360/MegaMath перенаправляет на IFM/MegaMath; в каталоге закреплён текущий адрес.
- **Cosmopedia v2:** перенаправляет в SmolLM-Corpus, config `cosmopedia-v2`. Не посчитана отдельным независимым корпусом поверх содержащей её записи.
- **HPLT:** рабочий ID `HPLT/HPLT3.0`, файлы вне Hub; global dedup имеет исключения, включая русский.
- **C4/mC4:** mC4 доступен как config `multilingual` в allenai/c4; одно семейство учтено одной записью.
- **SlimPajama:** исходный ID недоступен инструменту; использован официальный cerebras-archive. Это исторический baseline.
- **peS2o:** текущая официальная страница использует именно такое написание ID; дефект Dataset Viewer не приравнивается к отсутствию данных.
- **Dolma 3:** pool до mixing не равен train mix. Страница 7B mix предупреждает об удалённых science PDFs и советует 32B mix; PD12 ведёт на рекомендованный `dolma3_mix-6T`, а evidence сохраняет предупреждение исходной card.
- **Nemotron Code v3:** выпущены metadata для инкремента v1/v2, а не весь исходный код в Parquet. Cutoff 2025 не делает релиз 2026 старой публикацией.
- **Stack-Edu:** headline 125B и текущая языковая таблица не дают согласованного простого итога. Универсальный размер в PD22 не закрепляется; считать выбранные данные своим tokenizer.
- **Nemotron Legal/Specialized:** gains 64.6→74.7 и 40.2→50.2 — proxy ablations на Nano, не показатели Ultra и не установленный универсальный эффект. Источники с benchmark lineage требуют split-level проверки.
- **Qwen3.5 Base:** официальная card прямо отмечает обучение control tokens и multimodal назначение; не обещано отсутствие любого instruction-like материала.

## Границы проверки

У всех записей открыт официальный адрес. У части ресурсов проверены только паспорт/назначение; подробные составы опираются на указанные cards и связанные primary reports. Не утверждается полное чтение всех страниц. `usage_evidence` у датасета ведёт на страницу/отчёт, содержащие основание для описания; многие recipes дополнительно связаны локальными карточками в основном документе.

Зависящие от snapshot размеры и лицензии требуют повторной проверки перед запуском. Рабочий streaming пример включён как иллюстрация по официальной документации, но не отмечен как протестированный. Ссылки на `main` не считаются закреплёнными snapshots.

Локальная структурная проверка охватывает уникальность IDs, anchors, существование SVG/файлов, соответствие JSON и карточек, баланс details и GitHub math. Она не доказывает, что все удалённые ссылки останутся доступны, и не заменяет просмотр на GitHub.


## Закрытие практических пробелов · 3 декабря 2026

Добавлены **PD37–PD38** (OBELICS и MINT-1T) и **U19–U30**. Суммарно 68 записей: 38 корпусов/коллекций и 30 практических ресурсов. Корпуса сохраняются отдельными записями от research papers; MINT-1T — семейство subsets, а не несуществующий единый Hub repo.

Проверены первичные страницы и указанные части:

- [DataTrove](https://github.com/huggingface/datatrove): pipeline, executors, dedup examples и правило file/task; [Data-Juicer](https://github.com/datajuicer/data-juicer): назначение и текущий README; [NeMo Curator](https://github.com/NVIDIA-NeMo/Curator): GPU/Ray curation. Старые Dask tutorials не объявлены текущей архитектурой.
- [olmOCR](https://github.com/allenai/olmocr): PDF linearization, Markdown/Dolma, local/remote usage; [Docling](https://github.com/docling-project/docling): форматы, layout/reading order/table features и exports. Здесь extraction на своих документах не запускался.
- [Megatron Bridge](https://github.com/NVIDIA-NeMo/Megatron-Bridge): pretraining и conversion/verification; [Transformer Engine](https://github.com/NVIDIA/TransformerEngine): поддерживаемые precision recipes и hardware в README. Compatibility конкретного окружения не тестировалась.
- [LM Evaluation Harness](https://github.com/EleutherAI/lm-evaluation-harness): few-shot/backend support; [LightEval](https://github.com/huggingface/lighteval): multiple backends и per-sample outputs. Benchmark sweeps не запускались.
- [PyTorch Profiler](https://docs.pytorch.org/tutorials/recipes/recipes/profiler_recipe.html): shapes/memory flags; [DCP 2.15](https://docs.pytorch.org/docs/2.15/distributed.checkpoint.html): distributed save и оговорка о version compatibility; [Safetensors](https://huggingface.co/docs/safetensors/index): формат tensors. Полноценное resume требует состояния помимо весов — это практическое условие, не обещание автоматического сохранения всех объектов библиотекой.
- [OBELICS](https://huggingface.co/datasets/HuggingFaceM4/OBELICS): schema text/image URLs/metadata и число строк viewer; [MINT-1T collection](https://huggingface.co/collections/mlfoundations/mint-1t) и [официальный README](https://github.com/mlfoundations/MINT-1T): HTML/PDF/arXiv subsets и суммарный headline размер. Не выдан размер всей коллекции за размер отдельного HTML subset. Image URLs и доступность всех shards не проверены скачиванием.

Существующие 54 записи сохранены без изменений. Все download/execution/license-audit flags внешних ресурсов остаются false. Локальный HTML UI отдельно проверен в Chrome: это проверка нашего каталога, не запуск перечисленных инструментов.

Каталог теперь объединяет papers, datasets и tools. Для ресурсов без закреплённой первой даты используется null year и фильтр «Без даты в реестре»; дата доступа не превращена в дату релиза. Репозитории на main — подвижные источники: перед собственным запуском закреплять release/commit и окружение.

## Дополнительное чтение U01 · аудит рекомендаций

U01 обновлён после чтения указанных HTML-глав; JSON содержит reviewed_url, reading_status и конкретный verification_scope. [Журнал аудита](verification-notes.md#training-recommendations-audit) отделяет это чтение от выполнения примеров и от полного чтения всех связанных papers. Число ресурсов не изменилось; execution/download flags внешних материалов остаются false.
