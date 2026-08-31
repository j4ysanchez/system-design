"""Fixed-capacity LRU cache with O(1) get/put.

See README.md for the spec and the hint about dict + doubly-linked list.
"""
from __future__ import annotations


class _Node:
    __slots__ = ("key", "value", "prev", "next")

    def __init__(self, key=None, value=None):
        self.key = key
        self.value = value
        self.prev: "_Node | None" = None
        self.next: "_Node | None" = None


class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._map: dict = {}
        # TODO: set up sentinel head/tail nodes for your doubly-linked list,
        # e.g. self._head/self._tail, linked to each other, so real nodes
        # are always inserted between them (avoids null-checks at the ends).

    def get(self, key):
        """TODO: return value if key is present (and move it to
        most-recently-used position), else return None."""
        raise NotImplementedError

    def put(self, key, value) -> None:
        """TODO: insert/update key/value as most-recently-used. If this
        exceeds self.capacity, evict the least-recently-used entry first."""
        raise NotImplementedError
