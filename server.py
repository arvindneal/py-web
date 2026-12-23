import socket

HOST = "127.0.0.1"
PORT = 10001

def parse_request(raw_data: bytes) -> tuple[str, str, dict[str, str], str]:
    """Parses raw HTTP/1.1 bytes into method, path, headers, and body."""
    header_part, _, body = raw_data.decode("utf-8", errors="replace").partition("\r\n\r\n")
    lines = header_part.split("\r\n")
    
    # Request line: e.g., "GET /hello HTTP/1.1"
    method, path, _ = lines[0].split(" ", 2)
    
    headers = {}
    for line in lines[1:]:
        if ": " in line:
            key, value = line.split(": ", 1)
            headers[key.lower()] = value
            
    return method, path, headers, body

def build_response(status_code: int, status_text: str, body: str, content_type: str = "text/plain") -> bytes:
    """Constructs a valid HTTP/1.1 response frame."""
    body_bytes = body.encode("utf-8")
    headers = [
        f"HTTP/1.1 {status_code} {status_text}",
        f"Content-Type: {content_type}; charset=utf-8",
        f"Content-Length: {len(body_bytes)}",
        "Connection: close",
        "",
        "",
    ]
    return "\r\n".join(headers).encode("utf-8") + body_bytes

def run_server() -> None:
    # Create an IPv4 (AF_INET) TCP (SOCK_STREAM) socket
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        # Allow immediate port reuse after server restart (avoids TIME_WAIT errors)
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server_socket.bind((HOST, PORT))
        server_socket.listen(128)
        print(f"Listening on http://{HOST}:{PORT}")

        while True:
            try:
                client_conn, client_addr = server_socket.accept()
                with client_conn:
                    raw_request = client_conn.recv(4096)
                    if not raw_request:
                        continue

                    method, path, headers, body = parse_request(raw_request)
                    print(f"[{client_addr[0]}] {method} {path}")

                    # Basic routing
                    if method == "GET" and path == "/":
                        response = build_response(200, "OK", "<h1>Raw Socket HTTP Server</h1>", "text/html")
                    elif method == "GET" and path == "/health":
                        response = build_response(200, "OK", '{"status": "up"}', "application/json")
                    else:
                        response = build_response(404, "Not Found", "404 Not Found")

                    client_conn.sendall(response)
            except KeyboardInterrupt:
                print("\nShutting down server.")
                break
            except Exception as exc:
                print(f"Connection error: {exc}")

if __name__ == "__main__":
    run_server()