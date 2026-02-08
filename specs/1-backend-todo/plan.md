# Implementation Plan: Todo Full-Stack Web Application – Backend (Phase II)

**Branch**: `1-backend-todo` | **Date**: 2026-02-06 | **Spec**: [specs/1-backend-todo/spec.md](../1-backend-todo/spec.md)

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Secure FastAPI backend with JWT authentication using Better Auth, Neon PostgreSQL persistence, and strict user isolation. Implements full CRUD operations for tasks with proper authentication and authorization. All endpoints secured with JWT verification to prevent cross-user data access.

## Technical Context

**Language/Version**: Python 3.11
**Primary Dependencies**: FastAPI, SQLModel, PyJWT, python-jose[cryptography]
**Storage**: Neon PostgreSQL database
**Testing**: pytest for unit/integration testing
**Target Platform**: Linux server (containerizable)
**Project Type**: Backend web service
**Performance Goals**: Sub-200ms response times for API operations, 100+ concurrent users
**Constraints**: <200ms p95 latency, JWT-based auth only (no sessions), strict user data isolation
**Scale/Scope**: Individual user task management, 10k+ users supported

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Spec-Driven Development: Following approved specification in spec.md
- ✅ Zero Manual Coding: Using autonomous agents for all implementation
- ✅ Deterministic Specifications: All features explicitly defined in spec
- ✅ Separation of Concerns: Clear backend/frontend separation
- ✅ Security-by-Design: JWT authentication with user isolation enforced
- ✅ REST API Determinism: Well-defined endpoints with correct status codes
- ✅ Compliance with Technology Stack: Using FastAPI, SQLModel, Neon PostgreSQL

## Project Structure

### Documentation (this feature)
```text
specs/1-backend-todo/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)
```text
backend/
├── src/
│   ├── models/
│   │   ├── user.py      # User model for data association
│   │   └── task.py      # Task model with user relationship
│   ├── services/
│   │   ├── auth.py      # Authentication service (Better Auth integration)
│   │   └── task_service.py  # Task business logic with user isolation
│   ├── api/
│   │   ├── auth.py      # Authentication endpoints
│   │   └── tasks.py     # Task CRUD endpoints
│   └── core/
│       ├── config.py    # Settings and environment variables
│       ├── security.py  # JWT validation and auth utilities
│       └── database.py  # Database connection and session management
├── main.py              # Application entry point
├── requirements.txt     # Dependencies
├── .env.example         # Environment variables template
├── README.md            # Setup and usage instructions
└── tests/               # Test suite
```

**Structure Decision**: Backend web service structure chosen to provide secure API endpoints for task management with proper user isolation. FastAPI framework selected for performance and automatic API documentation generation.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| Multiple validation layers | Security necessity | Single-layer auth would create vulnerabilities |
| Better Auth JWT integration | User identity consistency | Rolling custom auth would be less secure |

## Phase 0: Research Findings

### JWT Library Choice
Decision: pyjwt vs python-jose[cryptography] - Chosen pyjwt for simplicity and speed with HS256 algorithm
Rationale: pyjwt is lightweight, well-maintained, and sufficient for JWT validation without encryption needs
Alternatives considered: python-jose[cryptography] (heavier but more features), authlib (overkill for simple validation)

### Database URL Handling
Decision: Rename provided Neon URL to standard DATABASE_URL for SQLModel compatibility
Rationale: Standardizes configuration and ensures compatibility with existing SQLModel patterns
Alternatives considered: Using original DATA_BASE_URL (non-standard) or keeping multiple variables

### User Model Strategy
Decision: Define lightweight User model with id:str as PK for potential future expansion
Rationale: Minimal model for user association while maintaining compatibility with Better Auth JWT payload
Alternatives considered: No User model (would break data relationships) or full authentication model (unnecessary complexity)

### Error Response Format
Decision: Standardized JSON with {"detail":"message"} and appropriate status codes
Rationale: Maintains FastAPI conventions while providing clear error information
Alternatives considered: Custom error formats (would break API consistency)

### Route Organization
Decision: Single tasks router for simplicity, with clear separation from auth
Rationale: Reduces complexity while maintaining modularity
Alternatives considered: Split routes across multiple files (unnecessary complexity for this scope)

### Session Management
Decision: Per-request async session dependency for best practices
Rationale: Ensures proper cleanup and resource management
Alternatives considered: Global sessions (poor resource management)

## Phase 1: Design & Contracts

### Data Model (data-model.md)
- User entity: Lightweight model with id (str/int conversion), email, and active status
- Task entity: Contains title, description, completion status, foreign key to User, timestamps
- Relationships: One-to-many (User to Tasks) with proper indexing
- Constraints: All required fields validated, proper indices on user_id and timestamps

### API Contracts (contracts/)
- POST /tasks/: Create task with JWT validation, returns 201 on success
- GET /tasks/: Retrieve user's tasks with filtering options, JWT validation, returns 200
- GET /tasks/{id}: Retrieve specific task, validates ownership, returns 200/404
- PUT /tasks/{id}: Update specific task, validates ownership, returns 200/404
- PATCH /tasks/{id}/complete: Toggle completion status, validates ownership, returns 200/404
- DELETE /tasks/{id}: Delete specific task, validates ownership, returns 204/404
- All endpoints require Authorization: Bearer <JWT>, return 401 for invalid/unauthorized requests

## Phase 2: Implementation Steps (to be detailed in tasks.md)

### Phase 1A: Foundation & Configuration
1. Set up FastAPI app with proper configuration
2. Load environment variables including Better Auth secrets
3. Configure async SQLModel engine with Neon DATABASE_URL
4. Create base models and database utilities

### Phase 1B: Database Models & Schema
1. Define SQLModel for User (minimal model for data association)
2. Define SQLModel for Task with user_id foreign key
3. Create proper indexes for performance
4. Set up table creation on startup

### Phase 1C: JWT Authentication Middleware
1. Implement reusable dependency for JWT extraction
2. Verify tokens with BETTER_AUTH_SECRET
3. Decode user_id from payload
4. Validate against path parameters with proper HTTP exceptions

### Phase 1D: Core Task Router
1. Create tasks router with all 6 endpoints
2. Inject current_user and db session dependencies
3. Define proper response models

### Phase 1E: CRUD Operations Implementation
1. Write async query logic for each endpoint
2. Ensure all operations filter by authenticated user_id
3. Implement proper validation and error handling

### Phase 1F: Error Handling & Responses
1. Standardize HTTPException usage across all endpoints
2. Consistent JSON response format
3. Input validation with Pydantic models

### Phase 1G: Integration & Security Polish
1. Final security review to ensure no data leakage paths
2. Add basic health check endpoint
3. Ensure CORS configuration for frontend integration
4. Performance optimizations

### Phase 1H: Final Validation & Full-Stack Readiness
1. Comprehensive testing of all scenarios
2. Simulate frontend integration
3. Confirm persistence and user isolation
4. Prepare demo documentation