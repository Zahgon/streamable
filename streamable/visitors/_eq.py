from typing import TYPE_CHECKING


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


class EqualityVisitor(Visitor[bool]):
    __slots__ = ("other",)

    def __init__(self, other: object):
        self.other: object = other

    def visit_catch_stream(self, s: "CatchStream") -> bool:
        pass

    def visit_do_stream(self, s: "DoStream") -> bool:
        pass

    def visit_filter_stream(self, s: "FilterStream") -> bool:
        pass

    def visit_flatten_stream(self, s: "FlattenStream") -> bool:
        pass

    def visit_group_stream(self, s: "GroupStream") -> bool:
        pass

    def visit_map_stream(self, s: "MapStream") -> bool:
        pass

    def visit_observe_stream(self, s: "ObserveStream") -> bool:
        pass

    def visit_skip_stream(self, s: "SkipStream") -> bool:
        pass

    def visit_take_stream(self, s: "TakeStream") -> bool:
        pass

    def visit_throttle_stream(self, s: "ThrottleStream") -> bool:
        pass

    def visit_buffer_stream(self, s: "BufferStream") -> bool:
        pass

    def visit_stream(self, s: "stream") -> bool:
        pass
