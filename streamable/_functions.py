import builtins
from concurrent.futures import Executor
import datetime
from contextlib import suppress
from operator import itemgetter
from typing import (
    Callable,
    Iterable,
    Iterator,
    List,
    Optional,
    Tuple,
    Type,
    TypeVar,
    Union,
    cast,
)

from streamable._tools._observation import Observation

from streamable import _iterators

with suppress(ImportError):
    pass

T = TypeVar("T")
U = TypeVar("U")
Exc = TypeVar("Exc", bound=Exception)


def buffer(
    iterator: Iterator[T],
    up_to: int,
) -> Iterator[T]:
    pass


def catch(
    iterator: Iterator[T],
    errors: Union[Type[Exc], Tuple[Type[Exc], ...]],
    *,
    where: Optional[Union[Callable[[Exc], object]]] = None,
    replace: Optional[Union[Callable[[Exc], U]]] = None,
    do: Optional[Union[Callable[[Exc], object]]] = None,
    stop: bool = False,
) -> Iterator[Union[T, U]]:
    pass


def filter(
    where: Union[Callable[[T], object]],
    iterator: Iterator[T],
) -> Iterator[T]:
    pass


def flatten(
    iterator: Iterator[Iterable[T]],
    *,
    concurrency: int = 1,
) -> Iterator[T]:
    pass


def group(
    iterator: Iterator[T],
    up_to: Optional[int] = None,
    *,
    within: Optional[datetime.timedelta] = None,
    by: Union[None, Callable[[T], U]] = None,
) -> Union[Iterator[List[T]], Iterator[Tuple[U, List[T]]]]:
    pass


def map(
    into: Union[Callable[[T], U]],
    iterator: Iterator[T],
    *,
    concurrency: Union[int, Executor] = 1,
    as_completed: bool = False,
) -> Iterator[U]:
    pass


def observe(
    iterator: Iterator[T],
    subject: str,
    every: Union[None, int, datetime.timedelta],
    do: Union[Callable[[Observation], object],],
) -> Iterator[T]:
    pass


def skip(
    iterator: Iterator[T],
    until: Union[int, Callable[[T], object]],
) -> Iterator[T]:
    pass


def take(
    iterator: Iterator[T],
    until: Union[int, Callable[[T], object]],
) -> Iterator[T]:
    pass


def throttle(
    iterator: Iterator[T],
    count: int,
    *,
    per: datetime.timedelta,
) -> Iterator[T]:
    pass
