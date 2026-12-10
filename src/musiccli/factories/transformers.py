def create_genre_filter(genre: str):
    """Возвращает фильтр, оставляющий треки указанного жанра.

    Args:
        genre: название жанра (например, "rock").
    """   
    def genre_filter(tracks):
        """Оставляет только треки с жанром genre."""     
        result = [track for track in tracks if track.genre == genre]
        return result
    return genre_filter

def create_duration_filter(max_seconds: int):
    """Возвращает фильтр, оставляющий треки не длиннее max_seconds.

    Args:
        max_seconds: максимальная длительность трека в секундах.
    """
    def duration_filter(tracks):
        """Оставляет треки с duration <= max_seconds."""       
        result = [track for track in tracks if track.duration <= max_seconds]
        return result
    return duration_filter

def create_bpm_filter(min_bpm: int, max_bpm: int):
    """Возвращает фильтр, оставляющий треки с BPM в диапазоне [min_bpm, max_bpm].

    Args:
        min_bpm: нижняя граница BPM (включительно).
        max_bpm: верхняя граница BPM (включительно).
    """
    if min_bpm > max_bpm:
        raise ValueError("min_bpm не может быть больше max_bpm")
    
    def bpm_filter(tracks):
        """Оставляет треки с min_bpm <= bpm <= max_bpm."""      
        result = [track for track in tracks if min_bpm <= track.bpm <= max_bpm]
        return result
    return bpm_filter

def create_pipeline(filters):
    """Возвращает функцию, применяющую фильтры последовательно слева направо.

    Args:
        filters: последовательность функций-фильтров.
    """  
    def pipeline(tracks):
        """Применяет все фильтры по порядку, начиная с исходных данных."""  
        result = tracks
        for musicfilter in filters:
            result = musicfilter(result)
        return result
    return pipeline