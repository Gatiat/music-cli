import logging

logger = logging.getLogger("musiccli")

class MusicPipeline:
    """Конвейер обработки плейлиста: применяет фильтры слева направо."""
    
    def __init__(self, filters) -> None:
        """Инициализирует конвейер.

        Args:
            filters: список функций-фильтров (замыканий из ``factories``).
        """
        self._filters = filters
        
    def process(self, tracks):
        """Применяет все фильтры по порядку с логированием каждого шага.

        Args:
            tracks: исходный список треков.
        """ 
        current = tracks
        for f in self._filters:
            current = f(current)
            logger.debug(f"Применён фильтр {f.__name__}, осталось треков: {len(current)}")
        return current
    
    def __len__(self) -> int:
        """Возвращает количество фильтров в конвейере."""
        return len(self._filters)
    
    def __iter__(self):
        """Итерирует по самим функциям-фильтрам (не парам)."""
        return iter(self._filters)