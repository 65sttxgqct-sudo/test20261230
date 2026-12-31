import json
import os
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlsplit

MAX_BODY_BYTES = 16 * 1024


def validate_payload(payload):
    if not isinstance(payload, dict):
        return "payload must be an object"
    text = payload.get("text")
    if not isinstance(text, str) or not text.strip():
        return "text is required"
    if len(text) > 1000:
        return "text is too long"
    return None


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        print(f"{self.address_string()} {fmt % args}", flush=True)

    def send_json(self, status, body):
        data = json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    @property
    def route_path(self):
        return urlsplit(self.path).path

    def do_GET(self):
        if self.route_path == "/health":
            self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"error": "not found"})

    def do_POST(self):
        if self.route_path != "/infer":
            self.send_json(404, {"error": "not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json(400, {"error": "invalid content-length"})
            return
        if length < 0:
            self.send_json(400, {"error": "invalid content-length"})
            return
        if length > MAX_BODY_BYTES:
            self.send_json(413, {"error": "payload too large"})
            return
        raw = self.rfile.read(length) if length > 0 else b""
        try:
            payload = json.loads(raw.decode("utf-8")) if raw else {}
        except (UnicodeDecodeError, json.JSONDecodeError):
            self.send_json(400, {"error": "invalid json"})
            return
        error = validate_payload(payload)
        if error:
            self.send_json(400, {"error": error})
            return
        # Placeholder inference: replace with local model call later.
        self.send_json(200, {"result": payload["text"].strip(), "model": "placeholder"})


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    print(f"listening on {port}", flush=True)
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
