from typing import (
    Any,
    AsyncIterator,
    Awaitable,
    Callable,
    Coroutine,
    TypeVar,
)

T = TypeVar("T")
R = TypeVar("R")

AsyncFunction = Callable[[T], Coroutine[object, object, R]]


# `builtins.anext` for pre 3.10
async def anext(aiterator: AsyncIterator[T]) -> T:  # pragma: nocover
    pass


async def awaitable_to_coroutine(aw: Awaitable[T]) -> T:
    pass


async def empty_aiter() -> AsyncIterator[Any]:
    pass
