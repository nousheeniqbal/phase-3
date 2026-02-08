# Test script to check if the issue is with Cohere client initialization
import os
import sys
sys.path.insert(0, r'D:\hackathon-2\phase-III\backend')

# Temporarily unset COHERE_API_KEY to test the None case
original_key = os.environ.get('COHERE_API_KEY')
if 'COHERE_API_KEY' in os.environ:
    del os.environ['COHERE_API_KEY']

try:
    from src.sqlmodel import create_engine, Session
    from src.services.ai_handler import AIHandler
    from src.models.user import User
    
    # Create a mock user
    mock_user = User(id=1, email="test@example.com", hashed_password="fake_hash")
    
    # Create a mock session (we won't actually use the database here)
    engine = create_engine("sqlite:///:memory:")
    session = Session(engine)
    
    # Initialize AIHandler - this should handle the missing API key gracefully
    ai_handler = AIHandler(session, mock_user)
    
    print(f"AI Handler initialized successfully. co = {ai_handler.co}")
    
    # Test the process_natural_language method
    result = ai_handler.process_natural_language("Hello, how are you?", 1)
    print(f"Result: {result}")
    
    print("Test passed - AI handler works with missing API key")
    
except Exception as e:
    print(f"Error during test: {e}")
    import traceback
    traceback.print_exc()

finally:
    # Restore the original key if it existed
    if original_key is not None:
        os.environ['COHERE_API_KEY'] = original_key