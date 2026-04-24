from functools import partial
from inspect import iscoroutinefunction
from typing import (
    Callable,
    Coroutine,
    Optional,
    TypeVar,
    Union,
    cast,
    overload,
)

from streamable._tools._async import AsyncFunction

T = TypeVar("T")
R = TypeVar("R")


def _sidified(func: Callable[[T], object], arg: T) -> T:
    pass


@overload
def sidify(
    func: AsyncFunction[T, object],
) -> AsyncFunction[T, T]: ...


@overload
def sidify(func: Callable[[T], object]) -> Callable[[T], T]: ...


def sidify(
    func: Callable[[T], object],
) -> Callable[[T], Union[T, Coroutine[object, object, T]]]:
    pass


async def _async_call(func: Callable[[T], R], o: T) -> R:
    pass


@overload
def asyncify(
    func: AsyncFunction[T, R],
) -> AsyncFunction[T, R]: ...


@overload
def asyncify(func: Callable[[T], R]) -> AsyncFunction[T, R]: ...


@overload
def asyncify(func: None) -> None: ...


def asyncify(
    func: Union[None, Callable[[T], R], AsyncFunction[T, R]],
) -> Optional[AsyncFunction[T, R]]:
    if not func or iscoroutinefunction(func):
        return cast(Optional[AsyncFunction[T, R]], func)
    return partial(_async_call, cast(Callable[[T], R], func))
