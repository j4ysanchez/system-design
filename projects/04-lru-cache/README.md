# Project 4: LRU Cache

Pairs with: [Curriculum Day 6 — Caching](../../curriculum/week-2-scaling-and-distribution/06-caching.md)

## Task

Implement a fixed-capacity LRU (Least Recently Used) cache in `lru_cache.py`:

- `LRUCache(capacity)` — a cache holding at most `capacity` items.
- `.get(key) -> value | None` — return the value if present (and mark it as most recently used), else `None`.
- `.put(key, value)` — insert or update. If this exceeds capacity, evict the **least** recently used item first.

Both operations must be **O(1)**. This is the mechanic underneath Redis and most in-process caches — a naive "scan a list to find the oldest item" implementation is O(n) and defeats the purpose.

## Hint

O(1) get + put + eviction requires two data structures working together:
- A `dict` for O(1) key lookup.
- A doubly-linked list (or Python's `collections.OrderedDict`, which is a linked hash map under the hood) to track usage order, so the least-recently-used item is always at one end.

Try implementing it with a plain `dict` + your own doubly-linked list first — using `OrderedDict` directly is the "solution," and skips the part that teaches you why the structure works.

## Self-check

```
pytest test_lru_cache.py
```

## Stretch goal (Day 6, Tier 2/3)

Add a `ttl_seconds` option so entries also expire after a fixed time regardless of recency, and add a `get_or_compute(key, compute_fn)` method that simulates cache-aside loading — useful groundwork if you later build a cache stampede guard.
