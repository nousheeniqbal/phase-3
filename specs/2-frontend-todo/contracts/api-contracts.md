# API Contracts: Frontend-Backend Integration for Todo Application

## Overview
This document defines the API contracts that the frontend will consume from the backend API. All endpoints follow the REST API contract established in the backend implementation.

## Base Configuration
- **Base URL**: `http://localhost:8000/api/v1` (development) | `https://api.yourdomain.com/v1` (production)
- **Authentication**: JWT tokens in `Authorization: Bearer {token}` header
- **Content-Type**: `application/json` for requests
- **Response Format**: JSON

## Authentication Endpoints

### POST /auth/register
Register a new user account

#### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Response (201)
```json
{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}
```

#### Response (400)
```json
{
  "detail": "Email already registered"
}
```

#### Frontend Implementation
- Use in Registration form
- Store JWT token in secure storage
- Redirect to dashboard on success

### POST /auth/login
Authenticate user and obtain JWT token

#### Request
```json
{
  "email": "user@example.com",
  "password": "securePassword123"
}
```

#### Response (200)
```json
{
  "access_token": "jwt_token_here",
  "token_type": "bearer"
}
```

#### Response (401)
```json
{
  "detail": "Incorrect email or password"
}
```

#### Frontend Implementation
- Use in Login form
- Store JWT token in secure storage
- Redirect to dashboard on success
- Show error message for invalid credentials

## Task Management Endpoints

### GET /tasks
Retrieve all tasks for the authenticated user

#### Headers
- Authorization: Bearer {jwt_token}

#### Query Parameters
- completed: boolean (optional) - filter by completion status
- limit: integer (optional) - max number of results (default: 50)
- offset: integer (optional) - number of records to skip

#### Response (200)
```json
[
  {
    "id": 1,
    "title": "Complete project proposal",
    "description": "Finish the project proposal document",
    "is_completed": false,
    "user_id": 1,
    "created_at": "2026-02-05T10:30:00Z",
    "updated_at": "2026-02-05T10:30:00Z"
  },
  {
    "id": 2,
    "title": "Buy groceries",
    "description": null,
    "is_completed": true,
    "user_id": 1,
    "created_at": "2026-02-05T09:15:00Z",
    "updated_at": "2026-02-05T11:45:00Z"
  }
]
```

#### Frontend Implementation
- Fetch on dashboard load
- Handle loading states
- Implement pagination
- Handle empty state

### POST /tasks
Create a new task for the authenticated user

#### Headers
- Authorization: Bearer {jwt_token}

#### Request
```json
{
  "title": "New task title",
  "description": "Optional task description"
}
```

#### Response (201)
```json
{
  "id": 3,
  "title": "New task title",
  "description": "Optional task description",
  "is_completed": false,
  "user_id": 1,
  "created_at": "2026-02-05T12:00:00Z",
  "updated_at": "2026-02-05T12:00:00Z"
}
```

#### Response (422)
```json
{
  "detail": "Validation error for title or other fields"
}
```

#### Frontend Implementation
- Use in Task creation modal/form
- Handle optimistic updates
- Show success/error feedback

### GET /tasks/{task_id}
Retrieve a specific task for the authenticated user

#### Path Parameters
- task_id: integer - The ID of the task to retrieve

#### Headers
- Authorization: Bearer {jwt_token}

#### Response (200)
```json
{
  "id": 1,
  "title": "Complete project proposal",
  "description": "Finish the project proposal document",
  "is_completed": false,
  "user_id": 1,
  "created_at": "2026-02-05T10:30:00Z",
  "updated_at": "2026-02-05T10:30:00Z"
}
```

#### Response (404)
```json
{
  "detail": "Task not found"
}
```

#### Frontend Implementation
- Use for task detail view
- Handle loading and error states

### PUT /tasks/{task_id}
Update an existing task for the authenticated user

#### Path Parameters
- task_id: integer - The ID of the task to update

#### Headers
- Authorization: Bearer {jwt_token}

#### Request
```json
{
  "title": "Updated task title",
  "description": "Updated task description",
  "is_completed": true
}
```

#### Response (200)
```json
{
  "id": 1,
  "title": "Updated task title",
  "description": "Updated task description",
  "is_completed": true,
  "user_id": 1,
  "created_at": "2026-02-05T10:30:00Z",
  "updated_at": "2026-02-05T14:20:00Z"
}
```

#### Response (404)
```json
{
  "detail": "Task not found"
}
```

#### Frontend Implementation
- Use in Task editing modal/form
- Handle optimistic updates
- Show success/error feedback

### PATCH /tasks/{task_id}/complete
Toggle the completion status of a task

#### Path Parameters
- task_id: integer - The ID of the task to update

#### Headers
- Authorization: Bearer {jwt_token}

#### Request
```json
{
  "is_completed": true
}
```

#### Response (200)
```json
{
  "id": 1,
  "title": "Complete project proposal",
  "description": "Finish the project proposal document",
  "is_completed": true,
  "user_id": 1,
  "created_at": "2026-02-05T10:30:00Z",
  "updated_at": "2026-02-05T14:25:00Z"
}
```

#### Response (404)
```json
{
  "detail": "Task not found"
}
```

#### Frontend Implementation
- Use for task completion toggle
- Handle optimistic updates
- Visual feedback for completion state

### DELETE /tasks/{task_id}
Delete a specific task for the authenticated user

#### Path Parameters
- task_id: integer - The ID of the task to delete

#### Headers
- Authorization: Bearer {jwt_token}

#### Response (204)
Empty response body

#### Response (404)
```json
{
  "detail": "Task not found"
}
```

#### Frontend Implementation
- Use for task deletion
- Confirmation dialog
- Handle optimistic updates
- Show undo option

## Health Check Endpoint

### GET /
Root endpoint for health check

#### Response (200)
```json
{
  "message": "Welcome to the Todo API"
}
```

### GET /health
Health check endpoint

#### Response (200)
```json
{
  "status": "healthy",
  "version": "0.1.0"
}
```

## Error Handling

### Common HTTP Status Codes
- 200: Success for GET, PUT, PATCH requests
- 201: Success for POST requests (resource created)
- 204: Success for DELETE requests (no content)
- 400: Bad Request - malformed request or validation error
- 401: Unauthorized - missing or invalid authentication
- 403: Forbidden - insufficient permissions
- 404: Not Found - requested resource doesn't exist
- 422: Unprocessable Entity - validation error for request body
- 500: Internal Server Error

### Frontend Error Handling Strategy
1. **Network Errors**: Show user-friendly message and retry option
2. **Authentication Errors**: Redirect to login page
3. **Validation Errors**: Highlight specific fields with error messages
4. **Resource Not Found**: Show appropriate empty state or redirect
5. **Server Errors**: Show generic error message with option to try again

## Frontend API Client Implementation

### Axios Configuration
```typescript
const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_BASE_URL || 'http://localhost:8000/api/v1',
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor to add auth token
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('auth_token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Redirect to login
      localStorage.removeItem('auth_token');
      window.location.href = '/auth/login';
    }
    return Promise.reject(error);
  }
);
```

### React Query Integration
```typescript
const queryClient = new QueryClient();

// For server state management and caching
export const useTasksQuery = () => {
  return useQuery<Task[]>({
    queryKey: ['tasks'],
    queryFn: () => apiClient.get('/tasks').then(res => res.data),
  });
};
```