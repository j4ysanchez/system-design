# 13. Microservices vs. Monoliths

## Concept

- **Monolith** — one codebase, one deployable unit, typically one database. Simple to develop, test, and deploy early on; internal calls are just function calls (fast, no network involved).
- **Microservices** — the system is split into independently deployable services (users, orders, payments, ...), each owning its own data, communicating over the network ([APIs from Day 2](../week-1-foundations/02-apis-and-communication.md)). Enables independent scaling and deployment per team/service, at the cost of network calls replacing function calls, and needing **service discovery** (how does the orders service find the current address of the payments service?) and an **API gateway** (a single entry point that routes external requests to the right internal service, handles auth, rate limiting, etc.).

## Why it matters

This is one of the most over-applied decisions in the industry — many teams adopt microservices before they have the scale or organizational size (multiple independent teams) that justifies the operational cost (network latency between former function calls, distributed transactions, more infrastructure to run). Interviewers care less about "which one is right" and more about whether you can articulate *when* the tradeoff favors each — this is genuinely one of the more nuanced, judgment-based topics in the whole curriculum.

## Progressive examples

1. **Tier 1 — a monolith that's the right call.** A 5-person startup building an MVP. One Postgres-backed monolith. Splitting into microservices now would mean 5 people running and coordinating deploys across N services for no scaling benefit they actually need yet — pure overhead.
2. **Tier 2 — the monolith starts to strain.** The company grows to 50 engineers across 6 teams, all deploying to the same monolith. A bug in the recommendations code now blocks the checkout team's unrelated deploy because they share one deployment pipeline and one failing test suite. This is an *organizational* scaling problem, not a traffic one — and it's the actual, most common real reason teams split into services.
3. **Tier 3 — service boundaries and the cost that comes with them.** Split into `orders`, `payments`, `inventory` services. Placing an order now needs a call to `payments` and `inventory` — no longer one local transaction, but two network calls that can each independently fail or time out. What used to be an ACID transaction (Day 4) is now a distributed one, requiring a pattern like the [Saga pattern](https://microservices.io/patterns/data/saga.html) (compensating actions if a later step fails) instead of a single database transaction.

## Hands-on exercise

No new project — take [Project 9's](../../projects/09-capstone-url-shortener/) capstone service and, on paper (a `SERVICES.md`), sketch how you'd split it into microservices if it needed to support 10 independent teams, and explicitly list what becomes harder (which former function calls become network calls, what needs a distributed transaction).

## Reading

- [Martin Fowler — Microservices (the canonical definition)](https://martinfowler.com/articles/microservices.html)
- [microservices.io — the Saga pattern](https://microservices.io/patterns/data/saga.html)

## Video

- [Gaurav Sen — Monolith vs Microservices (YouTube)](https://www.youtube.com/@gkcs)

## Case study

Amazon's move from a monolith to services in the early 2000s is the origin story most often cited for microservices — driven by needing independent teams to ship independently, not by a pure performance need. Contrast with Shopify and Basecamp, both of which have publicly and deliberately stayed on well-factored monoliths at very large scale, arguing the operational cost of microservices wasn't worth it for their team structure.
