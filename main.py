import tkinter 
import socket
import sys

class URL:
    def __init__(self, url: str):
        self.url = url
        self.scheme, self.path = url.split("://", 1)
        self.host, self.uri = self.path.split("/", 1) if "/" in self.path else (self.path, "index.html")
        self.uri = "/" + self.uri
        assert self.scheme == "http"

    def request(self):
        s = socket.socket(
            family = socket.AF_INET,
            type = socket.SOCK_STREAM,
            proto = socket.IPPROTO_TCP,
        )
        s.connect((self.host, 80))
        request = "GET {} HTTP/1.0\r\n".format(self.uri)
        request += "Host: {}\r\n".format(self.host)
        request +="\r\n"
        s.send(request.encode("utf8"))
        response = s.makefile("r", encoding="utf8", newline="\r\n")
        statusline = response.readline()
        version, status, explanation = statusline.split(" ", 2)
        response_headers = {}
        while True:
            line = response.readline()
            if line == "\r\n" : break
            header, value = line.split(":", 1)
            response_headers[header.casefold()] = value.strip()

        assert "transfer-encoding" not in response_headers
        assert "transfer-encoding" not in response_headers
        content = response.read()
        return content

class Browser:
    def __init__(self, url: URL):
        self.url = url

    def load(self):
        body = self.url.request()
        self.show(body)

    def show(self, body):
        in_tag = False
        for c in body:
            if  c == "<":
                in_tag = True
            elif c == ">":
                in_tag = False
            elif not in_tag:
                print(c, end="")

def main():
    browser  = Browser(URL("http://example.org/index.html"))
    browser.load()


# 4. EXECUTION GUARD: Ensures main() only runs when executed directly
if __name__ == "__main__":
    main()
