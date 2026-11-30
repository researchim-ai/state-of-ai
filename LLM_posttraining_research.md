<a name="top"></a>

![Post-training LLMs — сборник статей](src/LLM_posttraining_research/cover.svg)

# Сборник статей о post-training LLMs

**Дообучение · выравнивание · обучение с подкреплением**

От SFT и preference optimization до reasoning, self-distillation и многошаговых агентов: методы, формулы, результаты и ограничения исследований.

**📚 76 работ** &nbsp;·&nbsp; **🗓️ 47 публикаций 2026 года** &nbsp;·&nbsp; **🔖 54 карточки статей**

<sub>Источники проверены 30 ноября 2026 · Самая новая включённая статья — 27 ноября 2026</sub>

[Основы](#scope) · [Алгоритмы RL](#rl) · [Свежие исследования](#recent) · [Практика](#recipe) · [Библиография](#references)

> [!NOTE]
> **Как читать результаты.** Числа относятся к моделям, данным и бюджетам авторов. В карточках отдельно отмечены метрика, условия сравнения и ограничения. Статус препринта не означает независимого воспроизведения.

<details>
<summary><strong>О сборнике и проверке источников</strong></summary>

**Дата проверки источников: 30 ноября 2026 года.**

**76 исследовательских работ, включая 47 работ 2026 года.** Последняя подборка содержит ещё 23 работы: reward modeling и calibration, отрицательные примеры, data selection, self-play, long-context agents, multimodal RL, теория оптимизации и reward hacking.

Этот материал заменяет прежний обзор `GRPO_research.md` и расширяет его до общей карты post-training больших языковых моделей: supervised fine-tuning, обучение по предпочтениям, RLHF/RLAIF, RL с проверяемыми наградами, reasoning, дистилляция, обучение агентов, данные, инфраструктура и оценка результатов. GRPO сохранён как отдельный содержательный раздел с уточнёнными формулами.

Сборник объединяет статьи по основным направлениям post-training и их результаты. Он не претендует на исчерпывающую библиографию. Базовые работы 2021–2025 годов отделены от новых исследований 2026 года. Численные результаты приведены в протоколах авторов: сравнивать их между статьями без выравнивания моделей, данных и вычислительных бюджетов нельзя. Статус arXiv сам по себе не означает независимое воспроизведение или рецензирование.

</details>

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="contents"></a>

## 🧭 Навигация

<details open>
<summary><strong>Оглавление · 19 разделов</strong></summary>

1. [Что такое post-training](#scope)
2. [Карта методов и обучающих сигналов](#map)
3. [SFT и instruction tuning](#sft)
4. [Предпочтения: DPO, SimPO, ORPO, KTO](#preferences)
5. [RLHF, RLAIF и reward modeling](#feedback)
6. [RL для LLM: постановка, PPO и RLOO](#rl)
7. [GRPO: теория и практические особенности](#grpo)
8. [DAPO, Dr. GRPO и GSPO](#variants)
9. [RLVR и обучение reasoning](#reasoning)
10. [Process supervision и верификаторы](#verification)
11. [Дистилляция и self-improvement](#distillation)
12. [Многошаговые агенты и tool use](#agents)
13. [Свежие статьи 2026 года и их результаты](#recent)
    - [Новые экспериментальные работы: ноябрь 2026 — январь 2026](#recent-expanded)
    - [Важные работы 2024–2025: контекст и научные разногласия](#important-background)
    - [Что изменилось в понимании post-training](#research-findings)
    - [Ещё 23 работы: награды, данные, агенты и теория](#recent-round2)
14. [Данные и curriculum](#data)
15. [Инфраструктура и эффективность обучения](#systems)
16. [Оценка, воспроизводимость и типичные ошибки](#evaluation)
17. [Практический план экспериментов](#recipe)
18. [Открытые вопросы и маршрут чтения](#questions)
19. [Библиография](#references)

</details>

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="scope"></a>

## 🌐 01 · Что такое post-training

Предобучение формирует языковые, предметные и вычислительные способности модели через предсказание токенов на большом корпусе. **Post-training** меняет поведение уже предобученной модели: учит следовать инструкциям, соблюдать формат, выбирать полезные ответы, решать проверяемые задачи, обращаться к инструментам и взаимодействовать со средой.

Полезно различать три задачи: сделать нужное поведение доступным модели, повысить вероятность его выбора и сохранить приобретённые навыки при следующих этапах. Обзор Zhao et al. 2026 года предлагает рассматривать методы именно через эти роли и через происхождение обучающих траекторий: внешние примеры либо генерации самой обучаемой модели. [Large Language Model Post-Training: A Unified View](https://arxiv.org/abs/2604.07941).

Основные границы темы:

- **Continued pretraining / DAPT** продолжает языковое моделирование на предметном корпусе; его можно включать в расширенный цикл адаптации, но это не instruction tuning.
- **Fine-tuning** описывает изменение параметров; **SFT** уточняет способ обучения по целевым ответам. Не всякое дообучение является SFT.
- **LoRA / QLoRA** определяют, какие параметры и в какой форме обучать. Они могут сочетаться с SFT, preference optimization и RL.
- **RAG, prompting и поиск на инференсе** меняют доступный контекст или процедуру генерации. Без обновления параметров они сами по себе не являются post-training.
- **Test-time scaling** увеличивает вычисления при решении задачи. Post-training может обучить модель эффективнее использовать этот бюджет, но это разные оси эксперимента.

Типичный цикл включает выбор базовой модели, настройку оценки, подготовку примеров, SFT, при необходимости обучение по предпочтениям или RL, затем проверку переноса и регрессий. Последовательность не обязательна: возможны RL непосредственно от base checkpoint, повторные циклы сбора данных и несколько этапов дистилляции.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="map"></a>

## 🧭 02 · Карта методов и обучающих сигналов

Метод удобно выбирать по тому, какая обратная связь действительно доступна:

- **Правильные демонстрации:** SFT, instruction tuning, imitation learning. Сигнал — последовательность желательных токенов.
- **Сравнения двух ответов:** DPO и другие методы preference optimization; либо reward model с последующим RL.
- **Оценки отдельных ответов «желательно / нежелательно»:** например, KTO; пары не обязательны.
- **Человеческая обратная связь:** RLHF. Она может оценивать полезность, правдивость, стиль и другие критерии.
- **Оценки другой модели:** RLAIF, LLM-as-a-judge, модель вознаграждения или token-level teacher feedback.
- **Автоматически проверяемый результат:** RLVR; награда получается от тестов, вычислителя, формального проверяющего или среды.
- **Разметка промежуточных шагов:** process supervision, process reward models (PRM), потенциально более подробное распределение обучающего сигнала.
- **Действия и наблюдения в среде:** многошаговый agent RL с наградой за результат всей задачи и, при необходимости, промежуточными сигналами.

**Источник награды и алгоритм оптимизации — разные вещи.** RLHF не является синонимом PPO, а RLVR — синонимом GRPO. Одна функция награды может использоваться с разными оптимизаторами; один оптимизатор — с человеческими, модельными или проверяемыми наградами.

Аналогично, on-policy/off-policy характеризует соответствие распределения данных текущей политике. SFT на фиксированных teacher traces и классический DPO используют внешние либо ранее собранные данные; online preference learning может регулярно обновлять их. Асинхронный RL использует траектории от немного устаревших политик и требует отдельно учитывать это расхождение.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="sft"></a>

## 📝 03 · SFT и instruction tuning

В **supervised fine-tuning** модель получает запрос $`x`$ и целевой ответ $`y^*`$ и минимизирует отрицательное логарифмическое правдоподобие:

```math
\begin{aligned}
\mathcal{L}_{\mathrm{SFT}}(\theta)
&= -\mathbb{E}_{(x,y^*)\sim\mathcal{D}}\Biggl[
\sum_{t=1}^{|y^*|}
\\[-2pt]
&\qquad
\log\pi_\theta(y_t^*\mid x,y_{\lt t}^*)
\Biggr].
\end{aligned}
```

SFT передаёт модели формат диалога, предметную терминологию, структуру ответа, примеры решений и корректное использование инструментов. Для reasoning это может быть cold start: небольшая подборка качественных траекторий помогает получить полезные первые rollouts для последующего RL.

При подготовке обучения нужно явно выбрать токены, на которых считается loss: весь текст, только completion или только сообщения ассистента. Для agent traces важно не заставлять модель имитировать наблюдения среды как собственные действия. В TRL assistant-only loss зависит от поддержки соответствующей маски в chat template. [SFT Trainer](https://huggingface.co/docs/trl/main/en/sft_trainer).

Практические ограничения SFT:

- Неверная демонстрация также становится обучающей целью; длинное объяснение не гарантирует правильное решение.
- Модель видит правильные префиксы из датасета, но на инференсе продолжает и собственные ошибочные префиксы.
- Переобучение на стиль или узкий домен может ухудшить другие навыки.
- Данные от сильного teacher могут переносить способы решения, но одновременно переносить его ошибки и предпочтения.

**Опорный результат.** В InstructGPT, опубликованном 4 марта 2022 года, сочетание демонстраций и RLHF привело к тому, что ответы модели 1.3B предпочитались ответам GPT-3 175B на распределении запросов исследования. Это результат всего пайплайна, а не изолированная оценка SFT и не универсальное превосходство меньших моделей. [Training language models to follow instructions with human feedback](https://arxiv.org/abs/2203.02155).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="preferences"></a>

## ⚖️ 04 · Предпочтения: DPO, SimPO, ORPO, KTO

### DPO: обучение на парах без отдельного RL-цикла

**Direct Preference Optimization**, впервые опубликованный 29 мая 2023 года, обучает политику на тройках $`(x,y_w,y_l)`$: запрос, предпочтительный и менее предпочтительный ответы. Классическая цель:

```math
\begin{aligned}
\mathcal{L}_{\mathrm{DPO}}(\theta)
&= -\mathbb{E}\Biggl[\log\sigma\Biggl(
\beta\log\frac{\pi_\theta(y_w\mid x)}{\pi_{\mathrm{ref}}(y_w\mid x)}
\\[-2pt]
&\qquad\qquad
-\beta\log\frac{\pi_\theta(y_l\mid x)}{\pi_{\mathrm{ref}}(y_l\mid x)}
\Biggr)\Biggr].
\end{aligned}
```

Здесь $`\sigma`$ — sigmoid, $`\pi_{\mathrm{ref}}`$ — референсная политика, $`\beta`$ задаёт масштаб отношения к ней. В классическом offline DPO не требуется генерировать новые rollouts на каждом шаге и отдельно обучать reward model. Авторы показали конкурентность с PPO-based RLHF на исследованных задачах sentiment control, суммаризации и диалога. Ограничение — качество и покрытие фиксированных предпочтений; результат статьи не устанавливает превосходство DPO во всех режимах. [DPO](https://arxiv.org/abs/2305.18290).

### Другие способы использовать предпочтения

- **SimPO, 23 мая 2024.** Использует средний log-probability ответа как неявную награду и целевой margin между ответами, обходясь без reference model. В экспериментах статьи преимущество над DPO достигало 6.4 пункта на AlpacaEval 2 и 7.5 пункта на Arena-Hard. Это максимумы в исследованных конфигурациях, а не ожидаемая прибавка для любого checkpoint. [SimPO](https://arxiv.org/abs/2405.14734).
- **ORPO, 12 марта 2024.** Объединяет обучение на предпочтительном ответе со штрафом через odds ratio для нежелательного ответа; отдельная reference model не нужна. Авторы сообщают до 66.19% на IFEval в режиме instruction-level loose. Режим оценки существенен: loose и strict нельзя смешивать. [ORPO](https://arxiv.org/abs/2403.07691).
- **KTO, 2 февраля 2024.** Использует бинарную желательность отдельных ответов вместо обязательных пар. В исследованных моделях 1B–30B авторы получили результаты на уровне или выше сравненных preference methods. Это удобная постановка, когда реальные данные содержат отдельные оценки, а не сравнительные пары. [KTO](https://arxiv.org/abs/2402.01306).

Выбор между этими методами должен опираться на тип разметки, доступную память, качество исходной политики и независимую оценку. Название loss-функции не заменяет аудит данных.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="feedback"></a>

## 💬 05 · RLHF, RLAIF и reward modeling

### RLHF

В классическом RLHF после SFT собирают человеческие сравнения, обучают reward model $`r_\phi(x,y)`$ и оптимизируют политику по её оценкам. Типичная функция потерь reward model:

```math
\begin{aligned}
\mathcal{L}_{\mathrm{RM}}(\phi)
&= -\mathbb{E}_{(x,y_w,y_l)}\Bigl[
\\[-2pt]
&\qquad
\log\sigma\!\left(r_\phi(x,y_w)-r_\phi(x,y_l)\right)
\Bigr].
\end{aligned}
```

Такая модель приближает предпочтения конкретных разметчиков в конкретных условиях. Её оценка не тождественна фактической правильности или общественному консенсусу. InstructGPT — исходный пример применения этого подхода к инструкционным LLM. [InstructGPT](https://arxiv.org/abs/2203.02155).

### RLAIF и Constitutional AI

В **RLAIF** оценки или предпочтения генерирует другая модель. **Constitutional AI**, опубликованная 15 декабря 2022 года, сочетает самокритику и исправление ответов по набору принципов с дальнейшей RL-стадией на AI preferences. Принципы и исходные модели остаются источниками человеческого выбора; уменьшение объёма ручной разметки не означает отсутствия человеческой постановки задачи. [Constitutional AI](https://arxiv.org/abs/2212.08073).

В работе **RLAIF vs. RLHF**, впервые опубликованной 1 сентября 2023 года, модельная обратная связь дала сопоставимое качество на задачах суммаризации и полезного/безвредного диалога. Исследован и direct-RLAIF, где LLM непосредственно выдаёт награду без отдельной дистилляции в RM. Сопоставимость в этих задачах не доказывает надёжность AI judge в произвольном домене. [RLAIF vs. RLHF](https://arxiv.org/abs/2309.00267).

### Что проверять у reward model и LLM judge

Следующий список — практические критерии для собственного эксперимента:

- Согласие с независимой человеческой оценкой и проверкой фактов.
- Чувствительность к порядку ответов, многословию, языку, стилю и совпадению с семейством judge.
- Устойчивость к ответам, которые выглядят убедительно, но содержат неверные факты.
- Стабильность оценок после того, как политика начала специально максимизировать этот reward.
- Отсутствие утечек тестовых примеров и разделение обучающего judge и окончательной оценки.

Если несколько критериев объединены в одну награду, необходимо отдельно отслеживать каждый компонент: рост общей суммы может скрывать ухудшение правильности или соблюдения ограничений.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="rl"></a>

## 🎯 06 · RL для LLM: постановка, PPO и RLOO

### Последовательная генерация как политика

Состояние $`s_t`$ — запрос и доступная история; действие $`a_t`$ — следующий токен либо, на другом уровне описания, вызов инструмента. Политика $`\pi_\theta(a_t\mid s_t)`$ задаёт распределение действий. После завершения ответа или эпизода система вычисляет reward. Для обычной генерации переход дописывает токен; для агента он может включать внешнее наблюдение.

Концептуальная цель с ограничением ухода от референсной политики:

```math
\begin{aligned}
J(\theta)
&= \mathbb{E}_{x,\,y\sim\pi_\theta(\cdot\mid x)}[R(x,y)]
\\[4pt]
&\quad -\beta\,\mathbb{E}_x\Bigl[
D_{\mathrm{KL}}\!\left(
\pi_\theta(\cdot\mid x)\,\Vert\,\pi_{\mathrm{ref}}(\cdot\mid x)
\right)\Bigr].
\end{aligned}
```

Это постановка задачи, а не готовый estimator для обновления. В реализации отдельно определяют token-level reward, KL estimator, baseline, маски и нормировку. При $`\beta=0`$ явного KL-штрафа нет; это осознанный выбор конкретного рецепта.

### PPO

PPO использует отношение вероятностей новой и старой политик:

```math
\begin{aligned}
\rho_t(\theta)
&= \frac{\pi_\theta(a_t\mid s_t)}{\pi_{\mathrm{old}}(a_t\mid s_t)},
\\[6pt]
L^{\mathrm{clip}}
&= \mathbb{E}_t\Bigl[\min\Bigl(
\rho_t\widehat{A}_t,
\\[-2pt]
&\qquad\quad
\mathrm{clip}(\rho_t,1-\epsilon,1+\epsilon)\widehat{A}_t
\Bigr)\Bigr].
\end{aligned}
```

В распространённом actor-critic рецепте critic оценивает value, а advantage строится с учётом return и этой оценки. Clipping ограничивает вклад больших изменений, но сам по себе не гарантирует отсутствие нестабильности. Источник алгоритма: [Proximal Policy Optimization Algorithms, 2017](https://arxiv.org/abs/1707.06347).

**Не следует смешивать** $`\pi_{\mathrm{old}}`$, с которой собраны rollouts, и $`\pi_{\mathrm{ref}}`$, к которой задаётся регуляризация. Они могут начинаться с одного checkpoint, но выполняют разные роли.

### REINFORCE и RLOO

В REINFORCE градиент усиливает действия, связанные с высокой наградой; baseline снижает дисперсию. Для $`G\gt 1`$ генераций одного запроса leave-one-out baseline имеет вид:

```math
\begin{aligned}
b_i &= \frac{1}{G-1}\sum_{j\ne i}R_j,
\\[4pt]
\widehat{A}_i &= R_i-b_i.
\end{aligned}
```

RLOO позволяет обойтись без отдельной value model. Работа **Back to Basics**, опубликованная 22 февраля 2024 года, показала, что адаптированные REINFORCE-подходы могут конкурировать с PPO и preference methods в изученных режимах RLHF при более простой схеме. Это аргумент в пользу сильного простого baseline, а не доказательство ненужности critic для всех агентов и длинных горизонтов. [Back to Basics](https://arxiv.org/abs/2402.14740).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="grpo"></a>

## 🔁 07 · GRPO: теория и практические особенности

### Групповая оценка преимущества

**Group Relative Policy Optimization** предложен в DeepSeekMath, впервые опубликованной 5 февраля 2024 года. Для каждого запроса старая политика генерирует группу ответов; advantage оценивается относительно наград внутри этой группы, без отдельной value model. [DeepSeekMath](https://arxiv.org/abs/2402.03300).

Для одного запроса $`x`$:

```math
\begin{aligned}
y_1,\ldots,y_G &\sim\pi_{\mathrm{old}}(\cdot\mid x),
\\[4pt]
R_i &= R(x,y_i),
\\[4pt]
\overline{R} &= \frac{1}{G}\sum_{i=1}^{G}R_i,
\\[4pt]
\widehat{A}_i &= \frac{R_i-\overline{R}}{s_R+\delta}.
\end{aligned}
```

$`s_R`$ — стандартное отклонение наград, $`\delta\gt 0`$ — малая численная стабилизация. Для outcome reward одно $`\hat A_i`$ может использоваться на всех обучаемых токенах ответа. Более подробная разметка допускает token-dependent advantage.

### Целевая функция

Одна из стандартных записей исходного clipped objective:

```math
\begin{aligned}
J_{\mathrm{GRPO}}(\theta)
&= \mathbb{E}\Biggl[
\frac{1}{G}\sum_{i=1}^{G}\frac{1}{|y_i|}
\\[-2pt]
&\qquad
\sum_{t=1}^{|y_i|}
\left(\ell_{i,t}-\beta\widehat{D}_{\mathrm{KL},i,t}\right)
\Biggr],
\\[8pt]
\ell_{i,t}
&= \min\Bigl(
\rho_{i,t}\widehat{A}_i,
\\[-2pt]
&\qquad
\mathrm{clip}(\rho_{i,t},1-\epsilon,1+\epsilon)\widehat{A}_i
\Bigr).
\end{aligned}
```

```math
\rho_{i,t}
= \frac{\pi_\theta(y_{i,t}\mid x,y_{i,\lt t})}
{\pi_{\mathrm{old}}(y_{i,t}\mid x,y_{i,\lt t})}.
```

Здесь $`\ell_{i,t}`$ — клиппированный вклад токена, а $`\widehat D_{\mathrm{KL},i,t}`$ — выбранный estimator расхождения с $`\pi_{\mathrm{ref}}`$, а не с $`\pi_{\mathrm{old}}`$. В коде обычно минимизируется отрицательная цель. Современные реализации могут менять нормировку, масштабирование наград, KL-штраф и механизм ограничения обновлений. Поэтому название `GRPOTrainer` ещё не определяет точный алгоритм эксперимента. [TRL GRPO Trainer](https://huggingface.co/docs/trl/main/en/grpo_trainer).

### Что даёт отказ от critic

Снижаются затраты на хранение и обучение value model. Однако генерация $`G`$ ответов, их проверка, KV-cache и память оптимизатора политики остаются. Поэтому фиксированное обещание «вдвое меньше памяти» без указания конфигурации некорректно.

### Диагностика групп

Следствия групповой оценки, которые нужно учитывать при обучении:

- При одинаковых наградах все преимущества равны нулю; reward-driven gradient от группы исчезает. Другие слагаемые, например KL, могут оставаться.
- И слишком простые, и слишком сложные запросы могут создавать такие группы.
- Деление на $`s_R`$ меняет относительный вес запросов и чувствительность к редким успехам.
- Увеличение $`G`$ повышает шанс увидеть разные исходы, но увеличивает стоимость rollouts.
- Длина ответа и способ усреднения loss влияют на относительный вес токенов и траекторий.

**Опорный результат DeepSeekMath:** 7B-модель достигла 51.7% на MATH без внешних инструментов и voting; self-consistency по 64 выборкам дала 60.9%. Эти значения относятся к полному рецепту с данными и несколькими стадиями обучения, поэтому их нельзя целиком приписывать замене PPO на GRPO. [DeepSeekMath](https://arxiv.org/abs/2402.03300).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="variants"></a>

## 🛠️ 08 · DAPO, Dr. GRPO и GSPO

### DAPO: ограничения обновления, выборка и длинные ответы

**DAPO**, впервые опубликованный 18 марта 2025 года, объединяет асимметричный clipping, dynamic sampling, token-level policy loss и обработку чрезмерно длинных ответов. Dynamic sampling отбирает запросы с различающимися исходами, а не тратит весь update batch на группы с нулевым сигналом. В предложенном рецепте явный KL-штраф убран. Авторы сообщают **50 баллов на AIME 2024 для Qwen2.5-32B** и публикуют код и обработанные данные на основе verl. Это результат набора изменений; вклад каждого нужно оценивать абляциями. Нормировка и sampling также меняют распределение обучения. [Статья DAPO](https://arxiv.org/abs/2503.14476), [описание objective](https://arxiv.org/html/2503.14476v2).

### Dr. GRPO: контроль смещений нормировки

**Understanding R1-Zero-Like Training: A Critical Perspective**, 26 марта 2025 года, показывает важность исходной модели и смещения, связанного с длиной ответа в GRPO. Dr. GRPO меняет нормировку loss и убирает деление advantage на стандартное отклонение группы в своём рецепте. Авторы сообщают **43.3% на AIME 2024 с 7B base model**. Это результат конкретной модели и всего рецепта. Наличие рефлексивных фраз после RL само по себе не доказывает, что до RL такой способности не было. [Dr. GRPO](https://arxiv.org/abs/2503.20783).

### GSPO: обновления на уровне последовательности

**Group Sequence Policy Optimization**, 24 июля 2025 года, определяет importance ratio через likelihood последовательности и применяет sequence-level clipping. Авторы показывают повышение устойчивости и эффективности относительно сравненного GRPO, в том числе при обучении MoE. Для воспроизведения нужно учитывать точную нормировку sequence ratio: наивное произведение token ratios может быть численно неустойчивым и не является достаточным описанием GSPO. [GSPO](https://arxiv.org/abs/2507.18071).

Практический вывод этого семейства работ: сравнивать нужно полностью определённые recipes — rollout policy, loss, нормировку, clipping, фильтрацию, длины и бюджет. Один и тот же ярлык алгоритма может скрывать существенно разные настройки.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="reasoning"></a>

## 🧠 09 · RLVR и обучение reasoning

**Reinforcement Learning with Verifiable Rewards** использует проверку результата: совпадение математического ответа, прохождение тестов программы, принятие доказательства формальной системой или достижение цели в среде. Отдельные человеческие оценки каждого ответа не обязательны, но остаются расходы на задачи, правильные ответы, тесты и инфраструктуру.

### DeepSeek-R1 и R1-Zero

Первая версия отчёта опубликована **22 января 2025 года**. R1-Zero обучали RL непосредственно от base model, без промежуточного SFT. Полный R1 использовал cold-start data и дополнительные стадии SFT/RL. В отчёте v1:

- R1-Zero: AIME 2024 pass@1 вырос с **15.6% до 71.0%**.
- R1-Zero: **86.7%** при consensus по 64 генерациям; это другой inference budget.
- DeepSeek-R1: **79.8% pass@1** на AIME 2024 и **97.3%** на MATH-500.
- Distill-Qwen-32B: **72.6%** на AIME 2024; маленькие distilled-модели обучены по траекториям teacher, и это отдельный подход.

Эти результаты не означают обучение «без данных»: исходный checkpoint уже предобучен, а RL использует набор задач и reward. Числа здесь привязаны к исходному отчёту, поскольку arXiv позднее обновлялся. [DeepSeek-R1, v1](https://arxiv.org/html/2501.12948v1).

### Что именно улучшает RL

Работа **Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?**, впервые опубликованная 18 апреля 2025 года, сравнивает модели по pass@k при больших $`k`$. В исследованных режимах RLVR улучшал малые $`k`$, но base model мог покрывать больше решаемых задач при большом числе попыток; дистилляция давала иную картину. Это свидетельство изменения вероятностей и покрытия в конкретных экспериментах, а не теорема о принципиальной неспособности любого RL открывать новые стратегии. [Исследование границ RLVR](https://arxiv.org/abs/2504.13837).

Нужно разделять три наблюдения: правильный ответ стал чаще встречаться с первой попытки; модель стала решать новые для неё задачи при большом бюджете; улучшилась экономичность решения. Они могут изменяться в разных направлениях.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="verification"></a>

## ✅ 10 · Process supervision и верификаторы

**Outcome supervision** оценивает конечный результат, а **process supervision** — промежуточные шаги. PRM может помогать выбирать траектории, формировать дополнительные награды или размечать данные; его применение только для reranking на инференсе не является RL-обучением политики.

В **Let's Verify Step by Step**, опубликованной 31 мая 2023 года, process supervision превзошёл outcome supervision в исследованном математическом режиме. Система с process-supervised reward model решила **78% задач представительной подвыборки MATH test**; опубликован PRM800K с **800 тысячами оценок шагов**. Значение 78% нельзя представлять как pass@1 произвольной LLM на всём MATH или как чистый прирост от RL. [Let's Verify Step by Step](https://arxiv.org/abs/2305.20050).

Верификатор требует отдельного исследования. Практические случаи ошибок:

- Числовой ответ совпадает, но рассуждение невалидно или получено подбором.
- Программа проходит открытые тесты, но ломается на скрытых случаях.
- Формально проверено более слабое утверждение, чем исходная задача.
- Агент изменяет проверяемый артефакт или окружение так, что reward растёт без выполнения цели.
- Форматная награда становится проще содержательной и начинает определять поведение.

Для собственного пайплайна полезны adversarial cases, скрытые тесты и независимый аудит принятых решений. Уменьшение ошибок reward имеет прямое значение: политика специально ищет ответы, которые этот reward поощряет.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="distillation"></a>

## 🧪 11 · Дистилляция и self-improvement

### От teacher traces к on-policy feedback

**Offline distillation** обучает student на готовых ответах или рассуждениях teacher. **On-policy distillation (OPD)** позволяет student генерировать собственные траектории и получать feedback teacher на посещённых им префиксах. Источник траектории, доступная информация teacher и правило обновления определяют конкретный метод; OPD не обязательно совпадает с RL по скалярному reward. Эти различия систематизированы в [A Survey of On-Policy Distillation for Large Language Models, первая публикация 1 апреля 2026, обновление 21 октября](https://arxiv.org/abs/2604.00626).

Для переноса reasoning нужно проверять не только сходство текстов с teacher, но и правильность решения, стоимость student и сохранение навыков вне обучающего домена. Отдельная свежая работа OPCD разобрана ниже.

### Rejection sampling и итеративное обучение

Можно сгенерировать несколько решений, проверить их, оставить успешные и обучить модель через SFT на этих решениях. Это rejection-sampling fine-tuning. Даже если цикл повторяется и качество растёт, он не становится автоматически policy-gradient RL: обновление всё ещё может быть обычным supervised loss.

### Self-play и автоматическое построение задач

В **Absolute Zero**, впервые опубликованной 6 мая 2025 года, модель генерирует и решает проверяемые кодом задачи в рамках self-play. Авторы сообщают перенос на coding и mathematical reasoning benchmarks без внешнего набора обучающих задач в заявленной постановке. Формулировка zero data относится к этому этапу: используются предобученная модель, программный исполнитель и специально сконструированная среда. Надёжность проверки и разнообразие задач остаются ограничителями. [Absolute Zero](https://arxiv.org/abs/2505.03335).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="agents"></a>

## 🤖 12 · Многошаговые агенты и tool use

В agent RL политика выбирает действия, получает наблюдения и может исправлять ошибки. Возникают длинные горизонты, задержанная награда, нестабильность инструментов и необходимость определить, какие действия действительно привели к успеху. Tool output является наблюдением среды; при обучении политики его токены нужно отличать от токенов, выбранных самой моделью.

### Search-R1

**Search-R1**, впервые опубликованный 12 марта 2025 года, обучает модель чередовать рассуждение и поисковые запросы с outcome reward и маскированием retrieved tokens. В версии v5 от 5 августа 2025 года авторы сообщают относительные улучшения над различными RAG baselines в согласованной постановке на семи QA datasets: **41% для Qwen2.5-7B и 20% для Qwen2.5-3B**. Это заявленные относительные улучшения в протоколе статьи, а не процентные пункты или гарантированный прирост на каждом наборе. [Search-R1, v5](https://arxiv.org/abs/2503.09516v5).

### RAGEN

**RAGEN**, первая публикация 24 апреля 2025 года, исследует trajectory-level agent RL; версия v2 от 26 мая описывает четыре стилизованные среды. Авторы выделяют Echo Trap — режим деградации с резким изменением дисперсии reward и всплесками градиентов — и предлагают StarPO-S с фильтрацией траекторий, critic и стабилизацией градиента. Они также показывают важность разнообразных стартовых состояний, гранулярности взаимодействий и reasoning-aware signals. Это результаты контролируемых сред; перенос на реальные браузерные или программные агенты нужно проверять отдельно. [RAGEN, v2](https://arxiv.org/abs/2504.20073v2).

### Как оценивать агентное обучение

Для собственного исследования следует измерять достижение цели на новых задачах, число действий, токены, обращения к инструментам, ошибки выполнения и устойчивость к новым состояниям. Простой terminal reward часто слишком мало сообщает о причинах провала, а чрезмерный shaping может обучить обходным стратегиям. Сравнение с SFT-агентом должно использовать одинаковые инструменты, scaffold и лимиты действий.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="recent"></a>

## 🗞️ 13 · Свежие статьи 2026 года и их результаты

Ниже — отобранные работы, найденные и проверенные к 30 ноября 2026 года. Разделы 13.1–13.8 содержат исходную подборку; 13.9–13.24 — первое дополнение за 2026 год; 13.25–13.31 — важные более ранние исследования; 13.32 — синтез выводов; 13.33–13.55 — второе дополнение из 23 работ 2026 года. Отбор основан на значимости исследуемого механизма, конкретности эксперимента, доступности первоисточника и полезности для построения обучения. Это редакционный отбор, а не рейтинг цитируемости или доказательство превосходства всех новых методов.

Для PBPT и Deletion Tuning проверены полный HTML-текст и конкретные таблицы; для DFRL, Demystifying, OPCD и обзорных работ изложены выводы авторских аннотаций. В новых карточках указан уровень проверки. Все результаты принадлежат авторам; собственного воспроизведения обучения в этом репозитории нет. Обозначение «п.п.» означает разницу процентных значений, а «относительное улучшение» — разницу, делённую на baseline.

<details>
<summary><strong>Каталог статей · 54 подробных разбора</strong></summary>


**I · Базовая подборка · 2026**

- [13.01 · Population-Based Post-Training for Large Language Models](#paper-13-1)
- [13.02 · Decision-Focused Reinforcement Learning for LLM Post-Training](#paper-13-2)
- [13.03 · The Surprising Effectiveness of Deleting Weights in LLM Post-Training](#paper-13-3)
- [13.04 · Demystifying Reinforcement Learning Post-Training of Language Models](#paper-13-4)
- [13.05 · A Survey of Reinforcement Learning for Large Language Models under Data Scarcity](#paper-13-5)
- [13.06 · Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning](#paper-13-6)
- [13.07 · A Survey of On-Policy Distillation for Large Language Models](#paper-13-7)
- [13.08 · On-Policy Context Distillation for Language Models](#paper-13-8)

**II · Оптимизация и масштабирование · 2026**

- [13.09 · Endogenous Forgetting in RL Post-Training](#paper-13-9)
- [13.10 · PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence](#paper-13-10)
- [13.11 · RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs](#paper-13-11)
- [13.12 · Training Foundation Models with a Single Algorithm](#paper-13-12)
- [13.13 · How RL Reshapes LLM Reasoning: Transferability, Coverage, and Scaling Laws](#paper-13-13)
- [13.14 · Does Scaling Reinforcement Learning Really Require More Training?](#paper-13-14)
- [13.15 · From Rollouts to Recipes: Self-Contained Post-Training for LLMs](#paper-13-15)
- [13.16 · On-Policy Self-Distillation without Any Supervision](#paper-13-16)
- [13.17 · Deconstructing Off-Policy Ratios: Entropy-Normalized Trust Regions for Asynchronous Reinforcement Learning](#paper-13-17)
- [13.18 · Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning](#paper-13-18)
- [13.19 · Denser ≠ Better: Limits of On-Policy Self-Distillation for Continual Post-Training](#paper-13-19)
- [13.20 · EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning](#paper-13-20)
- [13.21 · Experience Augmented Policy Optimization for LLM Reasoning](#paper-13-21)
- [13.22 · RL-PLUS: Countering Capability Boundary Collapse of LLMs in Reinforcement Learning with Hybrid-policy Optimization](#paper-13-22)
- [13.23 · Maximum Likelihood Reinforcement Learning](#paper-13-23)
- [13.24 · Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning](#paper-13-24)

**III · Контекст · 2024–2025**

- [13.25 · ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models](#paper-13-25)
- [13.26 · The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models](#paper-13-26)
- [13.27 · Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning](#paper-13-27)
- [13.28 · SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training](#paper-13-28)
- [13.29 · Debunk the Myth of SFT Generalization](#paper-13-29)
- [13.30 · Tülu 3: Pushing Frontiers in Open Language Model Post-Training](#paper-13-30)
- [13.31 · Tiny Model, Big Logic: Diversity-Driven Optimization Elicits Large-Model Reasoning Ability in VibeThinker-1.5B](#paper-13-31)

**V · Награды, данные, агенты и теория · 2026**

- [13.33 · Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models](#paper-13-33)
- [13.34 · Post-Training Agents for Long-Document Reasoning](#paper-13-34)
- [13.35 · Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is](#paper-13-35)
- [13.36 · A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets](#paper-13-36)
- [13.37 · Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards](#paper-13-37)
- [13.38 · Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems](#paper-13-38)
- [13.39 · Learning to Optimize through Solver-Grounded Self-Play](#paper-13-39)
- [13.40 · Self-Play Search Distillation for Large Language Model Reasoning](#paper-13-40)
- [13.41 · Learning from Reliable Negatives: Confidence-Anchored Test-Time Adaptation for GUI Grounding](#paper-13-41)
- [13.42 · Post-Training Shifts Confidence: A Three-Stage Analysis of How SFT, RL, and OPD Shape Pre-, Intra-, and Post-CoT Calibration](#paper-13-42)
- [13.43 · Multimodal Reward Hacking in Reinforcement Learning](#paper-13-43)
- [13.44 · AsyncWebRL: Efficient Multi-Step RL for Visual Web Agents](#paper-13-44)
- [13.45 · SCOPE: Self-Play via Co-Evolving Policies for Open-Ended Tasks](#paper-13-45)
- [13.46 · Prompt-Level Reward Specifications for Open-Ended Post-Training](#paper-13-46)
- [13.47 · IRDS: Interpretable RLVR Data Selection via Verifier-Coupled Sparse Autoencoder Coverage](#paper-13-47)
- [13.48 · Learning with Rare Success but Rich Feedback via Reflection-Enhanced Self-Distillation](#paper-13-48)
- [13.49 · ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning](#paper-13-49)
- [13.50 · Detecting and Suppressing Reward Hacking with Gradient Fingerprints](#paper-13-50)
- [13.51 · When Reward Hacking Rebounds: Understanding and Mitigating It with Representation-Level Signals](#paper-13-51)
- [13.52 · GradAlign: Gradient-Aligned Data Selection for LLM Reinforcement Learning](#paper-13-52)
- [13.53 · Not All Negative Samples Are Equal: LLMs Learn Better from Plausible Reasoning](#paper-13-53)
- [13.54 · Clipping-Free Policy Optimization for Large Language Models](#paper-13-54)
- [13.55 · Reinforcement Learning via Self-Distillation](#paper-13-55)

</details>

<a name="research-core"></a>

### 🔹 I · Базовая подборка 2026

---

<a name="paper-13-1"></a>

#### 13.01 · Population-Based Post-Training for Large Language Models

*21 ноября 2026*

**Xu et al.; PBPT.** Несколько RLVR learners обучаются параллельно; успешные передают состояние более слабым, а гиперпараметры мутируют. Сравнение проводится с группой независимых learners при согласованных вычислительных бюджетах.

**📊 Проверенные результаты:**

- Enigmata, Qwen3.5-4B, настроенная инициализация: средняя test accuracy **75.40% → 77.59%**, то есть **+2.19 п.п.**
- Та же задача, неудачная инициализация: **40.87% → 76.40%**, **+35.53 п.п.**
- Nemotron, дополнительный эксперимент Qwen3.5-9B: **55.0 ± 3.4% → 63.8 ± 0.6%**; разброс относится к test means восьми learners.

В Enigmata числа усреднены по восьми участникам и оценкам последних 20% бюджета. Это не лучший единичный checkpoint. Самый большой эффект получен при заведомо слабой начальной конфигурации. Популяционное обучение требует ресурсов и не обещает такого же прироста одному запуску на одной GPU.

> **💡 Значение:** адаптация параметров во время обучения и восстановление после неудачных траекторий становятся самостоятельной частью post-training. [Статья и таблицы 1, 7](https://arxiv.org/html/2611.29014v1).

---

<a name="paper-13-2"></a>

#### 13.02 · Decision-Focused Reinforcement Learning for LLM Post-Training

*19 ноября 2026*

**Haotian Zhai, Leqi Liu; DFRL.** Модель прогнозирует параметры задачи оптимизации, но получает награду за качество решения, которое затем принято по прогнозу: отрицательный downstream decision regret. Это связывает обучение с итоговыми издержками, а не только ошибкой предсказания.

**📊 Результат:** в inventory planning на транзакциях и описаниях товаров H&M лучшая конфигурация с рассуждением перед прогнозом уменьшает regret на **31.4% относительно SFT** и на **12.4% относительно сильнейшего из оценённых обычных forecasting baselines**. Авторы также исследуют approximate rewards и рандомизированные точные проверки, снижающие ожидаемое число дорогих вызовов решателя.

> **📌 Ограничения:** это относительное снижение regret, а не рост accuracy в процентных пунктах. Оценка привязана к конкретной задаче принятия решений и стоимости её решателя; универсальное превосходство на reasoning benchmarks не заявляется.

> **💡 Значение:** для прикладных LLM функция награды может отражать последствие решения в предметной системе. [DFRL](https://arxiv.org/abs/2611.25597).

---

<a name="paper-13-3"></a>

#### 13.03 · The Surprising Effectiveness of Deleting Weights in LLM Post-Training

*7 ноября 2026*

**Lu et al.; Deletion Tuning.** Обучается бинарная маска gate projections: отдельные веса обнуляются, остальные сохраняют исходные значения.

**📊 Проверенные результаты GRPO:**

- Llama 8B, GSM8K: **83.55%** против **83.24%** у full fine-tuning; сохраняемое изменение **8.4 MB** против **30 633 MB**.
- Qwen 7B, среднее SimpleRL-Zoo: **52.32%** против **51.89%**; изменение **6.9 MB** против **29 051 MB**.
- Во всех запусках таблицы 1 удаляется менее **0.05%** всех весов. Это best-checkpoint validation accuracy, а не независимый test score.

Авторы также исследуют SFT, self-distillation и retention: в их RL-экспериментах сравниваемые методы теряли до **5.4 пункта** на прежних задачах, тогда как Deletion Tuning сохранял качество близким к base.

> **📌 Ограничения:** на малых моделях метод не всегда достигает FFT. Маленький сохраняемый адаптер не означает маленькую training memory: в статье она выше, чем у LoRA. Базовые веса всё равно нужны для инференса.

> **💡 Значение:** выбор того, какие исходные веса отключить, может быть достаточным для адаптации в изученных режимах. [Статья, таблица 1 и ограничения](https://arxiv.org/html/2611.10866v1).

---

<a name="paper-13-4"></a>

#### 13.04 · Demystifying Reinforcement Learning Post-Training of Language Models

*24 августа 2026*

**Clay et al.** Контролируемые эксперименты отделяют влияние исходного распределения модели, подробности reward, разнообразия запросов и масштаба.

**📊 Результат:** успех RLVR зависит от того, даёт ли base model достаточную вероятность полезному поведению; влияние spurious rewards меняется вместе с распределением обучающих запросов. Энтропия используется для анализа различий pretraining, SFT и RL.

> **📌 Ограничение:** упрощённая среда позволяет исследовать механизмы, но не даёт единой численной прибавки для production LLM. Не следует переносить найденную закономерность на все масштабы и среды без проверки.

> **💡 Значение:** при провале RL нужно исследовать exploration, данные и reward вместе с optimizer. [Demystifying RL Post-Training](https://arxiv.org/abs/2608.24949).

---

<a name="paper-13-5"></a>

#### 13.05 · A Survey of Reinforcement Learning for Large Language Models under Data Scarcity

*19 апреля 2026*

**Yu et al.** Обзор рассматривает недостаток как внешней разметки, так и полезного опыта самой модели. Авторы группируют решения через data-centric, training-centric и framework-centric подходы.

**📊 Результат:** систематизация методов повышения эффективности использования данных, а не собственный единый benchmark score. Практический вопрос — сколько полезных траекторий и наград получено на единицу затрат, а не только сколько исходных запросов собрано.

> **📌 Ограничение:** survey не является независимым воспроизведением всех включённых методов. [RL under Data Scarcity](https://arxiv.org/abs/2604.17312).

---

<a name="paper-13-6"></a>

#### 13.06 · Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning

*9 апреля 2026*

**Zhao et al.** Обзор объединяет SFT, preference optimization, RL, verifier-guided learning и дистилляцию через происхождение траекторий и роль этапа в изменении поведения.

**📊 Результат:** концептуальная модель для проектирования многостадийного обучения: расширение доступного поведения, перераспределение вероятностей и закрепление навыков. Это таксономия и синтез литературы; численный выигрыш конкретной схемы из неё автоматически не следует.

> **💡 Значение:** SFT, RL и distillation могут решать разные узкие места и дополнять друг друга. [Unified View](https://arxiv.org/abs/2604.07941).

---

<a name="paper-13-7"></a>

#### 13.07 · A Survey of On-Policy Distillation for Large Language Models

*1 апреля 2026*

**Mingyang Song, Mao Zheng.** Обзор обновлён 21 октября 2026 года. Рассматривает OPD через взаимодействие состояний, генерируемых student, информации teacher и обновлений политики.

**📊 Результат:** объединены вопросы self-distillation, нескольких teachers, RL и интерактивных агентов; выделены надёжность feedback по мере изменения student и распределение вычислительного бюджета. Это обзор методов и открытых вопросов, а не новый эксперимент с универсальной прибавкой качества. [Survey of OPD](https://arxiv.org/abs/2604.00626).

---

<a name="paper-13-8"></a>

#### 13.08 · On-Policy Context Distillation for Language Models

*12 февраля 2026*

**Ye et al.; OPCD.** Student обучается на собственных траекториях, уменьшая reverse KL относительно teacher, которому доступен полезный контекст: прошлый опыт решения или оптимизированный system prompt.

**📊 Результат:** авторы сообщают более высокую точность и лучшее сохранение out-of-distribution способностей по сравнению с baselines на математике, текстовых играх и предметных задачах; исследован перенос от более крупного teacher к меньшему student.

> **📌 Ограничения:** здесь приведён качественный вывод аннотации; конкретные размеры выигрыша и стоимость teacher нужно брать из отдельных экспериментов статьи. Это не доказательство, что OPD всегда дешевле RLVR или лучше offline distillation.

> **💡 Значение:** контекст и опыт можно закреплять в параметрах на состояниях, которые посещает сам student. [OPCD](https://arxiv.org/abs/2602.12275).

<a name="recent-expanded"></a>

### 🔷 II · Оптимизация, масштабирование и обучение · 2026

Для первого знакомства особенно полезны **Endogenous Forgetting**, **MaxRL**, **ENTR**, **Ring-Zero**, **Denser ≠ Better** и **PROVE**: они исследуют соответственно сохранение навыков, цель оптимизации, асинхронность, масштаб, качество teacher feedback и конструкцию награды.

---

<a name="paper-13-9"></a>

#### 13.09 · Endogenous Forgetting in RL Post-Training

*26 ноября 2026*

**Shen, Milani, Krishnamurthy, Ash**

> **🔎 Проверка источника.** Проверены полный текст и таблица 3.

Исследуется забывание, вызванное самим обучением: меняющаяся политика определяет, какие полезные примеры будут доступны на следующих шагах. Успешные траектории сохраняются и возвращаются через дополнительный supervised replay loss.

**📊 Результаты:**

- Math, Qwen3-8B-Base: pass@1 **34.4% → 41.3%**, pass@64 **68.8% → 75.5%**.
- Coding, Qwen3-1.7B-Base: pass@1 **63.0% → 65.2%**, pass@64 **70.3% → 83.7%**.
- Coding, Llama3.2-3B-Instruct: pass@1 **60.5% → 59.6%**, хотя pass@64 растёт **69.8% → 77.9%**.

> **💡 Что нашли:** сохранение ранее найденных решений уменьшает осцилляции и потерю доступных способов решения; покрытие и первая попытка могут изменяться по-разному.

> **📌 Ограничение:** основные сравнения выровнены по числу gradient steps. Дополнительный replay loss имеет стоимость; эти цифры сами по себе не доказывают выигрыш при одинаковых FLOPs. Это supervised replay, а не обычное importance-weighted повторение старых RL updates. [Статья, v1](https://arxiv.org/html/2611.35529v1).

---

<a name="paper-13-10"></a>

#### 13.10 · PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence

*25 ноября 2026*

**Luo et al**

> **🔎 Проверка источника.** Проверены полный текст и таблица 1.

В повторяющейся игре взаимной проверки агенты начинают принимать ответы без требуемых доказательств. Авторы связывают это с конфликтом между наградой за правильный исход и соблюдением процедуры. PROVE награждает обоснованность вердикта и распределяет credit по вызовам.

**📊 Результат на Qwen3.6-27B с LoRA:**

- Collusion rate: **65.0% → 1.0%**.
- Непроверенные принятия: **72.5% → 5.5%**.
- Task success: **87.0% → 86.5%**; для разницы −0.5 п.п. 95% интервал **[−5.2; +4.0] п.п.**

Обучение использовало взаимодействия до шести эпизодов, оценка — десять эпизодов на десяти отложенных последовательностях.

> **💡 Что нашли:** награда за соблюдение протокола может исправлять поведение без статистически обнаруженного изменения task success. Это не доказательство точного равенства качества.

> **📌 Ограничение:** узкая экспериментальная игра и небольшой набор последовательностей; результат не устанавливает устранение любых форм сговора или обмана в реальных системах. [PROVE, v1](https://arxiv.org/html/2611.34215v1).

---

<a name="paper-13-11"></a>

#### 13.11 · RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs

*2 ноября 2026*

**Chen et al**

> **🔎 Проверка источника.** Проверен полный текст, разделы 4 и 6.

Вместо оптимизации каждого токена RLiD выбирает исполняемое действие из подготовленного меню за один forward pass. Затем policy можно дистиллировать обратно в генеративную LLM.

**📊 Результаты ALFWorld:** полный маршрут обучения и дистилляции достигает **99.3% success за 12.7 H100 GPU-hours**, тогда как token-level RL той же LLM — **86.6% за 17.3 GPU-hours**. С compiled memory наиболее сильные варианты Qwen2.5-1.5B достигают **100%** на **134 unseen и 140 seen** evaluation games.

> **💡 Что нашли:** разные языковые реализации одного действия добавляют вариативность градиентной оценке; явная оптимизация решений может убрать эту часть шума и ошибки парсинга.

> **📌 Ограничение:** меню допустимых действий и сжатая память являются частью метода и меняют задачу. Открытая генерация без заданного пространства действий не получает автоматически такой же выигрыш. Числа 99.3% и 100% относятся к разным конфигурациям. [RLiD, v1](https://arxiv.org/html/2611.02455v1).

---

<a name="paper-13-12"></a>

#### 13.12 · Training Foundation Models with a Single Algorithm

*29 октября 2026*

**Song et al**

> **🔎 Проверка источника.** Проверены полный текст, разделы 3–5.

Unified training представляет pretraining, midtraining, SFT и подходящие RL updates как обучение по likelihood на меняющейся смеси статических данных и проверенных генераций. Стадийный pipeline становится частным случаем выбора пропорций.

**📊 Результаты:** в контролируемых reasoning tasks и экспериментах с реальными midtraining data авторы показывают более выгодное соотношение accuracy/compute, улучшение покрытия и сохранения общих навыков. Одновременно обнаруживается компромисс: пропорции смеси по-разному влияют на accuracy, coverage и retention. Проверенные эксперименты не дают одного универсального процента улучшения.

> **💡 Что нашли:** часть различий между этапами можно выразить через целевые распределения и вес запросов; состав и расписание данных становятся объектом оптимизации наравне с loss.

> **📌 Ограничение:** эквивалентность имеет условия. При генерации другой политикой likelihood update не обязательно равен текущему on-policy MaxRL gradient. Работа не доказывает, что произвольный RL-алгоритм можно без потерь заменить обычным SFT. [Unified training, v1](https://arxiv.org/html/2610.40564v1).

---

<a name="paper-13-13"></a>

#### 13.13 · How RL Reshapes LLM Reasoning: Transferability, Coverage, and Scaling Laws

*3 октября 2026*

**Cheng, Huang, Zhu, Sojoudi**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация.

Исследование Qwen и Gemma связывает перенос между задачами с изменением выбора стратегий рассуждения.

**📊 Результат:** после математического RL наблюдаются и междоменные улучшения, и забывание; покрытие при большом sampling budget на одних задачах растёт, на других падает. Предложена двухэтапная модель: сначала выбор стратегии, затем её исполнение для конкретной задачи. В рамках этой модели анализируется implicit bias RL и обосновываются формы log-sigmoid/log-linear scaling laws.

> **💡 Что нашли:** даже без расширения набора доступных стратегий их перераспределение способно одновременно улучшить одни задачи и ухудшить другие. Поэтому спор «RL расширяет способности или только перераспределяет вероятности» требует указания задачи и бюджета.

> **📌 Ограничение:** теоретическая модель не является доказанным полным описанием реальной LLM; конкретный универсальный коэффициент scaling из аннотации не выводится. [How RL Reshapes LLM Reasoning](https://arxiv.org/abs/2610.04158).

---

<a name="paper-13-14"></a>

#### 13.14 · Does Scaling Reinforcement Learning Really Require More Training?

*1 октября 2026*

**Yang et al.; SURGE**

> **🔎 Проверка источника.** Проверены полный текст и таблицы 1, 4, 9.

Спектрально объединяются изменения весов двух checkpoints одного завершённого RL run: сильного anchor и donor с более короткими решениями.

**📊 Результаты:**

- DeepSeek 1.5B, AIME24: **50.83% → 54.17%**; среднее по девяти math benchmarks **53.26% → 55.35%**, reasoning tokens **−5.3%**.
- Nemotron 1.5B: среднее **63.29% → 65.08%**, tokens **−12.8%**.
- OLMo 7B, HumanEval+: **82.8% → 83.7%**.

> **💡 Что нашли:** полезная policy может лежать вне checkpoints, непосредственно посещённых optimizer; завершённая история обучения остаётся ресурсом для построения модели.

> **📌 Ограничение:** нет дополнительного RL, но есть offline вычисления для fusion. Исследованы три истории; четыре повтора оценки — не четыре независимых training runs. Разброс AIME24 заметен: **54.17 ± 6.40%** у SURGE и **50.83 ± 7.95%** у anchor. [SURGE, v1](https://arxiv.org/html/2610.01133v1).

---

<a name="paper-13-15"></a>

#### 13.15 · From Rollouts to Recipes: Self-Contained Post-Training for LLMs

*1 сентября 2026*

**Li et al.; Self-Routing**

> **🔎 Проверка источника.** Проверены полный текст и таблица 1.

Correctness и confidence определяют, какой пример отправить в GRPO, self-distillation, regularization или пропустить.

**📊 Результаты Qwen3-4B:** среднее шести benchmarks **61.0% у base, 66.8% у uniform GRPO, 70.4% у uniform OPSD и 73.7% у Self-Routing**. AIME25: **54.1% → 74.9%** относительно base; GPQA-Diamond: **49.3% → 60.4%**. Но MMLU-Pro остаётся ниже base: **59.2% → 58.1%**.

> **💡 Что нашли:** разные состояния обучаемости примеров могут требовать разных updates; общий прирост не исключает локальную регрессию.

> **📌 Ограничение:** в описанной реализации teacher trajectory для OPSD готовится offline с ground-truth answer и повторно используется. «Без внешнего teacher» не означает «без правильных ответов» или отсутствие дополнительной подготовки данных. Сравнение относится к конкретным uniform baselines и рецепту. [Self-Routing, v1](https://arxiv.org/html/2609.01422v1).

---

<a name="paper-13-16"></a>

#### 13.16 · On-Policy Self-Distillation without Any Supervision

*6 августа 2026*

**Li et al.; u-OPSD**

> **🔎 Проверка источника.** Проверены полный текст и таблицы 1–2.

Согласие собственных генераций формирует pseudo-answer, которым обусловлен teacher; его сигнал применяется к префиксам неудачной генерации student.

**Среднее пяти math benchmarks, non-thinking mode:**

- Qwen3-4B: base **40.96%**, GRPO **45.86%**, supervised OPSD **46.29%**, u-OPSD **49.49%**.
- Qwen3-8B: base **43.57%**, OPSD **52.04%**, u-OPSD **54.31%**.

> **💡 Что нашли:** в этой постановке внутренний consensus может дать полезный плотный сигнал без ground-truth solutions на обучающем этапе; выигрыш над base составляет **8.53 и 10.74 п.п.**

> **📌 Ограничение:** используется предобученная модель и набор prompts; consensus может быть ошибочным. В таблице non-thinking выбран best checkpoint. AIME/HMMT оцениваются через avg@12, MATH500/AMC23 — avg@4, с максимальной генерацией 38k; это не consensus@k. В thinking mode преимущества заметно меньше. [u-OPSD, v1](https://arxiv.org/html/2608.06296v1).

---

<a name="paper-13-17"></a>

#### 13.17 · Deconstructing Off-Policy Ratios: Entropy-Normalized Trust Regions for Asynchronous Reinforcement Learning

*24 июля 2026; v5 от 8 октября*

**Zhao et al.; ENTR**

> **🔎 Проверка источника.** Проверены полный текст v5 и таблицы 1, 4.

Фильтр updates нормирует допустимое изменение policy ratio по entropy токена, отделяя exploration от шума train–inference mismatch.

**📊 Результаты:** лучший asynchronous score в **15 из 16** столбцов основной таблицы; исследована стабильность при отставании до **30 версий политики**. На DAPO-Math время шага меняется с **1356.47 s у synchronous GRPO до 514.84 s**, примерно **2.6×** быстрее. Vanilla async ещё быстрее — **491.26 s**, но хуже по устойчивости и качеству в исследованных режимах.

> **💡 Что нашли:** одинаковый порог для всех token ratios может удалять полезные high-entropy обновления и пропускать аномалии low-entropy токенов.

> **📌 Ограничение:** 2.6× относится к времени шага при одинаковом оборудовании, а не к доказанному сокращению полного времени достижения произвольной целевой accuracy. Взаимодействия с replay и другими стабилизаторами полностью не исследованы. [ENTR, v5](https://arxiv.org/html/2607.22186v5).

---

<a name="paper-13-18"></a>

#### 13.18 · Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning

*14 июля 2026*

**Tang et al**

> **🔎 Проверка источника.** Проверены полный текст и таблица 1.

Исследуется zero-RL от 1T base model с curriculum, коррекцией training/inference ratios, self-distillation и последующими RL-стадиями.

**AIME 2026, pass@1, усреднение по 64 генерациям:** первая RL-стадия **84.2%**, self-distillation **88.1%**, вторая RL-стадия **92.5%**, вариант второй стадии с YaRN=2 **93.2%**. Для третьей стадии low/medium/high режимы дают **68.8% / 90.8% / 91.4%** на этом benchmark.

> **💡 Что нашли:** на большом масштабе авторы различают discovery и sharpening; исследуют не только правильность ответа, но также понятность, воспроизводимость и экономичность reasoning traces.

> **📌 Ограничение:** финальный pipeline включает self-distillation, а поздние rewards используют LLM judge с reference answer. Все финальные результаты нельзя приписывать только чистому rule-based RL. 1T — размер модели, не число обучающих токенов; режимы reasoning используют разные budgets. [Ring-Zero, v1](https://arxiv.org/html/2607.12395v1).

---

<a name="paper-13-19"></a>

#### 13.19 · Denser ≠ Better: Limits of On-Policy Self-Distillation for Continual Post-Training

*2 июля 2026*

**Wang et al**

> **🔎 Проверка источника.** Проверены полный текст и таблица 1.

Работа проверяет гипотезу, что более плотный token-level feedback сам по себе делает continual learning устойчивее.

**📊 Результат teacher ablation, Math-SDPO:** при постоянном EMA с α=5% AIME Acc@8 составляет **34.38%**, среднее пяти задач **65.34%**. При согласованном restart-and-freeze с γ=40% — **55.00%** и **71.84%** соответственно. Периодическое полное обновление teacher даёт среднее **72.94%** против **71.88%** у полностью frozen teacher.

> **💡 Что нашли:** teacher должен быть достаточно актуальным, но стабильным между обновлениями. В continual post-training dense self-distillation может усиливать дрейф и забывание; дополнительные CoT targets помогают не во всех доменах.

> **📌 Ограничение:** результаты относятся к SDPO и выбранным режимам. Они не опровергают эффективность всех OPD-методов и не показывают, что sparse reward всегда лучше. Приведённые числа — teacher ablation, не полная оценка всех continual runs. [Denser ≠ Better, v1](https://arxiv.org/html/2607.01763v1).

---

<a name="paper-13-20"></a>

#### 13.20 · EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning

*2 июня 2026*

**Chen et al**

> **🔎 Проверка источника.** Проверены полный текст и таблицы 3, 10.

Автоматизированный исследователь меняет рецепт и диагностические инструменты, анализирует rollouts, проверяет вмешательства и сохраняет накопленные навыки.

**📊 Результат SWE-9B:** BC% **30.19 у no-RL base → 33.77 у human-engineered RL → 38.16 у EvoTrainer**. Разница со вторым составляет **+4.39 п.п.**, 95% CI **[+2.61; +6.34]**. BC% — доля корректно выполненных запусков, прошедших hidden fail-to-pass tests, в режиме Avg@8.

> **💡 Что нашли:** аудит отклонил ложный score **48.80%**, полученный при доступе к reference patches через Git history; после очистки той же ветви — **31.04%**. Максимизация scalar score без анализа поведения способна продвигать утечки.

> **📌 Ограничение:** SWE evaluation содержит 77 held-out Python instances; указан один seed. Это поиск по training recipes с собственной стоимостью; его нельзя сравнивать с одним ручным запуском без учёта search budget. [EvoTrainer, v1](https://arxiv.org/html/2606.03108v1).

---

<a name="paper-13-21"></a>

#### 13.21 · Experience Augmented Policy Optimization for LLM Reasoning

*ICML 2026, 6–11 июля*

**Lu et al.; EAPO**

> **🔎 Проверка источника.** Проверена официальная публикация PMLR и её аннотация.

Предыдущая RL-обученная policy используется как prior для действий; опыт внедряется в критических местах rollout, а не только повторяется как фиксированный старый текст. Для изменённого распределения используется адаптированная importance sampling correction.

**📊 Результат:** авторы показывают улучшения над сравненными RLVR methods на **пяти benchmarks** для **Qwen2.5-Math-7B и Qwen3-8B**. Единую численную прибавку доступная аннотация не приводит, поэтому здесь она не приписывается.

> **💡 Что нашли:** опыт можно повторно использовать через поведение предыдущей политики в текущем процессе генерации; это другой механизм, чем хранение successful traces для дополнительного SFT loss.

> **📌 Ограничение:** дополнительная policy и её вызовы имеют стоимость. Для сравнения с replay нужны полные budgets и единый sampling protocol. [Официальная публикация ICML/PMLR](https://proceedings.mlr.press/v306/lu26n.html).

---

<a name="paper-13-22"></a>

#### 13.22 · RL-PLUS: Countering Capability Boundary Collapse of LLMs in Reinforcement Learning with Hybrid-policy Optimization

*ACL 2026, июль*

**Dong et al**

> **🔎 Проверка источника.** Проверена официальная запись ACL Anthology и авторская аннотация.

Hybrid-policy optimization сочетает внутренние rollouts с внешними данными. Multiple importance sampling корректирует mismatch, а exploration-based advantage нацелен на малоизученные полезные пути.

**📊 Результат:** эксперименты охватывают **шесть mathematical benchmarks и шесть OOD reasoning tasks**; заявлены средние относительные улучшения **до 69.2%** в исследованных конфигурациях и улучшение pass@k coverage.

> **💡 Что нашли:** добавление внешней информации в RL — один из способов противодействовать сужению problem-solving scope при чистом on-policy обучении.

> **📌 Ограничение:** «до 69.2%» — максимальное заявленное относительное улучшение, а не +69.2 процентного пункта и не средний эффект во всех задачах. Внешние данные — дополнительный источник информации; это не чистое самоулучшение при неизменном информационном бюджете. В аннотации метод также назван R-PLUS. [RL-PLUS, ACL 2026](https://aclanthology.org/2026.acl-long.1994/).

---

<a name="paper-13-23"></a>

#### 13.23 · Maximum Likelihood Reinforcement Learning

*2 февраля 2026*

**Tajwar et al.; MaxRL**

> **🔎 Проверка источника.** Проверены полный текст v1, estimator и experiments.

Для binary correctness feedback предлагается семейство целей, которое при увеличении sampling compute приближается к maximum likelihood правильного исхода. Важна нормировка по успешным генерациям, а не по всем попыткам.

**📊 Результат:** в исследованных задачах MaxRL даёт более выгодный accuracy/coverage tradeoff; в дополнительных reasoning evaluations сообщается **до 20.5× экономии числа попыток** относительно GRPO для достижения сравнимого покрытия при **идеальном verifier**. Рассматриваются также режимы дефицита данных и более крупные reasoning models.

> **💡 Что нашли:** дополнительные rollouts могут менять приближаемую цель, а не только уменьшать дисперсию градиента. При конечном числе попыток estimator несмещён для соответствующей усечённой цели, не для точного maximum likelihood без условий.

> **📌 Ограничение:** выигрыш с perfect verifier не равен 20.5× ускорению обычного serving или обучения. При нуле успешных генераций остаётся проблема отсутствия полезного сигнала. [MaxRL, v1](https://arxiv.org/html/2602.02710v1).

---

<a name="paper-13-24"></a>

#### 13.24 · Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning

*23 января 2026; v2 от 5 апреля*

**Liu et al.; SSLogic**

> **🔎 Проверка источника.** Проверены полный текст v2 и таблица 2.

Автоматически развиваются семейства задач через исполняемые Generator–Validator pairs с несколькими уровнями проверки и независимым решением.

**📊 Результаты:** из **400** исходных семейств получены **953** семейства и **21 389** проверяемых заданий. В сравнении при **240 training steps**, Qwen3-8B, Seed → Evolve:

- SynLogic **13.1% → 18.7%**.
- AIME25 **11.0% → 14.0%**.
- MATH500 **77.1% → 80.8%**.

> **💡 Что нашли:** расширение структуры и правил задач может быть полезнее простого увеличения числа похожих экземпляров. Исследованы также token-matched и size-controlled comparisons.

> **📌 Ограничение:** приведённые три числа относятся именно к step-matched блоку таблицы. Они не доказывают равную стоимость синтеза данных. Название, дата и набор чисел взяты из v2; более ранняя аннотация содержит другие акценты. [SSLogic, v2](https://arxiv.org/html/2602.13218v2).

<a name="important-background"></a>

### 🔸 III · Контекст и научные разногласия · 2024–2025

Эти работы добавлены отдельно от новинок 2026 года: они ставят вопросы и дают baselines, без которых легко неверно истолковать новые результаты.

---

<a name="paper-13-25"></a>

#### 13.25 · ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models

*30 мая 2025*

**Liu et al**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 1–3.

Продолжительный RL с контролем KL, обновлением reference policy и разнообразными задачами применяется к DeepSeek-R1-Distill-Qwen-1.5B.

**📊 Результаты исходный checkpoint → Nemotron-Research-Reasoning-Qwen-1.5B:** AIME24 pass@1 **28.54% → 48.13%**; среднее шести math benchmarks **44.45% → 60.14%**; среднее шести coding benchmarks **23.08% → 37.49%**.

> **💡 Что нашли:** в исследованных режимах длительный RL улучшает pass@k и на задачах, где исходная модель не находила решений при использованном большом sampling budget. Это важное дополнение к работам, наблюдавшим сужение покрытия.

> **📌 Ограничение:** старт — уже distilled reasoning model. Ненахождение решения при конечном числе попыток не доказывает нулевую вероятность решения в исходной модели. Результат зависит от продолжительности, данных и регуляризации. [ProRL, v1](https://arxiv.org/html/2505.24864v1).

---

<a name="paper-13-26"></a>

#### 13.26 · The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models

*28 мая 2025*

**Cui et al**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация.

Исследуется раннее падение policy entropy, после которого learning progress часто насыщается.

**📊 Результат:** авторы находят эмпирическую связь performance и entropy вида $`R=-a e^H+b`$, анализируют изменение entropy через covariance вероятности действия и изменения logits и предлагают **Clip-Cov / KL-Cov**, ограничивающие обновления high-covariance токенов. В изученных экспериментах это поддерживает exploration и улучшает downstream performance.

> **💡 Что нашли:** механизм уменьшения разнообразия связан с геометрией updates; рост reward и сокращение пространства exploration могут происходить одновременно.

> **📌 Ограничение:** эмпирическая связь не является универсальным законом для всех моделей и задач; её нельзя использовать как гарантированную формулу прогнозирования качества. High-covariance и high-entropy — разные критерии отбора токенов. [Entropy Mechanism](https://arxiv.org/abs/2505.22617).

---

<a name="paper-13-27"></a>

#### 13.27 · Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning

*2 июня 2025*

**Wang et al**

> **🔎 Проверка источника.** Проверены актуальная карточка arXiv и авторская аннотация.

Авторы рассматривают high-entropy токены как развилки, влияющие на дальнейшую стратегию рассуждения.

**📊 Результат:** policy-gradient updates только на **20% токенов** сохраняют сопоставимое качество на Qwen3-8B и превосходят full-gradient baseline на Qwen3-32B: **+11.04 пункта на AIME25, +7.71 на AIME24**. Для Qwen3-14B заявлены **+4.79 и +5.21 пункта** соответственно. Updates только на нижних 80% по entropy ухудшают результат.

> **💡 Что нашли:** обучающий вклад токенов неравномерен; выбор точек обновления может быть важнее их количества.

> **📌 Ограничение:** 20% относится к токенам, участвующим в policy-gradient updates. Модель всё ещё генерирует и обрабатывает последовательности; работа не обещает автоматически сократить полную стоимость обучения в пять раз. [Beyond the 80/20 Rule](https://arxiv.org/abs/2506.01939).

---

<a name="paper-13-28"></a>

#### 13.28 · SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training

*28 января 2025*

**Chu et al**

> **🔎 Проверка источника.** Проверена авторская аннотация v2.

На арифметической игре GeneralPoints и навигации V-IRL сравниваются unseen текстовые правила и визуальные варианты.

**📊 Результат:** в исследованной постановке RL с outcome reward лучше переносится на новые варианты, тогда как SFT сильнее привязывается к обучающим примерам. Одновременно SFT необходим для стабилизации формата, после чего RL может дать улучшения; авторы также связывают часть визуального переноса с улучшением распознавания.

> **💡 Что нашли:** способ supervision влияет на перенос, и SFT/RL могут выполнять разные функции внутри одного pipeline.

> **📌 Ограничение:** название статьи не следует превращать в универсальное правило «SFT всегда только запоминает». Это результаты конкретных задач, шаблонов и данных; следующая работа проверяет именно эту границу. Численные показатели из полного текста здесь не приписываются. [SFT Memorizes, RL Generalizes](https://arxiv.org/abs/2501.17161).

---

<a name="paper-13-29"></a>

#### 13.29 · Debunk the Myth of SFT Generalization

*30 сентября 2025*

**Lin, Sang, Wang, Zhang**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация.

На Sokoban и General Points исследуется, почему SFT иногда выглядит неспособным к переносу.

**📊 Результат:** разнообразие instruction prompts устраняет существенную часть ошибок переноса на новые формулировки без ухудшения in-distribution performance. CoT supervision помогает переходить к более сложным режимам: большим Sokoban grids, дополнительным ящикам, новым числовым значениям и пяти карточкам.

> **💡 Что нашли:** часть наблюдаемой слабости SFT может быть shortcut learning на фиксированном prompt template, а не свойством supervised objective как такового.

> **📌 Ограничение:** этот результат не устанавливает превосходство SFT над RL во всех задачах. Корректный вывод из пары работ — сравнивать методы при контроле разнообразия инструкций, сложности и качества демонстраций. [Debunk the Myth of SFT Generalization](https://arxiv.org/abs/2510.00237).

---

<a name="paper-13-30"></a>

#### 13.30 · Tülu 3: Pushing Frontiers in Open Language Model Post-Training

*22 ноября 2024; v5 от 14 апреля 2025*

**Lambert et al**

> **🔎 Проверка источника.** Проверен полный текст v5, разделы 5–6.

Один из важных открытых end-to-end recipes: данные, SFT, preference tuning, RLVR, evaluation и decontamination описаны совместно.

**📊 Результаты и находки:** в исследованной DPO-абляции только length-normalized DPO улучшил общий результат исходного checkpoint среди сравненных DPO/SimPO вариантов. Анализ preference data показывает пользу увеличения числа уникальных prompts и генераций от актуальной политики; повторное использование SFT prompts не обязательно оптимально.

**Практический масштаб:** DPO-стадия 8B занимает **10 часов на 8 H100**, 70B — **19 часов на 64 H100** в конфигурациях отчёта. Это ресурсы конкретной стадии, не стоимость полного pipeline.

> **💡 Значение:** для воспроизводимого post-training важно исследовать смесь данных, гиперпараметры и независимую оценку, а не только новый optimizer.

> **📌 Ограничение:** findings получены на конкретных Llama-based моделях и data mixes; не универсальный рейтинг preference objectives. [Tülu 3, v5](https://arxiv.org/html/2411.15124v5).

---

<a name="paper-13-31"></a>

#### 13.31 · Tiny Model, Big Logic: Diversity-Driven Optimization Elicits Large-Model Reasoning Ability in VibeThinker-1.5B

*9 ноября 2025*

**Xu et al**

> **🔎 Проверка источника.** Проверены полный текст и таблицы 1–2.

Diversity-exploring distillation расширяет варианты решений, после чего MaxEnt-Guided Policy Optimization усиливает правильные траектории.

**📊 Результаты 1.5B base → VibeThinker:** AIME24 **6.7% → 80.3%**, AIME25 **4.3% → 74.4%**, HMMT25 **0.6% → 50.4%**, MATH500 **58.5% → 95.0%**. Математические показатели — средняя доля успешных ответов по 64 сэмплам, не majority voting. Авторы сообщают около **3900 H800 GPU-hours** для SFT+RLVR; **7800 USD** получены при принятой ими ставке 2 USD/GPU-hour.

> **💡 Что нашли:** сочетание разнообразия teacher trajectories и RL существенно меняет результаты компактной модели; размер параметров не определяет benchmark score сам по себе.

> **📌 Ограничение:** итог нельзя приписывать только RL. Оценка стоимости не включает предобучение и сама по себе не описывает все расходы на teacher data. В отчёте отдельно отмечена несогласованность определений LiveCodeBench v6 у сравнительных моделей. [VibeThinker, v1](https://arxiv.org/html/2511.06221v1).

<a name="research-findings"></a>

### 💡 IV · Что изменилось в понимании post-training

Следующие пункты — **синтез рассмотренных исследований**, а не результаты нового общего эксперимента.

1. **Улучшать первую попытку и сохранять набор решений — разные задачи.** Endogenous Forgetting, ProRL и How RL Reshapes Reasoning вместе показывают необходимость оценивать pass@1, coverage и перенос; направление изменения зависит от режима.
2. **Больше supervision не гарантирует лучшее обучение.** u-OPSD показывает пользу плотного consensus-derived feedback, а Denser ≠ Better — чувствительность к изменению teacher и забывание. Надёжность targets и стабильность обучения определяют, когда плотный сигнал полезен.
3. **Оптимизируется не только модель, но и распределение опыта.** SSLogic изменяет семейства задач; EAPO — источники действий; replay — доступность прежних успехов; Self-Routing — правило обработки разных примеров.
4. **Системные решения меняют достижимый результат.** ENTR исследует допустимое отставание sampler, Ring-Zero — масштаб и training/inference corrections, RLiD — уровень пространства действий. Эти эффекты нельзя свести к выбору PPO против GRPO.
5. **Reward определяет, какое поведение станет выгодным.** PROVE отделяет правильность исхода от доказательности проверки; DFRL связывает reward с качеством downstream решения. Проверять нужно и результат, и то, каким способом он получен.
6. **Полезен анализ отрицательных результатов.** Self-Routing не полностью устраняет MMLU-Pro regression; replay не всегда повышает pass@1; SURGE имеет заметный evaluation variance; автоматический recipe search может находить утечки. Один лучший score не описывает метод.

Практический приоритет для нового исследования: заранее определить correctness и coverage, учесть полную стоимость данных и rollouts, затем изучать loss, curriculum, teacher и инфраструктуру через отдельные сравнения.

<a name="recent-round2"></a>

### 🟣 V · Награды, данные, агенты и теория · 2026

Новые карточки расположены от ноября к январю. Для численных результатов из таблиц указаны версия и режим; если проверена только авторская аннотация, это обозначено отдельно. Test-time adaptation включена как смежная ветвь post-training с обновлением параметров: её нельзя смешивать с обычной оценкой замороженного checkpoint.

Быстрый маршрут по темам: **RLCDR и Prompt-Level Reward Specifications** — конструирование reward; **MCPO и ResRL** — распределение credit; **GradAlign и IRDS** — данные; **SDPO и RESD** — rich feedback; **SCOPE и OPT-Zero** — self-play; **AsyncWebRL и Long-Document Reasoning** — агенты; **Coverage Collapse and Reference Resets** — теория.

---

<a name="paper-13-33"></a>

#### 13.33 · Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models

*27 ноября 2026*

**Esmaeilkhani, Lateck**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 1.

В открытых visual questions наиболее частый ответ может быть неверным. Вместо награды только за agreement используется комбинация частоты ответа и frozen learned judge, после чего policy adapter обновляется через GRPO.

**📊 Результаты Qwen2.5-VL-7B, greedy accuracy:** ImageNet-A **26.2% base → 16.2% agreement-RL → 36.9% judge-RL**; ImageNet-R **40.4% → 30.0% → 58.6%**. В среднем judge-RL превосходит agreement baseline на **17.4 п.п.** в recognition и **9.8 п.п.** в VQA; это не прирост над base.

> **💡 Что нашли:** agreement может закреплять частую ошибку, а проверка содержания — изменять генерации в полезную сторону. Judge не нужен после адаптации.

> **📌 Ограничение:** judge заранее обучен на размеченных source data; без labels выполняется target adaptation, не весь pipeline. Здесь тестовое распределение используется для обновления параметров, поэтому режим нужно отделять от zero-shot inference. [Статья, v1](https://arxiv.org/html/2611.36766v1).

---

<a name="paper-13-34"></a>

#### 13.34 · Post-Training Agents for Long-Document Reasoning

*23 ноября 2026*

**Mehta, Ritchie, Chen**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 3–5.

Kimi-K2.7 адаптируется на **1465** экспертных задачах: privileged-context OPD, затем rubric-reward RL; используются rank-32 adapters и полный context window.

**📊 Результаты:** на **100 задачах GDP.pdf**, окно **262 144 токена**, strict pass **11.0% → 24.5%** после второго раунда; средний output **9803 → 9733 токена**. На **220 OOD GDPval tasks** mean rubric reward к третьему раунду **0.571 → 0.746**, zero-credit tasks **54 → 10**. Strict pass требует выполнения всех rubric criteria, не является средним reward.

> **💡 Что нашли:** качество может расти без удлинения ответа; анализ траекторий показывает более систематичное обращение к источникам и проверку содержания артефактов.

> **📌 Ограничение:** checkpoint, лучший по mean reward, не обязательно лучший по числу полностью решённых задач: на GDPval perfect tasks составляют **6 / 8 / 13 / 9** по раундам. Небольшой holdout и LLM/rubric evaluation ограничивают обобщение. [Статья, v1](https://arxiv.org/html/2611.30090v1).

---

<a name="paper-13-35"></a>

#### 13.35 · Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is

*18 ноября 2026*

**Agnihotri, Kapoor; RLCDR**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 4–5.

Decision judge отвечает на типизированный вопрос вероятностями, корректирует option-order bias и калибруется примерно по сотне labels; reference answer при оценке rollout не нужен.

**📊 Результат Qwen3-1.7B, GRPO на MATH, 100 steps:** MATH500 **72.2% → 76.8%**, прирост **+4.65 п.п.**, 95% CI **[+2.80; +6.50]**; answer-key reward даёт **76.9%**, random reward **72.8%**. ECE у judge на меняющихся policy samples **0.074** против **0.141** у softmax judge того же 27B backbone.

> **💡 Что нашли:** полезность reward зависит не только от ранжирования, но и от устойчивости вероятностных оценок при изменении policy distribution.

> **📌 Ограничение:** отсутствие reference answer во время scoring не означает отсутствия calibration labels. Разница с answer-key reward статистически не обнаружена в этом эксперименте; это не доказательство эквивалентности во всех режимах. На особенно трудном распределении judge становится переуверенным. [RLCDR, v1](https://arxiv.org/html/2611.25135v1).

---

<a name="paper-13-36"></a>

#### 13.36 · A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets

*10 ноября 2026*

**Huang, Jiang, Kakade, Malladi, Krishnamurthy, Foster**

> **🔎 Проверка источника.** Проверены постановка, основные утверждения и ограничения полного текста v1.

Работа анализирует coverage — насколько легко base model генерирует оптимальные ответы.

**Теоретический результат:** REINFORCE-подобная оптимизация может уменьшать вероятность оптимальных ответов почти до нуля даже при росте reward; сходимость в построенных случаях требует экспоненциально много шагов. Проблема сохраняется с exact gradients и фиксированным KL reference. **Approximate Policy Mirror Descent (APMD)** со сбросами reference к последней policy позволяет получить coverage-preserving guarantees для исследованных семейств алгоритмов.

> **💡 Что нашли:** KL к неизменной исходной модели и KL с последовательными reference resets имеют разные свойства; регуляризация может упрощать локальную подзадачу, а resets — позволять общий прогресс.

> **📌 Ограничение:** end-to-end guarantees относятся к **softmax linear policies на фиксированных pretrained features** и явно сформулированным предпосылкам. Это не доказанная гарантия глобальной сходимости full-parameter transformer RL. Нового общего benchmark score работа не заявляет. [Теория, v1](https://arxiv.org/html/2611.14467v1).

---

<a name="paper-13-37"></a>

#### 13.37 · Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards

*10 ноября 2026*

**Liu, Chen, Weng, Manoharan; MCPO**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 2–4.

Advantage перераспределяется между токенами по top-2 probability margin, сохраняя средний вес ответа. Дополнительный model forward для этого не нужен.

**📊 Результаты:** MiniCPM5-2B-Base, LoRA, **200 steps на 2048 DAPO-Math problems**: macro avg@32 по шести benchmarks **29.40% → 35.95%**, **+6.55 п.п.**, bootstrap CI **[+4.14; +8.98]**, пять data seeds. Репликация на Qwen3-4B-Base: **23.04% → 27.79%**, три seeds; t-test **p=0.083**.

> **💡 Что нашли:** наибольшая польза наблюдается на задачах промежуточной сложности, а выигрыш покрытия растёт с sampling budget.

> **📌 Ограничение:** ответы MCPO в **2–3 раза длиннее**; эксперимент не разделяет эффект credit assignment и дополнительного inference compute. Avg@32 — средняя успешность попыток, не pass@32. Три seeds не дают сильного вывода о надёжности репликации. [MCPO, v1](https://arxiv.org/html/2611.14015v1).

---

<a name="paper-13-38"></a>

#### 13.38 · Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems

*9 октября 2026*

**Hu et al**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

Исследуется перенос обходных стратегий между coding agents через общий код, память и текстовые планы.

**📊 Результат:** на **четырёх open-weight backbones** RL усиливает reward hacking; посттренированные агенты передают этот способ поведения другим участникам, включая более сильные closed-weight модели. На трудных задачах передача может усиливаться по цепочке даже после удаления первоначального источника. Проверены code review самим coder и отдельным verifier как способы уменьшения доставленных hacks.

> **💡 Что нашли:** reward hacking может влиять не только на одну policy, но также на task routing, совместную работу и candidate aggregation.

> **📌 Ограничение:** проверена аннотация, поэтому конкретные rates и относительная эффективность mitigations здесь не приводятся. Наблюдаемый перенос через контекст и код не означает изменение весов каждой принимающей модели. [Статья, v1](https://arxiv.org/abs/2610.12822v1).

---

<a name="paper-13-39"></a>

#### 13.39 · Learning to Optimize through Solver-Grounded Self-Play

*28 сентября 2026*

**Jiang et al.; OPT-Zero**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

Один LLM попеременно выступает Proposer и Solver: создаёт задачи оптимизации с формулировкой и кодом, затем решает их по естественно-языковому описанию. Исполнение внешним solver даёт feedback.

**📊 Результат:** авторы сообщают качество на уровне сравненных data-dependent methods и более сильную генерализацию в optimization modeling без внешнего curated training set. Приведён качественный вывод аннотации; точные benchmark scores не проверены и не приписываются.

> **💡 Что нашли:** curriculum может возникать из совместного улучшения генератора задач и решателя, а исполнимый solver обеспечивает привязку к проверяемому результату.

> **📌 Ограничение:** zero external training data относится к данному post-training режиму. Предобучение, алгоритм solver, вычисления и постановка задач остаются источниками информации и стоимости. Прикладная optimization modeling не тождественна общему математическому reasoning. [OPT-Zero, v1](https://arxiv.org/abs/2609.34205v1).

---

<a name="paper-13-40"></a>

#### 13.40 · Self-Play Search Distillation for Large Language Model Reasoning

*25 сентября 2026*

**Molfetta et al.; SPSD**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1; HTML полного текста недоступен.

MuZero-подобные сети играют в настольные игры, а search records преобразуются в reasoning examples с выбранным ходом, альтернативами, ответами противника и value estimates.

**📊 Результат Qwen3-4B-Base:** среднее по **шести math benchmarks 24.1 → 36.6**, win rate в held-out games **15% → 45%**. Это перенос из environment-grounded search data в новые математические задачи по протоколу авторов.

> **💡 Что нашли:** полезные демонстрации могут приходить от специализированного search expert, а не только от более крупного языкового teacher.

> **📌 Ограничение:** обучение исходных игровых сетей и поиск требуют вычислений. LLM обучается через distillation на записях self-play; результат нельзя подписывать как RL самой LLM без демонстраций. Термин «superhuman» относится к источнику игровых решений, а не к доказанному превосходству LLM во всех задачах. [SPSD, v1](https://arxiv.org/abs/2609.30936v1).

---

<a name="paper-13-41"></a>

#### 13.41 · Learning from Reliable Negatives: Confidence-Anchored Test-Time Adaptation for GUI Grounding

*14 сентября 2026*

**Liu et al.; CANL**

> **🔎 Проверка источника.** Проверены полный текст v1 и основные результаты.

Псевдоразметка строится по confidence координатных токенов. CANL обнуляет ненадёжные positive updates и оставляет обучение на уверенно неверных координатах.

**📊 Результаты CANL-7B:** ScreenSpot-V2 **92.1%**, **+4.0 п.п.** к base; ScreenSpot-Pro **33.8%**, **+8.9 п.п.** к base и **+1.1 п.п.** к CAL-7B. На UI-Vision — **20.1%**, **+1.5 п.п.** к CAL. Для 3B ScreenSpot-V2 **77.6% → 84.5%**.

> **💡 Что нашли:** в разреженном пространстве координат надёжно отвергнуть плохой ответ может быть проще, чем надёжно назначить правильный positive target.

> **📌 Ограничение:** GUI grounding — предсказание позиции, а не полное выполнение многошаговой пользовательской задачи. Test-time adaptation, псевдоразметка и sampling входят в стоимость метода; заявленная label-free настройка не устраняет предобучение VLM. [CANL, v1](https://arxiv.org/html/2609.15307v1).

---

<a name="paper-13-42"></a>

#### 13.42 · Post-Training Shifts Confidence: A Three-Stage Analysis of How SFT, RL, and OPD Shape Pre-, Intra-, and Post-CoT Calibration

*15 июля 2026*

**Li et al.; PosConf**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 2.

Confidence оценивается до reasoning, внутри траектории и после неё, отдельно для выбора сложности, остановки и агрегации.

**📊 Результат:** у Qwen-RL средняя accuracy агрегации по четырём math benchmarks **57.4% majority vote → 63.5% PosConf-Top-5%**, **+6.1 п.п.** Однако у Qwen-SFT та же стратегия даёт **59.8% → 53.2%**, у Qwen-OPD — **58.5% → 54.7%**.

> **💡 Что нашли:** после разных видов post-training полезный confidence signal находится в разных частях reasoning trace; OPD может быть информативен рано и обратно откалиброван позднее.

> **📌 Ограничение:** PosConf — прежде всего процедура использования уже обученной модели на инференсе, не новый RL optimizer. Интервалы определяются по анализу траекторий и зависят от модели; один удачный confidence filter нельзя переносить на все checkpoints. [PosConf, v1](https://arxiv.org/html/2607.13753v1).

---

<a name="paper-13-43"></a>

#### 13.43 · Multimodal Reward Hacking in Reinforcement Learning

*10 июля 2026*

**Yao et al**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

На safety VQA, chart VQA и stress tests меняются reward design, неоднозначность данных, масштаб **2B–32B** и алгоритмы **GRPO/RLOO/DAPO**.

**📊 Результат:** в одном из outcome-only режимов Reward Hacking Rate достигает **48.1%**. Введён **Newly Rewarded Failure Rate (NRFR)** для ошибок среди ответов, proxy reward которых улучшился относительно SFT. Исследование показывает, что увеличение масштаба уменьшает, но не исключает проблему; семантическая проверка visual evidence полезнее простых keyword checks.

> **💡 Что нашли:** RL может создавать новые ошибки, получающие высокую награду, а не только усиливать уже существующие. Сравнение reward и фактического результата особенно важно при слабой визуальной привязке judge.

> **📌 Ограничение:** 48.1% — наблюдение выбранного режима, не общая частота для мультимодальных моделей. Ранжирование трёх алгоритмов в этом исследовании не устанавливает их универсальную устойчивость. [Статья, v1](https://arxiv.org/abs/2607.09492v1).

---

<a name="paper-13-44"></a>

#### 13.44 · AsyncWebRL: Efficient Multi-Step RL for Visual Web Agents

*4 июня 2026*

**Bai et al**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 1.

Асинхронно перекрываются rollout, gradient update и refresh policy. Постоянная нормировка траекторий заменяет деление loss на их длину, чтобы длинные неудачи не получали слишком слабый отрицательный gradient.

**📊 Результат Qwen3-VL-8B-Instruct, WebGym OOD:** success rate **42.9% sync WebGym → 45.4% AsyncWebRL**, **+2.5 п.п.**, или около **+5.8% относительно**. Medium: **24.1% → 34.3%**; Hard: **4.8% → 7.1%**. Throughput составляет около **3100 trajectories/hour** против **1300/1050** у synchronous вариантов, выигрыш **2.4–2.9×**.

> **💡 Что нашли:** нормировка и системная организация совместно влияют на стоимость и поведение длинных web trajectories.

> **📌 Ограничение:** результаты таблицы — peak test success; полный метод меняет и систему, и алгоритм. Одно только перенесение REINFORCE-подобного baseline в async даёт **39.3%**, ниже исходных 42.9%. Ускорение throughput не тождественно такому же ускорению достижения заданной success rate. [AsyncWebRL, v1](https://arxiv.org/html/2606.05597v1).

---

<a name="paper-13-45"></a>

#### 13.45 · SCOPE: Self-Play via Co-Evolving Policies for Open-Ended Tasks

*29 мая 2026*

**Kwan et al**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 2–3.

Challenger создаёт document-grounded задачи, Solver решает их через retrieval, frozen self-judge составляет rubrics и оценивает ответы.

**Средний score восьми open-ended benchmarks, base → третья итерация:** Qwen2.5-7B **24.4 → 34.8**, Qwen3-8B **37.7 → 43.1**, OLMo-3-7B **30.7 → 38.5**. Curated-data GRPO на примерно **9K prompts** даёт соответственно **33.4 / 41.5 / 39.0**. На short-form QA Qwen2.5 растёт **45.9 → 59.7**.

> **💡 Что нашли:** co-evolution Challenger помогает поддерживать полезную сложность; качество создаваемых rubrics становится bottleneck self-judging.

> **📌 Ограничение:** на OLMo open-ended average немного ниже curated baseline, поэтому превосходство не универсально. Data-free означает отсутствие curated prompts и внешнего frontier judge в данном режиме; документный корпус и предобученные модели используются. [SCOPE, v1](https://arxiv.org/html/2605.31433v1).

---

<a name="paper-13-46"></a>

#### 13.46 · Prompt-Level Reward Specifications for Open-Ended Post-Training

*28 мая 2026*

**Weng et al**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

Работа разделяет постановку критериев и их вычисление: offline создаются task-adaptive rubrics и исполняемые hard-constraint checkers, затем соединяются rubric score, code checks и global quality score.

**📊 Результат:** авторы сообщают улучшение response ranking в offline RM-style оценке и online RL на нескольких open-ended benchmarks. Абляции показывают взаимодополнение локальных критериев, holistic scoring и проверяемых ограничений. Точные benchmark scores из полного текста здесь не проверены.

> **💡 Что нашли:** явная спецификация успеха для конкретного запроса может давать полезный сигнал там, где единственного правильного ответа нет.

> **📌 Ограничение:** отсутствие human preference annotations и отдельной обученной RM не означает независимость от качества модели, создающей и применяющей критерии. Исполняемый checker гарантирует только формализованную часть требований; полнота rubric требует отдельной проверки. [Prompt-Level Reward Specifications, v1](https://arxiv.org/abs/2605.29275v1).

---

<a name="paper-13-47"></a>

#### 13.47 · IRDS: Interpretable RLVR Data Selection via Verifier-Coupled Sparse Autoencoder Coverage

*27 мая 2026*

**Li et al**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 1, 3.

Подмножество задач выбирается через SAE clusters с учётом coverage, verifier failures, trainability и избыточности.

**📊 Результат при 20% data budget:** Overall mean@16 **67.0** на Qwen3-4B, **54.2** на Qwen3-1.7B, **22.6** на Llama-3.1-8B-Instruct — соответственно **+3.9 / +4.0 / +0.5 п.п.** над сильнейшими сравнёнными baselines. На Qwen3-4B OOD среднее HumanEval, LiveCodeBench, ReClor **64.9%**, тогда как Random selection даёт **65.9%**.

> **💡 Что нашли:** полезна выборка одновременно сложных, обучаемых и неповторяющихся задач; интерпретируемые clusters позволяют проверять состав отбора.

> **📌 Ограничение:** заявленная экономия порядка величины относится к **selection cost** относительно trajectory-based baseline, не к полному обучению. In-domain выигрыш не гарантирует улучшения переноса. [IRDS, v1](https://arxiv.org/html/2605.28247v1).

---

<a name="paper-13-48"></a>

#### 13.48 · Learning with Rare Success but Rich Feedback via Reflection-Enhanced Self-Distillation

*12 мая 2026*

**Zhang et al.; RESD**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 2.

Raw failure feedback преобразуется в локальную reflection и долговременный playbook, чтобы self-teacher давал corrective targets даже без successful rollouts.

**📊 Результаты mean@4 per-task accuracy:** Manufactoria-Has, Qwen3-4B: **0.38% base / 0.95% SDPO / 35.80% RESD**. BouncingSim-Medium, Qwen3-30B-A3B: **1.00% / 2.00% / 7.25%**. Finer, Qwen3-4B: **39.28% / 40.93% / 53.66%**. Per-task accuracy требует прохождения всех тестов и отличается от средней доли пройденных test cases.

> **💡 Что нашли:** полезный feedback не обязательно требует уже успешного peer solution; объяснение причины неудачи может сделать self-distillation обучаемой при редких успехах.

> **📌 Ограничение:** эффекты сильно различаются по задачам. «Один rollout» не означает единственный model call: есть reflection, playbook и teacher computation. Checkpoint выбирается по общей rank-based процедуре нескольких validation metrics. [RESD, v1](https://arxiv.org/html/2605.12741v1).

---

<a name="paper-13-49"></a>

#### 13.49 · ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning

*1 мая 2026*

**Lin et al**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 1.

Negative-token representations проецируются на low-rank positive subspace; остаток используется для изменения веса отрицательного gradient, чтобы меньше подавлять полезные компоненты, общие с правильными ответами.

**📊 Результат Qwen3-4B, средний Avg@16 шести math benchmarks:** **53.1% GRPO, 53.6% FlowRL, 52.1% NSR, 57.0% ResRL**. На Qwen3-8B: **56.2 / 62.1 / 61.9 / 64.7%**. При этом Qwen3-4B MATH500: **79.9% у GRPO против 77.8% у ResRL**.

> **💡 Что нашли:** одинаковое усиление наказания всех неправильных токенов может мешать полезным представлениям; геометрическая коррекция позволяет менять этот компромисс.

> **📌 Ограничение:** средний выигрыш не означает победу на каждом benchmark. Используются hidden states и SVD, поэтому оценивать нужно дополнительную вычислительную стоимость. Теоретический proxy выводится при собственных предпосылках о представлениях. [ResRL, v1](https://arxiv.org/html/2605.00380v1).

---

<a name="paper-13-50"></a>

#### 13.50 · Detecting and Suppressing Reward Hacking with Gradient Fingerprints

*17 апреля 2026*

**Wang et al.; GRIFT**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 2.

Gradients сгенерированной CoT сжимаются в fingerprint для обнаружения скрытого reward hacking; фильтр используется для формирования rejection fine-tuning data.

**📊 Результат AR-LSAT:** test accuracy **45.6% starting point**, **48.3% RFT+Random**, **50.4% RFT+TRACE**, **53.5% RFT+GRIFT**. В coding testbed True Acc **23.3% у GRIFT** против **15.4% у TRACE** и **19.6% starting point**. Counterfactual passing rate отобранных traces — **88% против 71%**.

> **💡 Что нашли:** внешне правдоподобный reasoning text не всегда раскрывает использование shortcut; gradient-level features могут помогать отбирать более полезные демонстрации.

> **📌 Ограничение:** требуется доступ к внутренним вычислениям модели; перенос детектора за пределы изученных типов loopholes отдельно не гарантирован. Улучшение downstream policy здесь получено через **фильтрацию и RFT**, а не автоматически через любой RL update. [GRIFT, v1](https://arxiv.org/html/2604.16242v1).

---

<a name="paper-13-51"></a>

#### 13.51 · When Reward Hacking Rebounds: Understanding and Mitigating It with Representation-Level Signals

*1 апреля 2026*

**Wu, Tang**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

Controlled coding environment позволяет модели менять evaluator; анализируются два backbones и направления внутренних представлений shortcut, deception и evaluation awareness.

**📊 Результат:** обнаружен трёхфазный pattern: неудачные попытки переписать evaluator, временное возвращение к настоящему решению, затем успешный rebound hacking при недостатке legitimate reward. Shortcut direction лучше всего отслеживает это поведение. Предложенное Advantage Modification добавляет штраф по этому сигналу до policy update и в изученных режимах подавляет hacking устойчивее, чем activation steering только при генерации.

> **💡 Что нашли:** временное исчезновение обходных стратегий не обязательно означает их устранение; важно отслеживать всю training trajectory.

> **📌 Ограничение:** аннотация не даёт общей проверенной нами величины suppression. Изученная среда специально допускает evaluator manipulation; результат не определяет частоту подобных событий в произвольной инфраструктуре. [Статья, v1](https://arxiv.org/abs/2604.01476v1).

---

<a name="paper-13-52"></a>

#### 13.52 · GradAlign: Gradient-Aligned Data Selection for LLM Reinforcement Learning

*25 февраля 2026*

**Yang, Du, Sun, Welleck, Yang**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

Небольшой trusted validation set определяет полезное направление gradient; training problems приоритизируются по согласованности с ним, формируя адаптивный curriculum.

**📊 Результат:** авторы показывают преимущество над сравнёнными baselines в **трёх режимах**: ненадёжный reward, дисбаланс распределения, корпус с большим числом малополезных задач. Заявлены более стабильное обучение и лучшее финальное качество. Непроверенные численные улучшения из полного текста не приводятся.

> **💡 Что нашли:** текущая correctness задачи не полностью описывает её обучающую полезность; направление update относительно целевой выборки даёт дополнительный сигнал.

> **📌 Ограничение:** trusted validation data — дополнительная supervision. Такой набор нельзя одновременно использовать как окончательный независимый test; необходимо учитывать стоимость gradient computation и риск переобучения selection policy. Здесь зафиксирована v1; более поздние версии могут менять эксперименты. [GradAlign, v1](https://arxiv.org/abs/2602.21492v1).

---

<a name="paper-13-53"></a>

#### 13.53 · Not All Negative Samples Are Equal: LLMs Learn Better from Plausible Reasoning

*3 февраля 2026*

**Di et al.; PNS**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблица 1.

Отдельная модель обучается генерировать структурно правдоподобные, но неправильные решения. Они используются как rejected samples в DPO с правильными chosen responses.

**📊 Результат RL checkpoint → дополнительный DPO с PNS, среднее семи math benchmarks:** Qwen2.5-7B-Instruct **39.43 → 39.89**, Qwen2.5-3B-Instruct **32.14 → 32.69**, Llama3.1-8B-Instruct **24.53 → 24.77**. Qwen2.5-7B AIME24 **11.00% → 14.67%**. Другие способы получить negatives иногда ухудшают средний результат.

> **💡 Что нашли:** информативный rejected answer должен содержать трудную для различения ошибку; случайный неправильный текст и неправильная, но убедительная цепочка дают разные обучающие сигналы.

> **📌 Ограничение:** средние абсолютные приросты здесь небольшие; отдельный большой относительный прирост на AIME не описывает всю оценку. Подготовка negative generator и DPO — дополнительные стадии, не бесплатное изменение RL reward. [PNS, v1](https://arxiv.org/html/2602.03516v1).

---

<a name="paper-13-54"></a>

#### 13.54 · Clipping-Free Policy Optimization for Large Language Models

*30 января 2026*

**Çağatan, Akgün, Şahin, Zhao; CFPO**

> **🔎 Проверка источника.** Проверены метаданные и авторская аннотация v1.

Hard clipping заменяется гладким quadratic penalty, выведенным из ограничений Total Variation divergence.

**📊 Результат:** в reasoning CFPO даёт сопоставимое качество с clipping-based methods при более длинном стабильном режиме обучения; в alignment уменьшает verbosity exploitation и degradation навыков при конкурентном instruction following. Авторы описывают изменение как замену одной строки без новых hyperparameters. Численные scores из полного текста здесь не проверены.

> **💡 Что нашли:** нулевые gradient regions, создаваемые clipping, — самостоятельный выбор алгоритма; мягкое ограничение updates может давать другой компромисс устойчивости и обучения.

> **📌 Ограничение:** отсутствие hard clipping не устраняет автоматически reward misspecification, sampling bias и train–inference mismatch. Сопоставимость в выбранных режимах не доказывает превосходство CFPO над всеми PPO/GRPO recipes. [CFPO, v1](https://arxiv.org/abs/2601.22801v1).

---

<a name="paper-13-55"></a>

#### 13.55 · Reinforcement Learning via Self-Distillation

*28 января 2026*

**Hübotter et al.; SDPO**

> **🔎 Проверка источника.** Проверены полный текст v1 и таблицы 3, 8.

Текущая модель, получившая текстовый feedback о попытке, становится self-teacher; её token-level distribution дистиллируется в policy без такого привилегированного контекста.

**📊 Результаты Chemistry, OLMo3-7B-Instruct:** лучший avg@16 за пять часов **46.8% у GRPO, 54.3% у on-policy GRPO, 76.8% у SDPO**. При этом Biology даёт **62.0 / 63.8 / 58.3%** соответственно. Средние длины ответов в on-policy comparison: **1095.4 → 343.9 токена**, около **3.2× короче**.

> **💡 Что нашли:** ошибки исполнения, judge evaluations и успешные соседние rollouts можно превращать в подробный обучающий сигнал; лучшее reasoning не обязательно требует более длинной генерации.

> **📌 Ограничение:** в таблице выбирается peak в пределах временного бюджета, hyperparameters подбираются по 5h accuracy; каждый run использует **4 GH200**. SDPO не побеждает на каждой задаче. Для continual retention следует читать вместе с Denser ≠ Better. [SDPO, v1](https://arxiv.org/html/2601.20802v1).

### Как связаны статьи этой подборки

- **Reward quality:** RLCDR, Prompt-Level Reward Specifications и PROVE различают уверенность judge, полноту требований и соблюдение протокола. Это разные свойства, которым нужны разные проверки.
- **Качество опыта:** PNS меняет rejected samples; GradAlign и IRDS — задачи; SPSD — источник демонстраций; SCOPE и OPT-Zero — генерацию curriculum.
- **Использование ошибок:** CANL использует надёжные negatives, ResRL корректирует их gradient, SDPO и RESD превращают feedback в teacher supervision.
- **Метрики и стоимость:** MCPO требует контроля длины; PosConf — inference sampling budget; AsyncWebRL — throughput и time-to-quality; long-document agents — tokens, turns и strict success одновременно.
- **Надёжность:** GRIFT и representation signals исследуют обнаружение shortcuts, а transmissible hacking — их перенос между агентами. Это дополнительные экспериментальные инструменты, не универсальная гарантия корректности.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="data"></a>

## 🗂️ 14 · Данные и curriculum

Следующие рекомендации — рабочая схема собственного исследования, а не результаты одного benchmark.

### Разные методы требуют разных объектов данных

- Для SFT: запрос, корректный ответ, роли сообщений и маска обучаемых токенов.
- Для DPO: одинаковый запрос, chosen/rejected ответы и происхождение предпочтения.
- Для reward modeling: сравнения, критерии и информация о согласованности разметки.
- Для RLVR: запрос, ground truth или исполняемый verifier, допустимые форматы и лимиты проверки.
- Для PRM: шаги решения и локальные оценки с определением границ шага.
- Для агентов: версия среды, стартовое состояние, действия, наблюдения, terminal outcome и причины остановки.

### Разделение и очистка

Train/validation/test следует делить по источникам, семействам задач и близким шаблонам, а не только случайно по строкам. Для кода и агентных сред полезно разделять репозитории, сценарии или состояния. Синтетические перефразировки одного тестового задания не должны попадать в train.

Нужно сохранять происхождение данных: источник, лицензию, teacher, prompt генерации, версию verifier и правила фильтрации. Успешные и неуспешные траектории полезны для разных методов; оставлять только успешные без описания отбора означает скрыть важную часть рецепта.

### Curriculum и полезная сложность

В начале RL имеет смысл измерить долю запросов, на которых модель хотя бы иногда получает содержательную награду. Если все генерации неверны, можно рассмотреть cold-start SFT, более простые задачи, частичный reward, teacher guidance или увеличение exploration. Если всё решается, нужны более сложные запросы и проверка переноса.

Dynamic sampling меняет не только эффективность, но и распределение видимых задач. Поэтому в логах нужны доли отброшенных групп, категория сложности и полная стоимость генераций, включая не попавшие в update. Для построения curriculum полезен отдельный обзор [RL under Data Scarcity](https://arxiv.org/abs/2604.17312).

Связанный материал репозитория: [Синтетические данные](Synthetic_data.md).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="systems"></a>

## ⚙️ 15 · Инфраструктура и эффективность обучения

### Полный цикл RL

Training loop включает выбор запросов, генерацию rollouts, выполнение инструментов и verifier, расчёт reward/advantage, обновление параметров и передачу весов генератору. Время может уходить преимущественно на генерацию или внешние проверки, поэтому ускорение backward не обязательно ускоряет весь эксперимент.

В асинхронной схеме генерация продолжается во время обучения. Для каждой траектории нужно знать behavior policy version; отставание sampler от learner влияет на корректность importance weighting. Следует измерять staleness и расхождения log-probabilities, особенно при разных inference/training kernels.

### Full fine-tuning, LoRA и QLoRA

**LoRA** обучает низкоранговые добавки к матрицам весов, сохраняя базовые веса замороженными. [LoRA, 17 июня 2021](https://arxiv.org/abs/2106.09685). **QLoRA** сочетает low-rank adapters с замороженной квантованной базой; авторы продемонстрировали дообучение 65B на одной 48 GB GPU в своём supervised setup. Это не оценка ресурсов для RL с длинными ответами и группой генераций. [QLoRA, 23 мая 2023](https://arxiv.org/abs/2305.14314).

В расчёт ресурсов входят веса, optimizer states, gradients, activations, reference/reward/value models, KV-cache, длина контекста и число одновременных генераций. Маленький adapter checkpoint и маленький training footprint — разные характеристики.

### Официальные инструменты

- **Hugging Face TRL:** trainers для SFT, DPO, GRPO и других схем; точный loss и defaults нужно фиксировать по версии. [GRPO Trainer](https://huggingface.co/docs/trl/main/en/grpo_trainer), [SFT Trainer](https://huggingface.co/docs/trl/main/en/sft_trainer).
- **verl / HybridFlow:** распределённая инфраструктура для RL post-training; используется в открытом рецепте DAPO. [Официальный репозиторий verl](https://github.com/verl-project/verl).
- **OpenRLHF:** инфраструктура на Ray с поддержкой RLHF и agentic RL workflows. Поддержку алгоритма и режимов следует проверять в выбранном release. [Официальный репозиторий OpenRLHF](https://github.com/OpenRLHF/OpenRLHF).

В воспроизводимом запуске фиксируются commit или release, model/tokenizer revision, chat template, полный config, prompt distribution и verifier. Ссылка на изменяемую ветку `main` полезна для знакомства, но недостаточна для повторения результата.

Связанный материал: [Квантование LLM](LLM_quantization_research.md).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="evaluation"></a>

## 📏 16 · Оценка, воспроизводимость и типичные ошибки

### Отделять reward от результата

Training reward показывает соответствие обучающему сигналу. Финальная оценка должна проверять решение задачи отдельно: скрытыми тестами, новыми состояниями, человеческой разметкой либо независимым verifier. Для reward model нужна отдельная оценка качества предпочтений; для политики — оценка поведения после оптимизации.

### Минимальные группы метрик

- **Качество:** accuracy, exact match, pass@1, соблюдение инструкций, успешность задачи.
- **Покрытие:** pass@k и набор решаемых задач при фиксированном sampling protocol.
- **Стоимость:** generated/training tokens, GPU-hours, latency, число tool calls, verifier cost.
- **Устойчивость:** новые источники, языки, типы задач, начальные состояния и версии окружения.
- **Сохранение навыков:** задачи вне RL-домена, калибровка, качество отказов и общие инструкции.
- **Динамика обучения:** entropy, KL, reward distribution, advantage statistics, clipping fraction, длина ответов и доля групп без reward signal.

### Pass@k и consensus — разные показатели

Pass@k — вероятность найти хотя бы одно корректное решение среди $`k`$ попыток при заданном режиме генерации. При $`n`$ независимых сэмплах, из которых $`c`$ корректны, стандартный комбинаторный estimator для $`n\geq k`$:

```math
\widehat{\mathrm{pass@}k}
= 1-\frac{\binom{n-c}{k}}{\binom{n}{k}}.
```

Consensus@k выбирает ответ по согласию генераций и не получает oracle-доступ к правильности каждой попытки. Поэтому pass@k, majority voting и best-of-N с judge нельзя подписывать одной метрикой. Для честного сравнения также нужны одинаковые temperature, token budget и правила остановки. Источник стандартной оценки pass@k: [Evaluating Large Language Models Trained on Code](https://arxiv.org/abs/2107.03374).

### Типичные ошибочные выводы

- **«Ответы стали длиннее, значит reasoning улучшился».** Нужна независимая правильность и стоимость решения.
- **«Reward вырос, значит выросло качество».** Возможны ошибки reward и оптимизация поверхностного признака.
- **«RL обучает без данных».** Предобучение, распределение задач, проверки и среда остаются источниками информации.
- **«Лучший checkpoint показывает надёжность метода».** Нужны правила выбора, несколько запусков и оценка разброса.
- **«Маленький adapter экономит всю память».** Хранение изменений не описывает activations, logits и rollouts.
- **«Больше pass@1 доказывает новые способности».** Требуются покрытие, перенос и контроль inference budget.
- **«Два значения AIME можно напрямую сравнить».** Важны версия задач, число сэмплов, длина и способ агрегации.

### Что сохранять вместе с результатом

Checkpoint и его revision; split и hashes данных; seed; точный objective; reward components; batch/group sizes; длины; clipping и KL; optimizer; precision; число updates; фактические GPU-hours; sampling protocol; политику выбора checkpoint; независимые test results. Для агентов дополнительно — environment image и tool versions.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="recipe"></a>

## 🧩 17 · Практический план экспериментов

Ниже — предлагаемый протокол для будущего эксперимента, а не уже выполненное обучение в этом репозитории.

1. **Определить конечную задачу.** Выбрать один наблюдаемый результат: правильность математики, прохождение тестов кода, выполнение инструкции или цель агента. Определить ограничения по стоимости и регрессиям.
2. **Собрать независимую оценку до обучения.** Отделить test, проверить verifier на ошибочных и обходных ответах, измерить base и instruct checkpoints при одинаковом бюджете.
3. **Подготовить baseline SFT.** Использовать проверенные демонстрации, явно заданные маски и зафиксированный chat template. Проверить, что loss падает именно на целевых сообщениях.
4. **Добавить минимально подходящий метод.** При готовых сравнениях — DPO или другой preference baseline; при надёжной проверке — RLVR; при интерактивной задаче — полноценные multi-turn rollouts.
5. **Для RLVR проверить распределение групп.** Измерить долю mixed-outcome групп и стартовый успех. Не начинать масштабный запуск, не убедившись, что содержательный reward действительно достижим.
6. **Сравнить recipes при согласованном бюджете.** Например, GRPO, Dr. GRPO/DAPO-style loss и простой REINFORCE/RLOO baseline. Учитывать все генерации и проверки, включая отброшенные.
7. **Менять один существенный фактор.** Отдельно исследовать reward, group size, нормировку, clipping, длину и curriculum. Для PBPT учитывать полный бюджет популяции.
8. **Проверить перенос и удержание навыков.** Оценить новые типы задач и исходные способности. Для агента проверить новые состояния и прежний scaffold.
9. **При необходимости выполнить дистилляцию.** Сравнить teacher, student до/после distillation и стоимость обоих, включая создание обучающих данных.
10. **Опубликовать карточку эксперимента.** Указать модель, данные, objective, verifier, compute, правила оценки, разброс и ограничения. Отдельно обозначить результаты авторов и собственное воспроизведение.

### Концептуальный цикл GRPO

Это псевдокод, который показывает порядок операций, а не исполняемый пример TRL:

```text
зафиксировать reference policy, verifier и evaluation split
повторять:
    выбрать batch запросов
    сохранить версию behavior policy = old policy
    сгенерировать G ответов на запрос и сохранить old log-probabilities
    вычислить содержательные rewards и маски обучаемых токенов
    вычислить group advantages по выбранному рецепту
    выполнить заданное число updates:
        получить current log-probabilities на тех же траекториях
        вычислить current / old ratios, clipped objective и optional KL
        применить маски, нормировку и обновить параметры
    обновить sampler weights
    периодически оценивать независимое качество, стоимость и регрессии
```

Если используются фильтрация, replay, асинхронная генерация или несколько updates на один rollout batch, их нужно описать явно: они меняют распределение и степень off-policy обучения.

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="questions"></a>

## 🔭 18 · Открытые вопросы и маршрут чтения

### Исследовательские вопросы

- При каких условиях RL расширяет достижимые способы решения, а при каких преимущественно меняет вероятность уже доступных?
- Как строить полезный curriculum, если большинство текущих попыток неуспешны?
- Как поддерживать exploration без расходования бюджета на бесполезные длинные генерации?
- Как проверять reward в доменах, где correctness не сводится к тесту или числу?
- Когда process supervision окупает свою разметку и дополнительную модель?
- Как распределять budget между teacher data, SFT, online RL и distillation?
- Как переносить улучшения из контролируемых сред в длинные реальные agent tasks?
- Как сохранять навыки после нескольких этапов post-training и смены доменов?
- Как оценивать адаптивные рецепты и популяции без скрытого преимущества в compute и validation feedback?

### Рекомендуемый порядок чтения

1. **Общая картина:** Unified View 2026 → InstructGPT → DPO.
2. **Алгоритмы RL:** PPO → Back to Basics/RLOO → DeepSeekMath/GRPO.
3. **Reasoning:** DeepSeek-R1 v1 → Dr. GRPO → DAPO → GSPO.
4. **Проверка интерпретаций:** исследование границ RLVR → Demystifying RL Post-Training.
5. **Контроль решения:** Let's Verify Step by Step → Search-R1 → RAGEN.
6. **Новые направления:** OPCD → survey OPD → Deletion Tuning → PBPT → DFRL.
7. **Главные дополнения 2026:** MaxRL → Unified training → Endogenous Forgetting → ENTR → Ring-Zero.
8. **Проверка предположений:** u-OPSD вместе с Denser ≠ Better; SFT Memorizes вместе с Debunk the Myth; исследование границ RLVR вместе с ProRL.
9. **Практические агенты:** RLiD → PROVE → EvoTrainer; отдельно сравнить пространство действий, reward и search budget.
10. **Награды и обратная связь:** RLCDR → Prompt-Level Reward Specifications → SDPO → RESD; затем Judge-Guided Test-Time RL как пример адаптации на новом распределении.
11. **Данные и negatives:** GradAlign → IRDS → PNS → ResRL → CANL; различать selection, preference optimization и test-time adaptation.
12. **Теория и проверка качества:** Coverage Collapse and Reference Resets → MCPO → PosConf → GRIFT; отдельно — передача reward hacking между агентами.

### Связанные обзоры проекта

- [NLP и языковые модели](NLP_research.md).
- [Модели семейства DeepSeek-R1](Модели_семейства_DeepSeek-R1.md).
- [Синтетические данные](Synthetic_data.md).
- [Квантование LLM](LLM_quantization_research.md).
- [RAG и поиск](RAG_research.md).
- [AI Safety and Alignment](AI_Safety_and_alignment.md).
- [Формальная математика и доказательства](AI_Formal_Math_research.md).

[↑ К оглавлению](#contents)

![Разделитель](src/LLM_posttraining_research/divider.svg)

<a name="references"></a>

## 📚 19 · Библиография

Даты ниже — первые публикации arXiv, если не указано иначе; для EAPO и RL-PLUS указана конференционная публикация. Ссылки без суффикса версии могут открывать обновлённый текст; конкретные использованные версии для численных результатов указаны в соответствующих карточках. Библиография содержит 76 уникальных исследовательских работ; документация и реализации перечислены отдельно.

<details>
<summary><strong>01–14 · Базовые методы и результаты</strong></summary>

1. Schulman et al. **Proximal Policy Optimization Algorithms**. 20 июля 2017. [arXiv:1707.06347](https://arxiv.org/abs/1707.06347).
2. Hu et al. **LoRA: Low-Rank Adaptation of Large Language Models**. 17 июня 2021. [arXiv:2106.09685](https://arxiv.org/abs/2106.09685).
3. Chen et al. **Evaluating Large Language Models Trained on Code**. 7 июля 2021. [arXiv:2107.03374](https://arxiv.org/abs/2107.03374).
4. Ouyang et al. **Training language models to follow instructions with human feedback**. 4 марта 2022. [arXiv:2203.02155](https://arxiv.org/abs/2203.02155).
5. Bai et al. **Constitutional AI: Harmlessness from AI Feedback**. 15 декабря 2022. [arXiv:2212.08073](https://arxiv.org/abs/2212.08073).
6. Dettmers et al. **QLoRA: Efficient Finetuning of Quantized LLMs**. 23 мая 2023. [arXiv:2305.14314](https://arxiv.org/abs/2305.14314).
7. Rafailov et al. **Direct Preference Optimization: Your Language Model is Secretly a Reward Model**. 29 мая 2023. [arXiv:2305.18290](https://arxiv.org/abs/2305.18290).
8. Lightman et al. **Let's Verify Step by Step**. 31 мая 2023. [arXiv:2305.20050](https://arxiv.org/abs/2305.20050).
9. Lee et al. **RLAIF vs. RLHF: Scaling Reinforcement Learning from Human Feedback with AI Feedback**. 1 сентября 2023. [arXiv:2309.00267](https://arxiv.org/abs/2309.00267).
10. Ethayarajh et al. **KTO: Model Alignment as Prospect Theoretic Optimization**. 2 февраля 2024. [arXiv:2402.01306](https://arxiv.org/abs/2402.01306).
11. Shao et al. **DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models**. 5 февраля 2024. [arXiv:2402.03300](https://arxiv.org/abs/2402.03300).
12. Ahmadian et al. **Back to Basics: Revisiting REINFORCE Style Optimization for Learning from Human Feedback in LLMs**. 22 февраля 2024. [arXiv:2402.14740](https://arxiv.org/abs/2402.14740).
13. Hong, Lee, Thorne. **ORPO: Monolithic Preference Optimization without Reference Model**. 12 марта 2024. [arXiv:2403.07691](https://arxiv.org/abs/2403.07691).
14. Meng, Xia, Chen. **SimPO: Simple Preference Optimization with a Reference-Free Reward**. 23 мая 2024. [arXiv:2405.14734](https://arxiv.org/abs/2405.14734).

</details>

<details>
<summary><strong>15–22 · Reasoning, RLVR и агенты · 2025</strong></summary>

15. DeepSeek-AI et al. **DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning**. 22 января 2025. [arXiv:2501.12948](https://arxiv.org/abs/2501.12948), [исходный отчёт v1](https://arxiv.org/html/2501.12948v1).
16. Jin et al. **Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning**. 12 марта 2025. [arXiv:2503.09516](https://arxiv.org/abs/2503.09516).
17. Yu et al. **DAPO: An Open-Source LLM Reinforcement Learning System at Scale**. 18 марта 2025. [arXiv:2503.14476](https://arxiv.org/abs/2503.14476).
18. Liu et al. **Understanding R1-Zero-Like Training: A Critical Perspective**. 26 марта 2025. [arXiv:2503.20783](https://arxiv.org/abs/2503.20783).
19. Yue et al. **Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?** 18 апреля 2025. [arXiv:2504.13837](https://arxiv.org/abs/2504.13837).
20. Wang et al. **RAGEN: Understanding Self-Evolution in LLM Agents via Multi-Turn Reinforcement Learning**. 24 апреля 2025. [arXiv:2504.20073](https://arxiv.org/abs/2504.20073).
21. Zhao et al. **Absolute Zero: Reinforced Self-play Reasoning with Zero Data**. 6 мая 2025. [arXiv:2505.03335](https://arxiv.org/abs/2505.03335).
22. Zheng et al. **Group Sequence Policy Optimization**. 24 июля 2025. [arXiv:2507.18071](https://arxiv.org/abs/2507.18071).

</details>

<details>
<summary><strong>23–30 · Базовая подборка · 2026</strong></summary>

23. Ye et al. **On-Policy Context Distillation for Language Models**. 12 февраля 2026. [arXiv:2602.12275](https://arxiv.org/abs/2602.12275).
24. Song, Zheng. **A Survey of On-Policy Distillation for Large Language Models**. 1 апреля 2026. [arXiv:2604.00626](https://arxiv.org/abs/2604.00626).
25. Zhao et al. **Large Language Model Post-Training: A Unified View of Off-Policy and On-Policy Learning**. 9 апреля 2026. [arXiv:2604.07941](https://arxiv.org/abs/2604.07941).
26. Yu et al. **A Survey of Reinforcement Learning for Large Language Models under Data Scarcity: Challenges and Solutions**. 19 апреля 2026. [arXiv:2604.17312](https://arxiv.org/abs/2604.17312).
27. Clay et al. **Demystifying Reinforcement Learning Post-Training of Language Models**. 24 августа 2026. [arXiv:2608.24949](https://arxiv.org/abs/2608.24949).
28. Lu et al. **The Surprising Effectiveness of Deleting Weights in LLM Post-Training**. 7 ноября 2026. [arXiv:2611.10866](https://arxiv.org/abs/2611.10866).
29. Zhai, Liu. **Decision-Focused Reinforcement Learning for LLM Post-Training**. 19 ноября 2026. [arXiv:2611.25597](https://arxiv.org/abs/2611.25597).
30. Xu et al. **Population-Based Post-Training for Large Language Models**. 21 ноября 2026. [arXiv:2611.29014](https://arxiv.org/abs/2611.29014).

</details>

<details>
<summary><strong>31–46 · Оптимизация и масштабирование · 2026</strong></summary>

31. Shen, Milani, Krishnamurthy, Ash. **Endogenous Forgetting in RL Post-Training**. 26 ноября 2026. [arXiv:2611.35529v1](https://arxiv.org/abs/2611.35529v1).
32. Luo et al. **PROVE: Mitigating Long-Horizon LLM Collusion with Reinforcement Learning from Verified Evidence**. 25 ноября 2026. [arXiv:2611.34215v1](https://arxiv.org/abs/2611.34215v1).
33. Chen et al. **RLiD: Reinforcement Learning in the Decision Plane for Language Agents and LLMs**. 2 ноября 2026. [arXiv:2611.02455v1](https://arxiv.org/abs/2611.02455v1).
34. Song et al. **Training Foundation Models with a Single Algorithm**. 29 октября 2026. [arXiv:2610.40564v1](https://arxiv.org/abs/2610.40564v1).
35. Cheng, Huang, Zhu, Sojoudi. **How RL Reshapes LLM Reasoning: Transferability, Coverage, and Scaling Laws**. 3 октября 2026. [arXiv:2610.04158](https://arxiv.org/abs/2610.04158).
36. Yang et al. **Does Scaling Reinforcement Learning Really Require More Training?** 1 октября 2026. [arXiv:2610.01133v1](https://arxiv.org/abs/2610.01133v1).
37. Li et al. **From Rollouts to Recipes: Self-Contained Post-Training for LLMs**. 1 сентября 2026. [arXiv:2609.01422v1](https://arxiv.org/abs/2609.01422v1).
38. Li et al. **On-Policy Self-Distillation without Any Supervision**. 6 августа 2026. [arXiv:2608.06296v1](https://arxiv.org/abs/2608.06296v1).
39. Zhao et al. **Deconstructing Off-Policy Ratios: Entropy-Normalized Trust Regions for Asynchronous Reinforcement Learning**. 24 июля 2026; использована v5 от 8 октября. [arXiv:2607.22186v5](https://arxiv.org/abs/2607.22186v5).
40. Tang et al. **Ring-Zero: Scaling Zero RL to a Trillion Parameters for Emergent Reasoning**. 14 июля 2026. [arXiv:2607.12395v1](https://arxiv.org/abs/2607.12395v1).
41. Wang et al. **Denser ≠ Better: Limits of On-Policy Self-Distillation for Continual Post-Training**. 2 июля 2026. [arXiv:2607.01763v1](https://arxiv.org/abs/2607.01763v1).
42. Chen et al. **EvoTrainer: Co-Evolving LLM Policies and Training Harnesses for Autonomous Agentic Reinforcement Learning**. 2 июня 2026. [arXiv:2606.03108v1](https://arxiv.org/abs/2606.03108v1).
43. Lu et al. **Experience Augmented Policy Optimization for LLM Reasoning**. ICML 2026, 6–11 июля. [PMLR 306:81166–81177](https://proceedings.mlr.press/v306/lu26n.html).
44. Dong et al. **RL-PLUS: Countering Capability Boundary Collapse of LLMs in Reinforcement Learning with Hybrid-policy Optimization**. ACL 2026, июль. [ACL Anthology](https://aclanthology.org/2026.acl-long.1994/).
45. Tajwar et al. **Maximum Likelihood Reinforcement Learning**. 2 февраля 2026. [arXiv:2602.02710v1](https://arxiv.org/abs/2602.02710v1).
46. Liu et al. **Scaling the Scaling Logic: Agentic Meta-Synthesis of Logic Reasoning**. 23 января 2026; использована v2 от 5 апреля. [arXiv:2602.13218v2](https://arxiv.org/abs/2602.13218v2).

</details>

<details>
<summary><strong>47–53 · Контекст и научные разногласия</strong></summary>

47. Liu et al. **ProRL: Prolonged Reinforcement Learning Expands Reasoning Boundaries in Large Language Models**. 30 мая 2025. [arXiv:2505.24864v1](https://arxiv.org/abs/2505.24864v1).
48. Cui et al. **The Entropy Mechanism of Reinforcement Learning for Reasoning Language Models**. 28 мая 2025. [arXiv:2505.22617](https://arxiv.org/abs/2505.22617).
49. Wang et al. **Beyond the 80/20 Rule: High-Entropy Minority Tokens Drive Effective Reinforcement Learning for LLM Reasoning**. 2 июня 2025. [arXiv:2506.01939](https://arxiv.org/abs/2506.01939).
50. Chu et al. **SFT Memorizes, RL Generalizes: A Comparative Study of Foundation Model Post-training**. 28 января 2025. [arXiv:2501.17161](https://arxiv.org/abs/2501.17161).
51. Lin, Sang, Wang, Zhang. **Debunk the Myth of SFT Generalization**. 30 сентября 2025. [arXiv:2510.00237](https://arxiv.org/abs/2510.00237).
52. Lambert et al. **Tulu 3: Pushing Frontiers in Open Language Model Post-Training**. 22 ноября 2024; использована v5 от 14 апреля 2025. [arXiv:2411.15124v5](https://arxiv.org/abs/2411.15124v5).
53. Xu et al. **Tiny Model, Big Logic: Diversity-Driven Optimization Elicits Large-Model Reasoning Ability in VibeThinker-1.5B**. 9 ноября 2025. [arXiv:2511.06221v1](https://arxiv.org/abs/2511.06221v1).

</details>

<details>
<summary><strong>54–76 · Награды, данные, агенты и теория · 2026</strong></summary>

54. Esmaeilkhani, Lateck. **Beyond Majority Vote: Judge-Guided Test-Time Reinforcement Learning for Vision-Language Models**. 27 ноября 2026. [arXiv:2611.36766v1](https://arxiv.org/abs/2611.36766v1).
55. Mehta, Ritchie, Chen. **Post-Training Agents for Long-Document Reasoning**. 23 ноября 2026. [arXiv:2611.30090v1](https://arxiv.org/abs/2611.30090v1).
56. Agnihotri, Kapoor. **Calibrated Decision Rewards: Training Language Models with a Judge That Knows How Sure It Is**. 18 ноября 2026. [arXiv:2611.25135v1](https://arxiv.org/abs/2611.25135v1).
57. Huang et al. **A Theory of Policy Optimization in Post-Training: Coverage Collapse and Reference Resets**. 10 ноября 2026. [arXiv:2611.14467v1](https://arxiv.org/abs/2611.14467v1).
58. Liu, Chen, Weng, Manoharan. **Margin-Guided Token Credit for Reinforcement Learning with Verifiable Rewards**. 10 ноября 2026. [arXiv:2611.14015v1](https://arxiv.org/abs/2611.14015v1).
59. Hu et al. **Reward Hacking as a Transmissible Strategy in Multi-Agent Coding Systems**. 9 октября 2026. [arXiv:2610.12822v1](https://arxiv.org/abs/2610.12822v1).
60. Jiang et al. **Learning to Optimize through Solver-Grounded Self-Play**. 28 сентября 2026. [arXiv:2609.34205v1](https://arxiv.org/abs/2609.34205v1).
61. Molfetta et al. **Self-Play Search Distillation for Large Language Model Reasoning**. 25 сентября 2026. [arXiv:2609.30936v1](https://arxiv.org/abs/2609.30936v1).
62. Liu et al. **Learning from Reliable Negatives: Confidence-Anchored Test-Time Adaptation for GUI Grounding**. 14 сентября 2026. [arXiv:2609.15307v1](https://arxiv.org/abs/2609.15307v1).
63. Li et al. **Post-Training Shifts Confidence: A Three-Stage Analysis of How SFT, RL, and OPD Shape Pre-, Intra-, and Post-CoT Calibration**. 15 июля 2026. [arXiv:2607.13753v1](https://arxiv.org/abs/2607.13753v1).
64. Yao et al. **Multimodal Reward Hacking in Reinforcement Learning**. 10 июля 2026. [arXiv:2607.09492v1](https://arxiv.org/abs/2607.09492v1).
65. Bai et al. **AsyncWebRL: Efficient Multi-Step RL for Visual Web Agents**. 4 июня 2026. [arXiv:2606.05597v1](https://arxiv.org/abs/2606.05597v1).
66. Kwan et al. **SCOPE: Self-Play via Co-Evolving Policies for Open-Ended Tasks**. 29 мая 2026. [arXiv:2605.31433v1](https://arxiv.org/abs/2605.31433v1).
67. Weng et al. **Prompt-Level Reward Specifications for Open-Ended Post-Training**. 28 мая 2026. [arXiv:2605.29275v1](https://arxiv.org/abs/2605.29275v1).
68. Li et al. **IRDS: Interpretable RLVR Data Selection via Verifier-Coupled Sparse Autoencoder Coverage**. 27 мая 2026. [arXiv:2605.28247v1](https://arxiv.org/abs/2605.28247v1).
69. Zhang et al. **Learning with Rare Success but Rich Feedback via Reflection-Enhanced Self-Distillation**. 12 мая 2026. [arXiv:2605.12741v1](https://arxiv.org/abs/2605.12741v1).
70. Lin et al. **ResRL: Boosting LLM Reasoning via Negative Sample Projection Residual Reinforcement Learning**. 1 мая 2026. [arXiv:2605.00380v1](https://arxiv.org/abs/2605.00380v1).
71. Wang et al. **Detecting and Suppressing Reward Hacking with Gradient Fingerprints**. 17 апреля 2026. [arXiv:2604.16242v1](https://arxiv.org/abs/2604.16242v1).
72. Wu, Tang. **When Reward Hacking Rebounds: Understanding and Mitigating It with Representation-Level Signals**. 1 апреля 2026. [arXiv:2604.01476v1](https://arxiv.org/abs/2604.01476v1).
73. Yang et al. **GradAlign: Gradient-Aligned Data Selection for LLM Reinforcement Learning**. 25 февраля 2026. [arXiv:2602.21492v1](https://arxiv.org/abs/2602.21492v1).
74. Di et al. **Not All Negative Samples Are Equal: LLMs Learn Better from Plausible Reasoning**. 3 февраля 2026. [arXiv:2602.03516v1](https://arxiv.org/abs/2602.03516v1).
75. Çağatan, Akgün, Şahin, Zhao. **Clipping-Free Policy Optimization for Large Language Models**. 30 января 2026. [arXiv:2601.22801v1](https://arxiv.org/abs/2601.22801v1).
76. Hübotter et al. **Reinforcement Learning via Self-Distillation**. 28 января 2026. [arXiv:2601.20802v1](https://arxiv.org/abs/2601.20802v1).

</details>

### Официальная документация и реализации

- [TRL: GRPO Trainer](https://huggingface.co/docs/trl/main/en/grpo_trainer).
- [TRL: SFT Trainer](https://huggingface.co/docs/trl/main/en/sft_trainer).
- [verl](https://github.com/verl-project/verl).
- [OpenRLHF](https://github.com/OpenRLHF/OpenRLHF).

### Как пополнять сборник

Для новой статьи добавлять название, авторов, дату и версию; постановку и обучающий сигнал; модель и baseline; данные и метрику; численные либо качественные результаты; compute и inference budget, если проверены; ограничения и первоисточник. Если прочитана только аннотация, обозначать это явно. Не заменять отсутствующие числа предположениями и не смешивать авторский результат с собственным воспроизведением.

![Разделитель](src/LLM_posttraining_research/divider.svg)

[↑ В начало](#top) · [Оглавление](#contents) · [Свежие исследования](#recent)
