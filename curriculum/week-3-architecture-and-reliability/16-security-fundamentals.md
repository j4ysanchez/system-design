# 16. Security Fundamentals

## Concept

- **Authentication (AuthN)** — verifying *who* someone is (login, tokens). Common mechanisms: sessions (server holds state), JWTs (self-contained signed tokens, the server verifies without a lookup), OAuth (delegated auth via a third party like Google).
- **Authorization (AuthZ)** — verifying *what* an authenticated identity is allowed to do (role-based access control, per-resource permissions). AuthN answers "who are you," AuthZ answers "are you allowed to do this."
- **TLS** — encrypts data in transit (already touched in [Day 1](../week-1-foundations/01-client-server-networking.md) as the "S" in HTTPS); prevents anyone on the network path from reading or tampering with requests.
- **Encryption at rest** — data is encrypted on disk, so a stolen disk or unauthorized DB dump doesn't expose raw data.
- **Secrets management** — database passwords, API keys, and encryption keys must never be hardcoded or committed to source; use a secrets manager (e.g., environment variables injected at deploy time, or a dedicated vault) with access control and rotation.

## Why it matters

A system can be perfectly scalable and still be a liability if it's insecure — and security is disproportionately about a handful of recurring mistakes (confusing "logged in" with "allowed to do this," storing secrets in code, trusting client input) rather than exotic attacks. In interviews, security is rarely the main topic but is a strong differentiator when you proactively mention it (e.g., "the payments service should validate the caller is authorized to act on this specific order, not just that they're logged in").

## Progressive examples

1. **Tier 1 — authentication only.** A login endpoint checks `email` + `password_hash` (from [Day 4](../week-1-foundations/04-databases-101.md)) and issues a session token. Every subsequent request includes the token; the server confirms it's valid. This proves *who* the user is — but by itself proves nothing about what they can do.
2. **Tier 2 — authorization is a separate, easy-to-forget check.** `GET /orders/{id}` is protected by authentication (you must be logged in) — but if the handler doesn't also check that the requesting user *owns* that specific order, any logged-in user can view any other user's order by guessing IDs. This exact class of bug (missing per-resource authorization) is one of the most common real vulnerabilities (OWASP calls it "broken access control") — and it's invisible if you only test "is auth required," not "is it required *and scoped correctly*."
3. **Tier 3 — secrets and defense in depth across services.** In the [microservices](13-microservices-vs-monoliths.md) split from Day 13, the `payments` service needs a database password and a third-party payment API key. Hardcoding either in source (or even in a config file checked into git) means anyone with repo access — or anyone who finds an old commit — has it. Instead: secrets live in a vault, injected as environment variables at deploy time, with access scoped per-service (the `inventory` service has no reason to be able to read the payments API key) and rotated periodically so a leaked credential has a limited window of usefulness.

## Hands-on exercise

No new project — instead, go back to [Project 2's](../../projects/02-rest-api-pagination/) REST API and add: (1) a simple token-based auth check, and (2) a deliberate per-resource authorization check (a user can only fetch/modify their own resources) with a test that proves a second user gets a 403, not just that an anonymous request gets a 401.

## Reading

- [OWASP Top 10 (the industry-standard list of common web vulnerabilities)](https://owasp.org/www-project-top-ten/)
- [Auth0 — JWT vs Session-based authentication](https://auth0.com/blog/cookies-vs-tokens-definitive-guide/)

## Video

- [Hussein Nasser — Authentication vs Authorization (YouTube)](https://www.youtube.com/@hnasr)

## Case study

Many real-world breaches (e.g., numerous "insecure direct object reference" incidents disclosed via bug bounty programs) trace back exactly to Tier 2 above — authentication was correctly enforced, but per-resource authorization was not, letting a logged-in attacker access other users' data just by changing an ID in the URL.
