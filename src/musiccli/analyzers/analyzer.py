class Track:
    """Трек: название, жанр, длительность (сек), BPM."""

    def __init__(self, title: str, genre: str, duration: int, bpm: int) -> None:
        """Инициализирует трек.

        Args:
            title: название трека.
            genre: музыкальный жанр.
            duration: длительность в секундах.
            bpm: количество ударов в минуту.
        """
        self.title = title
        self.genre = genre
        self.duration = duration
        self.bpm = bpm

    def __repr__(self):
        return f"Track({self.title!r})"

class Playlist:
    """Анализатор плейлиста: хранит треки и историю применённых фильтров."""

    def __init__(self, tracks: list[Track]) -> None:
        """Инициализирует плейлист.

        Args:
            tracks: начальный список треков.
        """
        self._tracks = tracks
        self._history = []

    def __call__(self, filter_func: [list[Track]]) -> "Playlist":
        """Применяет фильтр к трекам, мутирует объект и пишет имя в историю.

        Args:
            filter_func: функция-фильтр (замыкание из ``factories``).
        """
        self._tracks = filter_func(self._tracks)
        self._history.append(filter_func.__name__)
        return self

    def __len__(self) -> int:
        """Возвращает текущее количество треков в плейлисте."""
        return len(self._tracks)

    def __str__(self) -> str:
        """Красивое представление: количество треков и первые 3 названия."""
        titles = [t.title for t in self._tracks[:3]]
        return f"Плейлист ({len(self._tracks)} треков): {titles}"
        
    def history(self) -> list[str]:
       """Возвращает список имён применённых фильтров."""
       return self._history