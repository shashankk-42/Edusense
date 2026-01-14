import http.server
import socketserver
import os

# Define the port number for the server
PORT = 8000

# Get the current directory where the script is run
# This will be the root directory served by the HTTP server.
# Ensure your 'dashboard' and 'data/logs' folders are relative to this root.
WEB_ROOT = os.getcwd() # Set the current working directory as the root

# Change the current working directory to the WEB_ROOT
# This ensures the server serves files from the correct location.
os.chdir(WEB_ROOT)

Handler = http.server.SimpleHTTPRequestHandler

# Start the server
with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Serving files from '{WEB_ROOT}' at port {PORT}")
    print(f"You can access the dashboard at: http://localhost:{PORT}/dashboard/index.html")
    # You might need to adjust the path above if your index.html is directly in the root
    # e.g., http://localhost:PORT/index.html if dashboard folder is removed

    httpd.serve_forever()
