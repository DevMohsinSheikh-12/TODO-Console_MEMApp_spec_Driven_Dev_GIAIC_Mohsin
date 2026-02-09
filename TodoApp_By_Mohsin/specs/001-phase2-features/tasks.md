---

description: "Task list template for feature implementation"
---

# Tasks: Phase II - Enhanced Todo Features

**Input**: Design documents from `/specs/001-phase2-features/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- **Web app**: `backend/src/`, `frontend/src/`
- **Mobile**: `api/src/`, `ios/src/` or `android/src/`
- Paths shown below assume single project - adjust based on plan.md structure

<!--
  ============================================================================
  IMPORTANT: The tasks below are SAMPLE TASKS for illustration purposes only.

  The /sp.tasks command MUST replace these with actual tasks based on:
  - User stories from spec.md (with their priorities P1, P2, P3...)
  - Feature requirements from plan.md
  - Entities from data-model.md
  - Endpoints from contracts/

  Tasks MUST be organized by user story so each story can be:
  - Implemented independently
  - Tested independently
  - Delivered as an MVP increment

  DO NOT keep these sample tasks in the generated tasks.md file.
  ============================================================================
-->

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create project structure per implementation plan with proper src/todo_app/ layout
- [ ] T002 Initialize Python project with UV (uv init, pyproject.toml)
- [ ] T003 [P] Configure linting and formatting tools (black, ruff) to follow PEP 8 standards
- [ ] T004 [P] Set up proper Python type annotations configuration (__future__ import annotations)
- [ ] T005 [P] Configure Google-style docstring settings for documentation

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

Examples of foundational tasks (adjust based on your project):

- [X] T006 [P] Extend Task dataclass in src/todo_app/task.py with due_at, priority, and tags fields as specified in data-model.md
- [X] T007 [P] Extend InMemoryTodoStore class with set_due_date, set_priority, add_tag, remove_tag methods
- [X] T008 [P] Extend CLI command parsing infrastructure to handle named parameters
- [X] T009 Configure error handling to prevent stack traces from showing to users
- [X] T010 Setup proper type annotations throughout the codebase
- [X] T011 Implement Google-style docstrings for all public methods

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Enhanced Task Organization (Priority: P1) 🎯 MVP

**Goal**: Enable users to assign due dates to tasks so they can track deadlines and prioritize work effectively

**Independent Test**: Can be fully tested by adding tasks with due dates, viewing them in the list, and verifying they appear in the correct format.

### Tests for User Story 1 (OPTIONAL - only if tests requested) ⚠️

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T010 [P] [US1] Contract test for add command with due date in tests/contract/test_add_due_date.py
- [ ] T011 [P] [US1] Integration test for due date functionality in tests/integration/test_due_dates.py

### Implementation for User Story 1

- [X] T012 [P] [US1] Extend Task model with due_at field in src/todo_app/task.py
- [X] T013 [P] [US1] Create due date parsing utility in src/todo_app/utils/date_parser.py
- [X] T014 [US1] Implement due date functionality in InMemoryTodoStore in src/todo_app/storage.py
- [X] T015 [US1] Extend add command to accept due date parameter in src/todo_app/cli.py
- [X] T016 [US1] Extend update command to modify due date in src/todo_app/cli.py
- [X] T017 [US1] Update list output to show due date column in src/todo_app/cli.py
- [X] T018 [US1] Add validation and error handling for due dates in src/todo_app/cli.py

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Task Prioritization and Tagging (Priority: P1)

**Goal**: Enable users to assign priorities and tags to tasks so they can organize and filter them based on importance and category

**Independent Test**: Can be fully tested by adding tasks with priorities and tags, viewing them in the list, and verifying they appear correctly.

### Tests for User Story 2 (OPTIONAL - only if tests requested) ⚠️

- [ ] T019 [P] [US2] Contract test for add command with priority and tags in tests/contract/test_priority_tags.py
- [ ] T020 [P] [US2] Integration test for priority and tagging functionality in tests/integration/test_priorities_tags.py

### Implementation for User Story 2

- [X] T021 [P] [US2] Extend Task model with priority and tags fields in src/todo_app/task.py
- [X] T022 [US2] Implement priority and tag functionality in InMemoryTodoStore in src/todo_app/storage.py
- [X] T023 [US2] Extend add command to accept priority and tags parameters in src/todo_app/cli.py
- [X] T024 [US2] Extend update command to modify priority and tags in src/todo_app/cli.py
- [X] T025 [US2] Update list output to show priority and tags columns in src/todo_app/cli.py
- [X] T026 [US2] Add validation and error handling for priority and tags in src/todo_app/cli.py

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Search and Filter Capabilities (Priority: P2)

**Goal**: Enable users to search and filter tasks so they can quickly find specific tasks among many

**Independent Test**: Can be fully tested by creating multiple tasks, performing searches and filters, and verifying the correct subset is returned.

### Tests for User Story 3 (OPTIONAL - only if tests requested) ⚠️

- [ ] T027 [P] [US3] Contract test for search command in tests/contract/test_search.py
- [ ] T028 [P] [US3] Contract test for filter command in tests/contract/test_filter.py
- [ ] T029 [P] [US3] Integration test for search and filter functionality in tests/integration/test_search_filter.py

### Implementation for User Story 3

- [X] T030 [P] [US3] Implement search functionality in InMemoryTodoStore in src/todo_app/storage.py
- [X] T031 [US3] Implement filter functionality in InMemoryTodoStore in src/todo_app/storage.py
- [X] T032 [US3] Implement search command handler in src/todo_app/cli.py
- [X] T033 [US3] Implement filter command handler in src/todo_app/cli.py
- [X] T034 [US3] Add validation and error handling for search and filter in src/todo_app/cli.py

**Checkpoint**: At this point, User Stories 1, 2 AND 3 should all work independently

---

## Phase 6: User Story 4 - Sort Tasks (Priority: P3)

**Goal**: Enable users to sort tasks by different criteria so they can organize them in a way that makes sense for their workflow

**Independent Test**: Can be fully tested by creating multiple tasks, applying different sorts, and verifying the order changes appropriately.

### Tests for User Story 4 (OPTIONAL - only if tests requested) ⚠️

- [ ] T035 [P] [US4] Contract test for sort command in tests/contract/test_sort.py
- [ ] T036 [P] [US4] Integration test for sort functionality in tests/integration/test_sort.py

### Implementation for User Story 4

- [X] T037 [P] [US4] Implement sort functionality in InMemoryTodoStore in src/todo_app/storage.py
- [X] T038 [US4] Implement sort command handler in src/todo_app/cli.py
- [X] T039 [US4] Update list command to use current sort order in src/todo_app/cli.py
- [X] T040 [US4] Add validation and error handling for sort in src/todo_app/cli.py

**Checkpoint**: All user stories should now be independently functional

---

[Add more user story phases as needed, following the same pattern]

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T041 [P] Update help command to document new Phase II features in src/todo_app/cli.py
- [ ] T042 [P] Documentation updates in docs/
- [X] T043 Code cleanup and refactoring
- [X] T044 Performance optimization across all stories
- [ ] T045 [P] Additional unit tests (if requested) in tests/unit/
- [X] T046 Security hardening
- [X] T047 Run quickstart.md validation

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
- **User Story 2 (P1)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable
- **User Story 4 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2/US3 but should be independently testable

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
Task: "Contract test for add command with due date in tests/contract/test_add_due_date.py"
Task: "Integration test for due date functionality in tests/integration/test_due_dates.py"

# Launch all models for User Story 1 together:
Task: "Extend Task model with due_at field in src/todo_app/task.py"
Task: "Create due date parsing utility in src/todo_app/utils/date_parser.py"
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
5. Add User Story 4 → Test independently → Deploy/Demo
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
   - Developer D: User Story 4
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