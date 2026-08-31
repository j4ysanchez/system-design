# Project 1: Mini HTTP Server (raw sockets)

Pairs with: [Curriculum Day 1 — Client-Server & Networking](../../curriculum/week-1-foundations/01-client-server-networking.md)

## Task

Build a minimal HTTP/1.1 server using only the `socket` module — no `http.server`, no frameworks. This forces you to see the layers that libraries normally hide.

Implement `serve(host, port)` in `server.py` that:

1. Opens a TCP listening socket and accepts connections.
2. Reads the raw HTTP request (parse the request line and headers well enough to get the method and path).
3. Responds `200 OK` with body `"Hello, World!"` for `GET /`.
4. Responds `404 Not Found` for any other path.
5. Sends a well-formed HTTP response: status line, `Content-Length` header, blank line, body.

## Constraints

- No `http.server`, `socketserver`, `flask`, or similar — raw `socket` only.
- Handle one connection at a time (a simple accept loop) — concurrency isn't the point of this exercise.

## Self-check

```
pytest test_server.py
```

The test spins up your server in a background thread and makes real HTTP requests against it with `urllib` / `http.client`.

## Stretch goal

Once it passes, try adding `Connection: keep-alive` support (handle multiple requests on one socket) and observe the difference in a simple load test — this is the "TCP handshake cost" from the curriculum made concrete.
