# 2. APIs & Communication Styles

## Concept

Once you know clients and servers talk over HTTP (or raw TCP), the next question is: what *shape* does that conversation take?

- **REST** — resources (`/users/42`) manipulated with HTTP verbs (GET/POST/PUT/DELETE). Simple, cacheable, the default for public APIs.
- **RPC** (gRPC, Thrift) — call a remote function like a local one (`getUser(42)`). Strongly typed, binary, fast — common for internal service-to-service calls.
- **GraphQL** — the client specifies exactly which fields it wants in one request, instead of the server dictating the response shape. Solves over-fetching/under-fetching at the cost of server complexity.
- **WebSockets** — a long-lived, bidirectional connection, for when the server needs to *push* data (chat, live feeds) instead of waiting to be asked.

## Why it matters

Picking the wrong communication style creates real cost: REST over-fetches and needs N+1 requests for nested data; GraphQL pushes query complexity onto the server and complicates caching; RPC is fast internally but awkward for a public API a stranger has to discover; polling-based "real-time" wastes requests that WebSockets would avoid. Interviewers expect you to justify the choice, not just name a protocol.

## Progressive examples

1. **Tier 1 — REST CRUD.** Design `GET/POST/PUT/DELETE /users/{id}` for a simple user service. Notice how naturally it maps to resources.
2. **Tier 2 — nested/aggregated data.** The client needs a user *and* their last 5 orders in one screen. Pure REST forces either two requests or a bespoke `/users/{id}/summary` endpoint. Compare that to a GraphQL query that asks for exactly `user { name, orders(limit: 5) { total } }` in one round trip.
3. **Tier 3 — internal microservice calls + a live feature.** The order service needs to call the inventory service thousands of times a second internally (→ gRPC, low overhead, typed contracts) while the client-facing app needs live order-status updates pushed to the browser (→ WebSocket instead of polling `GET /orders/{id}` every 2 seconds).

## Hands-on exercise

→ [Project 2: REST API with pagination](../../projects/02-rest-api-pagination/) — build a resource-based API and handle the classic pitfall of listing a large collection cheaply (offset vs. cursor pagination).

## Reading

- [REST vs RPC vs GraphQL vs WebSockets — a practical comparison](https://github.com/donnemartin/system-design-primer#communication) (System Design Primer's "communication" section)
- [gRPC official concepts guide](https://grpc.io/docs/what-is-grpc/introduction/)

## Video

- [ByteByteGo — REST vs GraphQL vs gRPC (YouTube)](https://www.youtube.com/@ByteByteGo)

## Case study

Twitter/X's public API is REST (simple, cacheable, third-party-friendly), but internally, services like the timeline-assembly pipeline talk to each other over Thrift/RPC for low-latency, high-volume calls. Same company, two different communication styles chosen for two different audiences — the pattern you should expect to justify in an interview.
