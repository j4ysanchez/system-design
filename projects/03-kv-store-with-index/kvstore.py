"""Append-only file-backed key-value store, with and without an index.

See README.md for the spec. Storage format: one `key,value\\n` line per put,
latest line for a given key wins.
"""
from __future__ import annotations

import os


class KVStore:
    def __init__(self, path: str):
        self.path = path
        if not os.path.exists(path):
            open(path, "w").close()
        self._index: dict[str, int] | None = None

    def put(self, key: str, value: str) -> None:
        """TODO: append "key,value\\n" to the file. Invalidate any built index."""
        raise NotImplementedError

    def get(self, key: str) -> str | None:
        """TODO: scan the file from the start, return the value from the LAST
        line matching `key`, or None if not found. Deliberately O(n)."""
        raise NotImplementedError

    def build_index(self) -> None:
        """TODO: scan the file once, record each key's most recent line's
        starting byte offset in self._index (dict[key] -> offset)."""
        raise NotImplementedError

    def get_indexed(self, key: str) -> str | None:
        """TODO: use self._index to seek() directly to the key's line and
        read just that line. Build the index first if it doesn't exist yet.
        """
        raise NotImplementedError
