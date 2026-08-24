import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

class TimeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Get current time
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Simple HTML page
        html = f"""
        <!DOCTYPE html>
        <html lang=\"en\">
        <head>
            <meta charset=\"UTF-8\" />
            <title>Current Time</title>
            <style>
                body {{
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    height: 100vh;
                    font-family: Arial, Helvetica, sans-serif;
                    background: linear-gradient(135deg, #1e3c72, #2a5298);
                    color: #fff;
                    margin: 0;
                }}
                .clock {{ font-size: 3rem; }}
            </style>
        </head>
        <body>
            <div class="clock">{now}</div>
            <script>
                function updateTime() {{
                    const now = new Date();
                    const formatted = now.getFullYear() + '-' + String(now.getMonth() + 1).padStart(2, '0') + '-' + String(now.getDate()).padStart(2, '0') + ' '
                        + String(now.getHours()).padStart(2, '0') + ':' + String(now.getMinutes()).padStart(2, '0') + ':' + String(now.getSeconds()).padStart(2, '0');
                    document.querySelector('.clock').textContent = formatted;
                }}
                setInterval(updateTime, 1000);
            </script>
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
