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

## Как запустить тесты. 

```bash
python -m unittest discover tests -v
```

## Автор, группа. 

- **Автор: Гатиатуллин Эльдар**
- **Группа: ИТ 4-2026**
- **Лицензия: [MIT License](LICENSE)**
- **Ссылка на репозиторий: [Music CLI](https://github.com/Gatiat/music-cli)**