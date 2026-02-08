# Quickstart Guide: Todo Backend API

## Prerequisites

- Python 3.11+
- PostgreSQL database (Neon recommended for serverless)
- Better Auth configured for your frontend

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

### 4. Configure Environment
```bash
cp .env.example .env
```

Edit the `.env` file with your configuration:
```env
# Neon PostgreSQL Configuration
DATABASE_URL=postgresql://neondb_owner:npg_69cuZszjTMQk@ep-calm-cell-a7qe1qp7-pooler.ap-southeast-2.aws.neon.tech/neondb?sslmode=require&channel_binding=require

# Better Auth Configuration
BETTER_AUTH_SECRET=LfePZ8UsEN3FZsBz87Xdzq3M2hoxc62G
BETTER_AUTH_URL=http://localhost:3000

# JWT Configuration
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
```

## Running the Application

### Development Mode
```bash
# With auto-reload
uvicorn src.main:app --reload

# Or run directly
python -m src.main
```

### Production Mode
```bash
# Using uvicorn with production settings
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Docker Deployment

### Build and Run
```bash
# Build the image
docker build -t todo-backend .

# Run with environment variables
docker run -p 8000:8000 \
  -e DATABASE_URL="your_database_url" \
  -e BETTER_AUTH_SECRET="your_secret" \
  todo-backend
```

### Using Docker Compose
```bash
docker-compose up
```

## API Testing

### Health Check
```bash
curl http://localhost:8000/health
```

### Using the API

#### 1. Get Authenticated User Info
```bash
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/auth/me
```

#### 2. Create a Task
```bash
curl -X POST \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"title": "Test Task", "description": "Test Description"}' \
     http://localhost:8000/tasks/
```

#### 3. List Tasks
```bash
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/tasks/
```

#### 4. Get Specific Task
```bash
curl -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/tasks/1
```

#### 5. Update Task
```bash
curl -X PUT \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"title": "Updated Task", "is_completed": true}' \
     http://localhost:8000/tasks/1
```

#### 6. Toggle Task Completion
```bash
curl -X PATCH \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     -H "Content-Type: application/json" \
     -d '{"is_completed": true}' \
     http://localhost:8000/tasks/1/complete
```

#### 7. Delete Task
```bash
curl -X DELETE \
     -H "Authorization: Bearer YOUR_JWT_TOKEN" \
     http://localhost:8000/tasks/1
```

## Database Initialization

The application automatically creates tables on startup. No manual migration is required for initial setup.

## API Documentation

Once the application is running, visit:
- Interactive API docs: http://localhost:8000/docs
- Alternative API docs: http://localhost:8000/redoc

## Troubleshooting

### Common Issues

1. **Database Connection Error**: Verify DATABASE_URL is correctly configured and accessible
2. **JWT Authentication Fails**: Ensure BETTER_AUTH_SECRET matches your Better Auth configuration
3. **Cross-Origin Issues**: Check CORS settings in config.py if using with frontend
4. **Port Already in Use**: Change the port in the uvicorn command

### Environment Variables

Required variables:
- `DATABASE_URL`: PostgreSQL connection string
- `BETTER_AUTH_SECRET`: Better Auth secret key
- `BETTER_AUTH_URL`: Better Auth URL (usually http://localhost:3000)

### Logs

The application outputs logs to stdout. In development, you'll see SQL queries and request logs. In production, configure logging as needed.