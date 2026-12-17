
import json, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import atlas, grafico_svg, DEMO
from .web import PAGINA
PORT = 10220

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _send(self, code, body, ctype="application/json"):
        b = body.encode() if isinstance(body, str) else body
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGINA, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps({"ok": True, "agente": "ara1022", "porta": PORT}))
        elif self.path == "/api/demo": self._send(200, json.dumps(atlas(DEMO)))
        else: self._send(404, "not found", "text/plain")
    def do_POST(self):
        if self.path != "/api/atlas": self._send(404, "not found", "text/plain"); return
        try:
            data = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))))
            self._send(200, json.dumps(atlas(data)))
        except Exception as e: self._send(400, str(e), "text/plain")

def main(argv=None):
    args = list(sys.argv[1:] if argv is None else argv)
    cmd = args[0] if args else "demo"
    try:
        if cmd in ("--version", "version"): print("ara1022 1.0.0")
        elif cmd in ("--help", "help"): print("ARA 1022 Air Quality Atlas\nUsage: ara1022 demo|atlas <file.json>|grafico [path]|serve|--version")
        elif cmd == "demo": print(json.dumps(atlas(DEMO), indent=2))
        elif cmd == "atlas":
            if len(args) < 2: print("usage: ara1022 atlas <file.json>", file=sys.stderr); return 2
            print(json.dumps(atlas(json.load(open(args[1]))), indent=2))
        elif cmd == "grafico":
            path = args[1] if len(args) > 1 else "assets/grafico.svg"
            open(path, "w").write(grafico_svg()); print(path)
        elif cmd == "serve":
            print(f"ARA 1022 at http://127.0.0.1:{PORT}")
            HTTPServer(("127.0.0.1", PORT), H).serve_forever()
        else: print("unknown command: " + cmd, file=sys.stderr); return 2
    except Exception as e:
        print(str(e), file=sys.stderr); return 1
    return 0
