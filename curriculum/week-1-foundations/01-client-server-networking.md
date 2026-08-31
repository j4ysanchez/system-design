# 1. Client-Server Model & Networking Basics

## Concept

Almost every system you'll design is a set of **clients** (browsers, mobile apps, other services) talking to **servers** over a network, using layered protocols:

- **DNS** — translates a name (`api.example.com`) into an IP address.
- **TCP** — a reliable, ordered, connection-based transport (three-way handshake, retransmits lost packets). Most web traffic rides on TCP.
- **UDP** — a fire-and-forget transport: faster, no ordering/retry guarantees. Used where speed beats reliability (video calls, DNS itself, gaming).
- **HTTP/HTTPS** — an application-level request/response protocol built on top of TCP. HTTPS = HTTP + TLS encryption.

A request's full path: browser resolves DNS → opens a TCP connection to the resulting IP → (if HTTPS) does a TLS handshake → sends an HTTP request → server sends an HTTP response → connection is reused or closed.

## Why it matters

Every "how do we scale this" question is downstream of "where does the network spend time, and what can fail." If you don't know that DNS lookups, TCP handshakes, and TLS negotiation each cost round trips, you'll misjudge latency budgets and blame the wrong layer when something is slow. It's also the vocabulary the rest of the curriculum assumes — load balancers operate at L4 (TCP) or L7 (HTTP); CDNs work by manipulating DNS and caching HTTP responses.

## Progressive examples

1. **Tier 1 — single request.** A browser requests `example.com/index.html`. Trace every step: DNS lookup, TCP handshake, HTTP GET, HTTP 200 response, connection close. Draw it as a sequence diagram.
2. **Tier 2 — many clients, one server.** 1,000 users hit the same server. Each holds a TCP connection open (keep-alive). What resource on the server is finite and gets exhausted first (file descriptors, memory per connection)? This is why a single server has a request ceiling before you even talk about CPU.
3. **Tier 3 — global clients, distributed servers.** Users in Tokyo and Chicago both hit `example.com`. DNS can return *different* IPs per region (geo-DNS) so each user's TCP handshake terminates at a nearby server instead of crossing an ocean twice per request. This is the seed of CDN and multi-region design (Week 3).

## Hands-on exercise

→ [Project 1: mini HTTP server](../../projects/01-mini-http-server/) — build an HTTP server directly on raw TCP sockets (no `http.server` shortcuts) so you feel the layers instead of just naming them.

## Reading

- [High Performance Browser Networking, Ch. 1–2](https://hpbn.co/) — Ilya Grigorik's free book; the TCP and TLS chapters are the best short explanation of connection-setup cost available.
- [Cloudflare: What happens when you type a URL into your browser?](https://www.cloudflare.com/learning/dns/what-happens-when-you-type-example-com/)

## Video

- [Gaurav Sen — How does the Internet work? (YouTube)](https://www.youtube.com/results?search_query=gaurav+sen+how+does+the+internet+work)

## Case study

Every CDN (Cloudflare, Akamai, CloudFront) is fundamentally "use DNS + anycast to route a client's TCP connection to the *nearest* server, not the *origin* server." That single idea, applied at global scale, is most of what a CDN is — you'll see it again in [CDNs & geo-distribution](../week-3-architecture-and-reliability/14-cdns-and-geo-distribution.md).
