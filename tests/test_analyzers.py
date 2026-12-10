"""Тесты для анализатора."""
import unittest
from musiccli.analyzers import Playlist, Track
from musiccli.factories import create_genre_filter


class TestAnalyzers(unittest.TestCase):

    def test_playlist_len(self):
        #Проверяет, что __len__ возвращает правильное количество треков.
        tracks = [Track("A", "rock", 200, 120), Track("B", "pop", 180, 100)]
        pl = Playlist(tracks)
        self.assertEqual(len(pl), 2)

    def test_playlist_history(self) -> None:
        #Проверяет, что __call__ применяет фильтр и пишет имя в историю.
        tracks = [Track("A", "rock", 200, 120), Track("B", "pop", 180, 100)]
        pl = Playlist(tracks)
        pl(create_genre_filter("rock"))
        
        self.assertEqual(len(pl), 1)
        self.assertEqual(pl.history(), ["genre_filter"])