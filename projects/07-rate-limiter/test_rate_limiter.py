from rate_limiter import FixedWindowLimiter, SlidingWindowLimiter, TokenBucketLimiter


class FakeClock:
    def __init__(self, t: float = 0.0):
        self.t = t

    def __call__(self) -> float:
        return self.t


def test_fixed_window_allows_up_to_max_then_rejects():
    clock = FakeClock(0.0)
    limiter = FixedWindowLimiter(max_requests=3, window_seconds=60, now_fn=clock)
    assert [limiter.allow("u1") for _ in range(3)] == [True, True, True]
    assert limiter.allow("u1") is False


def test_fixed_window_resets_on_new_window():
    clock = FakeClock(0.0)
    limiter = FixedWindowLimiter(max_requests=2, window_seconds=60, now_fn=clock)
    assert limiter.allow("u1") is True
    assert limiter.allow("u1") is True
    assert limiter.allow("u1") is False
    clock.t = 61.0  # new window
    assert limiter.allow("u1") is True


def test_fixed_window_boundary_burst_flaw():
    """Demonstrates the known flaw: up to 2x max_requests can slip through
    right at a window boundary."""
    clock = FakeClock(59.9)
    limiter = FixedWindowLimiter(max_requests=10, window_seconds=60, now_fn=clock)
    allowed_before = sum(limiter.allow("u1") for _ in range(10))
    clock.t = 60.1  # crossed into the next window
    allowed_after = sum(limiter.allow("u1") for _ in range(10))
    assert allowed_before == 10
    assert allowed_after == 10  # 20 requests allowed in 0.2s — the flaw


def test_sliding_window_rejects_the_same_burst():
    clock = FakeClock(59.9)
    limiter = SlidingWindowLimiter(max_requests=10, window_seconds=60, now_fn=clock)
    allowed_before = sum(limiter.allow("u1") for _ in range(10))
    clock.t = 60.1
    allowed_after = sum(limiter.allow("u1") for _ in range(10))
    assert allowed_before == 10
    assert allowed_after == 0  # still within the 60s rolling window


def test_sliding_window_allows_again_once_old_requests_age_out():
    clock = FakeClock(0.0)
    limiter = SlidingWindowLimiter(max_requests=5, window_seconds=60, now_fn=clock)
    for _ in range(5):
        assert limiter.allow("u1") is True
    assert limiter.allow("u1") is False
    clock.t = 61.0
    assert limiter.allow("u1") is True


def test_token_bucket_allows_bursts_up_to_bucket_size():
    clock = FakeClock(0.0)
    limiter = TokenBucketLimiter(rate_per_second=1, bucket_size=5, now_fn=clock)
    assert [limiter.allow("u1") for _ in range(5)] == [True] * 5
    assert limiter.allow("u1") is False


def test_token_bucket_refills_over_time():
    clock = FakeClock(0.0)
    limiter = TokenBucketLimiter(rate_per_second=1, bucket_size=5, now_fn=clock)
    for _ in range(5):
        limiter.allow("u1")
    assert limiter.allow("u1") is False
    clock.t = 3.0  # 3 seconds pass -> 3 tokens refilled
    assert limiter.allow("u1") is True
    assert limiter.allow("u1") is True
    assert limiter.allow("u1") is True
    assert limiter.allow("u1") is False


def test_token_bucket_does_not_exceed_bucket_size():
    clock = FakeClock(0.0)
    limiter = TokenBucketLimiter(rate_per_second=1, bucket_size=5, now_fn=clock)
    clock.t = 1000.0  # huge idle gap
    assert sum(limiter.allow("u1") for _ in range(10)) == 5  # capped at bucket_size
