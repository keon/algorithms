"""The comparison used by sorting and minimum-first storage."""

from typing import Protocol, TypeVar

_C = TypeVar("_C", bound="Comparable")


class Comparable(Protocol):
    """Values must support less-than comparisons with their own type."""

    def __lt__(self: _C, other: _C, /) -> bool: ...
