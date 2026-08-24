import datetime
import platform
from http.server import BaseHTTPRequestHandler, HTTPServer

class TimeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Get current time
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Simple HTML page
        os_info = platform.platform()
        html = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8" />
            <title>OS Info</title>
        </head>
        <body>
            <h1>System Information</h1>
            <p>Current OS: {os_info}</p>
            <p>Current Time: {now}</p>
        </body>
        </html>
        """
        
        self.send_response(200)
        self.send_header("Content-type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))

if __name__ == "__main__":
    server_address = ("", 8000)  # Listen on all interfaces, port 8000
    httpd = HTTPServer(server_address, TimeHandler)
    print("Serving on http://localhost:8000 ...")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down server.")
        httpd.server_close()
