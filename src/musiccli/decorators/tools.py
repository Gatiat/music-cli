import functools

def log_calls(func):
    """Логирует вызов функции и её результат в stdout.

    Args:
        func: декорируемая функция.
    """
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        """Выводит аргументы, вызывает func, выводит результат."""   
        print(f"[LOG] Вызов '{func.__name__}' с аргументами {args}")
        result = func(*args, **kwargs)
        print(f"[LOG] Результат: {result}")
        return result
    return wrapper
    
def count_calls(func):
    """Считает количество вызовов функции через атрибут call_count.

    Args:
        func: декорируемая функция.
    """ 
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        """Увеличивает call_count и вызывает func."""   
        wrapper.call_count += 1
        result = func(*args, **kwargs)
        return result
    wrapper.call_count = 0 
    return wrapper

def retry(times=3):
    """Декоратор с параметром: повторяет вызов при исключении до times раз.

    Args:
        times: максимальное число попыток (по умолчанию 3).
    """
    def decorator(func):
        """Оборачивает func повторными попытками."""       
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            """Вызывает func до times раз; пробрасывает последнее исключение."""     
            last_exception = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as exc:
                    last_exception = exc
            raise last_exception
        return wrapper
    return decorator