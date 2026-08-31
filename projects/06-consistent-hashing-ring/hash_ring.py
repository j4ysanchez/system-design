"""Consistent hashing ring with virtual nodes.

See README.md for the spec.
"""
from __future__ import annotations

import bisect
import hashlib


def _hash(key: str) -> int:
    return int(hashlib.md5(key.encode()).hexdigest(), 16)


class HashRing:
    def __init__(self, nodes: tuple = (), virtual_nodes: int = 100):
        self.virtual_nodes = virtual_nodes
        self._ring: dict[int, str] = {}  # hash position -> real node
        self._sorted_positions: list[int] = []
        for node in nodes:
            self.add_node(node)

    def add_node(self, node: str) -> None:
        """TODO: for i in range(self.virtual_nodes), hash f"{node}#{i}" to a
        ring position, store it in self._ring mapping position -> node, and
        keep self._sorted_positions sorted (bisect.insort)."""
        raise NotImplementedError

    def remove_node(self, node: str) -> None:
        """TODO: remove all of this node's virtual positions from
        self._ring and self._sorted_positions."""
        raise NotImplementedError

    def get_node(self, key: str) -> str | None:
        """TODO: hash `key`, then use bisect to find the first position in
        self._sorted_positions that is >= that hash (wrapping around to the
        first position if the hash is past the last one). Return the real
        node at that position, or None if the ring is empty."""
        raise NotImplementedError
