# 18. Capstone: Progressive System Design Interview Problems

## Concept

This is where every fundamental from Weeks 1–3 gets applied together, in the format of a real interview: an open-ended prompt, a time box (45–60 min), and no single correct answer — only better and worse-justified tradeoffs. Work through these **in order** — each one deliberately reuses concepts from the last and adds exactly one or two new wrinkles, rather than throwing full complexity at you immediately.

For every problem, follow the same structure (this is the actual interview skill, not just the system):

1. **Clarify requirements** — functional (what must it do) and non-functional (how many users, read/write ratio, latency needs, consistency needs).
2. **Estimate capacity** — use your [Day 3 calculator](../../projects/02-rest-api-pagination/) to get QPS, storage, bandwidth.
3. **Sketch a basic design** — API, data model, a single-server version first.
4. **Identify the bottleneck** — given the numbers from step 2, what breaks first at scale?
5. **Apply the relevant fundamentals** to fix that bottleneck, and name the tradeoff each fix introduces.
6. **Address failure modes** — what happens when a component dies.

## Progressive problems

1. **URL shortener** (build this one — see [Project 9](../../projects/09-capstone-url-shortener/)). Core: encoding scheme for short codes, [DB schema](../week-1-foundations/04-databases-101.md), [read-heavy caching](../week-2-scaling-and-distribution/06-caching.md), basic [capacity estimation](../week-1-foundations/03-capacity-estimation.md). This is the "hello world" of system design interviews for a reason — it touches most fundamentals at the smallest possible scale.

2. **Pastebin.** Same shape as the URL shortener, but now storing large text blobs instead of tiny redirects — introduces object storage vs. database storage tradeoffs, and expiring/TTL'd content.

3. **Rate limiter as a service** (you already built this — [Project 7](../../projects/07-rate-limiter/)). New wrinkle: design it as a *shared service* other teams' APIs call into, not embedded per-app — now it needs its own availability/latency guarantees, since if it's down, does every dependent API fail open (allow all traffic) or fail closed (block all traffic)?

4. **News feed (read-heavy, fan-out).** Users follow other users; a feed shows recent posts from everyone they follow. Core new problem: fan-out-on-write (precompute each follower's feed when a post is made — fast reads, expensive/wasteful for users with millions of followers) vs. fan-out-on-read (compute the feed at request time by merging followed users' posts — slow reads, no wasted writes for inactive users). Real systems (Twitter) use a hybrid: fan-out-on-write for most users, fan-out-on-read for celebrities with huge follower counts.

5. **Chat application (real-time, bidirectional).** Introduces [WebSockets](../week-1-foundations/02-apis-and-communication.md) for live delivery, and a new state problem: a WebSocket connection is inherently *stateful* (Day 5) — which server holds a given user's live connection, and how does a message from user A get routed to the specific server holding user B's connection? (Answer: a connection-registry service, often backed by the same kind of shared store used for [distributed rate limiting](../week-2-scaling-and-distribution/12-rate-limiting.md).)

6. **Twitter-like feed at real scale.** Combine #4's fan-out problem with [consistent hashing](../week-2-scaling-and-distribution/10-consistent-hashing.md) (sharding the social graph and feed cache across many nodes) and [CAP tradeoffs](../week-2-scaling-and-distribution/09-consistency-and-cap.md) (a like count or follower count can be eventually consistent; a tweet's existence generally shouldn't be lost).

7. **Uber / ride-matching.** New core problem: geospatial queries (find nearby drivers fast — typically a geohash or quadtree index, a specialized case of [Day 4 indexing](../week-1-foundations/04-databases-101.md)), plus a real-time [matching pipeline](../week-2-scaling-and-distribution/11-message-queues-async.md) and strong consistency requirements around "don't assign two riders to the same driver" (back to [consensus/idempotency](15-reliability-and-consensus.md)).

8. **Netflix / video streaming.** New core problem: massive static-asset delivery ([CDN](14-cdns-and-geo-distribution.md) as the centerpiece, not a side optimization), plus an async transcoding pipeline ([message queues](../week-2-scaling-and-distribution/11-message-queues-async.md)) that converts one uploaded video into many resolutions/formats before it's servable.

## How to practice these for real

- Time-box each to 45 minutes, out loud (talk through it, even alone — the interview skill is verbal reasoning, not just the design).
- After each, write a one-paragraph "what would I do differently at 10x the scale" — this is the follow-up question interviewers almost always ask.
- Once comfortable solo, do a couple with a friend or mentor cold-reading the prompt to you, to simulate not having pre-read the problem.

## Reading

- [Alex Xu — System Design Interview, Vol. 1 & 2](https://bytebytego.com/) — the most widely used interview-prep book series; each chapter is one of the problems above, worked through in detail.
- [System Design Primer — full worked examples](https://github.com/donnemartin/system-design-primer#study-guide)

## Video

- [ByteByteGo — System Design Interview playlist (YouTube)](https://www.youtube.com/@ByteByteGo)
- [Exponent — mock system design interviews (YouTube)](https://www.youtube.com/@tryexponent)
