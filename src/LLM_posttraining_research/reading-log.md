# Журнал чтения · Post-training LLMs

Дата обновления: **1 декабря 2026**.

Чтение остановлено по просьбе пользователя. За последний проход завершены P48, P83, P86, P87, P88, P89; P49 прочитана выборочно. Незавершённые работы сохраняют соответствующие статусы.

**Последовательное чтение текста: 34/90.** Полные тексты доступны для 90/90; это отдельный показатель. Загрузка, извлечение текста и поиск по нему не считаются чтением. Этот журнал не объявляет полный аудит завершённым.

Статусы:

- **Прочитан текст:** последовательно прочитаны основной текст и доступный текст приложений; результаты и ограничения внесены в карточку. Содержимое всех изображений, скриншотов prompts и визуальных решений отдельно не проверено; статус не означает полной проверки каждого элемента PDF. Это не воспроизведение кода и не независимая верификация доказательств. Для графиков без табличных чисел не придумываются точные значения.
- **Выборочно:** прежняя проверка отдельных разделов или таблиц; полный разбор ещё нужен.
- **Аннотация:** прежнее описание опирается на abstract; результаты нельзя выдавать за проверенные по полному тексту.

Полные тексты загружены во временный рабочий каталог, не включены в репозиторий. Источники и SHA-256 извлечённого текста сохранены в [sources.json](sources.json). Контрольная сумма подтверждает использованный файл, а не достоверность выводов.

## Что изменилось после полного чтения

- **P48 · Полный разбор:** Прочитаны основной текст и приложения A–E, включая доказательства; просмотрены рисунки 1–14, таблицы 1–2 и Listing 1 PDF v1. Уточнены tabular/first-order assumptions, empirical fit, avg@32 и разные response lengths. Отмечено различие KL формулы и abs log-prob proxy псевдокода.

- **P01 · PPO:** разделены скорость обучения и финальный score; результаты Atari и MuJoCo не приписываются LLM. Источник: таблицы 1–6, приложения A–B.
- **P17 · DAPO:** записана последовательная абляция 30/36/38/41/42/50. Training steps не приравнены к compute; avg@32 не назван majority vote. Источник: §3–4, приложение A о преобразовании задач.
- **P22 · GSPO:** отмечены конкретный MoE, разные clipping ranges, изменение surrogate при length normalization и неполнота отчётности о seeds. Источник: §3–5.
- **P23 · OPCD:** добавлены числа из таблиц 1–6, преимущество frozen teacher и проигрыш одного safety режима. Выявлен выбор checkpoints по test accuracy в A.3/B.2.
- **P51 · Debunk the Myth:** добавлены исключения из выигрыша SFT, происхождение CoT от RL-дообученного teacher и выбор checkpoints по оцениваемым метрикам. Отмечено различие описаний Sokoban в §4.2/B.2.
- **P54 · Beyond Majority Vote:** добавлены один seed, 4–9% runtime overhead, определение strict matching и случаи, где reranking/source SFT лучше RL. Источник: приложения B–D.
- **P75 · CFPO:** добавлены проигрыш на Arena-Hard и оставшаяся нестабильность; iterations правильно описаны как sample reuse. Исправлена интерпретация convex/concave: штраф выпуклый, maximized objective вогнутый по ratio. Источник: таблицы 1–10, приложения A–D.

- **P27 · Demystifying:** добавлены численные результаты; выделены единственная AIME-задача, информативный PRM и неоднозначность sparse reward в C.1.
- **P29 · DFRL:** отделён thinking SFT от RL; показано, что correction не улучшает одночасовой результат во всех режимах. Ограничены выводы теории о stochastic policy.
- **P72 · Rebound Hacking:** добавлены hack rates и честные pass@1; отмечена неясность prompt/rollout hidden state в описании §4.1.
- **P73 · GradAlign:** добавлены финальные и промежуточные scores; отделены эмпирические результаты от неполного обоснования направления gradient в теореме 4.2.

- **P02 · Полный разбор:** Прочитаны основной текст и приложения A–H. Разделены trainable parameters, память обучения, хранение адаптера и merged inference; GPT-3 результаты обозначены как validation.

- **P07 · Полный разбор:** Прочитаны основной текст и приложения A–D. Разделены GPT-4 win rate и human head-to-head; указаны разные temperatures, слабый dialogue PPO baseline и ограниченность OOD результата.

- **P11 · Полный разбор:** Прочитаны основной текст и приложение A. Уточнено использование learned reward models, отделён эффект RL от pretraining/SFT и добавлен отрицательный результат по Pass@k.

- **P08 · Полный разбор:** Прочитаны основной текст и текст приложений A–I. Уточнены best-of-1860, отсутствие RL генератора, held-out 500 и неравные large-scale training sets; визуальные решения не верифицированы построчно.

- **P12 · Полный разбор:** Прочитаны основной текст и приложения A–E. Добавлены test-reward checkpoint selection, simulated evaluation и случай, где k=2 лучше k=4; вывод о clipping ограничен режимом исследования.

- **P15 · Полный разбор:** Прочитан исходный отчёт v1 целиком. Разделены R1-Zero, многостадийный R1 и SFT-distillation; добавлены особенности pass@1, ограничения teacher comparison и регрессия IFEval.

- **P18 · Полный разбор:** Прочитаны основной текст и текст приложений A–H. Добавлены matched generation budgets, 3-seed ablation, границы unbiasedness и отличие гипотезы о pretraining от установленного факта.

- **P06 · Полный разбор:** Прочитаны основной текст и приложения A–G. Уточнены baseline BF16 LoRA против full finetuning, смысл 99.3%, размер Vicuna, согласие судей и ограничения расчёта памяти.

- **P13 · Полный разбор:** Прочитаны основной текст и приложения A–I. Разделены raw AlpacaEval и LC, prompt/instruction IFEval, данные α/β; отмечены проигрыш OPT-125M DPO и неодинаковый compute.

- **P14 · Полный разбор:** Прочитаны основной текст и приложения A–J. Добавлены деградация GSM8K/MMLU в sweep learning rate, влияние PairRM/ArmoRM и условность сравнения ресурсов с наивным DPO.

- **P55 · Полный разбор:** Прочитаны основной текст и приложения A–C. Вынесено исключение 2 из 3 запусков M3, немонотонность reward и perfect scores, различие rendering и процедур измерения frontier baseline.

- **P58 · Полный разбор:** Прочитаны основной текст, Limitations и приложения A–C. Разделены avg@32/pass@32, data seeds/optimization seeds; отмечены длина ответов, отсутствие entropy baseline и нулевого контроля через тот же trainer.

- **P19 · Полный разбор:** Прочитаны основной текст и текст приложений A–E. Добавлены численные изменения pass@1/pass@256 и исключения из тезиса сужения в таблице 3. Perplexity не приравнена к доказательству отсутствия новых стратегий; prompt screenshots D отдельно не транскрибировались.

- **P50 · Полный разбор:** Прочитаны основной текст и текст приложений A–D. Уточнены 18 маршрутов, per-step против route success, shaped reward, revision feedback и зависимость от SFT initialization. Содержимое визуальных примеров отдельно не верифицировалось.

- **P47 · Полный разбор:** Прочитаны основной текст и текст приложений A–F. Уточнены distill initialization, 16K GPU-hours, benchmark-based monitoring/reset, изменение recipe между стадиями, форматные ошибки base и ограничения Creativity Index.

- **P26 · Полный разбор текста:** прочитаны основной текст и доступный текст приложений A–D. Разделены внешняя разметка и внутренний опыт, отбор до/после rollout, объём данных и compute. Отмечено несоответствие описания KTO в §4.3 исходной постановке; все перечисленные первоисточники не аудированы.

- **P77–P82 · Новые обзоры:** прочитаны выбранные разделы, классификации и таблицы; **ни один из шести не отмечен как прочитанный целиком**. Для каждого сохранены конкретный охват чтения и версия. P80 использует опубликованный текст EMNLP; arXiv с другим названием не считается отдельной работой.

## Статус каждой работы

- **[P01 · PPO](../../LLM_posttraining_research.md#p01)** — Прочитан текст. Версия: `1707.06347v2`. [Полный текст](https://arxiv.org/pdf/1707.06347v2).
- **[P02 · LoRA](../../LLM_posttraining_research.md#p02)** — Прочитан текст. Версия: `2106.09685v2`. [Полный текст](https://arxiv.org/html/2106.09685v2).
- **[P03 · Evaluating Code LMs](../../LLM_posttraining_research.md#p03)** — Выборочно — полное чтение впереди. Версия: `2107.03374v2`. [Полный текст](https://arxiv.org/html/2107.03374v2).
- **[P04 · InstructGPT](../../LLM_posttraining_research.md#p04)** — Выборочно — полное чтение впереди. Версия: `2203.02155v1`. [Полный текст](https://arxiv.org/html/2203.02155v1).
- **[P05 · Constitutional AI](../../LLM_posttraining_research.md#p05)** — Выборочно — полное чтение впереди. Версия: `2212.08073v1`. [Полный текст](https://arxiv.org/html/2212.08073v1).
- **[P06 · QLoRA](../../LLM_posttraining_research.md#p06)** — Прочитан текст. Версия: `2305.14314v1`. [Полный текст](https://arxiv.org/html/2305.14314v1).
- **[P07 · DPO](../../LLM_posttraining_research.md#p07)** — Прочитан текст. Версия: `2305.18290v3`. [Полный текст](https://arxiv.org/html/2305.18290v3).
- **[P08 · Let’s Verify Step by Step](../../LLM_posttraining_research.md#p08)** — Прочитан текст. Версия: `2305.20050v1`. [Полный текст](https://arxiv.org/html/2305.20050v1).
- **[P09 · RLAIF vs. RLHF](../../LLM_posttraining_research.md#p09)** — Выборочно — полное чтение впереди. Версия: `2309.00267v3`. [Полный текст](https://arxiv.org/html/2309.00267v3).
- **[P10 · KTO](../../LLM_posttraining_research.md#p10)** — Выборочно — полное чтение впереди. Версия: `2402.01306v5`. [Полный текст](https://arxiv.org/html/2402.01306v5).
- **[P11 · DeepSeekMath / GRPO](../../LLM_posttraining_research.md#p11)** — Прочитан текст. Версия: `2402.03300v3`. [Полный текст](https://arxiv.org/html/2402.03300v3).
- **[P12 · Back to Basics / RLOO](../../LLM_posttraining_research.md#p12)** — Прочитан текст. Версия: `2402.14740v2`. [Полный текст](https://arxiv.org/html/2402.14740v2).
- **[P13 · ORPO](../../LLM_posttraining_research.md#p13)** — Прочитан текст. Версия: `2403.07691v2`. [Полный текст](https://arxiv.org/html/2403.07691v2).
- **[P14 · SimPO](../../LLM_posttraining_research.md#p14)** — Прочитан текст. Версия: `2405.14734v3`. [Полный текст](https://arxiv.org/html/2405.14734v3).
- **[P15 · DeepSeek-R1](../../LLM_posttraining_research.md#p15)** — Прочитан текст. Версия: `2501.12948v1`. [Полный текст](https://arxiv.org/html/2501.12948v1).
- **[P16 · Search-R1](../../LLM_posttraining_research.md#p16)** — Выборочно — полное чтение впереди. Версия: `2503.09516v5`. [Полный текст](https://arxiv.org/html/2503.09516v5).
- **[P17 · DAPO](../../LLM_posttraining_research.md#p17)** — Прочитан текст. Версия: `2503.14476v2`. [Полный текст](https://arxiv.org/html/2503.14476v2).
- **[P18 · Dr. GRPO](../../LLM_posttraining_research.md#p18)** — Прочитан текст. Версия: `2503.20783v2`. [Полный текст](https://arxiv.org/html/2503.20783v2).
- **[P19 · RLVR beyond the base model?](../../LLM_posttraining_research.md#p19)** — Прочитан текст. Версия: `2504.13837v5`. [Полный текст](https://arxiv.org/html/2504.13837v5).
- **[P20 · RAGEN](../../LLM_posttraining_research.md#p20)** — Выборочно — полное чтение впереди. Версия: `2504.20073v2`. [Полный текст](https://arxiv.org/html/2504.20073v2).
- **[P21 · Absolute Zero](../../LLM_posttraining_research.md#p21)** — Выборочно — полное чтение впереди. Версия: `2505.03335v3`. [Полный текст](https://arxiv.org/html/2505.03335v3).
- **[P22 · GSPO](../../LLM_posttraining_research.md#p22)** — Прочитан текст. Версия: `2507.18071v2`. [Полный текст](https://arxiv.org/html/2507.18071v2).
- **[P23 · OPCD](../../LLM_posttraining_research.md#p23)** — Прочитан текст. Версия: `2602.12275v2`. [Полный текст](https://arxiv.org/html/2602.12275v2).
- **[P24 · Survey of OPD](../../LLM_posttraining_research.md#p24)** — Аннотация — полное чтение впереди. Версия: `2604.00626v5`. [Полный текст](https://arxiv.org/html/2604.00626v5).
- **[P25 · Unified View](../../LLM_posttraining_research.md#p25)** — Аннотация — полное чтение впереди. Версия: `2604.07941v2`. [Полный текст](https://arxiv.org/html/2604.07941v2).
- **[P26 · RL under Data Scarcity](../../LLM_posttraining_research.md#p26)** — Прочитан текст. Версия: `2604.17312v1`. [Полный текст](https://arxiv.org/html/2604.17312v1).
- **[P27 · Demystifying RL Post-Training](../../LLM_posttraining_research.md#p27)** — Прочитан текст. Версия: `2608.24949v2`. [Полный текст](https://arxiv.org/html/2608.24949v2).
- **[P28 · Deletion Tuning](../../LLM_posttraining_research.md#p28)** — Выборочно — полное чтение впереди. Версия: `2611.10866v1`. [Полный текст](https://arxiv.org/html/2611.10866v1).
- **[P29 · DFRL](../../LLM_posttraining_research.md#p29)** — Прочитан текст. Версия: `2611.25597v1`. [Полный текст](https://arxiv.org/html/2611.25597v1).
- **[P30 · PBPT](../../LLM_posttraining_research.md#p30)** — Выборочно — полное чтение впереди. Версия: `2611.29014v1`. [Полный текст](https://arxiv.org/html/2611.29014v1).
- **[P31 · Endogenous Forgetting](../../LLM_posttraining_research.md#p31)** — Выборочно — полное чтение впереди. Версия: `2611.35529v1`. [Полный текст](https://arxiv.org/html/2611.35529v1).
- **[P32 · PROVE](../../LLM_posttraining_research.md#p32)** — Выборочно — полное чтение впереди. Версия: `2611.34215v1`. [Полный текст](https://arxiv.org/html/2611.34215v1).
- **[P33 · RLiD](../../LLM_posttraining_research.md#p33)** — Выборочно — полное чтение впереди. Версия: `2611.02455v1`. [Полный текст](https://arxiv.org/html/2611.02455v1).
- **[P34 · Single Training Algorithm](../../LLM_posttraining_research.md#p34)** — Выборочно — полное чтение впереди. Версия: `2610.40564v1`. [Полный текст](https://arxiv.org/html/2610.40564v1).
- **[P35 · How RL Reshapes Reasoning](../../LLM_posttraining_research.md#p35)** — Аннотация — полное чтение впереди. Версия: `2610.04158v1`. [Полный текст](https://arxiv.org/html/2610.04158v1).
- **[P36 · SURGE](../../LLM_posttraining_research.md#p36)** — Выборочно — полное чтение впереди. Версия: `2610.01133v1`. [Полный текст](https://arxiv.org/html/2610.01133v1).
- **[P37 · From Rollouts to Recipes](../../LLM_posttraining_research.md#p37)** — Выборочно — полное чтение впереди. Версия: `2609.01422v1`. [Полный текст](https://arxiv.org/html/2609.01422v1).
- **[P38 · u-OPSD](../../LLM_posttraining_research.md#p38)** — Выборочно — полное чтение впереди. Версия: `2608.06296v1`. [Полный текст](https://arxiv.org/html/2608.06296v1).
- **[P39 · ENTR](../../LLM_posttraining_research.md#p39)** — Выборочно — полное чтение впереди. Версия: `2607.22186v5`. [Полный текст](https://arxiv.org/html/2607.22186v5).
- **[P40 · Ring-Zero](../../LLM_posttraining_research.md#p40)** — Выборочно — полное чтение впереди. Версия: `2607.12395v1`. [Полный текст](https://arxiv.org/html/2607.12395v1).
- **[P41 · Denser ≠ Better](../../LLM_posttraining_research.md#p41)** — Выборочно — полное чтение впереди. Версия: `2607.01763v1`. [Полный текст](https://arxiv.org/html/2607.01763v1).
- **[P42 · EvoTrainer](../../LLM_posttraining_research.md#p42)** — Выборочно — полное чтение впереди. Версия: `2606.03108v1`. [Полный текст](https://arxiv.org/html/2606.03108v1).
- **[P43 · EAPO](../../LLM_posttraining_research.md#p43)** — Аннотация — полное чтение впереди. Версия: `pmlr-eapo`. [Полный текст](https://raw.githubusercontent.com/mlresearch/v306/main/assets/lu26n/lu26n.pdf).
- **[P44 · RL-PLUS](../../LLM_posttraining_research.md#p44)** — Аннотация — полное чтение впереди. Версия: `acl-rlplus`. [Полный текст](https://aclanthology.org/2026.acl-long.1994.pdf).
- **[P45 · MaxRL](../../LLM_posttraining_research.md#p45)** — Выборочно — полное чтение впереди. Версия: `2602.02710v1`. [Полный текст](https://arxiv.org/html/2602.02710v1).
- **[P46 · SSLogic](../../LLM_posttraining_research.md#p46)** — Выборочно — полное чтение впереди. Версия: `2602.13218v2`. [Полный текст](https://arxiv.org/html/2602.13218v2).
- **[P47 · ProRL](../../LLM_posttraining_research.md#p47)** — Прочитан текст. Версия: `2505.24864v1`. [Полный текст](https://arxiv.org/html/2505.24864v1).
- **[P48 · Entropy Mechanism](../../LLM_posttraining_research.md#p48)** — Прочитан текст. Версия: `2505.22617v1`. Основной текст и приложения A–E; Рисунки 1–14, таблицы 1–2, Listing 1 (PDF v1). [Текст](https://arxiv.org/html/2505.22617v1).
- **[P49 · Beyond the 80/20 Rule](../../LLM_posttraining_research.md#p49)** — Выборочно. Версия: `2506.01939v2`. Прочитаны §1–5, таблицы 1–2; §6–8 и приложения не дочитаны. Уточнены Acc@16, response lengths, отдельный 29K experiment и cold-start Llama. [Текст](https://arxiv.org/html/2506.01939v2).
- **[P50 · SFT Memorizes, RL Generalizes](../../LLM_posttraining_research.md#p50)** — Прочитан текст. Версия: `2501.17161v2`. [Полный текст](https://arxiv.org/html/2501.17161v2).
- **[P51 · Debunk the Myth](../../LLM_posttraining_research.md#p51)** — Прочитан текст. Версия: `2510.00237v1`. [Полный текст](https://arxiv.org/html/2510.00237v1).
- **[P52 · Tülu 3](../../LLM_posttraining_research.md#p52)** — Выборочно — полное чтение впереди. Версия: `2411.15124v5`. [Полный текст](https://arxiv.org/html/2411.15124v5).
- **[P53 · VibeThinker-1.5B](../../LLM_posttraining_research.md#p53)** — Выборочно — полное чтение впереди. Версия: `2511.06221v1`. [Полный текст](https://arxiv.org/html/2511.06221v1).
- **[P54 · Beyond Majority Vote](../../LLM_posttraining_research.md#p54)** — Прочитан текст. Версия: `2611.36766v1`. [Полный текст](https://arxiv.org/html/2611.36766v1).
- **[P55 · Long-Document Agents](../../LLM_posttraining_research.md#p55)** — Прочитан текст. Версия: `2611.30090v1`. [Полный текст](https://arxiv.org/html/2611.30090v1).
- **[P56 · RLCDR](../../LLM_posttraining_research.md#p56)** — Выборочно — полное чтение впереди. Версия: `2611.25135v1`. [Полный текст](https://arxiv.org/html/2611.25135v1).
- **[P57 · Coverage Collapse / APMD](../../LLM_posttraining_research.md#p57)** — Выборочно — полное чтение впереди. Версия: `2611.14467v1`. [Полный текст](https://arxiv.org/html/2611.14467v1).
- **[P58 · MCPO](../../LLM_posttraining_research.md#p58)** — Прочитан текст. Версия: `2611.14015v1`. [Полный текст](https://arxiv.org/html/2611.14015v1).
- **[P59 · Transmissible Reward Hacking](../../LLM_posttraining_research.md#p59)** — Аннотация — полное чтение впереди. Версия: `2610.12822v1`. [Полный текст](https://arxiv.org/html/2610.12822v1).
- **[P60 · OPTZero](../../LLM_posttraining_research.md#p60)** — Аннотация — полное чтение впереди. Версия: `2609.34205v1`. [Полный текст](https://arxiv.org/html/2609.34205v1).
- **[P61 · SPSD](../../LLM_posttraining_research.md#p61)** — Аннотация — полное чтение впереди. Версия: `2609.30936v1`. [Полный текст](https://arxiv.org/pdf/2609.30936v1).
- **[P62 · CANL](../../LLM_posttraining_research.md#p62)** — Выборочно — полное чтение впереди. Версия: `2609.15307v1`. [Полный текст](https://arxiv.org/html/2609.15307v1).
- **[P63 · Post-Training Shifts Confidence](../../LLM_posttraining_research.md#p63)** — Выборочно — полное чтение впереди. Версия: `2607.13753v1`. [Полный текст](https://arxiv.org/html/2607.13753v1).
- **[P64 · Multimodal Reward Hacking](../../LLM_posttraining_research.md#p64)** — Аннотация — полное чтение впереди. Версия: `2607.09492v1`. [Полный текст](https://arxiv.org/html/2607.09492v1).
- **[P65 · AsyncWebRL](../../LLM_posttraining_research.md#p65)** — Выборочно — полное чтение впереди. Версия: `2606.05597v1`. [Полный текст](https://arxiv.org/html/2606.05597v1).
- **[P66 · SCOPE](../../LLM_posttraining_research.md#p66)** — Выборочно — полное чтение впереди. Версия: `2605.31433v1`. [Полный текст](https://arxiv.org/html/2605.31433v1).
- **[P67 · Prompt-Level Reward Specs](../../LLM_posttraining_research.md#p67)** — Аннотация — полное чтение впереди. Версия: `2605.29275v1`. [Полный текст](https://arxiv.org/html/2605.29275v1).
- **[P68 · IRDS](../../LLM_posttraining_research.md#p68)** — Выборочно — полное чтение впереди. Версия: `2605.28247v1`. [Полный текст](https://arxiv.org/html/2605.28247v1).
- **[P69 · RESD](../../LLM_posttraining_research.md#p69)** — Выборочно — полное чтение впереди. Версия: `2605.12741v1`. [Полный текст](https://arxiv.org/html/2605.12741v1).
- **[P70 · ResRL](../../LLM_posttraining_research.md#p70)** — Выборочно — полное чтение впереди. Версия: `2605.00380v1`. [Полный текст](https://arxiv.org/html/2605.00380v1).
- **[P71 · GRIFT](../../LLM_posttraining_research.md#p71)** — Выборочно — полное чтение впереди. Версия: `2604.16242v1`. [Полный текст](https://arxiv.org/html/2604.16242v1).
- **[P72 · Reward Hacking Rebounds](../../LLM_posttraining_research.md#p72)** — Прочитан текст. Версия: `2604.01476v1`. [Полный текст](https://arxiv.org/html/2604.01476v1).
- **[P73 · GradAlign](../../LLM_posttraining_research.md#p73)** — Прочитан текст. Версия: `2602.21492v1`. [Полный текст](https://arxiv.org/html/2602.21492v1).
- **[P74 · Plausible Negative Samples](../../LLM_posttraining_research.md#p74)** — Выборочно — полное чтение впереди. Версия: `2602.03516v1`. [Полный текст](https://arxiv.org/html/2602.03516v1).
- **[P75 · CFPO](../../LLM_posttraining_research.md#p75)** — Прочитан текст. Версия: `2601.22801v1`. [Полный текст](https://arxiv.org/html/2601.22801v1).
- **[P76 · SDPO](../../LLM_posttraining_research.md#p76)** — Выборочно — полное чтение впереди. Версия: `2601.20802v1`. [Полный текст](https://arxiv.org/html/2601.20802v1).
- **[P77 · Post-Training: Deep Dive](../../LLM_posttraining_research.md#p77)** — Выборочно. Версия: `2502.21321v2`. Прочитаны §I-A и III-A; оглавление разделов III–VII. [Текст](https://arxiv.org/html/2502.21321v2).
- **[P78 · RL for Large Reasoning Models](../../LLM_posttraining_research.md#p78)** — Выборочно. Версия: `2509.08827v3`. Прочитаны §4.1–4.2; оглавление разделов 3 и 5. [Текст](https://arxiv.org/html/2509.08827v3).
- **[P79 · Landscape of Agentic RL](../../LLM_posttraining_research.md#p79)** — Выборочно. Версия: `2509.02547v5`. Прочитаны §2.1, §2.3, §5.2 и таблица 11; оглавление разделов 3–6. [Текст](https://arxiv.org/html/2509.02547v5).
- **[P80 · Learning from Rewards](../../LLM_posttraining_research.md#p80)** — Выборочно. Версия: `ACL 2025.findings-emnlp.970`. Прочитаны Введение, §2.1–2.2 и начало §2.3; страницы 17847–17850. [Текст](https://aclanthology.org/2025.findings-emnlp.970.pdf).
- **[P81 · Modularized RL on LLMs](../../LLM_posttraining_research.md#p81)** — Выборочно. Версия: `2606.21943v1`. Прочитаны §2.3, §3.6, §4.6; оглавление раздела 5. [Текст](https://arxiv.org/html/2606.21943v1).
- **[P82 · Evaluating LLM Agents](../../LLM_posttraining_research.md#p82)** — Выборочно. Версия: `ACL 2026.findings-acl.1330`. Прочитаны Введение и схема Figure 1; §5; пункты §7.2 о fine-grained evaluation, cost и разделении LLM/harness. [Текст](https://aclanthology.org/2026.findings-acl.1330.pdf).
- **[P83 · SDFT](../../LLM_posttraining_research.md#p83)** — Прочитан текст. Версия: `2601.19897v2`. Основной текст и приложения A–B; графики и таблицы проверены. [Текст](https://arxiv.org/html/2601.19897v2).
- **[P84 · TTT-Discover](../../LLM_posttraining_research.md#p84)** — Выборочно. Версия: `2601.16175v2`. Охват: §3.2–3.3; §4.2 и §4.5, таблицы 4–5 и 8. [Текст](https://arxiv.org/html/2601.16175v2).
- **[P85 · OAPL](../../LLM_posttraining_research.md#p85)** — Прочитан текст. Версия: `2602.19362v2`. Охват: Основной текст и доступный текст приложения A; изображения графиков отдельно не оцифрованы. [Текст](https://arxiv.org/html/2602.19362v2).
- **[P86 · CapTrack](../../LLM_posttraining_research.md#p86)** — Прочитан текст. Версия: `2603.06610v2`. Основной текст и приложения A–H; Рисунки 1–20 и таблицы 1–6. [Текст](https://arxiv.org/html/2603.06610v2).
- **[P87 · Feature-Level RL Generalization](../../LLM_posttraining_research.md#p87)** — Прочитан текст. Версия: `2604.25011v1`. Основной текст, Limitations, приложения A–B; рисунки 1–13 и таблицы 1–5. [Текст](https://arxiv.org/html/2604.25011v1).
- **[P88 · Relax](../../LLM_posttraining_research.md#p88)** — Прочитан текст. Версия: `2604.11554v2`. Основной текст и приложения A–B; графики и таблицы проверены. [Текст](https://arxiv.org/html/2604.11554v2).
- **[P89 · PR2 / PR3](../../LLM_posttraining_research.md#p89)** — Прочитан текст. Версия: `2606.00395v2`. Основной текст и приложения A–G; Рисунки 1–6 и таблицы 1–4. [Текст](https://arxiv.org/html/2606.00395v2).
- **[P90 · DeepSeek-V4](../../LLM_posttraining_research.md#p90)** — Выборочно. Версия: `2606.19348v1`. Охват: §5.1.2; §5.2.1–5.2.2; §5.3.1 и таблицы 6–7; §6. [Текст](https://arxiv.org/html/2606.19348v1).

## Дополнение 2026 · 1 декабря

Отобраны восемь работ, закрывающих пробелы в continual learning, off-policy objectives, оценке забывания, mechanistic analysis, async/MoE infrastructure и полном multi-teacher pipeline. Это выбор по тематической полезности, не библиометрический рейтинг.

- **P83 · Полный разбор:** Прочитаны основной текст и приложения A–B; просмотрены рисунки 1–8 и таблицы 1–5. Добавлены остаточное забывание 65.5→64.5, проигрыш 3B на 3.3 п.п., смещение per-token KL estimator, teacher/context абляции и validation checkpoint selection.

- **P84 · TTT-Discover:** Разделены обновление весов при решении задачи, best-of-N и поиск с reuse. Сверены runtime TriMul, отдельная абляция и отрицательный результат по MLA-Decode; остальные домены/приложения не прочитаны целиком.

- **P85 · OAPL:** Последовательно прочитаны основной текст и текст приложения A. Отмечены moving inference reference, очистка буфера, два β, lag 418, benchmark-based checkpoint selection, невоспроизведённые 60.6% DeepCoder и отличие generations от compute.

- **P86 · Полный разбор:** Прочитаны основной текст и все приложения A–H; просмотрены все 20 рисунков и 6 таблиц. Добавлены RPO α=0.2 при описании стандартного DPO, различие основного sweep и matched control, evaluation seeds/T=0, baseline-зависимость relative drift, scope merging/LoRA и неоднозначный sample count. Drift поведения не назван безусловной потерей способностей.

- **P87 · Полный разбор:** Прочитаны основной текст, Limitations и приложения A–B; просмотрены все 13 рисунков и 5 таблиц. Уточнены subset denominators также для новых LogiQA/PIQA, LR/supervision confounds, оценочные повторы. Отмечено отсутствие описания matching features отдельных checkpoint crosscoders и отдельного random-feature intervention control; это неопределённость текста, не установленный баг кода.

- **P88 · Полный разбор:** Прочитаны основной текст и приложения A–B; просмотрены рисунки 1–11 и таблицы 1–2. Исправлен режим опыта 1.20× (off-policy в §5.3 вопреки abstract/conclusion); уточнены global restart для stateful ролей, отсутствие autoscaler в open-source release, FP16 setup и колебания AIME. Указана неясность нулевого порога staleness.

- **P89 · Полный разбор:** Прочитаны основной текст и приложения A–G, включая доказательства B; просмотрены все рисунки и таблицы. Разделены soft-route bound и hard top-k lemma, ограничен масштаб выводов, добавлены небольшой выигрыш OLMoE, отрицательные метрики PR3 и разные response lengths. 0.69% не назван end-to-end overhead.

- **P90 · DeepSeek-V4:** Проверены specialist-to-OPD схема, full-vocabulary logits scheduling, FP4 QAT, абсолютные scores таблиц 6–7 и mode/harness budgets. Полный архитектурный отчёт не прочитан; pipeline scores не приписаны одной OPD.

## Формат и развитие сборника

<details>
<summary><strong>Единый формат полного разбора и что ещё нужно доработать</strong></summary>

Каждая завершённая карточка должна содержать:

1. **Вопрос и контекст:** какую проблему решают и что нужно знать перед чтением.
2. **Изменение метода:** что именно добавлено относительно baseline; откуда берутся данные, награда и teacher signal.
3. **Устройство опыта:** модели, датасеты/splits, baselines, training и inference budget, seeds и выбор checkpoint.
4. **Главный результат:** исходное и итоговое значение, единицы, абсолютная/относительная разница; ссылка на конкретное место в зафиксированной версии.
5. **Проверка объяснения:** что показывают абляции, отрицательные результаты и случаи проигрыша.
6. **Границы вывода:** чего эксперимент не устанавливает; где мешают смешанные изменения, test-based selection или неполная отчётность.
7. **Связанные работы:** что продолжает, с чем расходится и какие различия протоколов объясняют расхождение.
8. **Происхождение разбора:** версия, дата и глубина чтения; код и независимые воспроизведения — только если они действительно проверены.

Состояние карточек неоднородно: часть базовых записей краткая, часть заметок основана на аннотации. **Наличие 90 записей не означает 90 завершённых разборов.** Очередь полной проверки и найденные исправления сохраняются в [журнале](reading-log.md). Статус повышается после чтения и правки карточки, а не после загрузки PDF.

</details>

Карточки хранятся в основном сборнике; подробные понятия и формулы — в [справочнике](reference.md). Подборки ссылаются на постоянные номера и не дублируют тексты карточек. Основная тема задаётся полем `category` в [реестре](sources.json); тип работы — `paper_type`. Перенос между полками не меняет номер или статус чтения.

## Контроль качества · 2 декабря 2026

- Полные названия работ связаны с зафиксированными источниками из реестра. Канонические landing pages в старых библиографических строках сохранены, но больше не являются единственным переходом из карточки. Это изменение навигации, а не свидетельство нового чтения всех 90 работ.
- **P03:** дополнена краткая карточка после выборочного чтения §2.1–2.2 и фрагмента приложения A. Добавлены 164 задачи HumanEval, n=200/k≤100, отличие unbiased estimator от plug-in approximation и ограниченность unit tests. Статус остаётся selective. [Источник v2](https://arxiv.org/html/2107.03374v2).
- **P04:** после выборочного чтения Figure 1, §4.1, §5.3, C.4 и E.6/E.11 разделены human preference, baseline 175B SFT на Figure 1 и сравнение с GPT-3; добавлены регрессии, PPO-ptx и стоимость pretraining updates. Статус остаётся selective. [Источник v1](https://arxiv.org/html/2203.02155v1).
- Все десять display formulas и 31 inline-выражение справочника успешно разобраны KaTeX в строгом режиме; использован совместимый синтаксис без `operatorname`. Серверный рендеринг GitHub не выполнялся.
- Сверены число работ и статусы с реестром; проверены ссылки восьми плиток карты. Полного повторного чтения всех статей в ходе этой проверки не было.

## Каталог обучающих ресурсов · 2 декабря 2026

В основной файл добавлен [раздел сред и датасетов](../../LLM_posttraining_research.md#training-resources): 117 ресурсных записей с отдельным реестром и [оговорками проверки](resource-notes.md). Он включает training tasks, demonstrations, preference/RM data, frameworks и отдельно помеченную evaluation. Ресурсные записи не меняют число статей P01–P90 или их статусы чтения.
