# 11. Message Queues & Async Processing

## Concept

Instead of a client waiting synchronously for a slow operation to complete, it can drop a message on a **queue** and get an immediate response, while one or more **consumers** process the message in the background.

- **Point-to-point queue** (SQS-style) — each message is consumed by exactly one worker; good for distributing discrete units of work (resize this image, send this email).
- **Pub/sub** (Kafka, SNS-style) — a message published to a topic is delivered to *every* subscriber; good for fanning one event out to multiple independent systems (an "order placed" event triggers email, analytics, and inventory updates independently).
- **Delivery guarantees**: at-most-once (may lose messages), at-least-once (may duplicate — requires idempotent consumers), exactly-once (hardest and most expensive to guarantee genuinely).
- **Backpressure** — if producers outpace consumers, the queue grows; you need either more consumers, a bounded queue that rejects/sheds load, or a way to signal producers to slow down.

## Why it matters

Async processing is how you decouple "the user needs a fast response" from "the work actually takes 30 seconds" (send an email, transcode a video, run a report). It also absorbs traffic spikes — a queue can buffer a burst of 10,000 requests and let a fixed pool of workers drain it steadily, instead of the spike directly overwhelming your database. The tradeoff is complexity: you now have an extra moving part, ordering and duplicate-delivery concerns, and eventual (not immediate) processing — connecting directly back to [consistency tradeoffs](09-consistency-and-cap.md).

## Progressive examples

1. **Tier 1 — decoupling a slow operation.** A signup endpoint needs to send a welcome email. Doing it inline adds 2s of latency to every signup and fails the whole request if the email provider is down. Instead, publish a `user_signed_up` message and return immediately; a worker consumes it and sends the email on its own time.
2. **Tier 2 — fan-out to multiple consumers.** The same `order_placed` event needs to trigger three independent things: charge the payment, update inventory, and send a confirmation email. A point-to-point queue can only deliver to one consumer — switch to pub/sub so all three subscribe to the same topic independently, and one failing (say, the email service is down) doesn't block the other two.
3. **Tier 3 — at-least-once delivery and idempotency.** The queue guarantees at-least-once delivery — under some failure conditions, the "charge the payment" consumer might receive the same message twice. If "charge $10" isn't written to be idempotent (e.g., keyed on a unique order ID so a repeat charge for the same order is a no-op), the customer gets double-charged. This is the same idempotency issue previewed in [Load balancing](07-load-balancing.md), now unavoidable rather than occasional.

## Hands-on exercise

→ [Project 8: pub/sub queue](../../projects/08-pubsub-queue/) — build an in-memory pub/sub broker first, then swap the backend for Redis pub/sub, and write a consumer that's deliberately idempotent (dedupes by message ID) to handle simulated duplicate delivery.

## Reading

- [Designing Data-Intensive Applications, Ch. 11 (Stream Processing)](https://dataintensive.net/)
- [Confluent — Kafka fundamentals: topics, partitions, consumer groups](https://developer.confluent.io/what-is-apache-kafka/)

## Video

- [Gaurav Sen — Message Queues (YouTube)](https://www.youtube.com/@gkcs)

## Case study

Uber's trip-processing pipeline uses Kafka to fan out a single "trip completed" event to pricing, driver payments, analytics, and fraud-detection systems independently — each consumer processes the same event at its own pace without any of them blocking the trip-completion response the rider sees.
