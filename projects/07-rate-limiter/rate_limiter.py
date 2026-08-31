"""Rate limiter implementations: fixed window, sliding window, token bucket.

See README.md for the spec. Every limiter takes an injectable now_fn so
tests can control time deterministically.
"""
from __future__ import annotations

import time
from typing import Callable


class FixedWindowLimiter:
    def __init__(self, max_requests: int, window_seconds: float, now_fn: Callable[[], float] = time.time):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.now_fn = now_fn
        # TODO: track per-client (window_index, count) state.

    def allow(self, client_id: str) -> bool:
        """TODO: compute the current window index as
        floor(now_fn() / window_seconds). If client's stored window differs
        from the current one, reset their count to 0. Increment and allow
        if count <= max_requests, else reject.
        """
        raise NotImplementedError


class SlidingWindowLimiter:
    def __init__(self, max_requests: int, window_seconds: float, now_fn: Callable[[], float] = time.time):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.now_fn = now_fn
        # TODO: track per-client list of request timestamps.

    def allow(self, client_id: str) -> bool:
        """TODO: drop timestamps older than now - window_seconds, then
        allow only if the remaining count < max_requests (and record this
        request's timestamp if allowed).
        """
        raise NotImplementedError


class TokenBucketLimiter:
    def __init__(self, rate_per_second: float, bucket_size: float, now_fn: Callable[[], float] = time.time):
        self.rate_per_second = rate_per_second
        self.bucket_size = bucket_size
        self.now_fn = now_fn
        # TODO: track per-client (tokens, last_refill_time) state.

    def allow(self, client_id: str) -> bool:
        """TODO: refill tokens based on elapsed time since last_refill_time
        (capped at bucket_size), then consume one token and allow if
        available, else reject.
        """
        raise NotImplementedError
