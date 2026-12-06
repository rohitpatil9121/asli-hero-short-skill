import os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
PAGE = b"""<html><body>receiver<script>
window.addEventListener('message', async e => {
  if (!['https://gemini.google.com','https://elevenlabs.io','https://flow.google.com','https://labs.google'].includes(e.origin)) return;
  const r = await fetch('/' + e.data.name, {method:'POST', body:e.data.blob});
  e.source.postMessage({done:e.data.name, status:r.status}, e.origin);
});
</script></body></html>"""
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200); self.send_header("Content-Type","text/html"); self.end_headers(); self.wfile.write(PAGE)
    def do_POST(self):
        n = os.path.basename(self.path.strip("/"))
        if not n.endswith((".png", ".jpg", ".mp4", ".mp3")):
            self.send_response(400); self.end_headers(); return
        d = self.rfile.read(int(self.headers["Content-Length"]))
        open(os.path.join(OUT, n), "wb").write(d); print("saved", n, len(d), flush=True)
        self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
HTTPServer(("127.0.0.1", 8767), H).serve_forever()
