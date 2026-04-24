from typing import (
    TYPE_CHECKING,
    Callable,
    Iterable,
    Iterator,
    TypeVar,
    Union,
    cast,
)

from streamable import _functions

from streamable._tools._func import sidify
from streamable._tools._iter import fn_to_iter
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


class IteratorVisitor(Visitor[Iterator[T]]):
    __slots__ = ()

    def visit_buffer_stream(self, s: "BufferStream[T]") -> Iterator[T]:
        pass

    def visit_catch_stream(self, s: "CatchStream[T, U]") -> Iterator[Union[T, U]]:
        pass

    def visit_do_stream(self, s: "DoStream[T]") -> Iterator[T]:
        pass

    def visit_filter_stream(self, s: "FilterStream[T]") -> Iterator[T]:
        pass

    def visit_flatten_stream(self, s: "FlattenStream[T]") -> Iterator[T]:
        pass

    def visit_group_stream(self, s: "GroupStream[T]") -> Iterator[T]:
        pass

    def visit_map_stream(self, s: "MapStream[U, T]") -> Iterator[T]:
        pass

    def visit_observe_stream(self, s: "ObserveStream[T]") -> Iterator[T]:
        pass

    def visit_skip_stream(self, s: "SkipStream[T]") -> Iterator[T]:
        pass

    def visit_take_stream(self, s: "TakeStream[T]") -> Iterator[T]:
        pass

    def visit_throttle_stream(self, s: "ThrottleStream[T]") -> Iterator[T]:
        pass

    def visit_stream(self, s: "stream[T]") -> Iterator[T]:
        pass
