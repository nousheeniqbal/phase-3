# Data Model: Todo Full-Stack Web Application – Backend (Phase II)

## Core Entities

### User
Represents an authenticated user in the system, identified by the user ID extracted from JWT claims.

**Fields**:
- `id`: int (Primary Key) - Unique identifier for the user in our application database (derived from Better Auth token)
- `email`: str (Unique) - User's email address from Better Auth token
- `hashed_password`: str - Placeholder field (empty for Better Auth users)
- `is_active`: bool - Whether the user account is active (default: True)
- `created_at`: datetime - Timestamp when user record was created
- `updated_at`: datetime - Timestamp when user record was last updated

**Relationships**:
- One-to-many with Task (user.tasks)

**Indexes**:
- Primary key index on `id`
- Unique index on `email`

### Task
Represents a todo item with properties like title, description, status, and a reference to the owning user.

**Fields**:
- `id`: int (Primary Key) - Unique identifier for the task
- `title`: str - Task title (min_length: 1, max_length: 255)
- `description`: Optional[str] - Task description (max_length: 1000, nullable)
- `is_completed`: bool - Whether the task is completed (default: False)
- `user_id`: int (Foreign Key) - Reference to the owning user (references User.id)
- `created_at`: datetime - Timestamp when task was created (indexed)
- `updated_at`: datetime - Timestamp when task was last updated

**Relationships**:
- Many-to-one with User (task.user)

**Indexes**:
- Primary key index on `id`
- Index on `user_id` for efficient user-based queries
- Index on `created_at` for sorting/filtering
- Index on `is_completed` for status filtering

## Validation Rules

### User Validation
- Email must match standard email format
- Email must be unique across all users
- User must be active to perform operations

### Task Validation
- Title must be 1-255 characters long
- Description can be up to 1000 characters if provided
- Task must belong to the authenticated user
- User can only access/update/delete their own tasks

## State Transitions

### Task States
- **Incomplete** (default): `is_completed = False`
- **Complete**: `is_completed = True`

State changes are triggered by:
- Creating a new task: Always starts as incomplete
- Toggling completion status: Switches between complete/incomplete states
- Updating task status via PATCH endpoint

## Data Integrity Constraints

### Foreign Key Constraints
- `tasks.user_id` references `users.id` with CASCADE delete on user removal
- Ensures referential integrity between tasks and users

### Business Logic Constraints
- All queries are filtered by user_id to enforce user isolation
- Cross-user access attempts return 404 (not found) to prevent information leakage
- Soft deletes could be implemented by adding `is_deleted` field if needed

## Security Considerations

### Access Control
- All queries must be filtered by `user_id` derived from JWT token
- Direct access to tasks without proper user context is prohibited
- Authorization happens at the service layer before database operations

### Data Isolation
- Users can only access their own tasks through proper authentication
- No cross-user queries allowed in any endpoint
- Database queries are scoped to authenticated user in service layer