# Test script to verify the chat API endpoint
import requests
import jwt
import time

# Create a mock JWT token for testing (this is just for testing purposes)
payload = {
    "sub": "1",  # User ID
    "email": "test@example.com",
    "exp": int(time.time()) + 3600  # Expires in 1 hour
}

# Use the same secret as in the backend config
secret = "your-super-secret-key-change-this-in-production"  # From .env file
token = jwt.encode(payload, secret, algorithm="HS256")

headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

data = {
    "message": "Hello, can you help me add a task?",
    "conversation_id": None
}

try:
    response = requests.post("http://localhost:8000/chat/1", json=data, headers=headers)
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Response: {result}")
    else:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Exception: {e}")