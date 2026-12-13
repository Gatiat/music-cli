"""CLI-утилита для обработки музыкальных плейлистов."""
import sys
import argparse
import json
from pathlib import Path
from datetime import datetime

from musiccli import __version__
from musiccli.analyzers import Playlist, Track
from musiccli.factories import create_genre_filter, create_duration_filter, create_bpm_filter, create_pipeline
from musiccli.pipeline import MusicPipeline
from musiccli.decorators import log_calls, count_calls, retry

def parse_args():
    """Разбирает аргументы командной строки."""
    parser = argparse.ArgumentParser(
        prog = "musiccli",
        description = "Утилита для фильтрации и анализа музыкальных треков.",
        epilog = "Пример: py main.py -i data/input.json --mode process --genre rock"
    )

    parser.add_argument(
        "-i", "--input", type = str, 
        required = True, help = "Путь к входному файлу")
    parser.add_argument(
        "-o", "--output", type = str, 
        default = "data/output.json", help = "Путь к выходному файлу")
    parser.add_argument(
        "-m", "--mode", type = str, 
        choices = ["process", "analyze"], default = "process", 
        help = "Режим работы: process (конвейер), analyze (анализатор)")
    parser.add_argument(
        "-v", "--verbose",
        action = "store_true", help = "Включить подробный вывод")
    
    #Собственные аргументы
    parser.add_argument(
        "--genre",
        type = str,
        default = None,
        help = "Фильтр по жанру (например, rock)")
    parser.add_argument(
        "--max-duration",
        type = int,
        default = None,
        help = "Максимальная длительность трека в секундах")
    parser.add_argument(
        "--bpm",
        type = int,
        nargs = 2,
        metavar = ("MIN", "MAX"),
        default = None,
        help = "Диапазон BPM (например: --bpm 100 130)")

    return parser.parse_args()

def write_log(level, message):
    """Записывает сообщение в лог-файл data/app.log."""
    log_path = Path("data/app.log")
    
    log_path.parent.mkdir(parents=True, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{level}] {message}\n"

    with log_path.open("a", encoding="utf-8") as f:
        f.write(log_entry)

def mode_process(data, args):
    """Собирает конвейер из фабрик по аргументам и применяет его."""
    filters = []
    if args.genre is not None:
        filters.append(create_genre_filter(args.genre))
        #Логируем информацию
        write_log("INFO", f"Применен фильтр: genre={args.genre}")
    if args.max_duration is not None:
        filters.append(create_duration_filter(args.max_duration))
        #Логируем информацию
        write_log("INFO", f"Применен фильтр: max_duration={args.max_duration}")
    if args.bpm is not None:
        filters.append(create_bpm_filter(args.bpm[0], args.bpm[1]))
        #Логируем информацию
        write_log("INFO", f"Применен фильтр: bpm={args.bpm[0]}-{args.bpm[1]}")
        
    if not filters:
        #Логируем предупреждение
        write_log("WARNING", f"Фильтры не заданы — возвращаю исходные данные.")
        print("Предупреждение: Фильтры не заданы — возвращаю исходные данные.")
        return data
    
    pipeline = MusicPipeline(filters)
    result = pipeline.process(data)    
      
    #Логируем информацию
    write_log("INFO", f"Конвейер отработал. Осталось треков: {len(result)}")
    return result

def mode_analyze(data, args):
    """Применяет преобразователи через класс-анализатор, показывает историю и размер."""
    playlist = Playlist(data)
    
    if args.genre is not None:
        playlist(create_genre_filter(args.genre))
        #Логируем информацию
        write_log("INFO", f"Анализатор применил фильтр: genre={args.genre}")
    if args.max_duration is not None:
        #Логируем информацию
        write_log("INFO", f"Анализатор применил фильтр: max_duration={args.max_duration}")
        playlist(create_duration_filter(args.max_duration))
    if args.bpm is not None:
        #Логируем информацию
        write_log("INFO", f"Анализатор применил фильтр: bpm={args.bpm[0]}-{args.bpm[1]}")
        playlist(create_bpm_filter(args.bpm[0], args.bpm[1]))
        
    print("\n--- Результаты анализа ---")
    print(f"Итоговый размер плейлиста: {len(playlist)} треков.")
    
    history = playlist.history()
    print(f"История применённых фильтров: {history}")
    #Логируем информацию
    write_log("INFO", f"История анализатора: {history}")

def load_data(filename):
    """Читает JSON-файл и превращает его в список объектов Track."""
    path = Path(filename)
    
    if not path.exists():
        #Логируем ошибку
        write_log("ERROR", f"Файл не найден: {path}")
        #Файл не существует
        raise FileNotFoundError(f"Файл не найден: {path}")
    if path.is_dir():
        #Логируем ошибку
        write_log("ERROR", f"Указанный путь является папкой: {path}")
        #Путь указывает на папку 
        raise IsADirectoryError(f"Указанный путь является папкой: {path}")
        
    text = path.read_text(encoding="utf-8")
    
    if not text.strip():
        #Логируем предупреждение
        write_log("WARNING", f"Файл пуст.")
        #Файл пустой
        print("Предупреждение: файл пуст.")
        return []
        
    try:
        raw_data = json.loads(text)
    except json.JSONDecodeError as e:
        #Логируем ошибку
        write_log("ERROR", f"Битый формат JSON: {e}")
        #Битый JSON
        raise ValueError(f"Битый формат JSON: {e}") from e
        
    tracks = []
    for item in raw_data:
        track = Track(
            title=item.get("title", "Unknown"),
            genre=item.get("genre", "Unknown"),
            duration=int(item.get("duration", 0)),
            bpm=int(item.get("bpm", 0))
        )
        tracks.append(track)
    #Логируем информацию
    write_log("INFO", f"Загружен файл: {path} ({len(raw_data)} треков)")
    return tracks
    
def save_data(result, filename):
    """Записывает список объектов Track в JSON-файл."""
    path = Path(filename)
    
    path.parent.mkdir(parents=True, exist_ok=True)
    
    raw_data = []
    for track in result:
        raw_data.append({
            "title": track.title,
            "genre": track.genre,
            "duration": track.duration,
            "bpm": track.bpm
        })
        
    with path.open("w", encoding="utf-8") as f:
        json.dump(raw_data, f, ensure_ascii=False, indent=2)
    print(f"Данные успешно сохранены в {path}")

def main() -> int:
    """Точка входа в программу."""
    args = parse_args()
    
    if args.verbose:
        print(f"=== Music CLI v{__version__} ===")
        print(f"Входной файл: {args.input}")
        print(f"Выходной файл: {args.output}")
        print(f"Режим работы: {args.mode}")

    #Логируем информацию о запуске и аргументах
    write_log("INFO", f"Запуск Music CLI v{__version__}")
    write_log("INFO", f"Аргументы: mode={args.mode}, input={args.input}, output={args.output}")
    

    try:
        data = load_data(args.input)
    except FileNotFoundError as e:
        print(f"Ошибка: {e}")
        return 1
    except IsADirectoryError as e:
        print(f"Ошибка: {e}")
        return 1
    except ValueError as e:
        print(f"Ошибка данных: {e}")
        return 3
    except PermissionError:
        print(f"Ошибка: нет прав на чтение файла {args.input}")
        return 1
    except Exception as e:
        print(f"Неизвестная ошибка: {e}")
        return 1
    
    if args.mode == "process":
        result = mode_process(data, args)
        try:
            save_data(result, args.output)
            #Логируем информацию
            write_log("INFO", f"Сохранен файл: {args.output} ({len(result)} треков)")
            print(f"Успешно обработано. Осталось треков: {len(result)}")
        except PermissionError:
            #Логируем ошибку
            write_log("ERROR", f"Нет прав на запись в {args.output}")
            print(f"Ошибка: нет прав на запись в {args.output}")
            return 2
        except Exception as e:
            #Логируем ошибку
            write_log("ERROR", f"Ошибка при сохранении файла; {e}")
            print(f"Ошибка при сохранении: {e}")
            return 2
            
    elif args.mode == "analyze":
        mode_analyze(data, args)
        #Логируем информацию
        write_log("INFO", "Анализ завершен")
        
    #Логируем информацию
    write_log("INFO", "Работа успешно завершена")
    return 0


if __name__ == "__main__":
    sys.exit(main())