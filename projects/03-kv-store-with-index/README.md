# Project 3: Key-Value Store With an Index

Pairs with: [Curriculum Day 4 — Databases 101](../../curriculum/week-1-foundations/04-databases-101.md)

## Task

Build a tiny append-only key-value store backed by a file, in `kvstore.py`:

- `KVStore(path)` — opens (creating if needed) a store backed by the file at `path`.
- `.put(key, value)` — appends a `key,value` line to the file. (Append-only: an update is a new line with the same key; the latest line for a key wins.)
- `.get(key)` — **without an index**: scans the file from the start looking for the *last* line matching `key`. This is deliberately slow — the point is to feel it.
- `.build_index()` — scans the file once and builds an in-memory `dict[key] -> byte_offset` pointing at each key's latest line.
- `.get_indexed(key)` — uses the index to `seek()` directly to the right byte offset and read just that line.

## What to measure

Write a quick benchmark (a `benchmark.py`, not graded, just for you) that:
1. Inserts 50,000 keys.
2. Times 1,000 random `get()` calls (unindexed).
3. Calls `build_index()`.
4. Times 1,000 random `get_indexed()` calls.

You should see an order-of-magnitude difference. This is [Day 4](../../curriculum/week-1-foundations/04-databases-101.md)'s "index turns an O(n) scan into an O(1) lookup" made concrete, not just asserted.

## Self-check

```
pytest test_kvstore.py
```

## Later exercises

- **Day 8 (sharding)**: extend this with a `shard(key) -> shard_id` function and split into N files.
- **Day 9 (consistency)**: write a `CONSISTENCY.md` on which operations would need strong vs. eventual consistency if this were distributed.
