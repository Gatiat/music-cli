"""Music CLI — пакет для обработки Треки / плейлист.""" 

__version__ = "1.0.0" 

from .analyzers import Playlist, Track
from .decorators import count_calls, log_calls, retry
from .factories import create_bpm_filter, create_duration_filter, create_genre_filter, create_pipeline
from .pipeline import MusicPipeline

__all__ = [
    "Track",
    "Playlist",
    "MusicPipeline",
    "create_genre_filter",
    "create_duration_filter",
    "create_bpm_filter",
    "create_pipeline",
    "log_calls",
    "count_calls",
    "retry",
    "__version__",
]