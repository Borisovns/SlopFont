# Этап 3. Сборка и проверки оригинального Slop Sans

Оригинал открыт в `~/Documents/ChatGPT/slopsans-original`. При проверке 2026-12-29 локальные `HEAD` и `origin/main` совпадали с коммитом курса `af4222c3fc2cca9315d18497eb586ce90ff28d8c`. История между первым публичным снимком и этим коммитом записана в [журнале](EXPERIMENTS.md#шаг-018-публичная-история-slop-sans). [Коммит оригинала](https://github.com/context-dot-dev/slopsans/commit/af4222c3fc2cca9315d18497eb586ce90ff28d8c)

## Карта файлов

| Файл оригинала | Роль | Место в SlopFont |
|---|---|---|
| `source/phrases.txt`, `source/training.txt` | Список оборотов и размеченные пары слов | Русские данные и разметку подготовим на этапах 5–9. |
| `build.py` | Сборка правил, подстановок и шрифта | В `src/` начнём с поиска строки, затем добавим сборку. |
| `source/rank.json`, `positioning.py` | Веса оценки отрывка и перенос весов в шрифт | На этапах 14–16 обучим оценку и встроим её в шрифт. |
| `dist/SlopSans.ttf`, `dist/SlopSans.woff2` | Готовые файлы шрифта | Для результатов сборки подготовлена папка `build/`. |
| `dist/index.html` | Локальный редактор и измерение оценки | Свой редактор соберём на этапе 17. |
| `eval/browser.py`, `eval/typography.py`, `eval/check.py` | Проверки в браузере, типографика, совпадения с разметкой | Для проверок подготовлена папка `tests/`. |

## Из оригинала. От фразы к подчёркиванию

1. В `build.py` фраза `let that sink in` записана в `CUES`. При сборке `main()` добавляет её начало в индекс префиксов, а `features()` создаёт правило для полного совпадения.
2. При наборе `Let that sink in.` функция шрифта `calt` подставляет варианты глифов с суффиксом `.flag`. У этих вариантов есть линия, а исходные буквы и их ширина сохраняются. В `Let that sink into.` после `in` идут буквы, поэтому проверка конца слова пропускает подсветку.
3. Chrome рисует линию из файла шрифта. Переключатель Underlines меняет `calt` в видимом поле редактора. [Код сборки](https://github.com/context-dot-dev/slopsans/blob/af4222c3fc2cca9315d18497eb586ce90ff28d8c/build.py#L257) [Код редактора](https://github.com/context-dot-dev/slopsans/blob/af4222c3fc2cca9315d18497eb586ce90ff28d8c/dist/index.html#L30)

## Из оригинала. От весов к оценке Font

1. `source/rank.json` хранит целые веса для последовательностей символов. Например, входящая в текст Tech последовательность `explor` даёт вклад +21. `compile_score()` в `positioning.py` кодирует эти вклады как поправки к ширине в таблице GPOS под переключателем `ss03`.
2. `cleanPassage()` готовит текст. `scoreDocument()` выключает `calt` у скрытой строки, измеряет её ширину с выключенным и включённым `ss03` и берёт разность. Значения из HarfBuzz для Tech составили 290 925 и 292 489 единиц шрифта. Разность **1564** совпала с результатом Chrome и суммой весов из JSON.
3. Балл 1564 выше порога 1292, поэтому редактор показывает `Strong AI-style signal`. Оценка относится к стилю отрывка. MiniLM в меню использует отдельный файл `dist/neural.js` и загружается при первой оценке отрывка от 45 слов в своём режиме. [Компиляция весов](https://github.com/context-dot-dev/slopsans/blob/af4222c3fc2cca9315d18497eb586ce90ff28d8c/positioning.py#L14) [Измерение в редакторе](https://github.com/context-dot-dev/slopsans/blob/af4222c3fc2cca9315d18497eb586ce90ff28d8c/dist/index.html#L78)

## Протокол запуска

Проверено 2026-12-29 и 2026-12-30 на Apple Silicon с Git 2.56.1, Python 3.14.7, uv 0.14.0 и Chrome 159. Команды запускаются в `slopsans-original`.

```sh
uv venv --python 3.14 --no-python-downloads
uv pip install --python .venv/bin/python -r requirements.txt
uv pip check --python .venv/bin/python
./.venv/bin/python build.py
file dist/SlopSans.ttf dist/SlopSans.woff2
```

Проверка зависимостей подтвердила 33 совместимых пакета. Сборка вывела `8920 phrases including 389 scored pairs`. Шрифты совпали побайтово с артефактами коммита курса.

```sh
./.venv/bin/python eval/browser.py dist/SlopSans.woff2 dist/SlopSans.ttf
./.venv/bin/python eval/typography.py dist/SlopSans.ttf
./.venv/bin/python eval/typography.py dist/SlopSans.woff2
./.venv/bin/python eval/check.py dist/SlopSans.ttf --extra
```

Chrome показал по 2634 красных пикселя в проверке каждого формата. Для `AV` кернинг составил −140 единиц в обоих форматах. Точные проверки дали 0 пропусков. В `extra` полностью покрыты 55 из 100 целевых фраз, перекрываются 63 фразы, ложное подчёркивание есть у 2 из 100 контрольных примеров. Код 1 у `--extra` отражает недостигнутый порог 75%.

При открытии `file://` в сеансе ученика возникли ошибки загрузки ресурсов. Проверенный способ запуска локальной страницы приведён ниже. Сервер открывает доступ к `dist` через адрес этого же компьютера.

```sh
python3 -m http.server --bind 127.0.0.1 --directory dist 8765
```

В Chrome открой `http://127.0.0.1:8765/index.html`. На этом адресе подтверждены подчёркивание и оценка MiniLM. Результаты экспериментов и условия проверок сохранены в [EXPERIMENTS.md](EXPERIMENTS.md#шаг-020-локальный-редактор-slop-sans-в-chrome).

## Сохранение этапа в Git

Ученик подтвердил результат мини-защиты и своими словами объяснил измерение для Font. Учебные записи можно сохранить локальным коммитом из корня `SlopFont`.

```sh
git add -- EXPERIMENTS.md PROGRESS.md ROADMAP.md STAGE-03.md
git diff --cached --name-status
git commit -m "Document Slop Sans reproduction"
```

`git show HEAD:STAGE-03.md` читает сохранённый файл из текущего коммита. Чтобы посмотреть его из конкретного снимка позже, подставь идентификатор того коммита вместо `HEAD`.
