#!/usr/bin/env python3
"""
Web Request Monitor Server
Displays information about the most recent HTTP request received.
"""

from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse
from datetime import datetime
import threading

class RequestInfo:
    """Class to store information about the most recent request"""
    def __init__(self):
        self.method = None
        self.path = None
        self.headers = {}
        self.payload = ""
        self.timestamp = None
        self.query_params = {}
        self.client_address = None

# Global variable to store the most recent request
latest_request = RequestInfo()
request_lock = threading.Lock()

class RequestMonitorHandler(BaseHTTPRequestHandler):
    """HTTP request handler that captures request details"""
    
    def do_GET(self):
        self._handle_request()
    
    def do_POST(self):
        self._handle_request()
    
    def do_PUT(self):
        self._handle_request()
    
    def do_DELETE(self):
        self._handle_request()
    
    def do_PATCH(self):
        self._handle_request()
    
    def do_HEAD(self):
        self._handle_request()
    
    def do_OPTIONS(self):
        self._handle_request()

    def _handle_request(self):
        """Handle any HTTP request and capture its details"""
        global latest_request
        
        # Parse the URL and query parameters
        parsed_url = urllib.parse.urlparse(self.path)
        
        # If this is a request to the root path, serve the monitoring page
        if parsed_url.path == '/' or parsed_url.path == '/monitor' or parsed_url.path == '/favicon.ico':
            if parsed_url.path == '/favicon.ico':
                # Send a simple 404 for favicon requests
                self.send_response(404)
                self.end_headers()
                return
            else:
                self._serve_monitor_page()
                return  # Don't capture monitor page requests
        
        with request_lock:
            query_params = urllib.parse.parse_qs(parsed_url.query)
            
            # Read payload for POST/PUT requests
            payload = ""
            if self.command in ['POST', 'PUT', 'PATCH']:
                content_length = int(self.headers.get('Content-Length', 0))
                if content_length > 0:
                    payload = self.rfile.read(content_length).decode('utf-8', errors='ignore')
            
            # Update latest request info
            latest_request.method = self.command
            latest_request.path = self.path
            latest_request.headers = dict(self.headers)
            latest_request.payload = payload
            latest_request.timestamp = datetime.now()
            latest_request.query_params = query_params
            latest_request.client_address = self.client_address[0]
        
        # For any other path, just return a simple response
        self._send_simple_response()

    def _serve_monitor_page(self):
        """Serve the HTML page showing request details"""
        html_content = self._generate_monitor_html()
        
        self.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.send_header('Content-Length', len(html_content.encode('utf-8')))
        self.end_headers()
        self.wfile.write(html_content.encode('utf-8'))

    def _send_simple_response(self):
        """Send a simple response for non-monitor requests"""
        response_body = f"Request received: {self.command} {self.path}"
        
        self.send_response(200)
        self.send_header('Content-type', 'text/plain')
        self.send_header('Content-Length', len(response_body.encode('utf-8')))
        self.end_headers()
        self.wfile.write(response_body.encode('utf-8'))

    def _generate_monitor_html(self):
        """Generate HTML content showing the latest request details"""
        with request_lock:
            if latest_request.timestamp is None:
                request_info = "<p><em>No requests received yet.</em></p>"
            else:
                # Format headers as HTML
                headers_html = ""
                for key, value in latest_request.headers.items():
                    headers_html += f"<tr><td><strong>{key}:</strong></td><td>{value}</td></tr>"
                
                # Format query parameters
                query_params_html = ""
                if latest_request.query_params:
                    for key, values in latest_request.query_params.items():
                        for value in values:
                            query_params_html += f"<tr><td><strong>{key}:</strong></td><td>{value}</td></tr>"
                else:
                    query_params_html = "<tr><td colspan='2'><em>No query parameters</em></td></tr>"
                
                # Format payload
                payload_display = latest_request.payload if latest_request.payload else "<em>No payload</em>"
                if latest_request.payload:
                    try:
                        # Try to pretty-print JSON if it's valid JSON
                        json_obj = json.loads(latest_request.payload)
                        payload_display = f"<pre>{json.dumps(json_obj, indent=2)}</pre>"
                    except json.JSONDecodeError:
                        # If not JSON, display as plain text
                        payload_display = f"<pre>{latest_request.payload}</pre>"
                
                request_info = f"""
                <div class="request-details">
                    <h2>Latest Request Details</h2>
                    <p><strong>Timestamp:</strong> {latest_request.timestamp.strftime('%Y-%m-%d %H:%M:%S')}</p>
                    <p><strong>Client IP:</strong> {latest_request.client_address}</p>
                    <p><strong>Method:</strong> <span class="method">{latest_request.method}</span></p>
                    <p><strong>Path:</strong> {latest_request.path}</p>
                    
                    <h3>Headers</h3>
                    <table class="headers-table">
                        {headers_html}
                    </table>
                    
                    <h3>Query Parameters</h3>
                    <table class="headers-table">
                        {query_params_html}
                    </table>
                    
                    <h3>Payload/Body</h3>
                    <div class="payload">
                        {payload_display}
                    </div>
                </div>
                """

        html_template = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Request Monitor</title>
            <style>
                body {{
                    font-family: Arial, sans-serif;
                    max-width: 1200px;
                    margin: 0 auto;
                    padding: 20px;
                    background-color: #f5f5f5;
                }}
                .container {{
                    background-color: white;
                    padding: 30px;
                    border-radius: 8px;
                    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
                }}
                h1 {{
                    color: #333;
                    text-align: center;
                    border-bottom: 2px solid #007acc;
                    padding-bottom: 10px;
                }}
                h2 {{
                    color: #007acc;
                    margin-top: 30px;
                }}
                h3 {{
                    color: #555;
                    margin-top: 25px;
                    margin-bottom: 10px;
                }}
                .method {{
                    background-color: #007acc;
                    color: white;
                    padding: 4px 8px;
                    border-radius: 4px;
                    font-weight: bold;
                }}
                .headers-table {{
                    width: 100%;
                    border-collapse: collapse;
                    margin: 10px 0;
                }}
                .headers-table td {{
                    padding: 8px;
                    border: 1px solid #ddd;
                    vertical-align: top;
                }}
                .headers-table td:first-child {{
                    background-color: #f8f9fa;
                    width: 200px;
                }}
                .payload {{
                    background-color: #f8f9fa;
                    border: 1px solid #ddd;
                    border-radius: 4px;
                    padding: 15px;
                    margin: 10px 0;
                }}
                pre {{
                    margin: 0;
                    white-space: pre-wrap;
                    word-wrap: break-word;
                }}
                .refresh-note {{
                    text-align: center;
                    margin-top: 20px;
                    color: #666;
                    font-style: italic;
                }}
                .instructions {{
                    background-color: #e3f2fd;
                    border-left: 4px solid #007acc;
                    padding: 15px;
                    margin: 20px 0;
                }}
            </style>
            <script>
                // Auto-refresh every 2 seconds
                setTimeout(function() {{
                    location.reload();
                }}, 2000);
            </script>
        </head>
        <body>
            <div class="container">
                <h1>🔍 HTTP Request Monitor</h1>
                
                <div class="instructions">
                    <h3>How to use:</h3>
                    <ul>
                        <li>Make HTTP requests to any path on this server</li>
                        <li>This page will show details of the most recent request</li>
                        <li>The page auto-refreshes every 2 seconds</li>
                        <li>Try: <code>curl -X POST http://localhost:8000/test -d "test data"</code></li>
                    </ul>
                </div>
                
                {request_info}
                
                <div class="refresh-note">
                    Page automatically refreshes every 2 seconds to show the latest request.
                </div>
            </div>
        </body>
        </html>
        """
        return html_template

    def log_message(self, format, *args):
        """Override to reduce console output"""
        # Only log important messages
        if "GET /monitor" not in format % args and "GET /" not in format % args:
            print(f"{datetime.now().strftime('%H:%M:%S')} - {format % args}")

def run_server(port=8000):
    """Start the HTTP server"""
    server_address = ('', port)
    httpd = HTTPServer(server_address, RequestMonitorHandler)
    
    print(f"🚀 Request Monitor Server starting on http://localhost:{port}")
    print(f"📊 Open http://localhost:{port} in your browser to view request details")
    print(f"🔄 Make requests to any path to see them captured")
    print(f"❌ Press Ctrl+C to stop the server")
    print("-" * 60)
    
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\n🛑 Server stopped by user")
        httpd.server_close()

if __name__ == "__main__":
    run_server()