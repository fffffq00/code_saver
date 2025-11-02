from functools import wraps
from typing import Any, Callable
from typing import Callable, TypeVar, cast
from functools import wraps
import threading
import multiprocessing

T = TypeVar("T")


def threaded(func: Callable[..., T]) -> Callable[..., threading.Thread]:
    """线程执行装饰器，返回线程对象"""

    @wraps(func)
    def wrapper(*args, **kwargs) -> threading.Thread:
        thread = threading.Thread(target=func, args=args, kwargs=kwargs, daemon=True)
        thread.start()
        return thread

    return wrapper


def multiprocessed(func: Callable[..., T]) -> Callable[..., multiprocessing.Process]:
    """多进程执行装饰器，返回进程对象"""

    @wraps(func)
    def wrapper(*args, **kwargs) -> multiprocessing.Process:
        process = multiprocessing.Process(target=func, args=args, kwargs=kwargs, daemon=True)
        process.start()
        return process

    return wrapper
