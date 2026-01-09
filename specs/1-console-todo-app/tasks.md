---

description: "Task list for Console Todo Application"
---

# Tasks: Console Todo Application

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan with src/models/, src/services/, src/store/, src/cli/, tests/unit/, tests/integration/
- [ ] T002 Initialize Python 3.13+ project with standard library dependencies only
- [ ] T003 [P] Configure pytest for testing in tests/ directory

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T004 Create Todo entity model in src/models/todo.py with id, title, status, description fields
- [ ] T005 Create TodoStore in-memory storage in src/store/todo_store.py with dictionary structure
- [ ] T006 Implement ID generation mechanism in src/store/id_generator.py
- [ ] T007 Create TodoService in src/services/todo_service.py with basic CRUD operations
- [ ] T008 Create CLI interface skeleton in src/cli/todo_cli.py with command loop
- [ ] T009 Implement error handling utilities in src/utils/error_handler.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add New Todo Item (Priority: P1) 🎯 MVP

**Goal**: Enable users to add new todo items to their list through the console interface

**Independent Test**: Can be fully tested by running the application, entering the add command with a description, and verifying that a new todo item appears in the list with a unique ID and pending status.

### Implementation for User Story 1

- [ ] T010 [P] [US1] Implement add_todo method in src/services/todo_service.py
- [ ] T011 [P] [US1] Implement add functionality in src/store/todo_store.py
- [ ] T012 [US1] Connect add command in src/cli/todo_cli.py to service layer
- [ ] T013 [US1] Add validation for empty titles in src/services/todo_service.py
- [ ] T014 [US1] Test add functionality with unit tests in tests/unit/test_todo_service.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - View Todo List (Priority: P2)

**Goal**: Allow users to view all their todo items with their IDs, descriptions, and current status

**Independent Test**: Can be tested by adding some todo items, then using the view command to display them, verifying that all items appear with correct details.

### Implementation for User Story 2

- [ ] T015 [P] [US2] Implement get_all_todos method in src/services/todo_service.py
- [ ] T016 [P] [US2] Implement get_all functionality in src/store/todo_store.py
- [ ] T017 [US2] Implement get_by_status functionality in src/store/todo_store.py
- [ ] T018 [US2] Connect view command in src/cli/todo_cli.py to service layer
- [ ] T019 [US2] Test view functionality with unit tests in tests/unit/test_todo_service.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Todo as Complete (Priority: P3)

**Goal**: Allow users to mark existing todo items as complete using their ID

**Independent Test**: Can be tested by adding a todo item, using the complete command with its ID, and verifying that its status changes to "complete".

### Implementation for User Story 3

- [ ] T020 [P] [US3] Implement mark_complete method in src/services/todo_service.py
- [ ] T021 [P] [US3] Implement update functionality in src/store/todo_store.py
- [ ] T022 [US3] Connect complete command in src/cli/todo_cli.py to service layer
- [ ] T023 [US3] Add validation for existing IDs in src/services/todo_service.py
- [ ] T024 [US3] Test mark complete functionality with unit tests in tests/unit/test_todo_service.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Update Todo Description (Priority: P4)

**Goal**: Allow users to update the description of existing todo items using their ID

**Independent Test**: Can be tested by adding a todo item, updating its description, and verifying that only the description changed while other properties remain the same.

### Implementation for User Story 4

- [ ] T025 [P] [US4] Implement update_todo method in src/services/todo_service.py
- [ ] T026 [US4] Connect update command in src/cli/todo_cli.py to service layer
- [ ] T027 [US4] Add validation for empty titles in src/services/todo_service.py
- [ ] T028 [US4] Test update functionality with unit tests in tests/unit/test_todo_service.py

**Checkpoint**: At this point, User Stories 1, 2, 3 AND 4 should all work independently

---

## Phase 7: User Story 5 - Delete Todo Item (Priority: P5)

**Goal**: Allow users to remove existing todo items using their ID

**Independent Test**: Can be tested by adding a todo item, deleting it by ID, and verifying that it no longer appears in the list.

### Implementation for User Story 5

- [ ] T029 [P] [US5] Implement delete_todo method in src/services/todo_service.py
- [ ] T030 [P] [US5] Implement delete functionality in src/store/todo_store.py
- [ ] T031 [US5] Connect delete command in src/cli/todo_cli.py to service layer
- [ ] T032 [US5] Test delete functionality with unit tests in tests/unit/test_todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase 8: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] T033 [P] Add comprehensive error handling for invalid commands in src/cli/todo_cli.py
- [ ] T034 [P] Add command validation and help functionality in src/cli/todo_cli.py
- [ ] T035 Implement integration tests in tests/integration/test_todo_app.py
- [ ] T036 Add main entry point in src/main.py
- [ ] T037 Run quickstart validation to ensure all commands work as expected
- [ ] T038 Code cleanup and documentation updates

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in priority order (P1 → P2 → P3 → P4 → P5)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### Within Each User Story

- Models before services
- Services before CLI integration
- Core implementation before validation
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can potentially start (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel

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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Add User Story 5 → Test independently → Deploy/Demo
7. Each story adds value without breaking previous stories

### Parallel Example: User Story 1

```bash
# Launch all components for User Story 1 together:
Task: "Implement add_todo method in src/services/todo_service.py"
Task: "Implement add functionality in src/store/todo_store.py"
```

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests pass after each task or logical group
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence