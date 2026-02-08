# Research: Backend Architecture for Todo Application

## Decision: Task Schema fields and relationships
**Rationale**: Based on the functional requirements (FR-003, FR-004) and user stories, the Task entity needs specific fields to support the core functionality of creating, viewing, updating, deleting, and marking tasks as complete.

**Fields identified**:
- id: Unique identifier for each task
- title: The main text of the task (required)
- description: Optional detailed description of the task
- is_completed: Boolean indicating completion status
- user_id: Foreign key linking to the user who owns the task
- created_at: Timestamp of when the task was created
- updated_at: Timestamp of when the task was last updated

**Relationships**:
- Task belongs to User (many-to-one relationship)
- User has many Tasks

## Decision: Error-handling strategy and HTTP status usage
**Rationale**: Following REST API best practices and the requirements for protecting routes (FR-002), proper HTTP status codes must be returned to enable frontend error handling and ensure consistent behavior.

**HTTP Status Codes**:
- 200: Successful GET, PUT, PATCH requests
- 201: Successful POST request (resource created)
- 204: Successful DELETE request (no content to return)
- 400: Bad Request (malformed request, validation errors)
- 401: Unauthorized (JWT token missing or invalid)
- 403: Forbidden (user lacks permission for requested resource)
- 404: Not Found (requested resource doesn't exist)
- 422: Unprocessable Entity (validation errors for request body)
- 500: Internal Server Error (unexpected server errors)

**Error Handling Strategy**:
- Use FastAPI's built-in exception handlers and custom HTTPException for consistent error responses
- Return standardized error response format with error details
- Implement JWT validation middleware to protect all routes requiring authentication
- Log errors appropriately for debugging while not exposing sensitive information to clients

## Decision: Database schema design
**Rationale**: Following the security-by-design principle from the constitution and requirement for user isolation (FR-004), the database must enforce user-scoped data access at the model level.

**User Model**:
- id: Primary key
- email: User's email address (unique, indexed)
- hashed_password: Securely hashed password
- created_at: Account creation timestamp
- is_active: Boolean to track account status

**Task Model**:
- Built with SQLModel to leverage both SQLAlchemy ORM and Pydantic validation
- Includes foreign key relationship to User for proper scoping
- Implements indexes for efficient querying by user_id
- Includes soft validation at the model level to prevent inconsistent states

## Decision: API Contract Structure
**Rationale**: To support the frontend requirements and maintain consistency with REST principles, the API endpoints will follow standard patterns while ensuring security and proper user isolation.

**Endpoints planned**:
- POST /auth/register - User registration
- POST /auth/login - User authentication
- GET /tasks - Retrieve user's tasks
- POST /tasks - Create new task for authenticated user
- GET /tasks/{task_id} - Retrieve specific task
- PUT /tasks/{task_id} - Update specific task
- PATCH /tasks/{task_id}/complete - Mark task as complete/incomplete
- DELETE /tasks/{task_id} - Delete specific task

All protected endpoints will require valid JWT token in Authorization header.