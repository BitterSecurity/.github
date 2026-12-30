"""Render the profile artwork: run `python3 art/render.py`, then open the printed address."""

import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ART = Path(__file__).resolve().parent
# Sibling checkouts that receive their README artwork, by file name prefix.
CHECKOUTS = {
    'decepticon-': ART.parent.parent / 'Decepticon',
    'autobot-': ART.parent.parent / 'AutoBot',
    'quantum-agent-': ART.parent.parent / 'QuantumAgent',
    'portage-': ART.parent.parent / 'portage',
    'vigilo-': ART.parent.parent / 'Vigilo',
}
PORT = 8765
ORIGIN = f'http://127.0.0.1:{PORT}'
NAME = re.compile(r'/([a-z-]+\.(?:webp|jpg))')


def destination(name):
    if name.startswith('social-'):
        return ART / 'social' / name
    for prefix, checkout in CHECKOUTS.items():
        if name.startswith(prefix):
            return checkout / 'assets' / 'readme' / name
    return ART.parent / 'profile' / 'assets' / name


class Handler(SimpleHTTPRequestHandler):
    def do_POST(self):
        # Only the page served here may write, and only under known names.
        match = NAME.fullmatch(self.path)
        if self.headers.get('Origin') != ORIGIN or not match:
            self.send_error(403)
            return
        data = self.rfile.read(int(self.headers['Content-Length']))
        path = destination(match[1])
        checkout = path.parents[2]
        if not checkout.is_dir():
            print(f'Skipped {match[1]}: no checkout at {checkout}', flush=True)
            self.send_response(204)
            self.end_headers()
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        self.send_response(204)
        self.end_headers()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


if __name__ == '__main__':
    print(f'Open {ORIGIN}/ and wait for the tab title to say Done. Ctrl+C stops the server.', flush=True)
    ThreadingHTTPServer(('127.0.0.1', PORT), partial(Handler, directory=str(ART))).serve_forever()
