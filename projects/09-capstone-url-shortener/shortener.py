"""URL shortener: SQLite storage + optional cache-aside + optional rate limiting.

See README.md for the spec. This project intentionally accepts a cache and
rate limiter as injected dependencies so you can plug in your Project 4 and
Project 7 implementations directly.
"""
from __future__ import annotations

import sqlite3
import string


class RateLimitExceeded(Exception):
    pass


_ALPHABET = string.digits + string.ascii_lowercase + string.ascii_uppercase  # base62


def _encode_base62(n: int) -> str:
    """TODO: encode a non-negative int as a base62 string using _ALPHABET.
    (0 -> "0"). This is the short-code generation scheme.
    """
    raise NotImplementedError


class UrlShortener:
    def __init__(self, db_path: str = ":memory:", cache=None, rate_limiter=None):
        self.conn = sqlite3.connect(db_path)
        self.cache = cache
        self.rate_limiter = rate_limiter
        self._init_db()

    def _init_db(self) -> None:
        """TODO: create a `urls` table (short_code TEXT PRIMARY KEY,
        long_url TEXT) if it doesn't already exist.
        """
        raise NotImplementedError

    def shorten(self, long_url: str, client_id: str = "anonymous") -> str:
        """TODO:
        - If self.rate_limiter is set and .allow(client_id) is False,
          raise RateLimitExceeded.
        - Generate a short code (e.g. base62-encode an auto-incrementing
          row id, or a hash of long_url — either is a defensible choice,
          just be able to explain the tradeoff).
        - Insert (short_code, long_url) into the urls table.
        - Return the short_code.
        """
        raise NotImplementedError

    def resolve(self, short_code: str) -> str | None:
        """TODO:
        - If self.cache is set, check it first; return on a hit.
        - On a miss (or no cache configured), query SQLite for long_url.
        - If self.cache is set and a row was found, populate the cache
          before returning.
        - Return None if short_code doesn't exist.
        """
        raise NotImplementedError
