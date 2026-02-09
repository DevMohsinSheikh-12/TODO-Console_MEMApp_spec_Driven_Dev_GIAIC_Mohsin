## Tasks: Todo CLI Application

### Feature Overview
- **Feature**: Todo CLI Application
- **Branch**: 1-todo-cli-app
- **Status**: Implementation Tasks

### Dependencies
- User Story 1 (Add Tasks) must be completed before US2, US3, US4, US5
- Foundational components (data model, storage) must be completed before user stories

### Parallel Execution Opportunities
- Task model and storage implementation can run in parallel with CLI implementation
- Individual command implementations can be developed in parallel after foundational components exist

### Implementation Strategy
- MVP: Implement User Story 1 (Add Tasks) with minimal functionality
- Incremental delivery: Add one user story at a time with full functionality
- Test each user story independently before moving to the next

---

## Phase 1: Setup

- [X] T001 Create project structure: pyproject.toml, README.md, qwen.md, CONSTITUTION.md
- [X] T002 Initialize UV project with Python 3.13+ configuration
- [X] T003 Create src/todo_app/ directory structure with __init__.py files

## Phase 2: Foundational Components

- [X] T004 [P] Create Task dataclass in src/todo_app/task.py with id, title, description, completed, created_at
- [X] T005 [P] Create InMemoryTodoStore class in src/todo_app/storage.py with CRUD methods
- [X] T006 [P] Set up basic CLI framework in src/todo_app/cli.py

## Phase 3: User Story 1 - Add New Tasks (P1)

- [X] T007 [US1] Implement add command in CLI to create tasks with required title and optional description
- [X] T008 [US1] Add validation to ensure title is provided when adding tasks
- [X] T009 [US1] Handle quoted arguments properly for titles and descriptions with spaces
- [X] T010 [US1] Test adding tasks with title only
- [X] T011 [US1] Test adding tasks with title and description
- [X] T012 [US1] Test error handling when no title is provided

## Phase 4: User Story 2 - View All Tasks (P1)

- [X] T013 [US2] Implement list command in CLI to display all tasks
- [X] T014 [US2] Format output as a readable table with ID, Status, Title, Description, Created columns
- [X] T015 [US2] Display status as [ ] for pending and ✓ for completed tasks
- [X] T016 [US2] Handle case when no tasks exist (display "No tasks found")
- [X] T017 [US2] Test viewing tasks with different statuses
- [X] T018 [US2] Test viewing empty task list

## Phase 5: User Story 3 - Update Existing Tasks (P2)

- [X] T019 [US3] Implement update command in CLI to modify task title and/or description by ID
- [X] T020 [US3] Support update syntax: update <id> title "new title" desc "new description"
- [X] T021 [US3] Handle partial updates (only title or only description)
- [X] T022 [US3] Validate that the task ID exists before updating
- [X] T023 [US3] Test updating task title only
- [X] T024 [US3] Test updating task description only
- [X] T025 [US3] Test updating both title and description
- [X] T026 [US3] Test error handling when updating non-existent task

## Phase 6: User Story 4 - Delete Tasks (P2)

- [X] T027 [US4] Implement delete command in CLI to remove tasks by ID
- [X] T028 [US4] Support multiple aliases: delete, del, remove
- [X] T029 [US4] Validate that the task ID exists before deletion
- [X] T030 [US4] Test deleting existing tasks
- [X] T031 [US4] Test error handling when deleting non-existent task
- [X] T032 [US4] Verify deleted tasks no longer appear in list

## Phase 7: User Story 5 - Mark Tasks Complete/Incomplete (P2)

- [X] T033 [US5] Implement complete command in CLI to toggle task completion status by ID
- [X] T034 [US5] Support multiple aliases: complete, done, toggle
- [X] T035 [US5] Validate that the task ID exists before toggling status
- [X] T036 [US5] Test toggling status from pending to complete
- [X] T037 [US5] Test toggling status from complete to pending
- [X] T038 [US5] Test error handling when toggling non-existent task

## Phase 8: CLI Enhancement & Error Handling

- [X] T039 Implement help command showing syntax examples for each command
- [X] T040 Implement quit/exit/q commands to exit the application
- [X] T041 Add proper error handling for invalid command syntax
- [X] T042 Display user-friendly error messages without stack traces
- [X] T043 Implement persistent REPL loop that continues until user exits
- [X] T044 Test all command aliases work correctly
- [X] T045 Test error handling for various invalid inputs

## Phase 9: Polish & Cross-Cutting Concerns

- [X] T046 Add type hints throughout the codebase
- [X] T047 Add Google-style docstrings to all classes and methods
- [X] T048 Ensure code follows PEP 8 style guidelines with snake_case naming
- [X] T049 Test complete workflow: add, list, update, delete, toggle, list
- [X] T050 Update README.md with setup and run instructions
- [X] T051 Final integration testing of all features
- [X] T052 Code review and refinement

---

### Independent Test Criteria

**User Story 1 Test**: Can be fully tested by adding tasks with various titles and descriptions, verifying they appear in the list command output.

**User Story 2 Test**: Can be fully tested by adding tasks and then viewing the list to confirm they appear correctly formatted.

**User Story 3 Test**: Can be fully tested by adding a task, updating it, and verifying the changes appear when viewing the list.

**User Story 4 Test**: Can be fully tested by adding tasks, deleting one, and verifying it no longer appears in the list.

**User Story 5 Test**: Can be fully tested by adding a task, marking it complete, and verifying the status changes in the list view.

### Suggested MVP Scope

The MVP would include:
- T001-T006: Project setup and foundational components
- T007-T012: User Story 1 (Add tasks)
- T013-T018: User Story 2 (View tasks)
- T039, T040, T042, T043: Basic CLI functionality (help, quit, error handling)