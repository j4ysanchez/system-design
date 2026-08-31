# 4. Databases 101

## Concept

- **SQL (relational)** — structured tables, enforced schema, relationships via foreign keys, strong support for transactions and joins. e.g. Postgres, MySQL.
- **NoSQL** — looser schema, built for horizontal scale or specific access patterns: document stores (MongoDB), key-value (Redis, DynamoDB), wide-column (Cassandra), graph (Neo4j).
- **Indexing** — a secondary data structure (usually a B-tree or hash) that lets the database find rows without scanning the whole table. The core tradeoff: indexes speed up reads on the indexed column but slow down writes (every write also updates the index) and cost storage.
- **Normalization** — splitting data into related tables to avoid duplication (a customer's address stored once, referenced by orders) vs. **denormalization** — duplicating data to avoid expensive joins, common once you scale reads.
- **ACID transactions** — Atomicity, Consistency, Isolation, Durability. The guarantee that a multi-step operation (transfer $10 from A to B) either fully happens or fully doesn't, even under concurrent access or a crash mid-operation.

## Why it matters

The database is usually the first bottleneck and the hardest part of a system to scale after the fact (stateless app servers are easy to add; a database holds state). Choosing SQL vs. NoSQL wrong, or forgetting an index on a column you query by, is the single most common root cause of "why is this system slow" in real production incidents — and the single most common "wait, why did you pick that" pushback in an interview.

## Progressive examples

1. **Tier 1 — a single table.** Model a `users` table for a login system: `id, email, password_hash, created_at`. Add a unique index on `email` — walk through why a login query (`WHERE email = ?`) is a full table scan without it, and O(log n) with it.
2. **Tier 2 — relationships.** Add `orders` (foreign key to `users`) and `order_items` (foreign key to `orders` and `products`). Write the join to get "all orders for a user with item details." Now ask: what happens to this query's cost as `orders` grows to 100M rows — does the foreign-key index save you, and where does it stop helping?
3. **Tier 3 — SQL vs NoSQL for a real access pattern.** A social app needs to store "who follows whom" for 500M users, and the only query that matters is "give me all followers of user X, fast." A relational join table works but a purpose-built key-value or wide-column store (Cassandra-style, partitioned by user ID) avoids the join entirely and scales horizontally more naturally. This is the moment "just use Postgres for everything" stops being the obvious answer — revisit in [Database scaling](../week-2-scaling-and-distribution/08-database-scaling.md).

## Hands-on exercise

→ [Project 3: key-value store with an index](../../projects/03-kv-store-with-index/) — build a tiny KV store backed by a file, then add an in-memory index and measure the lookup-speed difference with and without it.

## Reading

- [Use The Index, Luke — how indexes actually work](https://use-the-index-luke.com/)
- [Designing Data-Intensive Applications, Ch. 2–3](https://dataintensive.net/) (Martin Kleppmann) — the best single book for this whole curriculum if you only ever read one.

## Video

- [Hussein Nasser — SQL vs NoSQL (YouTube)](https://www.youtube.com/@hnasr)

## Case study

Instagram famously runs on sharded Postgres, not a "NoSQL at scale" story — proof that SQL scales further than most people assume when paired with the sharding and replication techniques in [Database scaling](../week-2-scaling-and-distribution/08-database-scaling.md). The "SQL vs NoSQL" decision is about access patterns and schema flexibility, not raw scale.
