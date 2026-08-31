/**
 * Self-check for the mini HTTP server. Run: javac Server.java ServerTest.java && java ServerTest
 */
import java.io.IOException;
import java.net.ServerSocket;
import java.net.URI;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;

public class ServerTest {

    private static int failures = 0;

    private static int freePort() throws IOException {
        try (ServerSocket s = new ServerSocket(0)) {
            return s.getLocalPort();
        }
    }

    private static int startServer() throws IOException, InterruptedException {
        int port = freePort();
        Thread t = new Thread(() -> {
            try {
                Server.serve("127.0.0.1", port);
            } catch (IOException e) {
                throw new RuntimeException(e);
            }
        });
        t.setDaemon(true);
        t.start();
        Thread.sleep(200); // let the socket start listening
        return port;
    }

    private static void check(String name, boolean condition, String detail) {
        if (condition) {
            System.out.println("PASS: " + name);
        } else {
            System.out.println("FAIL: " + name + " -- " + detail);
            failures++;
        }
    }

    public static void main(String[] args) throws Exception {
        HttpClient client = HttpClient.newHttpClient();

        int port = startServer();
        HttpResponse<String> root = client.send(
                HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port + "/")).GET().build(),
                HttpResponse.BodyHandlers.ofString());
        check("root returns 200", root.statusCode() == 200, "got " + root.statusCode());
        check("root body is 'Hello, World!'", "Hello, World!".equals(root.body()), "got '" + root.body() + "'");
        String contentLength = root.headers().firstValue("Content-Length").orElse(null);
        check("Content-Length matches body length",
                contentLength != null && contentLength.equals(String.valueOf(root.body().getBytes().length)),
                "Content-Length header was '" + contentLength + "'");

        int port2 = startServer();
        HttpResponse<String> notFound = client.send(
                HttpRequest.newBuilder(URI.create("http://127.0.0.1:" + port2 + "/nope")).GET().build(),
                HttpResponse.BodyHandlers.ofString());
        check("unknown path returns 404", notFound.statusCode() == 404, "got " + notFound.statusCode());

        if (failures > 0) {
            System.out.println(failures + " check(s) failed.");
            System.exit(1);
        } else {
            System.out.println("All checks passed.");
        }
    }
}
