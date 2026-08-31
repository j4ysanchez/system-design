# 15. Reliability: Redundancy, Failover, Consensus & Idempotency

## Concept

- **Redundancy** — run more than one copy of anything critical (servers, databases, even data centers) so a single failure doesn't cause an outage.
- **Failover** — the process of switching to a backup when the primary fails. Can be manual (an operator promotes a replica) or automatic (detected and handled by the system itself).
- **Consensus** — when multiple nodes need to agree on a single value or decision (who's the new leader after a failover, has this write actually been durably committed) *without* a central authority, and *despite* nodes potentially failing or messages getting delayed. Algorithms like **Raft** and **Paxos** solve this formally; **quorum** (requiring a majority, e.g. 3 of 5 nodes, to agree before an action is considered committed) is the practical mechanism most of these algorithms rely on.
- **Idempotency** — an operation that produces the same result no matter how many times it's applied (`set balance = 100` is idempotent; `balance += 10` is not). Critical because retries — from load balancers (Day 7), queues (Day 11), or clients — are unavoidable in distributed systems, and a non-idempotent operation applied twice is a bug.

## Why it matters

Failures are not an edge case in distributed systems — with enough servers running long enough, something is *always* failing somewhere (disk dies, process crashes, network partitions). Designing for "the happy path where nothing fails" is the most common gap between a beginner's design and a production-ready one, and it's exactly what interviewers probe with "what happens if this server dies mid-request."

## Progressive examples

1. **Tier 1 — redundancy without automatic failover.** Run 2 database replicas of a leader. If the leader dies, an operator manually promotes a replica — there's real downtime (however long it takes a human to notice and act), but no risk of two nodes both thinking they're the leader.
2. **Tier 2 — automatic failover and the split-brain risk.** Automate the promotion: if the leader doesn't respond to health checks for 5 seconds, a follower promotes itself. Now ask: what if it's not the leader that's dead, but the *network link* between the leader and the monitoring system? The leader is alive and still accepting writes, while a follower also just promoted itself — two leaders, two conflicting sets of writes ("split brain"). This is exactly the failure mode consensus algorithms exist to prevent, by requiring a *quorum* (a majority of nodes) to agree before a promotion is considered valid — a minority partition can never elect a new leader on its own.
3. **Tier 3 — idempotency under retries during failover.** During the failover window in Tier 2, a client's "place order" request times out (it doesn't know if the old leader processed it before dying) and retries against the new leader. If `place_order` isn't idempotent (e.g., keyed on a client-generated request ID that's checked before applying), the user now has two orders for one intended purchase — the same idempotency issue from [Load balancing](../week-2-scaling-and-distribution/07-load-balancing.md) and [Message queues](../week-2-scaling-and-distribution/11-message-queues-async.md), now shown to be a direct consequence of failover, not just retries.

## Hands-on exercise

No new project — this topic is best understood through failure-injection thinking rather than new code. Take [Project 5's](../../projects/05-load-balancer-sim/) load balancer simulator and add a scenario where a backend "dies" mid-request (stops responding without closing the connection cleanly); write the retry logic on the client side to be idempotent (dedupe by a request ID) and add a test proving a duplicate delivery doesn't double-apply.

## Reading

- [Raft Consensus Algorithm — the visual guide (raft.github.io)](https://raft.github.io/)
- [Designing Data-Intensive Applications, Ch. 8–9 (Trouble with Distributed Systems, Consistency and Consensus)](https://dataintensive.net/)

## Video

- [Raft algorithm visualized (raft.github.io interactive demo)](https://raft.github.io/)

## Case study

etcd and Consul (used by Kubernetes and many service-discovery systems) both use the Raft consensus algorithm to keep a cluster of nodes agreeing on a single source of truth even as individual nodes fail — the direct production implementation of the Tier 2/3 problem above.
