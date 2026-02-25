from http.server import SimpleHTTPRequestHandler, HTTPServer

# Define a request handler
class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            self.wfile.write(b"<h1>Hello, Shivkumar! 🚀 Your Python app is running!</h1>")
        else:
            super().do_GET()

# Run the server
if __name__ == "__main__":
    server_address = ("", 8000)  # localhost:8000
    httpd = HTTPServer(server_address, MyHandler)
    print("Serving on http://127.0.0.1:8000")
    httpd.serve_forever()