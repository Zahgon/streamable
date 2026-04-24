from abc import ABC
import logging
from typing import TYPE_CHECKING, List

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


class ReprVisitor(Visitor[str], ABC):
    __slots__ = ("operation_reprs", "max_len")

    def __init__(self, max_len: int = 80) -> None:
        self.operation_reprs: List[str] = []
        self.max_len = max_len

    def visit_buffer_stream(self, s: "BufferStream") -> str:
        pass

    def visit_catch_stream(self, s: "CatchStream") -> str:
        pass

    def visit_do_stream(self, s: "DoStream") -> str:
        pass

    def visit_filter_stream(self, s: "FilterStream") -> str:
        pass

    def visit_flatten_stream(self, s: "FlattenStream") -> str:
        pass

    def visit_group_stream(self, s: "GroupStream") -> str:
        pass

    def visit_map_stream(self, s: "MapStream") -> str:
        pass

    def visit_observe_stream(self, s: "ObserveStream") -> str:
        pass

    def visit_skip_stream(self, s: "SkipStream") -> str:
        pass

    def visit_take_stream(self, s: "TakeStream") -> str:
        pass

    def visit_throttle_stream(self, s: "ThrottleStream") -> str:
        pass

    def visit_stream(self, s: "stream") -> str:
        pass

    @classmethod
    def to_string(cls, o: object) -> str:
        pass
