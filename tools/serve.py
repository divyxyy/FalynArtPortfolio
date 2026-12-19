"""Serve tools/ on 127.0.0.1:8765; POST /save writes a data-URL JPEG to images/self-portrait.jpg."""
import base64, http.server, os

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, '..', 'images', 'self-portrait.jpg')


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=ROOT, **k)

    def do_POST(self):
        if self.path != '/save':
            return self.send_error(404)
        data = self.rfile.read(int(self.headers['Content-Length'])).decode()
        with open(OUT, 'wb') as f:
            f.write(base64.b64decode(data.split(',', 1)[1]))
        self.send_response(200); self.end_headers(); self.wfile.write(b'ok')


http.server.ThreadingHTTPServer(('127.0.0.1', 8765), H).serve_forever()
