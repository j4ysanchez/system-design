"""In-memory pub/sub broker.

See README.md for the spec.
"""
from __future__ import annotations

from typing import Callable


class InMemoryBroker:
    def __init__(self):
        self._subscribers: dict[str, list[Callable[[dict], None]]] = {}

    def subscribe(self, topic: str, handler: Callable[[dict], None]) -> None:
        """TODO: register `handler` to be called whenever a message is
        published on `topic`."""
        raise NotImplementedError

    def publish(self, topic: str, message: dict) -> None:
        """TODO: call every handler subscribed to `topic`, in subscription
        order, passing `message`. If there are no subscribers, do nothing.
        """
        raise NotImplementedError
