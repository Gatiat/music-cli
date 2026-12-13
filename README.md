# Music CLI 

CLI-утилита для фильтрации и анализа музыкальных плейлистов.



## Вариант и предметная область
Вариант Л.Р. № 8: Closure_5.
предметная область: Треки / плейлист.

## Обоснование формата данных
Выбран формат `.json`, так как он позволяет удобно хранить структурированные данные 
о треках (название, жанр, длительность, BPM) и легко обрабатывается стандартной 
библиотекой Python.

## Структура проекта
```text
music-cli/
├── README.md                      #описание, варианты, примеры запуска 
├── LICENSE                        #MIT 
├── requirements.txt               #зависимости 
├── .gitignore                     #исключения Git 
├── main.py                        #точка входа 
├── data/ 
│   ├── input.<ext>                
│   ├── output.<ext>               
│   └── app.log                    
├── src/ 
│   └── musiccli/ 
│       ├── __init__.py            #версия + публичный API пакета 
│       ├── factories/             
│       │   ├── __init__.py 
│       │   └── transformers.py 
│       ├── decorators/           
│       │   ├── __init__.py 
│       │   └── tools.py 
│       ├── analyzers/      
│       │   ├── __init__.py 
│       │   └── analyzer.py 
│       └── pipeline/              
│           ├── __init__.py 
│           └── processor.py 
├── tests/ 
│   ├── __init__.py 
│   ├── test_factories.py 
│   ├── test_decorators.py 
│   ├── test_analyzers.py 
│   └── test_pipeline.py 
└── examples/ 
    └── demo_usage.sh                 # Юнит-тесты
```

## Установка / требования к Python
### Требования: 
- **[Python 3.13+](https://www.python.org/downloads/)**
- Внешние зависимости: Отсутствуют (используется только стандартная библиотека).

### Для установки проекта в режиме разработки выполните:

```bash
pip install -e .
```

## Примеры запуска

### 1. **Просмотр справки:**
```bash
python main.py --help
```
### 2. **Режим process (фильтрация) с фильтрам по жанру и BPM:**
```bash
python main.py -i data/input.json -o data/output.json --mode process --genre rock --bpm 100 130
```
### 3. **Режим process с фильтром по длительности:**
```bash
python main.py -i data/input.json -o data/output.json --mode process --max-duration 200 -v
```
### 4. **Режим analyze (анализатор с историей):**
```bash
python main.py -i data/input.json --mode analyze --genre pop
```

## Формат входного файла (пример содержимого).

Программа ожидает на вход JSON-файл, содержащий массив объектов (список словарей). 
Каждый объект описывает один музыкальный трек и должен содержать следующие поля:
-   `title` (строка) — название трека.
-   `genre` (строка) — музыкальный жанр.
-   `duration` (целое число) — длительность трека в секундах.
-   `bpm` (целое число) — количество ударов в минуту (Beats Per Minute).

**Пример содержимого файла `data/input.json`:**
```json
[
  {"title": "Song 1", "genre": "rock", "duration": 200, "bpm": 120},
  {"title": "Song 2", "genre": "pop", "duration": 150, "bpm": 90},
  {"title": "Song 3", "genre": "rock", "duration": 300, "bpm": 130}
]
```

## Таблица аргументов CLI.

| Аргумент | Короткий | Описание | По умолчанию | 
|---|---|---|---|
| --input | -i | Путь к входному JSON файлу | - |
| --output | -o |Путь к выходному JSON файлу | data/output.json |
| --mode | -m | Режим работы утилиты (process, analyze) | process |
| --verbose | -v | Подробный вывод (логирование шагов) | False |
| --genre | - | Фильтр по жанру | None |
| --max-duration | - | Максимальная длительность (сек)| None |
| --bpm | - | Диапазон BPM (мин и макс) | None |

## История коммитов.

```bash
Elmir@DESKTOP-LDRT1VD MINGW64 /d/Python/music-cli (main)
$ git log --graph --oneline --all
* c4639e3 (HEAD -> main, origin/main) refactor: remove print from pipeline and decorators
* 5aef2d9 docs: add demo usage scripts
* 78c3267 docs: update repository link
* 0bdbd8a docs: add repository link
* 769dad6 docs: update README with project structure and file format
* a8b2e7d (origin/feature/cli, feature/cli) chore: add sample input data
* 2a6725b feat: add CLI interface with argparse and file IO
* 525dccf (origin/feature/refactoring, feature/refactoring) test: add smoke tests for factories and pipeline
* 6a6eec0 refactor: split LR8 code into modular package
* d05f683 chore: initialize project with gitignore and license
```

## Тесты. 

### Запуск тестов.

```bash
python -m unittest discover tests -v
```

### Результаты тестирования.

- test_playlist_history — проверяет, что при применении фильтра через анализатор (Playlist), имя этого фильтра корректно записывается в историю (_history).

- test_playlist_len — проверяет, что магический метод __len__ правильно возвращает текущее количество треков в плейлисте.

- test_count_calls_increments — проверяет работу декоратора @count_calls: счетчик вызовов call_count корректно увеличивается при каждом вызове функции.

- test_log_calls — проверяет, что декоратор @log_calls не ломает выполнение функции и сохраняет её оригинальное имя (благодаря functools.wraps).

- test_retry_eventually_succeeds — проверяет декоратор @retry(times=3): если функция падает с ошибкой первые два раза, декоратор успешно перехватывает исключения и возвращает результат с третьей попытки.

- test_filters_by_bpm_range — проверяет фабрику create_bpm_filter: правильно ли она оставляет только те треки, чей BPM попадает в заданный диапазон (включая границы).

- test_filters_by_duration — проверяет фабрику create_duration_filter: оставляет ли она только треки, длительность которых не превышает заданный максимум.

- test_filters_by_genre — проверяет фабрику create_genre_filter: корректно ли она фильтрует список по жанру.

- test_applies_filters_left_to_right — проверяет фабрику create_pipeline: применяются ли фильтры строго последовательно слева направо (результат первого передается во второй).

- test_pipeline_len_and_iter — проверяет магические методы класса MusicPipeline: __len__ возвращает количество фильтров, а __iter__ корректно итерирует по самим функциям-фильтрам.

- test_pipeline_process — проверяет основной метод process класса MusicPipeline: применяет фильтры и возвращает финальный список треков.

```bash
D:\Python\music-cli>py -m unittest discover tests -v
test_playlist_history (test_analyzers.TestAnalyzers.test_playlist_history) ... ok
test_playlist_len (test_analyzers.TestAnalyzers.test_playlist_len) ... ok
test_count_calls_increments (test_decorators.TestDecorators.test_count_calls_increments) ... ok
test_log_calls (test_decorators.TestDecorators.test_log_calls) ... ok
test_retry_eventually_succeeds (test_decorators.TestDecorators.test_retry_eventually_succeeds) ... ok
test_filters_by_bpm_range (test_factories.TestBpmFilter.test_filters_by_bpm_range) ... ok
test_filters_by_duration (test_factories.TestDurationFilter.test_filters_by_duration) ... ok
test_filters_by_genre (test_factories.TestGenreFilter.test_filters_by_genre) ... ok
test_applies_filters_left_to_right (test_factories.TestPipeline.test_applies_filters_left_to_right) ... ok
test_pipeline_len_and_iter (test_pipeline.TestPipeline.test_pipeline_len_and_iter) ... ok
test_pipeline_process (test_pipeline.TestPipeline.test_pipeline_process) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK
```

### Запуски негативных сценариев.

**1. Файл не существует**
```bash
py main.py -i data/missing.json
Ошибка: Файл не найден: data\missing.json
Код выхода: 1
```

**2. Путь указывает на папку, а не на файл**
```bash
py main.py -i data/
Ошибка: Указанный путь является папкой: data
Код выхода: 1
```

**3. Битый JSON или неверная структура**
```bash
py main.py -i data/broken.json
Ошибка данных: Битый формат JSON: Expecting property name enclosed in double quotes: line 1 column 3 (char 2)
Код выхода: 3
```

**4. Пустой файл**
```bash
py main.py -i data/empty.json --mode process
Предупреждение: файл пуст.
Предупреждение: Фильтры не заданы — возвращаю исходные данные.
Данные успешно сохранены в data\output.json
Успешно обработано. Осталось треков: 0
Код выхода: 0
```

**5. Нет прав на запись**
```bash
py main.py -i data/input.json -o C:\Windows\System32\test_out.json
Предупреждение: Фильтры не заданы — возвращаю исходные данные.
Ошибка: нет прав на запись в C:\Windows\System32\test_out.json
Код выхода: 2
```

## Пример содержимого лог-файла.

```bash
[2026-12-09 21:50:24] [INFO] Запуск Music CLI v1.0.0
[2026-12-09 21:50:24] [INFO] Аргументы: mode=process, input=data/input.json, output=C:Windows\System32\output.json
[2026-12-09 21:50:24] [INFO] Загружен файл: data\input.json (3 треков)
[2026-12-09 21:50:24] [WARNING] Фильтры не заданы — возвращаю исходные данные.
[2026-12-09 21:50:24] [ERROR] Нет прав на запись в C:Windows\System32\output.json
[2026-12-13 18:05:12] [INFO] Запуск Music CLI v1.0.0
[2026-12-13 18:05:12] [INFO] Аргументы: mode=process, input=data/broken.json, output=data/output.json
[2026-12-13 18:05:12] [ERROR] Битый формат JSON: Expecting value: line 4 column 12 (char 162)
[2026-12-13 18:05:48] [INFO] Запуск Music CLI v1.0.0
[2026-12-13 18:05:48] [INFO] Аргументы: mode=process, input=data/missing.json, output=data/output.json
[2026-12-13 18:05:48] [ERROR] Файл не найден: data\missing.json
```

## Автор, группа. 

- **Автор: Гатиатуллин Эльдар**
- **Группа: ИТ 4-2026**
- **Лицензия: [MIT License](LICENSE)**
- **Ссылка на репозиторий: [Music CLI](https://github.com/Gatiat/music-cli)**