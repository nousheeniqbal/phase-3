#!/usr/bin/env python3
"""
Simple test script to verify the chat API is working with mock responses
when the COHERE_API_KEY is not available.
"""

import requests
import json

# Test the chat API endpoint
def test_chat_api():
    # The backend should be running on localhost:8000
    base_url = "http://localhost:8000"
    
    # First, let's try to get a health check
    try:
        health_response = requests.get(f"{base_url}/health")
        print(f"Health check: {health_response.status_code} - {health_response.json()}")
    except Exception as e:
        print(f"Could not connect to backend: {e}")
        return
    
    # Test the chat endpoint with a mock user ID (1)
    # We'll need a valid JWT token for this to work
    # For now, let's just check if the endpoint exists
    headers = {
        "Content-Type": "application/json",
        "Authorization": "Bearer fake-token-for-testing"
    }
    
    # Test message
    test_message = {
        "message": "Hello, can you help me add a task?",
        "conversation_id": None
    }
    
    try:
        response = requests.post(
            f"{base_url}/chat/1",  # Using user ID 1 as a placeholder
            headers=headers,
            json=test_message
        )
        print(f"Chat API response: {response.status_code}")
        if response.status_code == 401:  # Unauthorized - expected without a real token
            print("Received 401 as expected - need a valid JWT token to test the chat functionality")
        elif response.status_code == 200:  # Success
            print(f"Chat API response: {response.json()}")
        else:
            print(f"Unexpected response: {response.text}")
    except Exception as e:
        print(f"Error calling chat API: {e}")

if __name__ == "__main__":
    test_chat_api()