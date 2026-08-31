# 10. Consistent Hashing

## Concept

A naive way to shard data across N servers is `hash(key) % N`. It works — until N changes (a server is added or removed), at which point *almost every key* maps to a different server, forcing a massive, simultaneous re-shuffle of data.

**Consistent hashing** fixes this: both servers and keys are hashed onto the same circular space (a "hash ring"). A key belongs to the first server found going clockwise from its position on the ring. When a server is added or removed, only the keys between it and its neighbor need to move — everything else stays put. **Virtual nodes** (each physical server gets many points on the ring, not one) smooth out uneven load distribution that a small number of real nodes would otherwise cause.

## Why it matters

This single idea underlies sharded databases, distributed caches, load balancer routing, and CDNs — anywhere you need "the same key should consistently land on the same node, and adding/removing nodes shouldn't be catastrophic." It's one of the most commonly *named* topics in system design interviews specifically because the naive `% N` approach seems fine until you ask "what happens when you scale from 4 to 5 servers," and the answer (almost everything moves) is the whole point of the topic.

## Progressive examples

1. **Tier 1 — the problem with `% N`.** 4 cache servers, `hash(key) % 4`. Compute which server a handful of keys land on. Now change to 5 servers and recompute — observe that nearly every key's assigned server changed, meaning a near-total cache flush right when you scaled up (the worst possible timing).
2. **Tier 2 — a basic hash ring.** Place the same 4 servers as points on a hash ring (hash their IDs to positions 0–359°). Place the same keys on the ring by hashing them too; each key belongs to the next server clockwise. Add a 5th server — verify only the keys between the new server and its counter-clockwise neighbor move.
3. **Tier 3 — uneven load with virtual nodes.** With only 4 real points on the ring, one server might end up owning a disproportionate arc (say 40% of the ring) just from where its hash happened to land. Give each server 100 virtual points scattered around the ring instead of 1 — the law of large numbers evens out each server's share of the keyspace close to 25% each.

## Hands-on exercise

→ [Project 6: consistent hashing ring](../../projects/06-consistent-hashing-ring/) — implement a hash ring with virtual nodes, and write a test that adds/removes a server and measures what fraction of keys actually moved (it should be close to `1/N`, not close to 100%).

## Reading

- [Consistent Hashing (original concept, explained plainly) — Toptal](https://www.toptal.com/big-data/consistent-hashing)
- [Amazon's Dynamo paper, §4.2 (the paper that popularized this for distributed systems)](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf)

## Video

- [Gaurav Sen — Consistent Hashing (YouTube)](https://www.youtube.com/@gkcs)

## Case study

Discord and Cassandra both use consistent hashing to distribute data (chat shards, and rows, respectively) across a dynamically resizable cluster of nodes without a full-cluster reshuffle every time capacity changes — the exact Tier 2/3 mechanic, running at production scale.
