# Quickstart Guide: Backend for Todo Application

## Prerequisites
- Python 3.11+
- PostgreSQL compatible database (Neon recommended)
- pip package manager

## Setup Instructions

### 1. Clone and Navigate
```bash
git clone <repository-url>
cd backend
```

### 2. Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a `.env` file in the backend root directory:
```env
DATABASE_URL=postgresql://username:password@localhost/dbname
SECRET_KEY=your-super-secret-jwt-signing-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### 5. Initialize Database
```bash
# Using Alembic for database migrations
alembic revision --autogenerate -m "Initial migration"
alembic upgrade head
```

### 6. Run the Application
```bash
# For development
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# For production
gunicorn src.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

## API Usage Examples

### Register a New User
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securePassword123"}'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securePassword123"}'
```

### Create a Task (with JWT token)
```bash
curl -X POST http://localhost:8000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE" \
  -d '{"title": "New Task", "description": "Task description"}'
```

### Get All Tasks (with JWT token)
```bash
curl -X GET http://localhost:8000/api/v1/tasks \
  -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
```

## Testing
```bash
# Run all tests
pytest

# Run tests with coverage
pytest --cov=src

# Run specific test file
pytest tests/unit/test_models.py
```

## Environment Configuration

### Development
```env
ENVIRONMENT=development
DEBUG=true
DATABASE_URL=postgresql://localhost/todo_dev
```

### Production
```env
ENVIRONMENT=production
DEBUG=false
DATABASE_URL=postgresql+asyncpg://username:password@neon_host/dbname
```

## Docker Setup (Alternative)

### Build and Run with Docker
```bash
# Build the container
docker build -t todo-backend .

# Run the container
docker run -p 8000:8000 -e DATABASE_URL=... -e SECRET_KEY=... todo-backend
```

### Using Docker Compose
```bash
docker-compose up -d
```

## Troubleshooting

### Common Issues

1. **Database Connection Errors**: Verify DATABASE_URL is correctly configured
2. **JWT Authentication Fails**: Check SECRET_KEY is set correctly in environment
3. **Migration Issues**: Run `alembic upgrade head` to ensure database is up to date
4. **Port Already in Use**: Change port in uvicorn command or stop other processes