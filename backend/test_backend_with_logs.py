import subprocess
import sys
import threading
import time
import requests

def run_backend_and_test():
    # Start the backend process
    process = subprocess.Popen([
        sys.executable, "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, 
    cwd=r"D:\hackathon-2\phase-III\backend", text=True, universal_newlines=True)
    
    # Print stdout in a separate thread
    def print_output(pipe, prefix):
        for line in iter(pipe.readline, ''):
            print(f"[{prefix}] {line.rstrip()}")
    
    stdout_thread = threading.Thread(target=print_output, args=(process.stdout, "OUT"))
    stderr_thread = threading.Thread(target=print_output, args=(process.stderr, "ERR"))
    
    stdout_thread.start()
    stderr_thread.start()
    
    # Wait for the server to start (give it some time)
    time.sleep(10)
    
    # Test the API while the server is running
    try:
        print("\nTesting health endpoint...")
        health_response = requests.get("http://localhost:8000/health", timeout=5)
        print(f"Health: {health_response.status_code} - {health_response.json()}")
        
        print("\nTesting chat endpoint...")
        # Create a mock JWT token for testing
        import jwt
        import time
        payload = {
            "sub": "1",  # User ID
            "email": "test@example.com",
            "exp": int(time.time()) + 3600  # Expires in 1 hour
        }
        secret = "your-super-secret-key-change-this-in-production"
        token = jwt.encode(payload, secret, algorithm="HS256")

        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
        data = {
            "message": "Hello, can you help me add a task?",
            "conversation_id": None
        }
        
        chat_response = requests.post(
            "http://localhost:8000/chat/1",
            headers=headers,
            json=data,
            timeout=10
        )
        print(f"Chat: {chat_response.status_code}")
        if chat_response.status_code != 200:
            print(f"Response: {chat_response.text}")
        else:
            print(f"Response: {chat_response.json()}")
    except Exception as e:
        print(f"Error during testing: {e}")
    
    # Terminate the process after testing
    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
    
    stdout_thread.join(timeout=1)
    stderr_thread.join(timeout=1)

if __name__ == "__main__":
    run_backend_and_test()