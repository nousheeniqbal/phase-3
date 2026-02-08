---
id: 1
title: Update Todo Constitution
stage: constitution
date: 2026-02-05
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /sp.constitution
labels: [constitution, todo-app, hackathon]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 -
---

## Prompt

/sp.constitution

Project: Todo Full-Stack Web Application (Hackathon Phase II)

Objective:
Transform an existing console-based Todo application into a modern, multi-user, full-stack web application using a strictly spec-driven, agentic development workflow.

Core principles:
- Spec-Driven Development as the single source of truth
- Zero manual coding by humans; all implementation via autonomous agents
- Deterministic, zero-ambiguity specifications
- Strong separation of concerns between backend, authentication, and frontend
- Security-by-design with enforced user isolation
- Reproducibility of development steps and decisions

Development methodology:
- Mandatory workflow: Constitution → Specification → Plan → Tasks → Implementation
- No agent may write or modify code without an approved specification
- Refinements must occur at the specification level, never directly in code
- Each phase and spec must be completed and validated before proceeding

Key standards:
- All features must map directly to explicit requirements
- No feature invention or scope expansion beyond defined specs
- REST API behavior must be fully deterministic and documented
- Authentication and authorization must be enforced on every protected route
- Frontend must act only as a consumer of backend APIs
- Backend must never trust client-side user input for identity

Technology constraints:
Frontend:
- Next.js 16+ using App Router
- Better Auth for authentication
- JWT-based authentication flow

Backend:
- Python FastAPI
- SQLModel ORM
- Neon Serverless PostgreSQL database

Authentication & Security:
- Better Auth must issue JWT tokens
- JWT verification must occur on every API request
- Shared secret managed via environment variables
- Stateless authentication (no shared sessions between services)

Architectural constraints:
- Backend, frontend, and authentication layers must remain decoupled
- User identity must be derived exclusively from verified JWT tokens
- All task operations must be scoped to the authenticated user
- No cross-user data access under any circumstances

Scope enforcement:
- Phase II includes only basic-level Todo functionality
- No advanced features (sharing, roles, analytics, reminders, etc.)
- No future-phase features may leak into Phase II
- UI must prioritize correctness and clarity over visual complexity

Quality standards:
- API endpoints must return correct HTTP status codes
- Unauthorized requests must return 401 responses
- Database schema must enforce data integrity
- Frontend must be responsive and usable on desktop and mobile

Success criteria:
- All requirements implemented exactly as specified
- All API routes secured with JWT authentication
- Each user can only see and modify their own tasks
- Backend, frontend, and auth layers operate independently yet coherently
- Entire project can be reviewed, understood, and reproduced via specs alone
- Hackathon judges can trace every implementation decision back to a spec

## Response snapshot

Created a new constitution file for the Todo Full-Stack Web Application with comprehensive principles and guidelines covering:
- Spec-Driven Development as Single Source of Truth
- Zero Manual Coding by Humans
- Deterministic, Zero-Ambiguity Specifications
- Strict Separation of Concerns
- Security-by-Design with User Isolation
- REST API Determinism
- Technology stack requirements for frontend, backend, and authentication
- Development workflow with mandatory phase progression
- Quality standards and scope enforcement
- Governance guidelines

The constitution is versioned as 1.0.1 and follows all the requirements specified in the user input.

## Outcome

- ✅ Impact: Created complete project constitution with specific principles for the Todo Full-Stack Web Application
- 🧪 Tests: No tests needed for constitution creation
- 📁 Files: Updated .specify/memory/constitution.md with the new constitution
- 🔁 Next prompts: Proceed with creating spec, plan, and tasks based on this constitution
- 🧠 Reflection: Constitution now serves as the authoritative guide for the entire project lifecycle

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): PASS
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Begin creating the feature specification based on this constitution