from http.server import BaseHTTPRequestHandler, HTTPServer
from app import add, multiply

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = f"Hello from my CI/CD pipeline v2!\n2 + 3 = {add(2, 3)}\n3 x 4 = {multiply(3, 4)}\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body.encode())

HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
