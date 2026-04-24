from concurrent.futures import Executor
import datetime
from inspect import iscoroutinefunction
from typing import (
    AsyncIterable,
    Callable,
    Iterable,
)


def validate_concurrency_executor(
    concurrency: Executor, fn: Callable[..., object], fn_name: str
) -> None:
    pass


def validate_positive_timedelta(interval: datetime.timedelta, *, name: str) -> None:
    pass


def validate_int(integer: int, *, gte: int, name: str) -> None:
    pass


def validate_sync_flatten_iterable(iterable: object) -> None:
    pass


def validate_async_flatten_iterable(iterable: object) -> None:
    pass
