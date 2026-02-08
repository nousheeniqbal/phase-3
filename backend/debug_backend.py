import subprocess
import sys
import threading
import time

def run_backend_and_monitor():
    # Start the backend process
    process = subprocess.Popen([
        sys.executable, "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"
    ], stdout=subprocess.PIPE, stderr=subprocess.PIPE, 
    cwd=r"D:\hackathon-2\phase-III\backend", text=True, universal_newlines=True)
    
    # Print stdout and stderr
    def print_output(pipe, prefix):
        for line in iter(pipe.readline, ''):
            print(f"[{prefix}] {line.rstrip()}")
    
    stdout_thread = threading.Thread(target=print_output, args=(process.stdout, "OUT"))
    stderr_thread = threading.Thread(target=print_output, args=(process.stderr, "ERR"))
    
    stdout_thread.start()
    stderr_thread.start()
    
    # Wait for a few seconds to let server start
    time.sleep(3)
    
    # Now make a request to trigger the error
    import requests
    try:
        # First login to get a valid token (since user already exists)
        login_resp = requests.post("http://localhost:8000/auth/login", 
                                  json={"email": "test@example.com", "password": "password123"},
                                  headers={"Content-Type": "application/json"})
        token = login_resp.json()["access_token"]
        
        # Now make the chat request
        chat_resp = requests.post(f"http://localhost:8000/chat/1", 
                                json={"message": "Hello", "conversation_id": None},
                                headers={
                                    "Content-Type": "application/json",
                                    "Authorization": f"Bearer {token}"
                                })
        print(f"Chat response: {chat_resp.status_code}")
        print(f"Chat content: {chat_resp.text}")
    except Exception as e:
        print(f"Request error: {e}")
    
    # Wait a bit more to see errors
    time.sleep(5)
    
    # Terminate the process
    process.terminate()
    try:
        process.wait(timeout=5)
    except subprocess.TimeoutExpired:
        process.kill()
    
    stdout_thread.join(timeout=2)
    stderr_thread.join(timeout=2)

if __name__ == "__main__":
    run_backend_and_monitor()