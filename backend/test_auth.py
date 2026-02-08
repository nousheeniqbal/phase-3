import requests
import json

print("Testing register endpoint...")
# Test the register endpoint
url = "http://localhost:8000/auth/register"
headers = {
    "Content-Type": "application/json"
}
data = {
    "email": "test@example.com",
    "password": "password123"
}

try:
    response = requests.post(url, headers=headers, json=data)
    print(f"Register - Status Code: {response.status_code}")
    print(f"Register - Response: {response.text}")
except Exception as e:
    print(f"Register - Error: {e}")

print("\nTesting login endpoint...")
# Test the login endpoint
url = "http://localhost:8000/auth/login"
data = {
    "email": "test@example.com",
    "password": "password123"
}

try:
    response = requests.post(url, headers=headers, json=data)
    print(f"Login - Status Code: {response.status_code}")
    print(f"Login - Response: {response.text}")
except Exception as e:
    print(f"Login - Error: {e}")

print("\nTesting chat endpoint...")
# Test the chat endpoint with the token
try:
    # First register to get a token
    register_resp = requests.post("http://localhost:8000/auth/register", 
                                 headers=headers, 
                                 json={"email": "chatuser2@example.com", "password": "password123"})
    token_data = register_resp.json()
    token = token_data.get("access_token")
    
    # Extract user ID from the token (simplified approach)
    import base64
    if token:
        parts = token.split('.')
        if len(parts) >= 2:
            # Decode the payload part
            payload = parts[1]
            # Add padding if needed
            payload += '=' * (4 - len(payload) % 4)
            decoded = base64.urlsafe_b64decode(payload)
            import json
            payload_json = json.loads(decoded)
            user_id = payload_json.get('sub', '1')  # Default to 1 if not found
        else:
            user_id = '1'
    else:
        user_id = '1'
    
    # Now test the chat endpoint
    chat_headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}"
    }
    chat_data = {
        "message": "Hello, can you help me add a task?",
        "conversation_id": None
    }
    
    chat_response = requests.post(f"http://localhost:8000/chat/{user_id}", 
                                 headers=chat_headers, 
                                 json=chat_data)
    print(f"Chat - Status Code: {chat_response.status_code}")
    print(f"Chat - Response: {chat_response.text}")
except Exception as e:
    print(f"Chat - Error: {e}")