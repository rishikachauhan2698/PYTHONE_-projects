
import http.server
import json
import urllib.parse

from http import HTTPStatus
from Numb_guess import NumberGuessingGame

game = NumberGuessingGame()
class ServerHandle(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.send_response(HTTPStatus.OK)
            self.send_header("Content-type", "text/html")
            self.end_headers()
            with open("index.html", "rb") as f:
                self.wfile.write(f.read())
        elif self.path.startswith("/guess"):
            query = urllib.parse.urlparse(self.path).query
            params = urllib.parse.parse_qs(query)
            try:
                number = int(params["n"][0])
                result = game.make_guess(number)
            except (KeyError, ValueError):
                result = {"status": "error", "message": "Please enter a valid number"}
            self.send_json(result)
        elif self.path == "/reset":
            game.reset()
            self.send_json({"status": "reset", "message": "Game reset successfully"})
        else:
            self.send_response(HTTPStatus.NOT_FOUND)
            self.end_headers()
    def send_json(self, data):
        self.send_response(HTTPStatus.OK)
        self.send_header("Content-type", "application/json")
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

if __name__ == "__main__":
    PORT = 8000
    server = http.server.HTTPServer(("", PORT), ServerHandle)
    print(f"Server running on port {PORT}, Game is running! Open your browser and go to → http://localhost:8000")

    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("Shutting down the server.")
       