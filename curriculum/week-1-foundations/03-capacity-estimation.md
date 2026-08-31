# 3. Back-of-the-Envelope Capacity Estimation

## Concept

Before you can decide "do I need caching / sharding / a queue," you need a number: how much traffic, storage, and bandwidth does this system actually see? Capacity estimation is the skill of turning a vague prompt ("design Twitter") into rough numbers using a small set of reference figures:

- 1 day ≈ 86,400s ≈ **100,000s** (round for fast mental math)
- Reads are usually 10–100x more frequent than writes
- 1 KB text row, ~200 bytes for a compact JSON object, ~200KB–2MB for an image
- A single modern server can handle roughly 1,000–10,000 simple requests/sec depending on work done per request
- Memory is ~1000x faster to access than disk; SSD is ~10-100x faster than spinning disk for random access

## Why it matters

Estimation is what separates a design that's *right for the scale asked* from over-engineering (sharding a system that fits on one Postgres instance) or under-engineering (a single-server design for a system that needs to handle 500K QPS). It's also usually the first 5 minutes of a real system design interview — get the order of magnitude right and everything downstream (do you need caching? sharding? a CDN?) follows logically instead of being guessed.

## Progressive examples

1. **Tier 1 — single number.** A URL shortener gets 100 new URLs/sec and 10x that in reads. Compute writes/day, reads/day, and storage after 5 years (assume 500 bytes/record). This tells you immediately: this is a small dataset, likely fits in memory, caching will crush most of the read load.
2. **Tier 2 — bandwidth + storage together.** A photo-sharing app has 1M daily active users, each uploading 2 photos/day at 2MB each. Compute daily upload bandwidth, daily storage growth, and 5-year storage total. Now decide: does this fit on one machine's disk, or do you need distributed storage?
3. **Tier 3 — QPS → server count → architecture decision.** A news-feed service needs to serve 50,000 reads/sec. If one server handles 5,000 req/sec, you need ~10 servers minimum — which immediately implies you need a load balancer (Week 2) and that "just run it on one box" is no longer on the table. Estimation is what *forces* the next fundamentals into the design.

## Hands-on exercise

No dedicated project — instead, extend [Project 2](../../projects/02-rest-api-pagination/) with a small `capacity.py` script that takes DAU, requests/user/day, and average payload size as input and prints QPS, daily bandwidth, and 1-year storage. You'll reuse this script for every design problem in the [capstone](../week-3-architecture-and-reliability/18-capstone-interview-problems.md).

## Reading

- [System Design Primer — "Numbers every programmer should know"](https://github.com/donnemartin/system-design-primer#numbers-every-programmer-should-know)
- [Latency Numbers Every Programmer Should Know (interactive)](https://colin-scott.github.io/personal_website/research/interactive_latency.html)

## Video

- [Exponent — Back of the Envelope Estimation for System Design Interviews (YouTube)](https://www.youtube.com/@tryexponent)

## Case study

When engineers estimated that Twitter's home timeline needed to serve reads far more often than tweets were written, it justified *precomputing* (fan-out-on-write) timelines into a cache instead of computing them on every read — a direct consequence of a back-of-envelope read/write ratio. You'll revisit this exact tradeoff in the [capstone](../week-3-architecture-and-reliability/18-capstone-interview-problems.md).
