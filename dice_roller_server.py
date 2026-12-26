"""Static file server for the dice roller (local testing only).

Usage: py dice_roller_server.py [port]   (default 8010)
"""
import functools
import http.server
import os
import sys

port = int(sys.argv[1]) if len(sys.argv) > 1 else 8010
root = os.path.dirname(os.path.abspath(__file__))


class NoCacheHandler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


handler = functools.partial(NoCacheHandler, directory=root)
with http.server.ThreadingHTTPServer(("0.0.0.0", port), handler) as httpd:
    print(f"Dice roller: http://localhost:{port}/  (Ctrl+C to stop)")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
