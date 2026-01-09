# Research: Console Todo Application

## Decision: Architecture Pattern
**Rationale**: Selected layered architecture with clear separation between domain logic, application services, and CLI interface to satisfy the "Clean Architecture" principle from the constitution. This allows for easy extension in Phase II when migrating to FastAPI + SQLModel.

**Alternatives considered**: 
- Monolithic approach: Would violate clean architecture principles
- Event-driven architecture: Too complex for simple console application

## Decision: In-Memory Storage Implementation
**Rationale**: Using Python dictionaries and lists for storing todo items in memory, satisfying the "No persistence" constraint from the constitution. Provides fast access and modification operations.

**Alternatives considered**:
- File-based storage: Would violate the "No file system usage" constraint
- Database storage: Would violate the "No external databases" constraint

## Decision: Command-Line Interface Design
**Rationale**: Implementing a simple command loop that parses user input and routes to appropriate service functions. This satisfies the "Console interface" requirement while keeping I/O separate from business logic.

**Alternatives considered**:
- GUI interface: Would violate the "No UI frameworks" constraint
- Web interface: Would violate the "Console-only" requirement

## Decision: Error Handling Strategy
**Rationale**: Implementing comprehensive input validation and exception handling to satisfy the "Error Resilience" principle. All user inputs will be validated before processing, with clear error messages returned to the console.

**Alternatives considered**:
- Minimal error handling: Would violate the error resilience principle
- Generic exception handling: Might not provide sufficient user feedback

## Decision: ID Generation Method
**Rationale**: Using a simple incremental counter for generating unique IDs for todo items. This is deterministic and satisfies the "Deterministic Behavior" principle.

**Alternatives considered**:
- UUID generation: Would work but is overkill for a simple console app
- Random number generation: Would violate deterministic behavior principle