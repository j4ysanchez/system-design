# 17. Observability: Logging, Metrics, Tracing, Alerting

## Concept

Observability is how you know what a running system is actually doing, without having to guess.

- **Logging** — discrete, timestamped records of events ("user 42 logged in," "payment failed: card declined"). Best for investigating a specific incident after the fact.
- **Metrics** — numeric measurements over time (requests/sec, p99 latency, error rate, CPU). Best for dashboards and detecting *trends* — is something degrading gradually.
- **Tracing** — follows a single request as it moves across multiple services (e.g., through the [microservices](13-microservices-vs-monoliths.md) split), showing exactly where time was spent. Essential once a request touches more than one service, because logs from each service alone can't show you the whole request's path or where it was slow.
- **Alerting** — automated notification when a metric crosses a threshold (error rate > 5%, p99 latency > 2s), so a human finds out *before* users start complaining, not after.

## Why it matters

Every other topic in this curriculum — caching, sharding, load balancing, consensus — eventually fails in some way in production, and observability is what turns "the system is slow/broken" into "the payments service's p99 latency spiked at 3:14pm right after the new deploy, and here's the trace showing it's waiting on a lock in the inventory DB." Without it, debugging a distributed system is close to impossible: no single log file has the whole picture, and by the time a user reports a problem, the state that caused it may be long gone.

## Progressive examples

1. **Tier 1 — logs on a single server.** One app server, structured logs (JSON, not free text) for every request: timestamp, endpoint, status code, duration. Good enough to grep through when there's one server and traffic is low.
2. **Tier 2 — metrics and dashboards across many servers.** Now there are 10 app servers behind a [load balancer](../week-2-scaling-and-distribution/07-load-balancing.md). Grepping 10 servers' logs individually doesn't scale. Aggregate key numbers (request rate, error rate, latency percentiles — p50/p95/p99, not just average, since averages hide the slow outliers that hurt real users) into a central metrics system with dashboards, and set an alert on error rate.
3. **Tier 3 — tracing across microservices.** A user reports "checkout is slow." The request touched the API gateway, `orders`, `inventory`, and `payments` services (Day 13). Individual logs from each service exist, but nothing ties them together. Add a **trace ID** generated at the gateway and propagated through every downstream call (in headers), so all 4 services' logs for this one request can be correlated — and a tracing tool can show a visual timeline: 5ms in orders, 800ms waiting on inventory, 20ms in payments. Now the slow part is obvious instead of guessed.

## Hands-on exercise

No new project — instead, add structured logging (JSON, with a generated request ID) to [Project 9's](../../projects/09-capstone-url-shortener/) capstone service, log request duration for every endpoint, and write a small script that parses the log file to compute p50/p95/p99 latency per endpoint — the exact metric a real dashboard would show.

## Reading

- [Google SRE Book, Ch. 6 (Monitoring Distributed Systems)](https://sre.google/sre-book/monitoring-distributed-systems/)
- [OpenTelemetry — concepts (the current standard for traces/metrics/logs)](https://opentelemetry.io/docs/concepts/)

## Video

- [Hussein Nasser — Observability: Logs, Metrics, and Traces (YouTube)](https://www.youtube.com/@hnasr)

## Case study

Google's SRE practice of tracking p50/p95/p99 latency (not averages) and setting alerts on *error budgets* rather than raw thresholds is the industry-standard reference for Tier 2 — it's the reasoning behind why "average latency looks fine" is a famous trap: a 1% of requests taking 10 seconds is invisible in an average but devastating in p99.
