import subprocess
import sys
import threading
import time
import requests

def run_backend_and_test():
    # Start the backend process
    process = subprocess.Popen([
        sys.executable, "-m", "src.main"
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
    time.sleep(8)
    
    # Test the API while the server is running
    try:
        print("\nTesting health endpoint...")
        health_response = requests.get("http://localhost:8000/health", timeout=5)
        print(f"Health: {health_response.status_code} - {health_response.json()}")
        
        print("\nTesting chat endpoint...")
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer fake-token"
        }
        test_message = {
            "message": "Hello",
            "conversation_id": None
        }
        
        chat_response = requests.post(
            "http://localhost:8000/chat/1",
            headers=headers,
            json=test_message,
            timeout=10
        )
        print(f"Chat: {chat_response.status_code}")
        if chat_response.status_code != 200:
            print(f"Response: {chat_response.text}")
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