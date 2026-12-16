import os, json, urllib.request as u
from http.server import BaseHTTPRequestHandler, HTTPServer
API = "https://api.hindsight.vectorize.io/v1/default/banks/"
def call(bank, path, body):
    r = u.Request(API + bank + path, json.dumps(body).encode(), {"Authorization": "Bearer " + os.environ["HINDSIGHT_API_KEY"], "Content-Type": "application/json"})
    return json.load(u.urlopen(r))
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8"); self.end_headers()
        self.wfile.write(open("index.html", "rb").read())
    def do_POST(self):
        d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/log":
            call("decision-memory", "/memories", {"items": [{"content": d["text"]}]})
            res = {"text": "Saved"}
        else:
            q = {"query": d["text"]}
            res = {"without": call("empty-test", "/reflect", q)["text"], "with": call("decision-memory", "/reflect", q)["text"]}
        self.send_response(200); self.send_header("Content-Type", "application/json"); self.end_headers()
        self.wfile.write(json.dumps(res).encode())
HTTPServer(("127.0.0.1", 8000), H).serve_forever()
