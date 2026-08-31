# 7. Load Balancing

## Concept

A load balancer sits in front of multiple servers and distributes incoming traffic across them.

- **L4 (transport layer)** — routes based on IP/port, doesn't look at HTTP content. Fast, protocol-agnostic.
- **L7 (application layer)** — routes based on HTTP content (URL path, headers, cookies). Slower per-request but enables smart routing (`/api/*` → API servers, `/static/*` → static servers).
- **Algorithms**: round robin (rotate evenly), least connections (send to the server with fewest active requests), consistent hashing (same client/key always routes to the same server — previewed here, detailed in [Consistent hashing](10-consistent-hashing.md)).
- **Health checks** — the load balancer periodically pings each backend; a failing server is automatically removed from rotation.

## Why it matters

This is the mechanism that makes horizontal scaling ([Scalability basics](../week-1-foundations/05-scalability-basics.md)) actually work in practice — without something distributing traffic, adding more servers does nothing. It's also your first real single-point-of-failure design problem: if the load balancer itself goes down, everything behind it is unreachable, which is why production load balancers are themselves deployed redundantly (active-passive pair, or DNS round-robin across multiple LBs).

## Progressive examples

1. **Tier 1 — round robin across identical servers.** 3 identical stateless app servers behind an L7 load balancer, round robin. Traffic splits evenly because every request costs roughly the same amount of work.
2. **Tier 2 — uneven request costs.** Some requests are cheap (`GET /health`) and some are expensive (`POST /generate-report`, takes 5s). Round robin now sends a slow server just as many *requests* but far more *work* than a fast one. Switch to least-connections so busy servers get fewer new requests until they catch up.
3. **Tier 3 — a server dies mid-traffic.** One of the 3 servers crashes. Health checks detect it within a few seconds and pull it from rotation — but what happens to the in-flight requests it was holding? This is where you need to reason about timeouts, retries, and idempotency (previewed here, covered fully in [Reliability](../week-3-architecture-and-reliability/15-reliability-and-consensus.md)) — a naive retry of a non-idempotent request (e.g., "charge $10") can double-charge a user.

## Hands-on exercise

→ [Project 5: load balancer simulator](../../projects/05-load-balancer-sim/) — implement round robin and least-connections routing over a set of mock backend workers with randomized processing times, and compare total throughput.

## Reading

- [NGINX — Load Balancing Algorithms explained](https://www.nginx.com/resources/glossary/load-balancing/)
- [System Design Primer — "Load balancer"](https://github.com/donnemartin/system-design-primer#load-balancer)

## Video

- [Gaurav Sen — Load Balancing (YouTube)](https://www.youtube.com/@gkcs)

## Case study

HAProxy and NGINX are the two load balancers you'll see referenced constantly in real architecture diagrams; cloud providers' managed equivalents (AWS ELB/ALB, GCP Load Balancer) implement the same L4/L7 split and health-check model described above, just fully managed.
