# System Design Fundamentals — 3-Week Curriculum (Plan)

## Context

Beginner-level, learning system design for interview prep + general mastery, fast 2–3 week pace, wants progressive examples, hands-on projects, reading, video, and case studies for each fundamental. Stack: Python (inferred from sibling `financial-tracker` project).

## Repo structure

```
system-design/
  README.md                        3-week schedule, checklist, how to use this repo
  repo_plan.md                     this file
  curriculum/
    week-1-foundations/
      01-client-server-networking.md
      02-apis-and-communication.md
      03-capacity-estimation.md
      04-databases-101.md
      05-scalability-basics.md
    week-2-scaling-and-distribution/
      06-caching.md
      07-load-balancing.md
      08-database-scaling.md
      09-consistency-and-cap.md
      10-consistent-hashing.md
      11-message-queues-async.md
      12-rate-limiting.md
    week-3-architecture-and-reliability/
      13-microservices-vs-monoliths.md
      14-cdns-and-geo-distribution.md
      15-reliability-and-consensus.md
      16-security-fundamentals.md
      17-observability.md
      18-capstone-interview-problems.md
  projects/
    01-mini-http-server/
    02-rest-api-pagination/
    03-kv-store-with-index/
    04-lru-cache/
    05-load-balancer-sim/
    06-consistent-hashing-ring/
    07-rate-limiter/
    08-pubsub-queue/
    09-capstone-url-shortener/
```

Each `curriculum/*.md` follows: Concept → Why it matters → Progressive examples (3 tiers) → Hands-on exercise pointer → Reading → Video → Case study.

Each `projects/*` folder gets: `README.md` (task + constraints), a starter Python stub, and `test_*.py` for self-checking via `pytest`.

## Topics

**Week 1 — Foundations**: client-server/networking, APIs & communication styles, capacity estimation, databases 101, scalability basics.

**Week 2 — Scaling & Distribution**: caching, load balancing, database scaling (replication/sharding), consistency & CAP, consistent hashing, message queues/async, rate limiting.

**Week 3 — Architecture, Reliability & Interview Practice**: microservices vs monoliths, CDNs/geo-distribution, reliability & consensus basics, security fundamentals, observability, capstone progressive interview problems (URL shortener → Pastebin → Rate limiter service → News feed → Chat app → Twitter-like feed → Uber → Netflix).

## Projects (paired to curriculum, increasing difficulty)

1. Mini HTTP server from raw sockets
2. REST API with pagination + capacity-estimation calculator
3. Key-value store with index
4. LRU cache with eviction
5. Load balancer simulator
6. Consistent hashing ring
7. Rate limiter (token bucket / sliding window)
8. Pub/sub queue (in-memory → Redis-backed)
9. Capstone: URL shortener (caching + rate limiting + real DB)

## Verification

Each project runs standalone via `pytest` in its folder. Top-level README has a day-by-day checklist.
