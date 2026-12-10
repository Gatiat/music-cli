"""Тесты фабрик-замыканий."""
import unittest
from musiccli.analyzers import Track
from musiccli.factories import create_bpm_filter, create_duration_filter, create_genre_filter, create_pipeline


def make_tracks() -> list[Track]:
    """Тестовый набор треков."""
    return [
        Track("A", "rock", 200, 120),
        Track("B", "rock", 400, 90),
        Track("C", "pop", 180, 100),
    ]


class TestGenreFilter(unittest.TestCase):
    def test_filters_by_genre(self):
        #sПроверяет, что фильтр жанра оставляет только треки с жанром 'rock' (это A и B)."""
        f = create_genre_filter("rock")
        self.assertEqual([t.title for t in f(make_tracks())], ["A", "B"])


class TestDurationFilter(unittest.TestCase):
    def test_filters_by_duration(self):
        #Проверяет, что фильтр длительности (макс. 300 сек) отсекает треки длиннее
        #(отсекает B с 400 сек, оставляет A и C).
        f = create_duration_filter(300)
        self.assertEqual([t.title for t in f(make_tracks())], ["A", "C"])


class TestBpmFilter(unittest.TestCase):
    def test_filters_by_bpm_range(self):
        #Проверяет, что фильтр BPM от 100 до 130 включительно оставляет A (120) и C (100),
        #отсекая B (90).
        f = create_bpm_filter(100, 130)
        self.assertEqual([t.title for t in f(make_tracks())], ["A", "C"])


class TestPipeline(unittest.TestCase):
    def test_applies_filters_left_to_right(self):
        #Проверяет совместную работу: сначала конвейер отбирает 'rock' (A, B), а затем из
        #них оставляет тех, у кого BPM от 100 до 130 (остается только A).
        p = create_pipeline([create_genre_filter("rock"), create_bpm_filter(100, 130)])
        self.assertEqual([t.title for t in p(make_tracks())], ["A"])
