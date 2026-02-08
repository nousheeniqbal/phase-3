<!-- SYNC IMPACT REPORT
Version change: N/A -> 1.0.0
Modified principles: N/A (new constitution)
Added sections: All principles and sections for AI Todo Chatbot Integration project
Removed sections: None
Templates requiring updates: ✅ updated (plan-template.md, spec-template.md, tasks-template.md)
Follow-up TODOs: None
-->

# AI Todo Chatbot Integration Constitution
<!-- AI Todo Chatbot Integration for The Evolution of Todo-Phase III:Full-Stack Web Application -->

## Core Principles

### Spec-driven development
<!-- I. Spec-Driven Development -->
All features, including AI chatbot integration, must start with structured specifications using Spec-Kit Plus conventions, ensuring seamless extension of Phase II's full-stack architecture (Next.js frontend, FastAPI backend, SQLModel ORM, Neon Serverless PostgreSQL, Better Auth with JWT).
<!-- Every feature starts with a detailed specification; Specifications must include user stories, acceptance criteria, examples, and request/response formats; Clear purpose required with testable requirements -->

### Integration fidelity
<!-- II. Integration Fidelity -->
The AI Todo Chatbot must integrate directly into the existing Phase II backend without new services—reuse and extend REST endpoints, database models, authentication, and MCP tools while adapting for conversational natural language processing.
<!-- Existing architecture components must be reused; New services are prohibited unless explicitly approved; Clear integration points defined with backward compatibility maintained -->

### AI adaptation accuracy
<!-- III. AI Adaptation Accuracy (NON-NEGOTIABLE) -->
Replace all OpenAI dependencies in the Agents SDK with Cohere API (COHERE_API_KEY=your-cohere-api-key-here) for LLM tasks like intent detection, tool chaining, response generation, and agent reasoning; ensure specs describe exact adaptations (e.g., cohere.chat for message handling, cohere.generate for tool selection).
<!-- All OpenAI references must be replaced with Cohere API; Specifications must explicitly detail API adaptations; Zero tolerance for OpenAI dependencies in production code -->

### Stateless and scalable design
<!-- IV. Stateless and Scalable Design -->
Emphasize stateless endpoints (e.g., /api/{user_id}/chat) that persist conversation state in the database, with MCP tools operating statelessly and storing/retrieving from Neon DB.
<!-- All endpoints must be stateless; Conversation state stored in database; Horizontal scaling must be supported; MCP tools must not maintain in-memory state -->

### Security and user isolation
<!-- V. Security and User Isolation -->
Enforce JWT authentication (from Better Auth) in all chatbot interactions, tools, and database operations to ensure user-specific data access.
<!-- JWT authentication required for all endpoints; User data must be properly isolated; Authentication must be validated on every request; No cross-user data access permitted -->

### Source and tool traceability
<!-- VI. Source and Tool Traceability -->
MCP tools must be defined with parameters, returns, examples, and DB interactions; prioritize peer-like rigor in descriptions for reproducibility.
<!-- All MCP tools must have complete documentation; Parameters, returns, and side effects must be clearly defined; Examples required for all tools; Reproducibility is mandatory -->

## Additional Standards and Constraints

### Specification Requirements
All specifications must include clear user stories, acceptance criteria, examples, request/response formats, and tool definitions (for MCP tools like add_task, list_tasks). Reference existing specs: Use @specs/path/to/file.md notation for cross-references (e.g., @specs/api/rest-endpoints.md for reusing Phase II APIs).

### AI Framework Compliance
Specs for agent behaviors must detail Cohere API usage (e.g., adapting OpenAI Agents SDK code to Cohere endpoints for runners, tool invocation, and error handling); prefer Cohere for natural language commands, confirmations, and chaining multiple tools.

### Implementation Constraints
- No manual coding: All implementation must derive from specs via Agentic Dev Stack (spec → plan → tasks → Claude Code).
- Phase integration: Limit to extending Phase II (no Phase IV Kubernetes unless specified); word count per spec file: 500-1,500 words equivalent in detail.
- Minimum elements per spec: 5 user stories, 10 acceptance criteria, 3 examples per tool/feature, at least 5 references to other specs.
- AI API restriction: Exclusively use Cohere API key for all LLM calls; no OpenAI calls allowed—specs must explicitly note adaptations (e.g., map OpenAI chat completions to Cohere's equivalents).
- Database extensions: Add conversation and message models linked to users/tasks, but reuse existing tasks schema.

## Development Workflow

### Success Criteria
- All specs verifiable against Phase II/III docs (e.g., seamless backend integration confirmed in architecture specs).
- Zero inconsistencies in AI adaptations (e.g., Cohere fully replaces OpenAI without functional loss).
- Passes review for completeness: Specs cover full conversational flow, stateless cycles, natural language examples, and MCP tool composition.
- Implementation readiness: Specs enable Claude Code to generate code that resumes conversations post-restart, handles errors gracefully, and scales horizontally.
- Overall project alignment: Ensures the chatbot manages tasks via natural language while maintaining Phase II's security, persistence, and multi-user support.

### Quality Gates
- Specifications must pass completeness review before implementation begins
- All AI adaptations must be verified against Cohere API documentation
- Security requirements must be validated by automated checks
- Integration fidelity must be confirmed through architecture review

## Governance
Constitution supersedes all other practices; Amendments require documentation, approval, and migration plan. All PRs/reviews must verify compliance with these principles; Complexity must be justified with clear benefits; Use specification documents for runtime development guidance.

**Version**: 1.0.0 | **Ratified**: 2026-02-07 | **Last Amended**: 2026-02-07
<!-- Version: 1.0.0 | Ratified: 2026-02-07 | Last Amended: 2026-02-07 -->
