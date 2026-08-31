"""Idempotent consumer wrapper, to survive at-least-once delivery.

See README.md for the spec.
"""
from __future__ import annotations

from typing import Callable


class IdempotentConsumer:
    def __init__(self, handler: Callable[[dict], None]):
        self._handler = handler
        self._seen_ids: set = set()
        self.duplicates_skipped = 0

    def handle(self, message: dict) -> None:
        """TODO: if message["id"] has been seen before, increment
        self.duplicates_skipped and return without calling the handler.
        Otherwise call self._handler(message) and record the id as seen.
        """
        raise NotImplementedError
