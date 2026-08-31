/**
 * Mini HTTP server built on raw TCP sockets (java.net.ServerSocket).
 *
 * Implement serve(host, port) and handleConnection(conn) below. See README.md for the spec.
 */
import java.io.IOException;
import java.net.ServerSocket;
import java.net.Socket;

public class Server {

    /**
     * Read one HTTP request from `conn` and write one HTTP response.
     *
     * TODO:
     * - Read the request until you have the full request line + headers
     *   (look for the blank line "\r\n\r\n").
     * - Parse the method and path from the request line, e.g. "GET / HTTP/1.1".
     * - If method equals "GET" and path equals "/": respond 200 with body "Hello, World!"
     * - Otherwise: respond 404 with an empty (or simple) body.
     * - Always include a correct Content-Length header.
     */
    static void handleConnection(Socket conn) throws IOException {
        throw new UnsupportedOperationException("TODO: implement handleConnection");
    }

    /**
     * Listen on (host, port) and handle connections one at a time.
     *
     * TODO:
     * - Create a ServerSocket bound to (host, port); enable SO_REUSEADDR before binding.
     * - Loop: accept() a connection, pass it to handleConnection(), close it.
     */
    static void serve(String host, int port) throws IOException {
        throw new UnsupportedOperationException("TODO: implement serve");
    }

    public static void main(String[] args) throws IOException {
        serve("127.0.0.1", 8080);
    }
}
