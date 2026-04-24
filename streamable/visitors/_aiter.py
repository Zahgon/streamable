from inspect import iscoroutinefunction
from typing import (
    TYPE_CHECKING,
    AsyncIterable,
    AsyncIterator,
    Callable,
    Coroutine,
    Iterable,
    TypeVar,
    Union,
    cast,
)

from streamable import _afunctions
from streamable._tools._func import sidify
from streamable._tools._iter import afn_to_aiter, fn_to_aiter, async_iter
from streamable.visitors import Visitor

if TYPE_CHECKING:  # pragma: no cover
    from streamable._stream import (
        BufferStream,
        CatchStream,
        DoStream,
        FilterStream,
        FlattenStream,
        GroupStream,
        MapStream,
        ObserveStream,
        SkipStream,
        stream,
        ThrottleStream,
        TakeStream,
    )


T = TypeVar("T")
U = TypeVar("U")


class AsyncIteratorVisitor(Visitor[AsyncIterator[T]]):
    __slots__ = ()

    def visit_buffer_stream(self, s: "BufferStream[T]") -> AsyncIterator[T]:
        pass

    def visit_catch_stream(self, s: "CatchStream[T, U]") -> AsyncIterator[Union[T, U]]:
        pass

    def visit_do_stream(self, s: "DoStream[T]") -> AsyncIterator[T]:
        pass

    def visit_filter_stream(self, s: "FilterStream[T]") -> AsyncIterator[T]:
        pass

    def visit_flatten_stream(self, s: "FlattenStream[T]") -> AsyncIterator[T]:
        pass

    def visit_group_stream(self, s: "GroupStream[T]") -> AsyncIterator[T]:
        pass

    def visit_map_stream(self, s: "MapStream[U, T]") -> AsyncIterator[T]:
        pass

    def visit_observe_stream(self, s: "ObserveStream[T]") -> AsyncIterator[T]:
        pass

    def visit_skip_stream(self, s: "SkipStream[T]") -> AsyncIterator[T]:
        pass

    def visit_take_stream(self, s: "TakeStream[T]") -> AsyncIterator[T]:
        pass

    def visit_throttle_stream(self, s: "ThrottleStream[T]") -> AsyncIterator[T]:
        pass

    def visit_stream(self, s: "stream[T]") -> AsyncIterator[T]:
        pass
