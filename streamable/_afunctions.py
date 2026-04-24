from concurrent.futures import Executor
import datetime
from contextlib import suppress
from inspect import iscoroutinefunction
from operator import itemgetter
from typing import (
    AsyncIterable,
    AsyncIterator,
    Callable,
    Iterable,
    List,
    Optional,
    Tuple,
    Type,
    TypeVar,
    Union,
    cast,
)

from streamable._tools._observation import Observation

from streamable import _aiterators
from streamable._tools._async import AsyncFunction
from streamable._tools._func import asyncify

with suppress(ImportError):
    pass

T = TypeVar("T")
U = TypeVar("U")
Exc = TypeVar("Exc", bound=Exception)


def buffer(
    aiterator: AsyncIterator[T],
    up_to: int,
) -> AsyncIterator[T]:
    pass


def catch(
    aiterator: AsyncIterator[T],
    errors: Union[Type[Exc], Tuple[Type[Exc], ...]],
    *,
    where: Optional[Union[Callable[[Exc], object], AsyncFunction[Exc, object]]] = None,
    replace: Optional[Union[Callable[[Exc], U], AsyncFunction[Exc, U]]] = None,
    do: Optional[Union[Callable[[Exc], object], AsyncFunction[Exc, object]]] = None,
    stop: bool = False,
) -> AsyncIterator[Union[T, U]]:
    pass


def filter(
    where: Union[Callable[[T], object], AsyncFunction[T, object]],
    aiterator: AsyncIterator[T],
) -> AsyncIterator[T]:
    pass


def flatten(
    aiterator: AsyncIterator[Union[Iterable[T], AsyncIterable[T]]],
    *,
    concurrency: int = 1,
) -> AsyncIterator[T]:
    pass


def group(
    aiterator: AsyncIterator[T],
    up_to: Optional[int] = None,
    *,
    within: Optional[datetime.timedelta] = None,
    by: Union[None, Callable[[T], U], AsyncFunction[T, U]] = None,
) -> Union[AsyncIterator[List[T]], AsyncIterator[Tuple[U, List[T]]]]:
    pass


def map(
    into: Union[Callable[[T], U], AsyncFunction[T, U]],
    aiterator: AsyncIterator[T],
    *,
    concurrency: Union[int, Executor] = 1,
    as_completed: bool = False,
) -> AsyncIterator[U]:
    pass


def observe(
    aiterator: AsyncIterator[T],
    subject: str,
    every: Union[None, int, datetime.timedelta],
    do: Union[
        Callable[[Observation], object],
        AsyncFunction[Observation, object],
    ],
) -> AsyncIterator[T]:
    pass


def skip(
    aiterator: AsyncIterator[T],
    until: Union[int, Callable[[T], object], AsyncFunction[T, object]],
) -> AsyncIterator[T]:
    pass


def take(
    aiterator: AsyncIterator[T],
    until: Union[int, Callable[[T], object], AsyncFunction[T, object]],
) -> AsyncIterator[T]:
    pass


def throttle(
    aiterator: AsyncIterator[T],
    count: int,
    *,
    per: datetime.timedelta,
) -> AsyncIterator[T]:
    pass
