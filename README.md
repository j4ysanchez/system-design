# System Design — Fundamentals

A self-paced, 3-week curriculum for learning system design from the ground up: 18 fundamentals with progressive examples, reading, video, and case studies, paired with 9 hands-on Python projects. Built for interview prep + durable, general understanding.

## How to use this repo

- Work through `curriculum/` in order — each topic builds on the last.
- Each `curriculum/*.md` file has: **Concept**, **Why it matters**, **Progressive examples** (3 tiers of the same problem at increasing scale), a pointer to the matching **hands-on project**, **reading**, **video**, and a **case study** of a real system.
- Each `projects/*` folder has a `README.md` task description, a starter stub, and a `test_*.py`. Implement the stub, then run `pytest` in that folder to self-check.
- Don't skip the projects — reading about caching and building an LRU cache teach different things.

## Schedule & checklist

### Week 1 — Foundations
- [ ] Day 1 — [Client-server & networking](curriculum/week-1-foundations/01-client-server-networking.md) → [Project 1: mini HTTP server](projects/01-mini-http-server/)
- [ ] Day 2 — [APIs & communication styles](curriculum/week-1-foundations/02-apis-and-communication.md) → [Project 2: REST API + pagination](projects/02-rest-api-pagination/)
- [ ] Day 3 — [Capacity estimation](curriculum/week-1-foundations/03-capacity-estimation.md) → capacity calculator (part of Project 2)
- [ ] Day 4 — [Databases 101](curriculum/week-1-foundations/04-databases-101.md) → [Project 3: KV store with index](projects/03-kv-store-with-index/)
- [ ] Day 5 — [Scalability basics](curriculum/week-1-foundations/05-scalability-basics.md) → review + catch-up

### Week 2 — Scaling & Distribution
- [ ] Day 6 — [Caching](curriculum/week-2-scaling-and-distribution/06-caching.md) → [Project 4: LRU cache](projects/04-lru-cache/)
- [ ] Day 7 — [Load balancing](curriculum/week-2-scaling-and-distribution/07-load-balancing.md) → [Project 5: load balancer sim](projects/05-load-balancer-sim/)
- [ ] Day 8 — [Database scaling](curriculum/week-2-scaling-and-distribution/08-database-scaling.md) → extend Project 3 with replication notes
- [ ] Day 9 — [Consistency & CAP](curriculum/week-2-scaling-and-distribution/09-consistency-and-cap.md) → no new project, focus on reading + diagrams
- [ ] Day 10 — [Consistent hashing](curriculum/week-2-scaling-and-distribution/10-consistent-hashing.md) → [Project 6: consistent hashing ring](projects/06-consistent-hashing-ring/)
- [ ] Day 11 — [Message queues & async](curriculum/week-2-scaling-and-distribution/11-message-queues-async.md) → [Project 8: pub/sub queue](projects/08-pubsub-queue/)
- [ ] Day 12 — [Rate limiting](curriculum/week-2-scaling-and-distribution/12-rate-limiting.md) → [Project 7: rate limiter](projects/07-rate-limiter/)

### Week 3 — Architecture, Reliability & Interview Practice
- [ ] Day 13 — [Microservices vs monoliths](curriculum/week-3-architecture-and-reliability/13-microservices-vs-monoliths.md)
- [ ] Day 14 — [CDNs & geo-distribution](curriculum/week-3-architecture-and-reliability/14-cdns-and-geo-distribution.md)
- [ ] Day 15 — [Reliability & consensus basics](curriculum/week-3-architecture-and-reliability/15-reliability-and-consensus.md)
- [ ] Day 16 — [Security fundamentals](curriculum/week-3-architecture-and-reliability/16-security-fundamentals.md)
- [ ] Day 17 — [Observability](curriculum/week-3-architecture-and-reliability/17-observability.md)
- [ ] Day 18+ — [Capstone: progressive interview problems](curriculum/week-3-architecture-and-reliability/18-capstone-interview-problems.md) → [Project 9: URL shortener](projects/09-capstone-url-shortener/)

## Repo map

```
curriculum/       18 topic write-ups, grouped by week
projects/         9 runnable Python exercises, one per key topic
repo_plan.md      the plan this repo was built from
```
