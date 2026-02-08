# Implementation Tasks: Todo Full-Stack Web Application – Backend (Phase II)

## Feature: Secure FastAPI Backend with Better Auth JWT and Neon PostgreSQL

This document outlines the testable tasks for implementing the secure FastAPI backend with Better Auth JWT integration and Neon PostgreSQL persistence.

## Dependencies

- **User Story 1 depends on**: Foundational phase tasks
- **User Story 2 depends on**: Foundational phase tasks
- **User Story 3 depends on**: User Story 1 and User Story 2
- **Polish phase depends on**: All user stories completion

## Parallel Execution Opportunities

Each user story can be developed in parallel after the foundational phase. Within each story, tasks like models, services, and API endpoints can be developed in parallel as they follow the layered architecture pattern.

## Implementation Strategy

1. **MVP Approach**: Start with User Story 1 (secure task management) as it forms the foundation
2. **Incremental Delivery**: Each user story delivers a complete, testable feature
3. **Security First**: Authentication (User Story 2) is implemented early as it's required for other features
4. **Data Integrity**: Database persistence (User Story 3) ensures all operations are properly stored

---

## Phase 1: Setup Tasks

- [X] T001 Initialize project structure with proper directory layout per plan.md
- [X] T002 [P] Set up requirements.txt with FastAPI, SQLModel, PyJWT, python-jose[cryptography]
- [X] T003 [P] Create .env.example with required environment variables (DATABASE_URL, BETTER_AUTH_SECRET, BETTER_AUTH_URL)
- [X] T004 [P] Create main.py with basic FastAPI application structure
- [X] T005 Create gitignore file with Python/Docker/IDE exclusions
- [X] T006 Initialize pyproject.toml with project metadata and dependencies

## Phase 2: Foundational Tasks

- [X] T010 [P] Create src/core/config.py with Settings class for environment variables
- [X] T011 [P] Create src/core/database.py with async SQLModel engine and session management
- [X] T012 [P] Create src/core/security.py with JWT token validation utilities
- [X] T013 [P] Configure CORS middleware in main.py for frontend integration
- [X] T014 [P] Add health check endpoints (/ and /health) to main.py
- [X] T015 Create base models in src/models/__init__.py

## Phase 3: User Story 1 - Secure Task Management (Priority: P1)

### Story Goal
As a logged-in user, I want to securely manage my tasks through the backend API so that I can create, read, update, and delete my personal tasks with confidence that my data is protected and isolated from other users.

### Independent Test Criteria
- Authenticate with JWT token and perform CRUD operations
- Verify users can only access their own tasks
- Confirm data persists correctly in the database

- [X] T020 [P] [US1] Create src/models/task.py with Task model per data-model.md
- [X] T021 [P] [US1] Create src/models/user.py with User model per data-model.md
- [X] T022 [P] [US1] Create Pydantic models (TaskCreate, TaskUpdate, TaskPatch, TaskRead) in src/models/task.py
- [X] T023 [US1] Create src/services/task_service.py with user-isolated CRUD operations
- [X] T024 [US1] Implement TaskService.create_task() method with user_id association
- [X] T025 [US1] Implement TaskService.get_tasks() method with user filtering
- [X] T026 [US1] Implement TaskService.get_task_by_id() method with ownership validation
- [X] T027 [US1] Implement TaskService.update_task() method with ownership validation
- [X] T028 [US1] Implement TaskService.patch_task_completion() method with ownership validation
- [X] T029 [US1] Implement TaskService.delete_task() method with ownership validation
- [X] T030 [US1] Create src/api/tasks.py with GET /tasks/ endpoint
- [X] T031 [US1] Create src/api/tasks.py with POST /tasks/ endpoint
- [X] T032 [US1] Create src/api/tasks.py with GET /tasks/{task_id} endpoint
- [X] T033 [US1] Create src/api/tasks.py with PUT /tasks/{task_id} endpoint
- [X] T034 [US1] Create src/api/tasks.py with PATCH /tasks/{task_id}/complete endpoint
- [X] T035 [US1] Create src/api/tasks.py with DELETE /tasks/{task_id} endpoint
- [X] T036 [US1] Add tasks router to main.py
- [X] T037 [US1] Implement query filtering by user_id in all task endpoints

## Phase 4: User Story 2 - JWT-Based Authentication (Priority: P1)

### Story Goal
As a user, I want my requests to be authenticated using JWT tokens so that I can securely interact with the backend API without maintaining server-side sessions.

### Independent Test Criteria
- Send requests with valid/invalid JWT tokens
- Verify only valid tokens grant access to protected resources

- [X] T040 [P] [US2] Enhance src/core/security.py with get_current_user dependency
- [X] T041 [US2] Implement JWT token extraction from Authorization header in security.py
- [X] T042 [US2] Implement token verification using BETTER_AUTH_SECRET in security.py
- [X] T043 [US2] Implement user identity extraction from JWT claims in security.py
- [X] T044 [US2] Create src/services/auth.py with user record management
- [X] T045 [US2] Implement ensure_user_exists() in auth service
- [X] T046 [US2] Add auth endpoints to src/api/auth.py with GET /auth/me
- [X] T047 [US2] Apply JWT authentication to all task endpoints using Depends(get_current_user)
- [X] T048 [US2] Implement proper 401 Unauthorized responses for invalid tokens
- [X] T049 [US2] Create authentication middleware for token validation

## Phase 5: User Story 3 - Data Persistence with PostgreSQL (Priority: P2)

### Story Goal
As a user, I want my task data to be reliably stored and retrieved from a PostgreSQL database so that my data persists across sessions and is available when I return to the application.

### Independent Test Criteria
- Create tasks and verify they're stored in PostgreSQL
- Retrieve tasks and confirm they match what was sent to the API

- [X] T050 [P] [US3] Configure Neon PostgreSQL connection settings in config.py
- [X] T051 [US3] Set up database table creation on application startup
- [X] T052 [US3] Create proper database indexes per data-model.md (user_id, created_at, is_completed)
- [X] T053 [US3] Implement connection pooling settings for Neon in database.py
- [X] T054 [US3] Test data persistence across application restarts
- [X] T055 [US3] Implement proper transaction handling in task_service.py
- [X] T056 [US3] Add database constraint validation per data-model.md
- [X] T057 [US3] Implement proper error handling for database operations

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T060 Implement standardized error responses per API contracts
- [X] T061 Add comprehensive input validation with Pydantic models
- [X] T062 Implement proper logging configuration
- [X] T063 Add request/response validation middleware
- [X] T064 Optimize database queries to prevent N+1 issues
- [X] T065 Add API documentation with proper examples
- [X] T066 Create comprehensive README.md with setup instructions
- [X] T067 Implement proper shutdown handling for database connections
- [X] T068 Add security headers and configurations
- [X] T069 Perform security audit to ensure no data leakage paths
- [X] T070 Create Docker configuration files
- [X] T071 Add proper testing configuration with pytest
- [X] T072 Complete IMPLEMENTATION_LOG.md with all phase completions
- [X] T073 Final validation of user isolation and security requirements
- [X] T074 Prepare demo documentation and notes