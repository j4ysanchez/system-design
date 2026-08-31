# 8. Database Scaling: Replication & Sharding

## Concept

- **Replication** — copy the same data onto multiple database servers. Typically **leader-follower**: writes go to one leader, which streams changes to followers; reads can be served from any replica. Increases read capacity and provides failover, but followers can lag behind the leader (**replication lag**), meaning a follower read can return stale data.
- **Sharding (partitioning)** — split the data itself across multiple servers, each holding a subset (e.g., users A–M on shard 1, N–Z on shard 2). Increases both read *and* write capacity, but queries that span shards (a join across A–M and N–Z) become expensive, and picking a good shard key is critical (a bad key creates "hot shards" that get disproportionate traffic).

These two techniques are usually combined: shard for write scale, replicate each shard for read scale and failover.

## Why it matters

A single database server has a hard ceiling on write throughput no matter how big you make the box (vertical scaling has a ceiling too — see [Scalability basics](../week-1-foundations/05-scalability-basics.md)). Replication and sharding are how you push past that ceiling, but both trade away something: replication trades consistency (a stale follower read) and sharding trades query flexibility (no more free joins/transactions across the whole dataset). This tradeoff is the practical, concrete version of the [CAP theorem](09-consistency-and-cap.md) you'll cover next.

## Progressive examples

1. **Tier 1 — read replicas.** One leader DB is overwhelmed by read traffic (reports, dashboards) while writes are fine. Add 2 read replicas; route all `SELECT` queries to them, all writes to the leader. Immediately ask: what happens if a user writes data, then immediately reads it back and it hits a lagging replica that hasn't caught up yet? (This is "read-your-writes consistency" — a real bug class.)
2. **Tier 2 — leader failover.** The leader crashes. A follower must be promoted to the new leader. If this is manual, you have downtime until an operator acts; if automatic, you need a way to detect the failure and elect a new leader without two nodes both thinking they're the leader ("split brain") — a preview of [consensus basics](../week-3-architecture-and-reliability/15-reliability-and-consensus.md).
3. **Tier 3 — sharding by key.** Writes have outgrown a single leader even with replicas. Shard the `users` table by `user_id % 4` across 4 database clusters (each with its own replicas). Now: "get all orders for a user" is still one shard (good, shard key chosen well), but "get total revenue across all users" now requires querying all 4 shards and aggregating in the application — a query that used to be a single `SUM()` is now distributed work.

## Hands-on exercise

No new project — extend [Project 3's](../../projects/03-kv-store-with-index/) KV store with a `shard(key) -> shard_id` function using a simple hash-mod, split the data file into N shard files accordingly, and write a `get`/`put` that routes to the right shard file. This is sharding's core mechanic without needing a real distributed cluster.

## Reading

- [Designing Data-Intensive Applications, Ch. 5–6 (Replication, Partitioning)](https://dataintensive.net/)
- [MongoDB — Sharding concepts](https://www.mongodb.com/docs/manual/sharding/)

## Video

- [Hussein Nasser — Database Replication Explained (YouTube)](https://www.youtube.com/@hnasr)

## Case study

Instagram shards Postgres by user ID with a custom ID-generation scheme that encodes the shard into the ID itself, so a client can route directly to the correct shard without a lookup — a well-known real-world answer to "how do you pick a shard key" that you'll want to reference in interviews.
