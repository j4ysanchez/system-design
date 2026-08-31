# 5. Scalability Basics

## Concept

- **Vertical scaling** — make one machine bigger (more CPU/RAM). Simple, but has a ceiling and a single point of failure.
- **Horizontal scaling** — add more machines and split the work between them. No hard ceiling, but requires the work to actually be splittable, and introduces coordination problems (that's most of Week 2).
- **Stateless vs. stateful services** — a stateless service keeps no per-user data between requests (any server can handle any request), which is what makes horizontal scaling easy. A stateful service (holding a session, a WebSocket connection, an in-memory cache) ties a client to a specific server, which complicates scaling and failover.

## Why it matters

This is the fork in the road for almost every design decision that follows: if your app servers are stateless, load balancing (Week 2) is trivial — throw more identical boxes behind it. If they're stateful, you need sticky sessions, external session storage, or a rethink. Vertical scaling is often the *right* first move (it's free complexity-wise) — the mistake is either scaling vertically forever past its ceiling, or reaching for horizontal scaling and its coordination costs before you need to.

## Progressive examples

1. **Tier 1 — vertical only.** A small app server hits 80% CPU under load. Bump it from 2 to 8 cores. Cheap, no code changes — but note the ceiling: cloud providers cap instance size, and cost stops scaling linearly at the high end.
2. **Tier 2 — horizontal, stateless.** Traffic outgrows the biggest single instance. Run 5 identical stateless app servers behind a load balancer. Any request can go to any server because none of them hold session state locally — this only works because of the stateless design choice made earlier.
3. **Tier 3 — horizontal, stateful, and why it's harder.** Now add a login session stored in server memory. A user's second request might hit a different server that's never seen their session → they appear logged out. Fixing this means either sticky sessions (route the same user to the same server — reintroduces a scaling limit) or externalizing session state to shared storage (Redis) — which is the real-world reason "move state out of the app server" is a near-universal pattern, previewing [Caching](../week-2-scaling-and-distribution/06-caching.md).

## Hands-on exercise

No new project — go back to [Project 2's](../../projects/02-rest-api-pagination/) REST API and deliberately store a counter in a global in-memory variable, then run two instances of the server on different ports behind a manual round-robin script and observe the counter desync. This is the stateful-scaling bug you'll be avoiding for the rest of the curriculum.

## Reading

- [System Design Primer — "Scalability"](https://github.com/donnemartin/system-design-primer#scalability)
- [Scaling a Web Application (article) — vertical vs horizontal tradeoffs in practice](https://github.com/donnemartin/system-design-primer#horizontal-scaling)

## Video

- [Gaurav Sen — Vertical vs Horizontal Scaling (YouTube)](https://www.youtube.com/@gkcs)

## Case study

Stack Overflow famously ran on a small number of powerful, vertically-scaled servers for years longer than most companies at their traffic level — proof vertical scaling is a legitimate long-term strategy for read-heavy, well-optimized workloads, not just a stopgap. Contrast with Netflix, whose stateless microservices architecture scales almost entirely horizontally because their workload (millions of concurrent, largely independent streams) is naturally splittable.
