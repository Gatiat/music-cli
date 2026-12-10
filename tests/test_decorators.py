"""Тесты для декораторов."""
import unittest
from musiccli.decorators import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):
    def test_log_calls(self):
        #Проверяет, что @log_calls не ломает функцию и сохраняет её имя.
        @log_calls
        def add(a: int, b: int):
            return a + b

        self.assertEqual(add(2, 3), 5)
        # Проверяем, что functools.wraps сохранил оригинальное имя функции
        self.assertEqual(add.__name__, "add")
    
    def test_count_calls_increments(self):
        #Проверяет, что счетчик вызовов работает.
        @count_calls
        def dummy():
            pass

        dummy()
        dummy()
        self.assertEqual(dummy.call_count, 2)

    def test_retry_eventually_succeeds(self):
        #Проверяет, что retry повторяет вызов и в итоге возвращает результат.
        attempts = {"count": 0}

        @retry(times=3)
        def flaky():
            attempts["count"] += 1
            if attempts["count"] < 3:
                raise ValueError("Fail")
            return "Success"

        self.assertEqual(flaky(), "Success")
        self.assertEqual(attempts["count"], 3)