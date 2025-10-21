# HTTP Request Monitor Server

A Python web server that captures and displays detailed information about the most recent HTTP request received.

## Features

- 🔍 **Real-time monitoring** - Displays the latest HTTP request details
- 📊 **Complete request info** - Shows method, headers, query parameters, and payload
- 🎨 **Clean web interface** - Auto-refreshing HTML page with styled display
- 🌐 **All HTTP methods** - Supports GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS
- 📝 **JSON formatting** - Pretty-prints JSON payloads automatically
- 🕒 **Timestamps** - Shows when each request was received
- 🖥️ **Client info** - Displays the IP address of the requesting client

## Quick Start

1. **Start the server:**
   ```bash
   python request_monitor.py
   ```

2. **Open the monitor page:**
   - Go to `http://localhost:8000` in your browser
   - The page will show "No requests received yet" initially

3. **Make test requests:**
   - Run the test script: `python test_requests.py`
   - Or use curl commands (see examples below)

## Usage Examples

### Using curl commands:

```bash
# GET request with query parameters
curl "http://localhost:8000/api/users?page=1&limit=10"

# POST request with JSON data
curl -X POST http://localhost:8000/api/users \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "email": "john@example.com"}'

# PUT request with data
curl -X PUT http://localhost:8000/api/users/123 \
  -H "Authorization: Bearer token123" \
  -d "Updated user data"

# DELETE request
curl -X DELETE http://localhost:8000/api/users/123
```

### Using the test script:

```bash
python test_requests.py
```

This will send various types of requests to test all the monitoring features.

## What You'll See

The monitor page displays:

- **Request Method** (GET, POST, etc.)
- **Full URL Path** including query parameters
- **Timestamp** of when the request was received
- **Client IP Address**
- **All HTTP Headers** in a formatted table
- **Query Parameters** parsed and displayed
- **Request Body/Payload** with automatic JSON pretty-printing

## Technical Details

- Built with Python's built-in `http.server` module
- Thread-safe request capturing
- Auto-refreshing web interface (2-second intervals)
- Handles all standard HTTP methods
- Graceful error handling for malformed requests
- No external dependencies for the server (only uses standard library)

## Files

- `request_monitor.py` - Main server application
- `test_requests.py` - Test script to generate sample requests
- `README.md` - This documentation

## Configuration

You can modify the server port by changing the `run_server()` call in `request_monitor.py`:

```python
if __name__ == "__main__":
    run_server(port=8080)  # Use port 8080 instead of 8000
```

## Stopping the Server

Press `Ctrl+C` in the terminal where the server is running to stop it gracefully.

## Use Cases

- **API Development** - Monitor incoming requests during development
- **Debugging** - See exactly what requests your application receives
- **Testing** - Verify that client applications send correct requests
- **Learning** - Understand HTTP request structure and headers
- **Webhook Testing** - Monitor webhook payloads from external services