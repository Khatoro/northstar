from http.server import HTTPServer, BaseHTTPRequestHandler
import json

CACHE_FILE = "inventory_cache.json"

class WebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path == "/webhooks/inventory":
            content_length = int(self.headers["Content-Length"])
            post_data = self.rfile.read(content_length)
            payload = json.loads(post_data.decode("utf-8"))
            
            try:
                with open(CACHE_FILE, "r") as f:
                    cache = json.load(f)
            except FileNotFoundError:
                cache = {}

            cache[payload["sku"]] = {
                "in_stock": payload["quantity"] > 0,
                "quantity": payload["quantity"],
                "last_updated": payload.get("timestamp")
            }

            with open(CACHE_FILE, "w") as f:
                json.dump(cache, f, indent=2)

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "SUCCESS"}).encode())
        else:
            self.send_response(404)
            self.end_headers()

if __name__ == "__main__":
    server = HTTPServer(("localhost", 8080), WebhookHandler)
    print("Live Inventory Webhook Listener running on http://localhost:8080...")
    server.serve_forever()