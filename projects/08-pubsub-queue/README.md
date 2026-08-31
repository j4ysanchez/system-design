# Project 8: Pub/Sub Queue (in-memory, then Redis-backed)

Pairs with: [Curriculum Day 11 — Message Queues & Async Processing](../../curriculum/week-2-scaling-and-distribution/11-message-queues-async.md)

## Task, part 1: in-memory broker

Implement `broker.py`:

- `class InMemoryBroker` — `.subscribe(topic, handler)` registers a callable to receive messages on `topic`; `.publish(topic, message)` calls every subscribed handler for that topic synchronously, in order (no real threading needed — the point is the fan-out semantics, not concurrency).

Prove fan-out works: subscribe 3 independent handlers (e.g. `charge_payment`, `update_inventory`, `send_email`) to the same `order_placed` topic, publish one message, and confirm all 3 fire.

## Task, part 2: idempotent consumer under duplicate delivery

Real message queues typically guarantee **at-least-once** delivery, meaning a consumer might see the same message twice. Implement `consumer.py`:

- `class IdempotentConsumer` — wraps a handler function and a "seen message IDs" set. `.handle(message)` looks up `message["id"]`; if already seen, it's a no-op (and you should record that a duplicate was skipped); otherwise it calls the wrapped handler and marks the ID seen.

Write a test that publishes the *same* message twice (simulating at-least-once redelivery) through an `IdempotentConsumer` wrapping a "charge $10" handler, and confirms the charge is only applied once.

## Task, part 3 (stretch): Redis-backed version

If you have Redis available locally, implement `redis_broker.py` using `redis.Redis().publish` / `.pubsub()` with the same `.subscribe`/`.publish` interface as `InMemoryBroker`, so `consumer.py`'s idempotency logic works unchanged against either backend. Not covered by the required test suite (needs a real Redis instance) — this part is for your own exploration.

## Self-check

```
pytest test_broker.py test_consumer.py
```
