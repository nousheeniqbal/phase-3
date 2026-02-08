import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from dotenv import load_dotenv
load_dotenv()

import cohere

def test_cohere_connection():
    """Test if Cohere API is accessible with the provided key."""
    api_key = os.getenv("COHERE_API_KEY")
    
    if not api_key:
        print("ERROR: COHERE_API_KEY not found in environment variables")
        return False
    
    try:
        co = cohere.Client(api_key)
        
        # Test the connection with a simple chat call (new API)
        response = co.chat(
            message='Hello, world!',
            max_tokens=5,
            temperature=0.7
        )
        
        print("SUCCESS: Cohere API connection successful!")
        print(f"Response: {response.text}")
        return True
        
    except Exception as e:
        print(f"ERROR: Error connecting to Cohere API: {str(e)}")
        return False

if __name__ == "__main__":
    test_cohere_connection()