# 9. Consistency Models & the CAP Theorem

## Concept

- **Strong consistency** — every read sees the most recent write, everywhere, immediately. Simple to reason about, expensive to provide across a network.
- **Eventual consistency** — after a write, reads may return stale data for some period, but will *eventually* converge to the latest value once updates propagate. Cheaper, faster, and often good enough.
- **CAP theorem** — in the presence of a **network Partition** (a real possibility in any distributed system), you must choose between **Consistency** (every node sees the same data) and **Availability** (every request gets a response, even if some nodes can't confirm they have the latest data). You cannot have all three when a partition happens — hence "CAP." Outside of a partition, you get both C and A; CAP is specifically about the tradeoff *during* a network failure.

This isn't abstract: it's the same tradeoff you just saw concretely in [replication lag](08-database-scaling.md) — a stale follower read is "choosing A over C" in miniature.

## Why it matters

This is the theoretical backbone that explains *why* so many of the tradeoffs in this curriculum exist — it's not a separate topic so much as the name for the pattern you've already seen twice (caching staleness, replication lag). Interviewers use "would you choose consistency or availability here, and why" as a direct probe of whether you understand tradeoffs at all, versus just naming technologies.

## Progressive examples

1. **Tier 1 — a single, obviously CP choice.** A bank balance. Two ATMs, network partition between them. Do you let both keep processing withdrawals (risking overdraft — availability wins) or halt one until the partition heals (consistency wins)? Banks choose consistency here — better to be unavailable than to let the balance go wrong.
2. **Tier 2 — a single, obviously AP choice.** A "like" counter on a social post. During a partition, would you rather the count be briefly inconsistent across regions (off by a few) or the like button stop working entirely for some users? Almost every product chooses availability here — a slightly wrong count is invisible; a broken button is not.
3. **Tier 3 — the same system needs both.** An e-commerce site: inventory count during checkout needs strong consistency (don't oversell the last item), but the product recommendation carousel can be eventually consistent (a few minutes stale is invisible to the user). Real systems apply CAP *per subsystem*, not as one global choice — this is the answer interviewers are actually listening for.

## Hands-on exercise

No new project — this topic is conceptual. Instead, go back to [Project 3](../../projects/03-kv-store-with-index/) (or its sharded version from Day 8) and write up, in a `CONSISTENCY.md`, which of its operations would need strong consistency vs. which could tolerate eventual consistency if it were distributed across multiple nodes. Articulating the "why" in writing is the actual skill being tested here.

## Reading

- [Julia Evans — CAP theorem, explained simply](https://jvns.ca/blog/2016/03/02/a-consistent-explanation-of-the-cap-theorem/)
- [Designing Data-Intensive Applications, Ch. 9 (Consistency and Consensus)](https://dataintensive.net/)

## Video

- [Gaurav Sen — CAP Theorem (YouTube)](https://www.youtube.com/@gkcs)

## Case study

DynamoDB (and the Dynamo paper it's based on) explicitly offers a tunable consistency model — you choose strongly-consistent or eventually-consistent *reads per query*, letting a single system serve both the Tier 1 and Tier 2 examples above depending on what each call needs.
