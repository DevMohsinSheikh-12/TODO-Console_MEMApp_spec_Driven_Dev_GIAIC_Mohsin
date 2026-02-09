---

description: "Task list for implementing file persistence in Todo Evolution"
---

# Tasks: File Persistence for Todo Evolution

**Input**: Design documents from `/specs/002-file-persistence/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, quickstart.md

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

- [x] T006 [P] Implement Task dataclass in src/todo_app/task.py with id, title, description, completed, created_at, due_at, priority, tags, recurrence, last_completed, and reminder_triggered fields
- [x] T007 [P] Implement PersistentTodoStore class with add, get_by_id, update, delete, list_all, toggle_complete, load_from_file, and save_to_file methods
- [x] T008 [P] Setup CLI command parsing infrastructure with file persistence support
- [x] T009 Configure error handling to prevent stack traces from showing to users
- [x] T010 Setup proper type annotations throughout the codebase
- [x] T011 Implement Google-style docstrings for all public methods
- [x] T012 Verify implementation complies with current active phase requirements (Phase III)
- [x] T013 Implement graceful shutdown handling with signal/atexit for auto-saving

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Persistent Task Management (Priority: P1) 🎯 MVP

**Goal**: Enable tasks to persist across application restarts so users don't lose their work when closing the application.

**Independent Test**: The application should save tasks to the `todo_data.json` file when changes are made and load them back when restarted.

### Implementation for User Story 1

- [x] T014 [P] [US1] Implement load_from_file method in src/todo_app/storage.py to load tasks from JSON file
- [x] T015 [P] [US1] Implement save_to_file method in src/todo_app/storage.py to save tasks to JSON file
- [x] T016 [US1] Update PersistentTodoStore constructor in src/todo_app/storage.py to auto-load on initialization
- [x] T017 [US1] Update all mutating methods in src/todo_app/storage.py to call save_to_file after changes
- [x] T018 [US1] Implement atexit registration in src/todo_app/storage.py for graceful shutdown saving
- [x] T019 [US1] Add signal handling for Ctrl+C in src/todo_app/storage.py to save before exit
- [x] T020 [US1] Update main.py to initialize PersistentTodoStore with data file parameter
- [x] T021 [US1] Test that tasks persist across application restarts

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Graceful Error Handling (Priority: P2)

**Goal**: Ensure the application handles corrupted or missing data files gracefully so that the application remains usable.

**Independent Test**: The application should start normally even if the data file is missing or corrupted, with appropriate user messaging.

### Implementation for User Story 2

- [x] T022 [P] [US2] Add file existence check in load_from_file method in src/todo_app/storage.py
- [x] T023 [US2] Add JSON parsing error handling in load_from_file method in src/todo_app/storage.py
- [x] T024 [US2] Implement user-friendly error messages for missing/corrupted files in src/todo_app/storage.py
- [x] T025 [US2] Add logging for file operation errors in src/todo_app/storage.py
- [x] T026 [US2] Test application behavior with missing data file
- [x] T027 [US2] Test application behavior with corrupted data file

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Automatic Saving (Priority: P3)

**Goal**: Ensure changes to tasks are automatically saved so that users don't lose work if the application crashes.

**Independent Test**: After performing any task modification (add, update, delete, complete), the changes should be reflected in the `todo_data.json` file.

### Implementation for User Story 3

- [x] T028 [P] [US3] Verify all mutating methods in src/todo_app/storage.py call save_to_file after changes
- [x] T029 [US3] Add file write error handling in save_to_file method in src/todo_app/storage.py
- [x] T030 [US3] Test that changes are saved immediately after each operation
- [x] T031 [US3] Test that all tasks are saved on graceful exit (quit command)
- [x] T032 [US3] Test that all tasks are saved on Ctrl+C exit

**Checkpoint**: All user stories should now be independently functional

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [ ] TXXX [P] Documentation updates in docs/
- [ ] TXXX Code cleanup and refactoring
- [ ] TXXX Performance optimization across all stories
- [ ] TXXX [P] Additional unit tests (if requested) in tests/unit/
- [ ] TXXX Security hardening
- [ ] TXXX Run quickstart.md validation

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

- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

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
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence