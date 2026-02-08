# Data Model: Backend for Todo Application

## User Entity

**Purpose**: Represents an authenticated individual with unique token for session management and data isolation (as specified in feature spec)

### Fields
- `id`: Integer, Primary Key, Auto-increment
- `email`: String (255), Unique, Indexed, Required
- `hashed_password`: String (255), Required
- `created_at`: DateTime, Default: current timestamp, Required
- `updated_at`: DateTime, Auto-updated, Required
- `is_active`: Boolean, Default: True

### Relationships
- `tasks`: One-to-Many relationship with Task entity (back_populates: "user")

### Constraints
- Email must be unique across all users
- Email must follow valid email format (validated at application level)
- Password must be securely hashed before storage

## Task Entity

**Purpose**: Represents a task item owned by a specific user, with properties like title, description, completion status, and timestamps (as specified in feature spec)

### Fields
- `id`: Integer, Primary Key, Auto-increment
- `title`: String (255), Required
- `description`: Text, Optional (nullable)
- `is_completed`: Boolean, Default: False
- `user_id`: Integer, Foreign Key referencing User.id, Required
- `created_at`: DateTime, Default: current timestamp, Required
- `updated_at`: DateTime, Auto-updated, Required

### Relationships
- `user`: Many-to-One relationship with User entity (back_populates: "tasks")

### Constraints
- Each task must belong to exactly one user (enforced by foreign key)
- Title cannot be empty
- Only the owner of a task can view, update, or delete it (enforced by application logic)

## Authentication Session

**Purpose**: Represents a validated authentication state that grants access to protected routes and user-specific data (as specified in feature spec)

### Notes
- This will be implemented using JWT tokens stored client-side
- Token validation will occur via middleware on protected endpoints
- No persistent storage needed as JWTs are stateless
- Contains user identity and expiry information encoded in the token

## Database Schema Relations

```
Users (1) <---> (*) Tasks
PK: id      FK: user_id -> Users.id
```

### Access Control Rules
1. A user can only access tasks where user_id equals their own user ID
2. A user can only modify/delete their own tasks
3. Users cannot view or modify other users' tasks
4. Admin privileges are not implemented in Phase II scope (per constitution scope enforcement)

## Validation Rules

### User Validation
- Email: Must be valid email format (RFC 5322 compliant)
- Password: Must meet minimum security requirements (to be defined in implementation)
- Active status: Only active users can authenticate

### Task Validation
- Title: Required, maximum 255 characters
- Description: Optional, maximum 1000 characters
- Completion status: Boolean, default false
- Ownership: Task must belong to authenticated user making request

## Indexing Strategy

### Required Indexes
- User.email: Unique index for fast lookup during authentication
- Task.user_id: Index for efficient retrieval of user-specific tasks
- Task.created_at: Index for chronological ordering and filtering

### Composite Indexes
- (Task.user_id, Task.is_completed): For efficient retrieval of user's completed/incomplete tasks
- (Task.user_id, Task.created_at): For chronological listing of user's tasks