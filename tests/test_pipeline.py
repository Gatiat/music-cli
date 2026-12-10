"""Тесты для конвейера."""
import unittest
from musiccli.analyzers import Track
from musiccli.factories import create_genre_filter
from musiccli.pipeline import MusicPipeline


class TestPipeline(unittest.TestCase):

    def test_pipeline_process(self) -> None:
        #Проверяет, что process применяет фильтры и возвращает результат.
        tracks = [Track("A", "rock", 200, 120), Track("B", "pop", 180, 100)]
        pipeline = MusicPipeline([create_genre_filter("rock")])
        
        result = pipeline.process(tracks)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].title, "A")

    def test_pipeline_len_and_iter(self) -> None:
        #Проверяет, что __len__ и __iter__ работают корректно.
        f = create_genre_filter("rock")
        pipeline = MusicPipeline([f])
        
        self.assertEqual(len(pipeline), 1)
        self.assertEqual(list(pipeline), [f])