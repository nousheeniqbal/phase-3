---
description: "Task list for backend implementation of Todo application"
---

# Tasks: Backend for Todo Application

**Input**: Design documents from `/specs/1-frontend-todo/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create backend directory structure per implementation plan
- [X] T002 Initialize Python project with FastAPI, SQLModel, and related dependencies in backend/requirements.txt
- [X] T003 [P] Configure linting and formatting tools (black, ruff) in backend/pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Setup database configuration and connection in backend/src/core/database.py
- [X] T005 [P] Implement JWT authentication framework in backend/src/core/security.py
- [X] T006 [P] Setup API routing structure in backend/src/main.py
- [X] T007 Create base models and database entities in backend/src/models/
- [X] T008 Configure error handling and logging infrastructure in backend/src/core/config.py
- [X] T009 Setup environment configuration management in backend/.env.example

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Authentication and Registration (Priority: P1) 🎯 MVP

**Goal**: Enable new users to create accounts and authenticate securely to access todo management features

**Independent Test**: Can be fully tested by registering a new user, verifying the signup forms work properly with validation, and ensuring authentication works correctly with the backend API integration.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests first, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for auth endpoints in backend/tests/contract/test_auth.py
- [ ] T011 [P] [US1] Integration test for user registration flow in backend/tests/integration/test_auth.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Create User model in backend/src/models/user.py
- [X] T013 [P] [US1] Create authentication service in backend/src/services/auth.py
- [X] T014 [US1] Implement registration endpoint in backend/src/api/auth.py
- [X] T015 [US1] Implement login endpoint in backend/src/api/auth.py
- [X] T016 [US1] Add password hashing and validation logic in backend/src/core/security.py
- [X] T017 [US1] Add JWT token creation and validation in backend/src/core/security.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Todo Management Dashboard (Priority: P1)

**Goal**: Allow authenticated users to create, view, update, delete, and mark todo items as complete with proper user isolation

**Independent Test**: Can be fully tested by adding, viewing, updating, deleting, and marking complete various todo items with visual feedback, all secured by authentication.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T018 [P] [US2] Contract test for task endpoints in backend/tests/contract/test_tasks.py
- [ ] T019 [P] [US2] Integration test for task management flow in backend/tests/integration/test_tasks.py

### Implementation for User Story 2

- [X] T020 [P] [US2] Create Task model in backend/src/models/task.py
- [X] T021 [P] [US2] Create task service in backend/src/services/task_service.py
- [X] T022 [US2] Implement JWT middleware for protected routes in backend/src/core/security.py
- [X] T023 [US2] Implement GET /tasks endpoint in backend/src/api/tasks.py
- [X] T024 [US2] Implement POST /tasks endpoint in backend/src/api/tasks.py
- [X] T025 [US2] Implement GET /tasks/{task_id} endpoint in backend/src/api/tasks.py
- [X] T026 [US2] Implement PUT /tasks/{task_id} endpoint in backend/src/api/tasks.py
- [X] T027 [US2] Implement PATCH /tasks/{task_id}/complete endpoint in backend/src/api/tasks.py
- [X] T028 [US2] Implement DELETE /tasks/{task_id} endpoint in backend/src/api/tasks.py
- [X] T029 [US2] Add user authorization checks to ensure user isolation in backend/src/services/task_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Enhanced Features (Priority: P2)

**Goal**: Provide enhanced task management features and ensure proper error handling and security

**Independent Test**: Can be tested by verifying all API endpoints return proper HTTP status codes and handle edge cases correctly.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T030 [P] [US3] Contract test for error handling in backend/tests/contract/test_errors.py
- [ ] T031 [P] [US3] Integration test for security scenarios in backend/tests/integration/test_security.py

### Implementation for User Story 3

- [ ] T032 [P] [US3] Add task filtering and pagination to GET /tasks in backend/src/api/tasks.py
- [ ] T033 [US3] Add proper HTTP status codes and error responses in backend/src/api/tasks.py
- [ ] T034 [US3] Add comprehensive validation to all task endpoints in backend/src/api/tasks.py
- [ ] T035 [US3] Add database indexes based on data-model requirements in backend/src/models/task.py
- [ ] T036 [US3] Add rate limiting and security headers to API in backend/src/main.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T037 [P] Documentation updates in backend/docs/
- [X] T038 Code cleanup and refactoring
- [X] T039 Performance optimization across all stories
- [X] T040 [P] Additional unit tests (if requested) in backend/tests/unit/
- [X] T041 Security hardening
- [X] T042 Run quickstart.md validation
- [X] T043 Add Alembic migration files in backend/alembic/versions/
- [X] T044 Set up Docker configuration in backend/docker-compose.yml
- [X] T045 Update README with backend setup instructions

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
Task: "Contract test for auth endpoints in backend/tests/contract/test_auth.py"
Task: "Integration test for user registration flow in backend/tests/integration/test_auth.py"

# Launch all models for User Story 1 together:
Task: "Create User model in backend/src/models/user.py"
Task: "Create authentication service in backend/src/services/auth.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence