import tkinter 
import socket
import sys
import ssl

class URL:
    def __init__(self, url: str):
        self.url = url
        self.scheme, url = url.split("://", 1)
        if (self.scheme == "https"):
            self.port = 443
        elif (self.scheme == "http"):
            self.port = 80
        self.host, self.uri = url.split("/", 1) if "/" in url else (url, "index.html")
        self.uri = "/" + self.uri
        if ":" in self.host:
            self.host, pt = self.host.split(":", 1)
            self.port = int(pt)


    def request(self):
        s = socket.socket(
            family = socket.AF_INET,
            type = socket.SOCK_STREAM,
            proto = socket.IPPROTO_TCP,
        )
        s.connect((self.host, self.port))
        if (self.scheme == "https"):
            ctx = ssl.create_default_context()
            s = ctx.wrap_socket(s, server_hostname = self.host)
        request = "GET {} HTTP/1.0\r\n".format(self.uri)
        request += "Host: {}\r\n".format(self.host)
        request +="\r\n"
        s.send(request.encode("utf8"))
        response = s.makefile("r", encoding="utf8", newline="\r\n")
        statusline = response.readline()
        version, status, explanation = statusline.split(" ", 2)
        response_headers = {}
        if( self.scheme  == "http"):
            while True:
                line = response.readline()
                if line == "\r\n" : break
                header, value = line.split(":", 1)
                response_headers[header.casefold()] = value.strip()

            assert "transfer-encoding" not in response_headers
            assert "transfer-encoding" not in response_headers
            self.content = response.read()
        elif (self.scheme == "https"):
            chunks = []
            while True:
                data = s.recv(8192)
                if not data:
                    break
                chunks.append(data)
            self.content = b"".join(chunks)
        return self.content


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
    # url1 = URL("http://github.com/arvindneal/devenv")
    url = URL("http://127.0.0.1:10001/arvindneal/devenv")
    x  = Browser(url)
    y  = Browser(url)
    y.load()


# 4. EXECUTION GUARD: Ensures main() only runs when executed directly
if __name__ == "__main__":
    main()
