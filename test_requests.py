#!/usr/bin/env python3
"""
Test script to send various HTTP requests to the monitor server
"""

import requests
import json
import time

def test_requests():
    """Send various test requests to the monitor server"""
    base_url = "http://localhost:8000"
    
    print("🧪 Testing the Request Monitor Server")
    print("Make sure the server is running first!")
    print("-" * 50)
    
    # Test GET request
    print("1. Sending GET request...")
    try:
        response = requests.get(f"{base_url}/api/users?page=1&limit=10")
        print(f"   Status: {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("   ❌ Server not running. Start it with: python request_monitor.py")
        return
    
    time.sleep(1)
    
    # Test POST request with JSON
    print("2. Sending POST request with JSON...")
    json_data = {
        "name": "John Doe",
        "email": "john@example.com",
        "age": 30
    }
    response = requests.post(f"{base_url}/api/users", json=json_data)
    print(f"   Status: {response.status_code}")
    
    time.sleep(1)
    
    # Test PUT request
    print("3. Sending PUT request...")
    response = requests.put(f"{base_url}/api/users/123", data="Updated user data")
    print(f"   Status: {response.status_code}")
    
    time.sleep(1)
    
    # Test DELETE request
    print("4. Sending DELETE request...")
    response = requests.delete(f"{base_url}/api/users/123")
    print(f"   Status: {response.status_code}")
    
    time.sleep(1)
    
    # Test POST with form data
    print("5. Sending POST request with form data...")
    form_data = {
        "username": "testuser",
        "password": "secret123"
    }
    response = requests.post(f"{base_url}/login", data=form_data)
    print(f"   Status: {response.status_code}")
    
    print("\n✅ Test requests completed!")
    print(f"📊 Check the monitor page at {base_url}")

if __name__ == "__main__":
    test_requests()