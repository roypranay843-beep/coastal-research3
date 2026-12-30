"""Serve only the browser dashboard on this machine."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from pathlib import Path
import webbrowser, sys
if __name__ == '__main__':
    path=Path(__file__).resolve().parent/'dashboard'
    with ThreadingHTTPServer(('127.0.0.1',8765),partial(SimpleHTTPRequestHandler,directory=str(path))) as server:
        url='http://localhost:8765/'
        print('Open',url,'and keep this window running. Press Ctrl+C to stop.')
        if '--no-browser' not in sys.argv:
            webbrowser.open(url)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
