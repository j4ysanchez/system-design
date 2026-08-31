"""Mini HTTP server built on raw TCP sockets.

Implement `serve(host, port)` below. See README.md for the spec.
"""
import socket


def handle_connection(conn: socket.socket) -> None:
    """Read one HTTP request from `conn` and write one HTTP response.

    TODO:
    - Read the request until you have the full request line + headers
      (look for the blank line "\\r\\n\\r\\n").
    - Parse the method and path from the request line, e.g. "GET / HTTP/1.1".
    - If method == "GET" and path == "/": respond 200 with body "Hello, World!"
    - Otherwise: respond 404 with an empty (or simple) body.
    - Always include a correct Content-Length header.
    """
    raise NotImplementedError


def serve(host: str = "127.0.0.1", port: int = 8080) -> None:
    """Listen on (host, port) and handle connections one at a time.

    TODO:
    - Create a TCP socket, set SO_REUSEADDR, bind, and listen.
    - Loop: accept() a connection, pass it to handle_connection(), close it.
    """
    raise NotImplementedError


if __name__ == "__main__":
    serve()
