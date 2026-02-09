---

description: "Task list template for feature implementation"
---

# Tasks: Console Todo App

**Input**: Design documents from `/specs/1-console-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Constitution Alignment**: All tasks must align with core principles outlined in constitution.md
**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Constitution Compliance Check

*GATE: All tasks must pass this check before implementation begins.*

- **Simplicity First**: Tasks avoid unnecessary complexity for current phase
- **Incremental Architecture Evolution**: Tasks build appropriately on previous phases
- **Separation of Concerns**: Tasks maintain clear component boundaries
- **Production-Minded Design**: Tasks follow production-quality standards
- **AI-Native Integration**: AI-related tasks follow safe, deterministic patterns
- **Phase-Based Development**: Task scope aligns with current phase requirements

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project structure per implementation plan in src/
- [x] T002 [P] Create models directory in src/models/
- [x] T003 [P] Create services directory in src/services/
- [x] T004 [P] Create cli directory in src/cli/
- [x] T005 [P] Create tests directory with unit and integration subdirectories

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T006 Create Todo model in src/models/todo.py
- [x] T007 Create TodoService class in src/services/todo_service.py
- [x] T008 Create main CLI controller in src/cli/main.py
- [x] T009 Setup in-memory storage mechanism in src/services/todo_service.py
- [x] T010 Create basic menu system in src/cli/main.py

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Todo Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to perform all 5 basic operations (Add, View, Update, Delete, Mark Complete) with in-memory persistence

**Independent Test**: The application can be run and all 5 basic operations can be performed successfully without errors.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

- [x] T011 [P] [US1] Unit test for Todo model in tests/unit/models/test_todo.py
- [x] T012 [P] [US1] Unit test for TodoService add_todo method in tests/unit/services/test_todo_service.py
- [x] T013 [P] [US1] Unit test for TodoService view_todos method in tests/unit/services/test_todo_service.py
- [x] T014 [P] [US1] Unit test for TodoService update_todo method in tests/unit/services/test_todo_service.py
- [x] T015 [P] [US1] Unit test for TodoService delete_todo method in tests/unit/services/test_todo_service.py
- [x] T016 [P] [US1] Unit test for TodoService mark_complete method in tests/unit/services/test_todo_service.py
- [x] T017 [US1] Integration test for complete user workflow in tests/integration/test_cli_flow.py

### Implementation for User Story 1

- [x] T018 [P] [US1] Implement Todo model with id, title, description, completed status in src/models/todo.py
- [x] T019 [US1] Implement add_todo method in src/services/todo_service.py
- [x] T020 [US1] Implement view_todos method in src/services/todo_service.py
- [x] T021 [US1] Implement update_todo method in src/services/todo_service.py
- [x] T022 [US1] Implement delete_todo method in src/services/todo_service.py
- [x] T023 [US1] Implement mark_complete method in src/services/todo_service.py
- [x] T024 [US1] Implement add todo functionality in CLI menu in src/cli/main.py
- [x] T025 [US1] Implement view todos functionality in CLI menu in src/cli/main.py
- [x] T026 [US1] Implement update todo functionality in CLI menu in src/cli/main.py
- [x] T027 [US1] Implement delete todo functionality in CLI menu in src/cli/main.py
- [x] T028 [US1] Implement mark complete functionality in CLI menu in src/cli/main.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Interactive CLI Experience (Priority: P2)

**Goal**: Provide a user-friendly menu interface that guides users through available operations

**Independent Test**: The application presents a clear menu interface when launched, allowing users to navigate between operations using numbered selections.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [x] T029 [P] [US2] Unit test for CLI menu display in tests/unit/cli/test_main.py
- [x] T030 [P] [US2] Integration test for menu navigation in tests/integration/test_cli_flow.py

### Implementation for User Story 2

- [x] T031 [US2] Enhance CLI menu with clear options and instructions in src/cli/main.py
- [x] T032 [US2] Implement input validation for menu selection in src/cli/main.py
- [x] T033 [US2] Add error handling for invalid menu selections in src/cli/main.py
- [x] T034 [US2] Improve user prompts with clear instructions in src/cli/main.py
- [x] T035 [US2] Add confirmation prompts for destructive operations (delete) in src/cli/main.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Session Persistence (Priority: P3)

**Goal**: Maintain task data consistency throughout the application session

**Independent Test**: Tasks added during a session remain available for viewing, updating, deleting, and marking complete throughout the same session.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [x] T036 [P] [US3] Unit test for in-memory storage persistence in tests/unit/services/test_todo_service.py
- [x] T037 [US3] Integration test for session data consistency in tests/integration/test_cli_flow.py

### Implementation for User Story 3

- [x] T038 [US3] Ensure in-memory store maintains state during session in src/services/todo_service.py
- [x] T039 [US3] Add session lifecycle management in src/cli/main.py
- [x] T040 [US3] Implement data validation to maintain consistency in src/services/todo_service.py

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T041 [P] Add comprehensive error handling throughout application
- [x] T042 [P] Add logging functionality for debugging
- [x] T043 [P] Add input sanitization and validation
- [x] T044 [P] Code cleanup and refactoring
- [x] T045 [P] Documentation updates in README.md
- [x] T046 Run quickstart.md validation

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
Task: "Unit test for Todo model in tests/unit/models/test_todo.py"
Task: "Unit test for TodoService add_todo method in tests/unit/services/test_todo_service.py"
Task: "Unit test for TodoService view_todos method in tests/unit/services/test_todo_service.py"

# Launch all models for User Story 1 together:
Task: "Implement Todo model with id, title, description, completed status in src/models/todo.py"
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