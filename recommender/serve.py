"""Related-products recommendations for the product page.

The model is trained offline by the data team and committed here; this service loads it once at startup and
answers GET /related?product=<id> for the shop's frontend.
"""
import pickle
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

MODEL_PATH = "recommender/model/recommender.pkl"


def load_model(path=MODEL_PATH):
    with open(path, "rb") as f:
        return pickle.load(f)


MODEL = load_model()


def related(product_id, k=3):
    w = MODEL["weights"]
    return [(product_id + i + 1) % 40 + 1 for i, _ in sorted(enumerate(w), key=lambda x: -x[1])[:k]]


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        q = parse_qs(urlparse(self.path).query)
        ids = related(int(q.get("product", ["1"])[0]))
        body = ("[" + ",".join(map(str, ids)) + "]").encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 3100), Handler).serve_forever()
