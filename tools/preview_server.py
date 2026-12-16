#!/usr/bin/env python3
"""Local preview only: serves the repo and resolves extensionless URLs to .html
the way Netlify does. It does NOT model Netlify redirect precedence."""
import http.server, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=ROOT, **k)
    def send_head(self):
        p = self.path.split('?')[0].split('#')[0]
        if p != '/' and '.' not in os.path.basename(p) and os.path.exists(ROOT + p + '.html'):
            self.path = p + '.html'
        return super().send_head()
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
http.server.ThreadingHTTPServer(('127.0.0.1', int(sys.argv[1]) if len(sys.argv) > 1 else 8791), H).serve_forever()
