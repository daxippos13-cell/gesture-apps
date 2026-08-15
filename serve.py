#!/usr/bin/env python3
"""Static server with correct MIME types for .mjs / .wasm and no-cache headers."""
import http.server, socketserver, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {
        **http.server.SimpleHTTPRequestHandler.extensions_map,
        ".mjs": "text/javascript",
        ".js": "text/javascript",
        ".wasm": "application/wasm",
        ".task": "application/octet-stream",
        ".png": "image/png",
        ".html": "text/html",
    }
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        # allow the sandboxed preview iframe to request the camera
        self.send_header("Permissions-Policy", "camera=*, microphone=*")
        self.send_header("Feature-Policy", "camera *; microphone *")
        super().end_headers()
    def log_message(self, fmt, *a):
        print("%s - %s" % (self.address_string(), fmt % a), flush=True)

socketserver.ThreadingTCPServer.allow_reuse_address = True
with socketserver.ThreadingTCPServer(("0.0.0.0", 8090), H) as httpd:
    print("serving http://0.0.0.0:8090", flush=True)
    httpd.serve_forever()
