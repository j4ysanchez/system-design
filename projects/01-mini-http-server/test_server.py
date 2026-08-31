"""Self-check for the mini HTTP server. Run: pytest test_server.py"""
import http.client
import socket
import threading
import time

from server import serve


def _free_port() -> int:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.bind(("127.0.0.1", 0))
    port = s.getsockname()[1]
    s.close()
    return port


def _start_server():
    port = _free_port()
    t = threading.Thread(target=serve, args=("127.0.0.1", port), daemon=True)
    t.start()
    time.sleep(0.2)  # let the socket start listening
    return port


def test_root_returns_200_hello_world():
    port = _start_server()
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
    conn.request("GET", "/")
    resp = conn.getresponse()
    body = resp.read().decode()
    assert resp.status == 200
    assert body == "Hello, World!"


def test_unknown_path_returns_404():
    port = _start_server()
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
    conn.request("GET", "/nope")
    resp = conn.getresponse()
    resp.read()
    assert resp.status == 404


def test_response_has_content_length():
    port = _start_server()
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
    conn.request("GET", "/")
    resp = conn.getresponse()
    body = resp.read()
    assert resp.getheader("Content-Length") == str(len(body))
