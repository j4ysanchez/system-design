# 6. Caching

## Concept

A cache stores a cheap-to-read copy of expensive-to-compute or expensive-to-fetch data. Layers, from closest to the user to furthest:

- **Client-side cache** — browser cache, mobile app local storage.
- **CDN cache** — caches static (and sometimes dynamic) HTTP responses at edge locations near the user.
- **Application/server-side cache** — an in-memory store (Redis, Memcached) in front of the database.
- **Database cache** — the DB's own internal buffer pool.

Key strategies:
- **Cache-aside (lazy loading)** — app checks cache; on miss, reads DB and populates cache. Simple, but the first request after an eviction is always slow.
- **Write-through** — every write goes to the cache and the DB together. Reads are always fresh; writes are slower.
- **Write-back** — write to cache immediately, flush to DB later (async). Fast writes, risk of data loss if the cache dies before flushing.
- **Invalidation** — the hard part. TTL (expire after N seconds, simple but can serve stale data), or explicit invalidation on write (correct but requires tracking every place data could change).

## Why it matters

Caching is usually the single highest-leverage fix for a slow system — cutting database load 10-100x. But "cache invalidation" is a genuinely famous hard problem (one of the "two hard things in computer science") — get it wrong and you serve stale or, worse, *inconsistent* data (user updates their name, sees the old one on refresh). Interviewers probe specifically for whether you've thought about invalidation, not just "add a cache."

## Progressive examples

1. **Tier 1 — single cache, cache-aside.** A product page hits the DB on every load. Add a Redis cache-aside layer with a 60-second TTL. Reads drop dramatically; worst case, product info is up to 60s stale — acceptable for a product description.
2. **Tier 2 — cache + explicit invalidation.** Now cache a user's account balance. A 60-second stale balance after a purchase is *not* acceptable. Switch to write-through (update cache and DB atomically on every balance change) or explicit invalidation (delete the cache key on write, let the next read repopulate it).
3. **Tier 3 — multi-layer cache with a stampede problem.** A celebrity's profile page gets 50,000 requests/sec. Its cache entry expires — now 50,000 requests simultaneously miss and hammer the DB at once ("cache stampede" / "thundering herd"). Solutions: lock so only one request repopulates the cache while others wait, or serve stale-while-revalidate (return the expired value immediately while one request refreshes it in the background).

## Hands-on exercise

→ [Project 4: LRU cache](../../projects/04-lru-cache/) — implement a fixed-size in-memory cache with O(1) get/put and LRU eviction, the data structure Redis and most in-process caches use internally.

## Reading

- [AWS — Caching Strategies and Best Practices](https://aws.amazon.com/caching/best-practices/)
- [Designing Data-Intensive Applications, Ch. 3 (caching sections)](https://dataintensive.net/)

## Video

- [ByteByteGo — Caching Strategies (YouTube)](https://www.youtube.com/@ByteByteGo)

## Case study

Facebook's TAO and Memcached-at-scale papers describe caching hundreds of millions of reads/sec in front of MySQL, with explicit invalidation propagated on every write — the write-through/invalidate pattern from Tier 2, at a scale where a stampede (Tier 3) is a daily operational reality rather than a hypothetical.
