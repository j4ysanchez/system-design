# Project 2: REST API with Pagination + Capacity Calculator

Pairs with: [Curriculum Day 2 — APIs & Communication](../../curriculum/week-1-foundations/02-apis-and-communication.md) and [Day 3 — Capacity Estimation](../../curriculum/week-1-foundations/03-capacity-estimation.md)

## Task, part 1: paginated REST API

Implement an in-memory "articles" resource in `api.py`:

- `create_article(title, body) -> dict` — adds an article with an auto-incrementing `id` and `created_at`, returns it.
- `list_articles(cursor=None, limit=10) -> dict` — returns `{"items": [...], "next_cursor": ... or None}`.

Use **cursor-based pagination**, not offset-based: `cursor` is the `id` of the last item seen, and you return the next `limit` items with `id > cursor`, ordered by `id`. This avoids the classic offset-pagination bug where inserting a new item shifts every subsequent page and can duplicate or skip rows for a client paging through.

## Task, part 2: capacity calculator

Implement `estimate(dau, requests_per_user_per_day, avg_payload_bytes, retention_days) -> dict` in `capacity.py`, returning:

- `qps` — average requests/sec
- `daily_bandwidth_bytes`
- `total_storage_bytes` — assuming every request is stored for `retention_days`

You'll reuse this for every problem in the [capstone](../../curriculum/week-3-architecture-and-reliability/18-capstone-interview-problems.md).

## Self-check

```
pytest test_api.py test_capacity.py
```

## Later (Day 5 exercise)

Add a `used_by` note: this same `api.py` is reused in the [Scalability basics](../../curriculum/week-1-foundations/05-scalability-basics.md) exercise, where you deliberately add a stateful in-memory counter to observe multi-instance desync.
