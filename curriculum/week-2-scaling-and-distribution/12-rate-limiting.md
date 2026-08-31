# 12. Rate Limiting

## Concept

A rate limiter restricts how many requests a client (per user, per IP, per API key) can make in a time window, protecting a system from being overwhelmed — whether by abuse, a runaway client bug, or a legitimate traffic spike.

Common algorithms:
- **Fixed window** — count requests in a fixed clock window (e.g., per calendar minute). Simple, but allows a burst of 2x the limit right at the window boundary (e.g., max requests at 11:59:59 and again at 12:00:00).
- **Sliding window** — count requests in a rolling window ending "now," avoiding the boundary-burst problem, at the cost of more bookkeeping.
- **Token bucket** — a bucket holds tokens that refill at a steady rate; each request consumes a token, and requests are rejected when the bucket is empty. Naturally allows short bursts (up to the bucket size) while enforcing a steady average rate.
- **Leaky bucket** — requests are queued and processed at a fixed steady rate, smoothing bursts into a constant output rate rather than allowing them.

## Why it matters

Without rate limiting, one misbehaving client (a buggy retry loop, a scraper, or an attacker) can consume capacity meant for everyone else, or take the whole system down — this is the practical, everyday version of a denial-of-service problem, not just a theoretical one. It's also one of the most commonly asked standalone system design interview questions specifically because it requires reasoning about *where* to enforce it (client, gateway, per-service) and *how it behaves distributed across multiple servers*, not just picking an algorithm.

## Progressive examples

1. **Tier 1 — single server, fixed window.** Limit each API key to 100 requests/minute on one server, using an in-memory counter keyed by API key + current minute, reset every 60s. Cheap, but demonstrate the boundary-burst flaw described above with a quick timeline.
2. **Tier 2 — single server, token bucket.** Replace it with a token bucket (refill rate = 100/min, bucket size = 20) to smooth that boundary issue and explicitly allow short legitimate bursts (a user quickly retrying a few times) without allowing sustained abuse.
3. **Tier 3 — distributed rate limiting.** The API now runs behind a [load balancer](07-load-balancing.md) across 5 servers. An in-memory counter per server means the *effective* limit is now 500/min (100 × 5), not 100 — each server only sees its own slice of traffic. Fix: move the counter to a shared store (Redis, using `INCR` + `EXPIRE`, or a Redis-native token bucket script) so all 5 servers check and update the same counter — reconnecting to why [caching/shared state](06-caching.md) exists in the first place.

## Hands-on exercise

→ [Project 7: rate limiter](../../projects/07-rate-limiter/) — implement fixed-window, sliding-window, and token-bucket limiters, with tests that specifically demonstrate the fixed-window boundary-burst flaw and confirm the other two avoid it.

## Reading

- [Stripe — How we built rate limiting for the Stripe API](https://stripe.com/blog/rate-limiters)
- [System Design Primer — related: throttling patterns](https://github.com/donnemartin/system-design-primer)

## Video

- [ByteByteGo — Rate Limiting Algorithms Explained (YouTube)](https://www.youtube.com/@ByteByteGo)

## Case study

Stripe's public writeup on their rate limiter is one of the most concrete, widely cited real-world implementations of the token-bucket-at-scale problem (Tier 3) — worth reading in full once you've built your own, to compare your design decisions against a production system's.
