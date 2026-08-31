# Project 6: Consistent Hashing Ring

Pairs with: [Curriculum Day 10 — Consistent Hashing](../../curriculum/week-2-scaling-and-distribution/10-consistent-hashing.md)

## Task

Implement a consistent hash ring with virtual nodes in `hash_ring.py`:

- `HashRing(nodes=(), virtual_nodes=100)` — builds a ring. Each real node gets `virtual_nodes` points on the ring (hash `f"{node}#{i}"` for `i` in `range(virtual_nodes)`).
- `.add_node(node)` — adds a real node's virtual points to the ring.
- `.remove_node(node)` — removes them.
- `.get_node(key) -> node` — hashes `key` and returns the real node owning the first ring position clockwise from it.

Use `hashlib.md5` (or similar) for hashing, mapped into a fixed integer space, with points kept in sorted order for efficient lookup (`bisect` module).

## What to measure

Write a script (`benchmark.py`, not graded) that:
1. Builds a ring with 4 nodes and 10,000 keys, records `key -> node` for all of them.
2. Adds a 5th node.
3. Recomputes `key -> node` for all 10,000 keys and counts how many **changed**.

With consistent hashing + virtual nodes, roughly `1/5` of keys should move — nowhere near the ~100% you'd get with naive `hash(key) % N`. This is the entire point of the topic, made empirical instead of theoretical.

## Self-check

```
pytest test_hash_ring.py
```

Includes a test that specifically asserts the fraction of remapped keys after adding a node stays well under a "near-total reshuffle" threshold.
