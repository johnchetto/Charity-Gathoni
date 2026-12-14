# server.py
# A simple local server to run and preview your portfolio.
# Usage: python server.py

import http.server
import socketserver
import webbrowser
import os

PORT = 8000  # Change this if the port is busy (e.g. 8080, 5500)

class PortfolioHandler(http.server.SimpleHTTPRequestHandler):
    """Serve files from the portfolio folder with no caching (good for development)."""

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, must-revalidate")
        super().end_headers()

    def log_message(self, format, *args):
        # Keep the terminal output clean
        pass


def main():
    # Make sure the server serves from the folder where this script lives
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    # Allow restarting quickly if the port is still in use
    socketserver.TCPServer.allow_reuse_address = True

    try:
        with socketserver.TCPServer(("", PORT), PortfolioHandler) as httpd:
            url = f"http://localhost:{PORT}/index.html"
            print("=" * 45)
            print("  Charity Gathoni | Portfolio Server")
            print("=" * 45)
            print(f"  Running at : {url}")
            print("  Stop with  : Ctrl + C")
            print("=" * 45)

            webbrowser.open(url)  # opens your portfolio automatically
            httpd.serve_forever()

    except KeyboardInterrupt:
        print("\nServer stopped. Bye!")
    except OSError:
        print(f"\nPort {PORT} is already in use.")
        print("Close the other server, or change PORT at the top of server.py to 8080.")


if __name__ == "__main__":
    main()