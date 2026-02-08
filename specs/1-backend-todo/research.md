# Research Findings: Todo Full-Stack Web Application – Backend (Phase II)

## JWT Library Selection

**Decision**: pyjwt for simplicity and speed with HS256 algorithm
**Rationale**: pyjwt is lightweight, well-maintained, and sufficient for JWT validation without encryption needs. It has a simpler API compared to python-jose and integrates well with FastAPI security patterns.
**Alternatives considered**:
- python-jose[cryptography]: More comprehensive but heavier than needed for simple validation
- authlib: Feature-rich but overkill for basic JWT validation
- custom implementation: Would introduce security risks

## Database URL Configuration

**Decision**: Rename provided Neon URL to standard DATABASE_URL for SQLModel compatibility
**Rationale**: Standardizes configuration and ensures compatibility with existing SQLModel patterns. Most examples and documentation use DATABASE_URL as the standard environment variable name.
**Alternatives considered**:
- Keep original DATA_BASE_URL: Would be non-standard and confusing
- Use multiple variables: Would add unnecessary complexity

## User Model Strategy

**Decision**: Define lightweight User model with id:str as PK for potential future expansion
**Rationale**: Need a minimal model for data association while maintaining compatibility with Better Auth JWT payload. The model serves as a bridge between our application data and Better Auth user identities.
**Alternatives considered**:
- No User model: Would break data relationships and make user isolation impossible
- Full authentication model: Would duplicate Better Auth functionality unnecessarily

## Error Response Format

**Decision**: Standardized JSON with {"detail":"message"} and appropriate status codes
**Rationale**: Maintains FastAPI conventions while providing clear error information. Users of the API will expect FastAPI's standard error format.
**Alternatives considered**:
- Custom error formats: Would break API consistency and developer expectations
- Plain text responses: Would not follow REST conventions

## Route Organization

**Decision**: Single tasks router for simplicity, with clear separation from auth
**Rationale**: Reduces complexity while maintaining modularity. For a small API with one main resource (tasks), a single router keeps things simple.
**Alternatives considered**:
- Split routes across multiple files: Would add unnecessary complexity for this scope
- Combined auth/tasks router: Would mix concerns inappropriately

## Session Management

**Decision**: Per-request async session dependency for best practices
**Rationale**: Ensures proper cleanup and resource management. Each request gets a fresh session that's properly closed after the request completes.
**Alternatives considered**:
- Global sessions: Poor resource management and thread safety issues
- Connection pooling without per-request lifecycle: Would risk session state leakage

## Better Auth Integration Pattern

**Decision**: JWT verification using BETTER_AUTH_SECRET environment variable
**Rationale**: Secure approach that verifies tokens issued by Better Auth without duplicating authentication logic. Maintains the security benefits of the external auth provider.
**Alternatives considered**:
- Internal authentication system: Would defeat the purpose of using Better Auth
- Session-based approach: Would contradict the requirement for stateless backend
- Direct user ID passing: Would bypass security validation entirely

## Neon PostgreSQL Configuration

**Decision**: Use connection pooling with appropriate pool size and connection recycling
**Rationale**: Neon PostgreSQL is a serverless database that benefits from proper connection management to optimize costs and performance.
**Alternatives considered**:
- No connection pooling: Would create new connections for each request
- Static connections: Would waste resources and potentially hit limits