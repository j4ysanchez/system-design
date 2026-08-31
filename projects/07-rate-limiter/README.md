# Project 7: Rate Limiter

Pairs with: [Curriculum Day 12 — Rate Limiting](../../curriculum/week-2-scaling-and-distribution/12-rate-limiting.md)

## Task

Implement three rate limiters in `rate_limiter.py`, each with the same interface:

- `.allow(client_id: str) -> bool` — returns whether a request from `client_id` should be allowed *right now*.

All limiters take a fake, injectable clock (a `now_fn: Callable[[], float]` defaulting to `time.time`) so tests can control time precisely instead of using real `sleep()` calls.

1. **`FixedWindowLimiter(max_requests, window_seconds, now_fn=time.time)`** — counts requests per `client_id` in the current fixed window (`floor(now / window_seconds)`), resets the counter each new window.
2. **`SlidingWindowLimiter(max_requests, window_seconds, now_fn=time.time)`** — keeps a rolling log of request timestamps per client and counts only those within `[now - window_seconds, now]`.
3. **`TokenBucketLimiter(rate_per_second, bucket_size, now_fn=time.time)`** — each client has a bucket that refills continuously at `rate_per_second`, capped at `bucket_size`; `.allow()` consumes one token if available.

## What to prove

Write a test that specifically demonstrates the **fixed-window boundary-burst flaw**: with `max_requests=10, window_seconds=60`, send 10 requests at `t=59.9` (all allowed, end of window 0) and 10 more at `t=60.1` (all allowed, start of window 1) — 20 requests in 0.2 real seconds, double the intended rate. Then show `SlidingWindowLimiter` correctly rejects the second batch.

## Self-check

```
pytest test_rate_limiter.py
```

## Stretch goal (Day 12, Tier 3)

Add a `SharedTokenBucketLimiter` backed by a plain `dict` passed in externally (simulating a shared store like Redis) instead of instance state, and write a test with two separate limiter instances sharing the same dict — proving a single logical limit holds even when "requests" arrive at two different "servers."
