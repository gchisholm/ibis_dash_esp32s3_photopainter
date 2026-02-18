#!/usr/bin/env python3
"""Launch Ibis Setup in your browser.

Run this script, then configure your board in the browser tab that opens.
Requires Chrome or Edge (for Web Serial API support).
"""
import http.server
import webbrowser
import os
import sys

PORT = 8089

os.chdir(os.path.dirname(os.path.abspath(__file__)))

url = f"http://localhost:{PORT}/ibis-setup.html"
print(f"Starting Ibis Setup at {url}")
print("Press Ctrl+C to stop.\n")

webbrowser.open(url)

handler = http.server.SimpleHTTPRequestHandler
try:
    with http.server.HTTPServer(("", PORT), handler) as httpd:
        httpd.serve_forever()
except KeyboardInterrupt:
    print("\nStopped.")
