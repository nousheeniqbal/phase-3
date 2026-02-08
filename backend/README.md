# Todo Backend API with AI Chatbot Integration

Backend API for the Todo application using FastAPI and SQLModel with Better Auth JWT integration, Neon PostgreSQL persistence, and Cohere-powered AI chatbot for natural language task management.

## Features

- JWT-based authentication with Better Auth integration
- Todo management with full CRUD operations
- Perfect user isolation (users can only access their own tasks)
- Zero-vulnerability security with strict validation
- RESTful API design with proper error handling
- Async support with modern Python
- Neon PostgreSQL serverless database integration
- AI Chatbot integration with Cohere API for natural language processing
- MCP-style tools for task operations (add_task, list_tasks, update_task, complete_task, delete_task, get_current_user)
- Conversation and message persistence in database
- Stateless chat endpoint design

## Tech Stack

- Python 3.11+
- FastAPI
- SQLModel
- Neon PostgreSQL (serverless)
- Better Auth for JWT validation
- PyJWT for token handling
- Alembic for migrations
- Cohere API for AI processing
- SQLModel for database modeling

## Setup

1. Clone the repository
2. Navigate to the backend directory
3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Copy the environment file and configure:
   ```bash
   cp .env.example .env
   ```
6. Update the `.env` file with your configuration (see .env.example for required variables)
7. Add the Cohere API key to your environment:
   - `COHERE_API_KEY`: Your Cohere API key (required for AI functionality)

## Running the Application

```bash
# Run with uvicorn in development mode
uvicorn src.main:app --reload

# Run in production mode
uvicorn src.main:app --host 0.0.0.0 --port 8000

# Or run the main module directly
python -m src.main
```

## API Documentation

Once the application is running, visit:
- Interactive API docs: http://localhost:8000/docs
- Alternative API docs: http://localhost:8000/redoc

## Environment Variables

Required variables:
- `DATABASE_URL`: PostgreSQL connection string (Neon recommended)
- `BETTER_AUTH_SECRET`: Better Auth secret key for JWT validation
- `BETTER_AUTH_URL`: Better Auth URL (usually http://localhost:3000)
- `SECRET_KEY`: Secret key for JWT signing (fallback)
- `ALGORITHM`: Algorithm for JWT encoding (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes
- `COHERE_API_KEY`: Cohere API key for AI processing

## AI Chatbot Endpoint

The application includes a stateless chat endpoint at `/chat/{user_id}` that:
- Accepts POST requests with JSON payload: `{"message": "your message", "conversation_id": optional_conversation_id}`
- Processes natural language using Cohere API
- Executes appropriate MCP-style tools based on user intent
- Maintains conversation context in the database
- Returns responses with optional tool call information

Example request:
```bash
curl -X POST http://localhost:8000/chat/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{"message": "Add a task to buy groceries", "conversation_id": null}'
```

## Database Models

New models added for AI chatbot functionality:
- `Conversation`: Tracks conversation threads with user_id and creation timestamp
- `Message`: Stores individual messages with role (user/assistant), content, and timestamps

## Docker Support

Build and run with Docker:
```bash
docker build -t todo-backend .
docker run -p 8000:8000 -e DATABASE_URL="your_db_url" -e BETTER_AUTH_SECRET="your_secret" -e COHERE_API_KEY="your_cohere_key" todo-backend
```

Or use docker-compose:
```bash
docker-compose up
```

## Testing

Run the tests with pytest:
```bash
pytest
```

## Security Features

- All API routes require valid JWT authentication from Better Auth
- Strict user isolation - users can only access their own tasks and conversations
- Secure JWT verification using BETTER_AUTH_SECRET
- Path parameter validation against JWT user ID to prevent ID manipulation
- 401 responses for unauthorized requests, 404 for cross-user access attempts
- Conversation access restricted to owning user

## Integration with Frontend

This backend is designed to integrate seamlessly with the Next.js frontend using Better Auth for authentication. The API endpoints are designed to match frontend expectations with proper error handling and consistent response formats. The new AI chatbot functionality is accessed through the `/chat/{user_id}` endpoint and integrates with the floating chatbot UI component.

## AI Integration

The AI chatbot functionality:
- Uses Cohere's API for natural language understanding
- Implements MCP-style tools for task operations
- Maintains conversation history in the database
- Provides natural language interface for all task operations
- Preserves user isolation and security requirements