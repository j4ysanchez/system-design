# Project 1 (Java variant): Mini HTTP Server (raw sockets)

Pairs with: [Curriculum Day 1 — Client-Server & Networking](../../../curriculum/week-1-foundations/01-client-server-networking.md)

Same exercise as the [Python version](../README.md), implemented with `java.net.ServerSocket` instead — useful if you want to feel the same protocol mechanics from a statically-typed, blocking-I/O-by-default language. No Maven/Gradle needed; everything here runs with plain `javac`/`java` (JDK 11+, for `java.net.http.HttpClient` in the test).

## Task

Build a minimal HTTP/1.1 server using only `java.net.ServerSocket` and `Socket` — no `com.sun.net.httpserver`, no Spring, no frameworks.

Implement the two TODOs in `Server.java`:

1. `serve(String host, int port)` — open a TCP listening socket (`ServerSocket`), set it to reuse the address, and loop: `accept()` a connection, hand it to `handleConnection`, close it.
2. `handleConnection(Socket conn)` — read the raw HTTP request off the socket's `InputStream` (parse the request line and headers well enough to get the method and path), then write a well-formed response to the `OutputStream`:
   - `GET /` → `200 OK` with body `Hello, World!`
   - anything else → `404 Not Found`
   - always include a correct `Content-Length` header, status line, and the blank line separating headers from body.

## Constraints

- No `com.sun.net.httpserver.HttpServer`, no servlet containers, no HTTP client/server libraries on the server side — raw `Socket`/`ServerSocket` only.
- Handle one connection at a time (a simple accept loop) — concurrency isn't the point of this exercise.

## Self-check

```
javac Server.java ServerTest.java
java ServerTest
```

`ServerTest` starts your server on a background thread and makes real HTTP requests against it with `java.net.http.HttpClient`, then prints `PASS`/`FAIL` per check and exits non-zero if anything failed.

## Stretch goal

Same as the Python version: add `Connection: keep-alive` support (read and respond to multiple requests on one socket before closing it) and compare handshake overhead in a quick load test. Once that works, try swapping the accept loop for one thread per connection (`new Thread(() -> handleConnection(conn)).start()`) and notice how much of the "concurrency" story Java's threads give you for free compared to the raw-socket version — that contrast is the point of doing this exercise twice.
