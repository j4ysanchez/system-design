# 14. CDNs & Geo-Distribution

## Concept

A **CDN (Content Delivery Network)** is a network of servers distributed globally that cache content close to users, so requests don't have to cross the planet to reach a single origin server. Building on [Day 1's networking](../week-1-foundations/01-client-server-networking.md): a CDN typically uses **anycast** or geo-DNS so a user's request is routed to the nearest edge location automatically.

- **Static content** (images, CSS, JS, video) is the classic CDN use case — cache it at the edge with a long TTL.
- **Dynamic content** can also be cached at the edge for short periods, or accelerated even when not cacheable (CDNs often provide faster routing to origin even on a cache miss).
- **Multi-region deployment** — beyond just caching content, running full application servers and databases in multiple geographic regions, so a user's *entire* request (not just static assets) is served nearby. This adds real complexity: which region is authoritative for writes, how data replicates between regions, and what happens if one region goes down entirely.

## Why it matters

Latency has a physical floor — light (and therefore data) takes roughly 130-150ms round-trip to cross from the US to Asia, no amount of server optimization changes that. For a global product, a CDN is often the single highest-leverage latency fix, and it's also a load-shedding mechanism: every request served from a cached edge is a request your origin server never sees.

## Progressive examples

1. **Tier 1 — static assets only.** A website's images, CSS, and JS are served through a CDN with a 1-day TTL. A user in Sydney gets these from a nearby edge node instead of an origin server in Virginia — massively cutting load time for those assets, with zero change to how dynamic content works.
2. **Tier 2 — cacheable dynamic content.** A product listing page is mostly the same for every user and changes infrequently. Cache it at the edge with a short TTL (30s) plus [explicit invalidation](../week-2-scaling-and-distribution/06-caching.md) on product updates — the same cache-aside/invalidate pattern from Day 6, just running at the edge instead of in your data center.
3. **Tier 3 — full multi-region with a write problem.** The application itself (not just its assets) is deployed in US and EU regions for latency. A user's *profile update* needs to go somewhere authoritative — do you pick one "home region" per user (writes always go there, reads can be local) or allow writes in both regions and reconcile conflicts later (multi-leader replication, and now you're squarely back in [CAP theorem](../week-2-scaling-and-distribution/09-consistency-and-cap.md) territory, at a harder scale than a single-region system).

## Hands-on exercise

No new project — this is primarily conceptual/architectural. Instead, take [Project 9's](../../projects/09-capstone-url-shortener/) URL shortener and write a short `MULTI-REGION.md`: which of its operations (short-link creation, redirect lookup, click-count updates) would you serve from a local region vs. route to a single authoritative region, and why.

## Reading

- [Cloudflare — What is a CDN?](https://www.cloudflare.com/learning/cdn/what-is-a-cdn/)
- [AWS — Multi-region application architecture](https://aws.amazon.com/blogs/architecture/tag/multi-region/)

## Video

- [ByteByteGo — How CDNs Work (YouTube)](https://www.youtube.com/@ByteByteGo)

## Case study

Netflix's Open Connect is a purpose-built CDN embedded directly inside ISP networks worldwide, caching video content as close to the end user as physically possible — an extreme, highly specialized version of Tier 1, built because video bandwidth at Netflix's scale made a generic third-party CDN insufficiently cost-effective.
