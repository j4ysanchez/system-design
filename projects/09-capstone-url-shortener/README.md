# Project 9 (Capstone): URL Shortener

Pairs with: [Curriculum Day 18 — Capstone Interview Problems](../../curriculum/week-3-architecture-and-reliability/18-capstone-interview-problems.md), problem #1

This is the culmination project — it deliberately reuses pieces from earlier projects instead of building everything from scratch, the same way a real system reuses well-understood building blocks.

## Task

Implement `shortener.py`, backed by a real SQLite database (`sqlite3`, standard library — no server to run):

- `UrlShortener(db_path=":memory:", cache=None, rate_limiter=None)`
  - `db_path` — SQLite file (or `:memory:` for tests).
  - `cache` — optional object with `.get(key)` / `.put(key, value)` — pass in your [Project 4 LRUCache](../04-lru-cache/lru_cache.py) here.
  - `rate_limiter` — optional object with `.allow(client_id) -> bool` — pass in your [Project 7 TokenBucketLimiter](../07-rate-limiter/rate_limiter.py) here.

- `.shorten(long_url: str, client_id: str) -> str` — checks the rate limiter first (raise `RateLimitExceeded` if not allowed); generates a short code (base62, ~7 chars is enough for billions of URLs — compute why, using [Day 3's estimation](../../curriculum/week-1-foundations/03-capacity-estimation.md) approach, in a comment); stores `(short_code, long_url)` in SQLite; returns the short code.

- `.resolve(short_code: str) -> str | None` — checks the cache first; on a cache hit, return immediately. On a miss, query SQLite, populate the cache, and return the result (or `None` if not found). This is the cache-aside pattern from [Day 6](../../curriculum/week-2-scaling-and-distribution/06-caching.md), applied to a real read path.

## Design questions to answer in a `DESIGN.md` in this folder (not code-checked, but do it — this is the actual interview skill)

1. Using your Day 3 capacity calculator: at 100 shortens/sec and 10,000 resolves/sec, what's your storage growth over 5 years, and does a single SQLite file remain viable, or would you need [sharding](../../curriculum/week-2-scaling-and-distribution/08-database-scaling.md)?
2. Which operation(s) need strong consistency vs. can tolerate eventual consistency, per [Day 9](../../curriculum/week-2-scaling-and-distribution/09-consistency-and-cap.md)?
3. If this were deployed across 3 app servers, what breaks with an in-memory rate limiter and in-memory cache per server (tie back to [Day 5](../../curriculum/week-1-foundations/05-scalability-basics.md) and [Day 12](../../curriculum/week-2-scaling-and-distribution/12-rate-limiting.md))?

## Self-check

```
pytest test_shortener.py
```
