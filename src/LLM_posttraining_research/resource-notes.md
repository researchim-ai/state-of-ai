# Каталог сред и датасетов · Проверка источников

**Проверено 2 декабря 2026 · [Каталог](../../LLM_posttraining_research.md#training-resources) · [117 записей JSON](resources.json)**

## Охват

Каталог E01–E33 / D01–D64 / I01–I10 / B01–B10 добавлен к основному сборнику. Для каждой позиции открыта официальная страница проекта или dataset card; ссылки с переездами заменены на найденный canonical URL. Наличие страницы не подтверждает доступность всех файлов, работоспособность зависимостей или пригодность набора для конкретного production use.

Назначение и формат описаны кратко по метаданным и официальным описаниям; отдельные README-фрагменты просмотрены выборочно. Полного аудита содержимого 117 ресурсов, лицензий, всех splits и всех связанных статей не было. Никакие datasets, models или environments не устанавливались и не запускались. `download_tested`, `execution_tested`, `license_audited` в реестре везде `false`.

«Популярные» не используется как количественный рейтинг: включены базовые ресурсы, известные открытые training recipes и специализированные исследовательские наборы. Downloads, stars и число downstream models не сопоставлялись. Ресурсы пересекаются и не представляют 117 независимых источников данных.

## Подтверждённые примеры использования

- [Zephyr model card](https://huggingface.co/HuggingFaceH4/zephyr-7b-beta): UltraChat для SFT, UltraFeedback и TRL для preference alignment. Это подтверждает конкретный опубликованный recipe, а не превосходство этих данных во всех задачах.
- [Tülu 3 SFT card](https://huggingface.co/datasets/allenai/tulu-3-sft-mixture): состав смеси и использование в Tülu 3; в карточке также указаны разные лицензии и non-commercial компоненты.
- [SWE-Gym README](https://github.com/SWE-Gym/SWE-Gym): обучение software engineering agents и verifiers, исполняемые задачи, test verification. Авторы отдельно указывают git shortcut и необходимость cleanup против reward hacking.
- [AppWorld README](https://github.com/StonyBrookNLP/appworld): train предназначен для обучения/RL и demonstrations, dev — tuning, test_normal/test_challenge — для итоговой оценки. Не показывать test ground truth агенту.
- [AgentGym-RL](https://github.com/WooooDyy/AgentGym-RL): пример agent RL training stack. Это не лицензирует произвольное смешивание всех исходных benchmark задач в train.
- [Harbor README](https://github.com/harbor-framework/harbor): генерация rollouts для RL и официальный harness Terminal-Bench 2.0; сам benchmark остаётся отдельным task set.
- [Open-R1 Codeforces card](https://huggingface.co/datasets/open-r1/codeforces): verifiable-prompts, official/generated tests, executable flags; tests нужно загружать отдельно.

## Уточнения и исправления при отборе

- **Текущие адреса:** OpenEnv находится в `openenv/OpenEnv`; RAGEN — `mll-lab-nu/RAGEN`; TextArena — `TextArena/TextArena`; ToolSandbox — `apple-aiml-research/ToolSandbox`; verl — `verl-project/verl`; AReaL — `areal-project/AReaL`; SkyRL — `skyrl-project/SkyRL`.
- **Terminal-Bench:** прежний адрес ведёт на `harbor-framework/terminal-bench-1`. Он помечен как legacy E24; E33 ссылается на Harbor и поясняет связь с Terminal-Bench 2.0.
- **Dataset namespaces:** Aya — `CohereLabs`; NuminaMath CoT/TIR/1.5 — `project-numina`. Переезды записаны как canonical URL, исходный запрос сохранён в `requested_url`.
- **WebLINX / AgentInstruct:** прямые обращения к двум HF-страницам не были доступны браузерному инструменту. Использованы проверенные официальные GitHub-проекты McGill-NLP/WebLINX и THUDM/AgentTuning. D52 относится к AgentInstruct проекта AgentTuning, а не к одноимённому Microsoft research project.
- **Классификация:** E содержит также interface libraries и benchmark suites, а не только готовые RL environments. BFCL явно обозначен как оценка function calling. I — инструменты, B — оценочные наборы/протоколы. D — наборы или семейства; FLAN не представлен как единый неизменный файл.
- **HelpSteer3:** предпочтение может быть tie и иметь знак/силу; scalar ratings и пары не считаются одним форматом.
- **OpenMathReasoning:** CoT, TIR, GenSelect и problems-only требуют разной подготовки. Поле solution в DeepScaleR бывает пустым.
- **Holdout:** GSM8K/MATH/APPS/Code Contests/MBPP допускают обучение на предназначенных train portions. MATH-500, опубликованные AIME evaluation tasks, HumanEval test и другие B-записи не названы дополнительными обучающими данными.

## Поля JSON

`resource_id` — постоянный якорь; `category` — раздел; `usage` — роль; `source` — найденный официальный/canonical адрес; `requested_url` — исходная проверенная ссылка; `checked_on` — дата доступа; `verification_scope` — предел проверки. `popularity_rank: null` означает отсутствие количественного ранжирования. Лицензии нужно проверять отдельно для выбранного snapshot и компонентов.

[Открыть каталог](../../LLM_posttraining_research.md#training-resources)

## Проверка оформления

Сверены 117 записей с текстом и постоянными IDs; прежние 90 paper IDs и ссылки на зафиксированные источники сохранены. Проверены локальные ссылки и anchors, парность раскрывающихся блоков, 16 активных плиток в основном документе. Все восемь новых SVG прошли XML-проверку, локально отрендерены и просмотрены. Проверка не включала публикацию на GitHub или выполнение training runs.
