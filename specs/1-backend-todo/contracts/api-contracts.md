# API Contracts: Todo Full-Stack Web Application – Backend (Phase II)

## Authentication & Security

All endpoints require JWT authentication via Better Auth. Requests must include:
- Header: `Authorization: Bearer <JWT_TOKEN>`
- Token verified using `BETTER_AUTH_SECRET` environment variable
- User identity extracted from token claims (`sub` field)

Unauthorized requests return `401 Unauthorized` with:
```json
{
  "detail": "Could not validate credentials"
}
```

Unauthorized access to resources owned by other users returns `404 Not Found` to prevent information disclosure.

## Endpoints

### Health Check
```
GET /
```
**Description**: Root endpoint for health check
**Response**: `200 OK`
**Body**:
```json
{
  "message": "Welcome to the Todo API"
}
```

```
GET /health
```
**Description**: Health check endpoint
**Response**: `200 OK`
**Body**:
```json
{
  "status": "healthy",
  "version": "0.1.0"
}
```

### Authentication
```
GET /auth/me
```
**Description**: Get current user information from JWT token
**Headers**: `Authorization: Bearer <JWT>`
**Response**: `200 OK`
**Body**:
```json
{
  "id": 123,
  "email": "user@example.com",
  "is_active": true
}
```
**Errors**:
- `401 Unauthorized`: Invalid or missing token

### Tasks Management

```
GET /tasks/
```
**Description**: Get all tasks for the authenticated user
**Headers**: `Authorization: Bearer <JWT>`
**Query Parameters**:
- `completed`: Filter by completion status (optional, boolean)
- `limit`: Maximum number of results (optional, default: 50)
- `offset`: Number of records to skip (optional, default: 0)
**Response**: `200 OK`
**Body**:
```json
[
  {
    "id": 1,
    "title": "Sample task",
    "description": "Task description",
    "is_completed": false,
    "user_id": 123,
    "created_at": "2023-01-01T00:00:00",
    "updated_at": "2023-01-01T00:00:00"
  }
]
```
**Errors**:
- `401 Unauthorized`: Invalid or missing token

```
POST /tasks/
```
**Description**: Create a new task for the authenticated user
**Headers**: `Authorization: Bearer <JWT>`
**Request Body**:
```json
{
  "title": "New task",
  "description": "Task description"
}
```
**Response**: `201 Created`
**Body**:
```json
{
  "id": 1,
  "title": "New task",
  "description": "Task description",
  "is_completed": false,
  "user_id": 123,
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```
**Errors**:
- `401 Unauthorized`: Invalid or missing token
- `422 Unprocessable Entity`: Invalid request body

```
GET /tasks/{task_id}
```
**Description**: Get a specific task by ID for the authenticated user
**Path Parameter**: `task_id` (integer)
**Headers**: `Authorization: Bearer <JWT>`
**Response**: `200 OK`
**Body**:
```json
{
  "id": 1,
  "title": "Sample task",
  "description": "Task description",
  "is_completed": false,
  "user_id": 123,
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-01T00:00:00"
}
```
**Errors**:
- `401 Unauthorized`: Invalid or missing token
- `404 Not Found`: Task not found (either doesn't exist or doesn't belong to user)

```
PUT /tasks/{task_id}
```
**Description**: Update a specific task for the authenticated user
**Path Parameter**: `task_id` (integer)
**Headers**: `Authorization: Bearer <JWT>`
**Request Body**:
```json
{
  "title": "Updated task",
  "description": "Updated description",
  "is_completed": true
}
```
**Response**: `200 OK`
**Body**:
```json
{
  "id": 1,
  "title": "Updated task",
  "description": "Updated description",
  "is_completed": true,
  "user_id": 123,
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-02T00:00:00"
}
```
**Errors**:
- `401 Unauthorized`: Invalid or missing token
- `404 Not Found`: Task not found (either doesn't exist or doesn't belong to user)
- `422 Unprocessable Entity`: Invalid request body

```
PATCH /tasks/{task_id}/complete
```
**Description**: Toggle completion status of a task for the authenticated user
**Path Parameter**: `task_id` (integer)
**Headers**: `Authorization: Bearer <JWT>`
**Request Body**:
```json
{
  "is_completed": true
}
```
**Response**: `200 OK`
**Body**:
```json
{
  "id": 1,
  "title": "Sample task",
  "description": "Task description",
  "is_completed": true,
  "user_id": 123,
  "created_at": "2023-01-01T00:00:00",
  "updated_at": "2023-01-02T00:00:00"
}
```
**Errors**:
- `401 Unauthorized`: Invalid or missing token
- `404 Not Found`: Task not found (either doesn't exist or doesn't belong to user)
- `422 Unprocessable Entity`: Invalid request body

```
DELETE /tasks/{task_id}
```
**Description**: Delete a specific task for the authenticated user
**Path Parameter**: `task_id` (integer)
**Headers**: `Authorization: Bearer <JWT>`
**Response**: `204 No Content`
**Errors**:
- `401 Unauthorized`: Invalid or missing token
- `404 Not Found`: Task not found (either doesn't exist or doesn't belong to user)

## Common Error Responses

### 401 Unauthorized
Returned when no valid authentication token is provided or token is invalid/expired.

```json
{
  "detail": "Could not validate credentials"
}
```

### 404 Not Found
Returned when a requested resource does not exist OR does not belong to the authenticated user.

```json
{
  "detail": "Task not found"
}
```

### 422 Unprocessable Entity
Returned when request body contains invalid data.

```json
{
  "detail": [
    {
      "loc": ["body", "title"],
      "msg": "Field required",
      "type": "value_error.missing"
    }
  ]
}
```

## Data Models

### TaskCreate
Request model for creating a new task.
```json
{
  "title": "string (1-255 chars)",
  "description": "string (optional, max 1000 chars)"
}
```

### TaskUpdate
Request model for updating a task.
```json
{
  "title": "string (optional, 1-255 chars)",
  "description": "string (optional, max 1000 chars)",
  "is_completed": "boolean (optional)"
}
```

### TaskPatch
Request model for patching task completion status.
```json
{
  "is_completed": "boolean (optional)"
}
```

### TaskRead
Response model for task data.
```json
{
  "id": "integer",
  "title": "string",
  "description": "string (nullable)",
  "is_completed": "boolean",
  "user_id": "integer",
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

## Security Considerations

1. **User Isolation**: All operations are scoped to the authenticated user. Users cannot access tasks belonging to other users.

2. **Information Disclosure Prevention**: When a user attempts to access another user's task, the API returns 404 Not Found instead of 403 Forbidden to prevent enumeration attacks.

3. **JWT Validation**: All requests to protected endpoints require valid JWT tokens issued by Better Auth.

4. **Rate Limiting**: Not implemented in this version but recommended for production deployments.

5. **Input Validation**: All inputs are validated using Pydantic models to prevent injection attacks.