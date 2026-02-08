# Frontend Data Model: Todo Application

## User Entity (Frontend Types)

**Purpose**: Represents an authenticated user in the frontend application

### TypeScript Interface
```typescript
interface User {
  id: number;
  email: string;
  createdAt: string; // ISO date string
  updatedAt: string; // ISO date string
}
```

### State Management
- Stored in Auth Context after successful authentication
- Retrieved from JWT token claims when needed
- Cached in memory during session lifetime

## Task Entity (Frontend Types)

**Purpose**: Represents a task item in the frontend application with properties matching backend API

### TypeScript Interface
```typescript
interface Task {
  id: number;
  title: string;
  description?: string | null;
  isCompleted: boolean;
  userId: number;
  createdAt: string; // ISO date string
  updatedAt: string; // ISO date string
}
```

### Form Types
```typescript
interface TaskFormData {
  title: string;
  description?: string;
}

interface TaskUpdateData extends Partial<TaskFormData> {
  isCompleted?: boolean;
}
```

## Authentication State

**Purpose**: Manages authentication state in the frontend application

### TypeScript Interface
```typescript
interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  isLoading: boolean;
  token: string | null;
}
```

### Actions
- LOGIN_SUCCESS: Set user and token
- LOGOUT: Clear user and token
- TOKEN_REFRESH: Update token
- SET_LOADING: Update loading state

## API Response Structures

### Authentication Responses
```typescript
interface LoginResponse {
  access_token: string;
  token_type: string;
}

interface RegisterResponse extends LoginResponse {}
```

### Task API Responses
```typescript
// GET /tasks returns Task[]
// POST /tasks returns Task
// GET /tasks/{id} returns Task
// PUT /tasks/{id} returns Task
// PATCH /tasks/{id}/complete returns Task
```

## Form Validation Schemas

### User Registration Form
- email: Required, valid email format
- password: Required, minimum 8 characters

### Task Creation Form
- title: Required, maximum 255 characters
- description: Optional, maximum 1000 characters

### Task Update Form
- title: Optional, if provided must be 1-255 characters
- description: Optional, maximum 1000 characters
- isCompleted: Optional, boolean

## Error Response Format

### API Error Response
```typescript
interface ApiErrorResponse {
  detail: string; // Human-readable error message
}
```

### Validation Error Response
```typescript
interface ValidationErrorResponse {
  detail: string; // General error
  body?: Array<{
    loc: string[]; // Location of error
    msg: string;   // Error message
    type: string;  // Error type
  }>;
}
```

## UI State Management

### Task List State
```typescript
interface TaskListState {
  tasks: Task[];
  loading: boolean;
  error: string | null;
  filters: {
    completed?: boolean;
    search?: string;
  };
  pagination: {
    page: number;
    limit: number;
    total: number;
  };
}
```

### Form State
```typescript
interface FormState {
  loading: boolean;
  error: string | null;
  success: boolean;
}
```

## Local Storage Keys

### Persistent Data
- `auth_token`: JWT token storage (secure)
- `user_preferences`: User interface preferences
- `recent_tasks`: Recently viewed tasks (optional)

### Session Data
- `temp_form_data`: Temporary form data during navigation
- `last_visited_route`: Last visited protected route for redirect after login